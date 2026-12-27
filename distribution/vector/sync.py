#!/usr/bin/env python3
"""署名済み APK を検証し、Vector の配布先と照合・同期する。"""

import argparse
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen
from zipfile import BadZipFile, ZipFile

CATALOG = Path(__file__).with_name("modules.json")
VERSION_TAG = re.compile(r"([1-9][0-9]*)-[A-Za-z0-9._+-]+")
ENTRY_POINTS = {"META-INF/xposed/java_init.list", "META-INF/xposed/native_init.list",
                "assets/xposed_init"}


class SyncError(Exception):
    """ログに表示してよい、機密情報を含まないエラー。"""


class ApiError(SyncError):
    def __init__(self, status, detail="", retry_after=""):
        self.status = status
        self.limited = status == 429 or (
            status == 403 and "rate limit" in detail.lower()
        )
        self.transient = self.limited or status == 408 or 500 <= status < 600
        self.delay = int(retry_after) if str(retry_after).isdigit() else 0
        if self.limited:
            reason = "API の利用制限です。解除後に再実行してください"
        elif status == 401:
            reason = "トークンが無効または期限切れです。再発行してシークレットを更新してください"
        elif status == 403:
            reason = "権限不足です。Contents の書き込み権限と組織の承認を確認してください"
        elif status == 404:
            reason = "対象が見つかりません。リポジトリ名とトークンのアクセス範囲を確認してください"
        else:
            reason = "GitHub への要求に失敗しました"
        super().__init__(f"HTTP {status} {reason}")


def retry(operation):
    for attempt in range(4):
        try:
            return operation()
        except ApiError as error:
            if not error.transient or attempt == 3:
                raise
            delay = max(error.delay, (60 if error.limited else 2) * 2**attempt)
        except (OSError, http.client.HTTPException, subprocess.TimeoutExpired):
            if attempt == 3:
                raise SyncError("通信に繰り返し失敗しました。接続を確認してください") from None
            delay = 2 ** (attempt + 1)
        time.sleep(delay)


def api_once(endpoint, method="GET", **fields):
    args = ["gh", "api", "--hostname", "github.com", "--method", method, endpoint]
    payload = None
    if fields:
        args.extend(["--input", "-"])
        payload = json.dumps(fields).encode()
    result = subprocess.run(args, input=payload, capture_output=True, timeout=120)
    if result.returncode:
        # gh の出力に含まれる URL や応答本文はログに転記しない。
        detail = result.stderr.decode(errors="replace")
        if match := re.search(r"HTTP(?:/[\d.]+)? (\d{3})", detail):
            raise ApiError(int(match[1]), detail)
        if re.search(r"timeout|timed out|connection|EOF|no such host|network|TLS|dial tcp",
                     detail, re.I):
            raise ConnectionError
        raise SyncError("gh api が失敗しました。gh の設定と認証を確認してください")
    return json.loads(result.stdout)


def github(endpoint, method="GET", **fields):
    return retry(lambda: api_once(endpoint, method, **fields))


def check_auth(repo):
    if not os.getenv("GH_TOKEN", "").strip():
        raise SyncError("GH_TOKEN が未設定です。VECTOR_SYNC_TOKEN を登録して渡してください")
    if github(f"repos/{repo}").get("permissions", {}).get("push") is not True:
        raise SyncError("push 権限がありません。配布先への書き込み権限を付与してください")
    # permissions.push はトークンではなくユーザー本人の権限なので、これだけでは書き込めるか分からない。
    # Fine-grained PAT の対象外や classic PAT の public_repo 欠落でも true になり、公開時に初めて 403 になる。
    # リリース作成と同じ Contents の書き込み権限を要求し、副作用のない API で実際に確かめる。
    try:
        github(f"repos/{repo}/releases/generate-notes", "POST", tag_name="vector-sync-probe")
    except ApiError as error:
        if error.status in (403, 404) and not error.limited:
            raise SyncError(
                f"HTTP {error.status} トークンは配布先を読めますが書き込めません。"
                "Classic PAT の public_repo で発行し直して VECTOR_SYNC_TOKEN を更新してください"
                "（外部コラボレーターは Fine-grained PAT の所有者に Xposed-Modules-Repo を選べません）"
            ) from None
        raise


def releases(repo):
    items = []
    page = 1
    while True:
        batch = github(f"repos/{repo}/releases?per_page=100&page={page}")
        items.extend(batch)
        if len(batch) < 100:
            return items
        page += 1


def latest_sources(repo, wait):
    deadline = time.monotonic() + wait
    while True:
        visible = [r for r in releases(repo) if not r["draft"]]
        selected = []
        for preview in (False, True):
            candidates = [r for r in visible if r["prerelease"] == preview]
            if not candidates:
                continue
            release = max(candidates, key=lambda r: (r["published_at"], r["id"]))
            assets = [a for a in release["assets"] if a["name"].lower().endswith(".apk")]
            if len(assets) > 1:
                raise SyncError("配布元の最新リリースに複数の APK があります")
            if not assets or assets[0]["state"] != "uploaded":
                break
            selected.append((release, assets[0]))
        else:
            if selected:
                return selected
        # 公開直後に一つ前のリリースを同期してしまわないよう再取得する。
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise SyncError("最新リリースの APK が未公開です。アップロード完了後に再実行してください")
        time.sleep(min(5, remaining))


def build_tools(path):
    root = Path(os.environ.get("ANDROID_HOME", ".")) / "build-tools"
    preferred = path or root / "36.1.0"

    def usable(directory):
        return all(os.access(directory / name, os.X_OK) for name in ("aapt2", "apksigner"))

    if usable(preferred):
        return preferred
    versions = [p for p in root.glob("*") if re.fullmatch(r"\d+(?:\.\d+)*", p.name) and usable(p)]
    if not versions:
        raise SyncError("Android SDK の Build Tools を導入し、ANDROID_HOME を設定してください")
    return max(versions, key=lambda p: tuple(map(int, p.name.split("."))))


def download(repo, release, asset, directory):
    name = asset["name"]
    if name != Path(name).name or "\\" in name or any(ord(c) < 32 for c in name):
        raise SyncError("不正な APK ファイル名です")
    tag = quote(release["tag_name"], safe="")
    url = f"https://github.com/{repo}/releases/download/{tag}/{quote(name, safe='')}"
    path = directory / name
    size = asset["size"]
    if type(size) is not int or size <= 0:
        raise SyncError("APK の公称サイズが不正です")

    def fetch():
        checksum = hashlib.sha256()
        try:
            response = urlopen(Request(url, headers={"User-Agent": "Vector-Sync"}), timeout=90)
        except HTTPError as error:
            with error:
                raise ApiError(error.code, error.read(4096).decode(errors="replace"),
                               error.headers.get("Retry-After")) from None
        with response, path.open("wb") as stream:
            while chunk := response.read(1024 * 1024):
                if stream.tell() + len(chunk) > size:
                    raise SyncError("APK が公称サイズを超えています")
                stream.write(chunk)
                checksum.update(chunk)
            if stream.tell() != size:
                raise http.client.IncompleteRead(b"")
        digest = "sha256:" + checksum.hexdigest()
        if asset.get("digest") is not None and asset["digest"] != digest:
            raise SyncError("APK の SHA-256 が配布元の値と一致しません")
        return path, digest

    return retry(fetch)


def run_tool(executable, *args):
    env = {k: v for k, v in os.environ.items() if k not in ("GH_TOKEN", "GITHUB_TOKEN")}
    result = subprocess.run([executable, *args], capture_output=True, timeout=120, env=env)
    if result.returncode:
        raise SyncError(f"{executable.name} による APK 検証に失敗しました")
    return result.stdout.decode("utf-8")


def inspect_apk(path, module, tools, preview):
    badging = run_tool(tools / "aapt2", "dump", "badging", path)
    package = re.search(r"^package: name='([^']+)' versionCode='([0-9]+)' versionName='([^']*)'",
                        badging, re.M)
    if package and preview and package[1] == module.get("previousPackage"):
        return None
    if not package or package[1] != module["package"]:
        raise SyncError("APK のパッケージ名が登録と一致しません")
    version = f"{package[2]}-{package[3].replace(' ', '_')}"
    if not VERSION_TAG.fullmatch(version):
        raise SyncError("versionCode または versionName が Vector のタグ形式に適合しません")
    output = run_tool(tools / "apksigner", "verify", "--print-certs", path)
    signers = re.findall(r"^Signer #\d+ certificate SHA-256 digest: (.*)$", output, re.M)
    if len(signers) != 1 or signers[0] not in module["certificates"]:
        raise SyncError("APK が単一署名でないか、署名証明書が登録と一致しません")
    try:
        with ZipFile(path) as archive:
            if not any(archive.read(name).strip() for name in ENTRY_POINTS & set(archive.namelist())):
                raise SyncError("APK に有効な Xposed エントリがありません")
    except BadZipFile:
        raise SyncError("APK の ZIP が破損しています") from None
    return version, package[3]


def matches(release, digest):
    assets = [a for a in release["assets"] if a["name"].lower().endswith(".apk")]
    return (len(assets) == 1 and assets[0]["state"] == "uploaded"
            and assets[0].get("digest") == digest)


def already_published(items, preview, digest):
    return any(not item["draft"] and item["prerelease"] == preview
               and VERSION_TAG.fullmatch(item["tag_name"]) and matches(item, digest)
               for item in items)


def by_tag(items, tag):
    candidates = [item for item in items if item["tag_name"] == tag]
    if len(candidates) > 1:
        raise SyncError(f"{tag} に複数のリリースが存在します。下書きを確認してください")
    return candidates[0] if candidates else None


def upload(endpoint, path):
    # トークンは GitHub のアップロード専用ホストにだけ送信し、転送は追跡しない。
    connection = http.client.HTTPSConnection("uploads.github.com", timeout=120)
    try:
        with path.open("rb") as stream:
            connection.request("POST", f"/{endpoint}/assets?name={quote(path.name, safe='')}",
                               body=stream, headers={
                                   "Authorization": "Bearer " + os.environ["GH_TOKEN"],
                                   "Content-Type": "application/vnd.android.package-archive",
                                   "Content-Length": str(path.stat().st_size),
                                   "User-Agent": "Vector-Sync",
                               })
            with connection.getresponse() as response:
                if response.status != 201:
                    raise ApiError(response.status, response.read(4096).decode(errors="replace"),
                                   response.getheader("Retry-After"))
    finally:
        connection.close()


def publish_release(repo, tag, name, source, path, digest):
    collection = f"repos/{repo}/releases"
    body = f"{source.get('body') or ''}\n\n[Original GitHub release]({source['html_url']})".lstrip()
    fields = dict(name=name, body=body, prerelease=source["prerelease"])

    def publish_once():
        # 応答が失われた場合にも、作成・添付を繰り返す前に現在の状態を調べる。
        items = releases(repo)
        if already_published(items, source["prerelease"], digest):
            return "一致"
        mirror = by_tag(items, tag)
        if mirror is None:
            mirror = api_once(collection, "POST", tag_name=tag, draft=True, **fields)
        endpoint = f"{collection}/{mirror['id']}"
        if mirror["draft"] and not mirror["assets"]:
            upload(endpoint, path)
            mirror = github(endpoint)
        if not matches(mirror, digest) or (mirror["draft"] and len(mirror["assets"]) != 1):
            raise SyncError(f"{tag} の既存アセットが一致しません。上書きせず停止しました")
        if not mirror["draft"] and mirror["prerelease"] == source["prerelease"]:
            return "一致"
        if not mirror["draft"] and not mirror["prerelease"]:
            raise SyncError(f"{tag} の安定版をプレリリースに変更できません")
        published = api_once(endpoint, "PATCH", draft=False, **fields,
                             make_latest="false" if source["prerelease"] else "true")
        if (published["draft"] or published["prerelease"] != source["prerelease"]
                or not matches(published, digest)):
            raise SyncError(f"{tag} の公開結果を確認できませんでした")
        return "公開"

    return retry(publish_once)


def sync_module(module, options, rows):
    package = module["package"]
    repo = f"Xposed-Modules-Repo/{package}"
    if options.check_auth or options.publish:
        check_auth(repo)
        if options.check_auth:
            rows.append(dict(package=package, status="権限あり"))
            return
    tools = build_tools(options.build_tools)
    sources = latest_sources(module["source"], options.wait_asset_seconds)
    mirrors = releases(repo)
    stable_code = 0
    for source, asset in sources:
        preview = source["prerelease"]
        row = dict(package=package, channel="プレリリース" if preview else "安定版")
        with tempfile.TemporaryDirectory() as directory:
            path, digest = download(module["source"], source, asset, Path(directory))
            result = inspect_apk(path, module, tools, preview)
            if result is None:
                rows.append(dict(row, status="対象外（旧パッケージ）"))
                continue
            tag, name = result
            row.update(tag=tag, digest=digest)
            code = int(tag.split("-", 1)[0])
            if not preview:
                stable_code = code
            elif code <= stable_code:
                rows.append(dict(row, status="対象外（安定版以下）"))
                continue
            if already_published(mirrors, preview, digest):
                status = "一致"
            elif options.publish:
                status = publish_release(repo, tag, name, source, path, digest)
            else:
                mirror = by_tag(mirrors, tag)
                status = "未同期"
                if mirror and mirror["assets"] and not matches(mirror, digest):
                    status = "未同期（既存アセット不一致）"
            rows.append(dict(row, status=status))


def report(rows, options):
    failed = sum(r["status"] == "失敗" for r in rows)
    drift = sum(r["status"].startswith("未同期") for r in rows)
    lines = [f"### Vector 同期結果（未同期 {drift} 件、失敗 {failed} 件）", "",
             "| パッケージ | 区分 | タグ | 結果 |", "|---|---|---|---|"]
    for row in rows:
        message = row.get("error", row["status"])
        lines.append(f"| {row['package']} | {row.get('channel', '')} | "
                     f"{row.get('tag', '')} | {message} |")
    summary = "\n".join(lines) + "\n\n"
    print(summary)
    if options.summary_out:
        with options.summary_out.open("a", encoding="utf-8") as file:
            file.write(summary)
    if options.json_out:
        data = dict(drift=drift, failed=failed, results=rows)
        options.json_out.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                                    encoding="utf-8")
    if failed:
        return 1
    return 2 if options.check_drift and drift else 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--module", action="append", help="パッケージ名（複数指定可）")
    selection.add_argument("--all", action="store_true", help="全モジュールを対象にする")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--publish", action="store_true", help="検証済みの APK を公開する")
    mode.add_argument("--check-drift", action="store_true", help="未同期があれば終了コード 2 を返す")
    mode.add_argument("--check-auth", action="store_true", help="配布先の書き込み権限だけを調べる")
    parser.add_argument("--json-out", type=Path, help="JSON の出力先")
    parser.add_argument("--summary-out", type=Path, help="Markdown の追記先")
    parser.add_argument("--build-tools", type=Path, help="Android Build Tools のディレクトリ")
    parser.add_argument("--wait-asset-seconds", type=int, default=30, help="APK の待機秒数")
    options = parser.parse_args(argv)
    if options.wait_asset_seconds < 0:
        parser.error("待機秒数には 0 以上を指定してください")
    catalog = {entry["package"]: entry for entry in json.loads(CATALOG.read_text(encoding="utf-8"))}
    packages = catalog.keys() if options.all else dict.fromkeys(options.module)
    if set(packages) - catalog.keys():
        print("未登録のパッケージが指定されました", file=sys.stderr)
        return 1
    rows = []
    for package in packages:
        try:
            sync_module(catalog[package], options, rows)
        except Exception as error:
            # 外部コマンドの引数、応答本文、例外の詳細はレポートにも残さない。
            message = str(error) if isinstance(error, SyncError) else f"処理エラー（{type(error).__name__}）"
            print(f"{package}: {message}", file=sys.stderr)
            rows.append(dict(package=package, status="失敗", error=message))
    return report(rows, options)


if __name__ == "__main__":
    sys.exit(main())
