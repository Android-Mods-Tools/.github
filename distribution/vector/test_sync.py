"""実際の公開や外部通信を伴わない同期処理の回帰テスト。"""

from contextlib import redirect_stderr, redirect_stdout
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import Mock, patch
from zipfile import ZipFile

import sync


MODULES = json.loads(sync.CATALOG.read_text())
MODULE = MODULES[0]
PACKAGE = MODULE["package"]
REPO = f"Xposed-Modules-Repo/{PACKAGE}"
DIGEST = "sha256:" + hashlib.sha256(b"apk").hexdigest()
ASSET = dict(state="uploaded", digest=DIGEST, size=3, name="sample.apk")
SOURCE = dict(tag_name="v1", id=1, draft=False, prerelease=False, published_at="2026-01-01",
              assets=[ASSET], body="更新内容", html_url="https://github.com/example/release")
PUBLISHED = dict(SOURCE, tag_name="10-1.0", id=2)
DRAFT = dict(PUBLISHED, draft=True)
EMPTY = dict(DRAFT, assets=[])


class NetworkTests(unittest.TestCase):
    @patch("sync.time.sleep")
    def test_backoff(self, sleep):
        operation = Mock(side_effect=[ConnectionResetError(), sync.ApiError(502),
                                      subprocess.TimeoutExpired("gh", 10), "完了"])
        self.assertEqual(sync.retry(operation), "完了")
        self.assertEqual([call.args[0] for call in sleep.call_args_list], [2, 4, 8])

    @patch("sync.time.sleep")
    def test_rate_limit(self, sleep):
        operation = Mock(side_effect=[sync.ApiError(429, retry_after="80"),
                                      sync.ApiError(403, "secondary rate limit"), True])
        self.assertTrue(sync.retry(operation))
        self.assertEqual([call.args[0] for call in sleep.call_args_list], [80, 120])

    @patch("sync.time.sleep")
    def test_permanent_error(self, sleep):
        for status in (401, 403, 404, 422):
            with self.subTest(status=status), self.assertRaises(sync.ApiError):
                sync.retry(Mock(side_effect=sync.ApiError(status)))
        sleep.assert_not_called()

    @patch("sync.time.sleep")
    @patch("sync.urlopen")
    def test_download(self, open_url, sleep):
        with tempfile.TemporaryDirectory() as directory:
            def fetch(**changes):
                return sync.download("owner/repo", SOURCE, dict(ASSET, **changes), Path(directory))

            open_url.side_effect = [io.BytesIO(b"ap"), io.BytesIO(b"apk")]
            path, digest = fetch(digest=None)
            self.assertEqual((path.read_bytes(), digest), (b"apk", DIGEST))
            sleep.assert_called_once()
            for changes in [dict(size=2), dict(size=4), dict(digest="sha256:bad"),
                            dict(name="../file.apk")]:
                open_url.side_effect = lambda *args, **kwargs: io.BytesIO(b"apk")
                with self.subTest(changes=changes), self.assertRaises(sync.SyncError):
                    fetch(**changes)

    @patch("sync.time.sleep")
    @patch("sync.releases")
    def test_wait_for_newest_asset(self, releases, sleep):
        old = dict(SOURCE, published_at="2025-03-10")
        releases.side_effect = [[old, dict(SOURCE, assets=[])], [old, SOURCE]]
        self.assertEqual(sync.latest_sources("source", 30), [(SOURCE, ASSET)])
        sleep.assert_called_once()
        releases.side_effect = [[old, dict(SOURCE, assets=[])]]
        with self.assertRaises(sync.SyncError):
            sync.latest_sources("source", 0)

    @patch("sync.subprocess.run")
    def test_auth_errors_and_redaction(self, run):
        with patch.dict(os.environ, GH_TOKEN=""), self.assertRaisesRegex(sync.SyncError, "未設定"):
            sync.check_auth(REPO)
        run.assert_not_called()
        secret = "private-test-value"
        with patch.dict(os.environ, GH_TOKEN=secret):
            for status, reason in [(401, "期限切れ"), (403, "権限不足"), (404, "見つかりません")]:
                run.return_value = subprocess.CompletedProcess([], 1, b"", f"{secret} (HTTP {status})".encode())
                log = io.StringIO()
                with self.subTest(status=status), redirect_stderr(log), redirect_stdout(log):
                    self.assertEqual(sync.main(["--module", PACKAGE, "--check-auth"]), 1)
                self.assertIn(reason, log.getvalue())
                self.assertNotIn(secret, log.getvalue())
            run.return_value = subprocess.CompletedProcess([], 0, b'{"permissions":{"push":false}}')
            with self.assertRaisesRegex(sync.SyncError, "push"):
                sync.check_auth(REPO)
            run.return_value = subprocess.CompletedProcess([], 0, b'{"permissions":{"push":true}}')
            sync.check_auth(REPO)

    @patch("sync.subprocess.run")
    def test_auth_probes_real_write_access(self, run):
        """push=true でもトークンが書き込めなければ、公開前に検出する（偽陽性の回帰）。"""
        secret = "private-test-value"
        read = subprocess.CompletedProcess([], 0, b'{"permissions":{"push":true}}')
        for status in (403, 404):
            denied = subprocess.CompletedProcess([], 1, b"", f"{secret} (HTTP {status})".encode())
            run.side_effect = [read, denied]
            with self.subTest(status=status), patch.dict(os.environ, GH_TOKEN=secret):
                with self.assertRaisesRegex(sync.SyncError, f"HTTP {status}.*書き込めません.*public_repo") as raised:
                    sync.check_auth(REPO)
                self.assertNotIn(secret, str(raised.exception))
        # プローブは副作用のない generate-notes で、リリースやタグを作らない。
        endpoint = run.call_args_list[-1].args[0]
        self.assertIn(f"repos/{REPO}/releases/generate-notes", endpoint)
        # 利用制限は権限不足と区別して、再実行を促す。
        limited = subprocess.CompletedProcess([], 1, b"", b"API rate limit exceeded (HTTP 403)")
        run.side_effect = [read, *[limited] * 4]
        with patch.dict(os.environ, GH_TOKEN=secret), patch("sync.time.sleep"):
            with self.assertRaisesRegex(sync.SyncError, "利用制限"):
                sync.check_auth(REPO)
        run.side_effect = [read, subprocess.CompletedProcess([], 0, b'{"name":"n","body":"b"}')]
        with patch.dict(os.environ, GH_TOKEN=secret):
            sync.check_auth(REPO)


class ApkTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.path = self.root / "file.apk"
        self.write_entry("assets/xposed_init", "example.Entry")

    def write_entry(self, name, data):
        with ZipFile(self.path, "w") as archive:
            archive.writestr(name, data)

    def inspect(self, package=PACKAGE, code="10", name="1.0", signers=None, preview=False):
        badging = f"package: name='{package}' versionCode='{code}' versionName='{name}'"
        if signers is None:
            signers = MODULE["certificates"]
        output = "\n".join(f"Signer #{index} certificate SHA-256 digest: {cert}"
                           for index, cert in enumerate(signers, 1))
        with patch("sync.run_tool", side_effect=[badging, output]):
            return sync.inspect_apk(self.path, MODULE, self.root, preview)

    def test_signer(self):
        for signers in ([], ["0" * 64], MODULE["certificates"] * 2):
            with self.subTest(signers=signers), self.assertRaisesRegex(sync.SyncError, "署名"):
                self.inspect(signers=signers)

    def test_entry_points(self):
        for entry in sync.ENTRY_POINTS:
            self.write_entry(entry, "example.Entry")
            self.assertEqual(self.inspect(), ("10-1.0", "1.0"))
        for entry in ("other", "assets/xposed_init"):
            self.write_entry(entry, "  \n")
            with self.assertRaisesRegex(sync.SyncError, "Xposed"):
                self.inspect()

    def test_package_and_version(self):
        self.assertIsNone(self.inspect(package=MODULE["previousPackage"], preview=True))
        for changes in (dict(package=MODULE["previousPackage"]), dict(code="0"),
                        dict(code="01"), dict(name=""), dict(name="a/b")):
            with self.subTest(changes=changes), self.assertRaises(sync.SyncError):
                self.inspect(**changes)

    def test_tools_fallback(self):
        with patch.dict(os.environ, ANDROID_HOME=str(self.root)):
            for version in ("9.0.0", "35.0.1", "37.0.0"):
                folder = self.root / "build-tools" / version
                folder.mkdir(parents=True)
                for tool in ("apksigner", "aapt2"):
                    (folder / tool).touch(mode=0o755)
            self.assertEqual(sync.build_tools(self.root / "missing"), folder)
            self.assertEqual(sync.build_tools(None), folder)


class PublicationTests(unittest.TestCase):
    def setUp(self):
        self.releases = self.enterContext(patch("sync.releases"))
        self.upload = self.enterContext(patch("sync.upload"))
        self.api = self.enterContext(patch("sync.api_once", return_value=PUBLISHED))
        self.sleep = self.enterContext(patch("sync.time.sleep"))

    def publish(self):
        return sync.publish_release(REPO, "10-1.0", "1.0", SOURCE, Path("file.apk"), DIGEST)

    def test_empty_draft(self):
        self.releases.return_value = [EMPTY]
        self.api.side_effect = [DRAFT, PUBLISHED]
        self.assertEqual(self.publish(), "公開")
        self.upload.assert_called_once()
        self.assertEqual(self.api.call_args.args[1], "PATCH")
        self.assertFalse(self.api.call_args.kwargs["draft"])
        self.assertIn(f"[Original GitHub release]({SOURCE['html_url']})", self.api.call_args.kwargs["body"])

    def test_existing_draft(self):
        self.releases.return_value = [DRAFT]
        self.assertEqual(self.publish(), "公開")
        self.upload.assert_not_called()
        self.api.assert_called_once()

    def test_published_skip(self):
        self.releases.return_value = [PUBLISHED]
        self.assertEqual(self.publish(), "一致")
        self.upload.assert_not_called()
        self.api.assert_not_called()

    def test_duplicate_digest(self):
        self.releases.return_value = [dict(PUBLISHED, tag_name="10-1.0.0")]
        self.assertEqual(self.publish(), "一致")
        self.upload.assert_not_called()
        self.api.assert_not_called()

    def test_conflict_never_overwrites(self):
        for mirror in (DRAFT, PUBLISHED):
            self.releases.return_value = [dict(mirror, assets=[dict(ASSET, digest="different")])]
            with self.assertRaisesRegex(sync.SyncError, "上書き"):
                self.publish()
        self.upload.assert_not_called()
        self.api.assert_not_called()

    def test_lost_creation_and_upload_response(self):
        self.releases.side_effect = [[], [EMPTY], [DRAFT]]
        self.api.side_effect = [sync.ApiError(503), PUBLISHED]
        self.upload.side_effect = ConnectionResetError()
        self.assertEqual(self.publish(), "公開")
        self.upload.assert_called_once()
        self.assertEqual([call.args[1] for call in self.api.call_args_list], ["POST", "PATCH"])

    def test_retry_upload_if_still_empty(self):
        self.releases.return_value = [EMPTY]
        self.api.side_effect = [DRAFT, PUBLISHED]
        self.upload.side_effect = [sync.ApiError(502), None]
        self.assertEqual(self.publish(), "公開")
        self.assertEqual(self.upload.call_count, 2)


class CommandTests(unittest.TestCase):
    def setUp(self):
        self.log = io.StringIO()
        self.enterContext(redirect_stdout(self.log))
        self.enterContext(redirect_stderr(self.log))
        self.enterContext(patch("sync.build_tools"))
        self.enterContext(patch("sync.download", return_value=(Path("file.apk"), DIGEST)))
        self.inspect = self.enterContext(patch("sync.inspect_apk", return_value=("10-1.0", "1.0")))
        self.sources = self.enterContext(patch("sync.latest_sources", return_value=[(SOURCE, ASSET)]))
        self.releases = self.enterContext(patch("sync.releases", return_value=[]))
        self.publish = self.enterContext(patch("sync.publish_release", return_value="公開"))

    def test_drift_and_reports(self):
        with tempfile.TemporaryDirectory() as directory:
            report = Path(directory) / "report.json"
            summary = Path(directory) / "report.md"
            args = ["--module", PACKAGE, "--check-drift", "--json-out", str(report),
                    "--summary-out", str(summary)]
            for releases in ([], [DRAFT], [dict(PUBLISHED, assets=[dict(ASSET, digest=None)])]):
                self.releases.return_value = releases
                self.assertEqual(sync.main(args), 2)
                self.assertEqual(json.loads(report.read_text())["drift"], 1)
            self.releases.return_value = [PUBLISHED]
            self.assertEqual(sync.main(args), 0)
            self.assertIn("一致", summary.read_text())
            self.assertEqual(json.loads(report.read_text())["drift"], 0)
            self.publish.assert_not_called()

    def test_invalid_package_is_not_drift(self):
        self.assertEqual(sync.main(["--module", "unknown", "--check-drift"]), 1)
        self.sources.assert_not_called()

    def test_default_is_read_only(self):
        self.assertEqual(sync.main(["--module", PACKAGE]), 0)
        self.publish.assert_not_called()

    @patch("sync.check_auth")
    def test_preview_only_when_newer(self, auth):
        self.sources.return_value = [(SOURCE, ASSET), (dict(SOURCE, prerelease=True), ASSET)]
        self.releases.return_value = [PUBLISHED]
        for preview in (None, ("9-0.9", "0.9"), ("10-1.0", "1.0"), ("11-1.1", "1.1")):
            self.inspect.side_effect = [("10-1.0", "1.0"), preview]
            self.assertEqual(sync.main(["--module", PACKAGE, "--publish"]), 0)
        self.publish.assert_called_once()
        self.assertEqual(self.publish.call_args.args[1], "11-1.1")

    def test_partial_failure(self):
        self.sources.side_effect = [RuntimeError("private-test-value")] + [
            [(SOURCE, ASSET)] for _ in MODULES[1:]]
        self.assertEqual(sync.main(["--all", "--check-drift"]), 1)
        self.assertEqual(self.sources.call_count, len(MODULES))
        self.assertIn(MODULES[-1]["package"], self.log.getvalue())
        self.assertNotIn("private-test-value", self.log.getvalue())


if __name__ == "__main__":
    unittest.main()
