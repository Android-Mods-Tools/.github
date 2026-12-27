# Vector への自動同期

各配布元のリリース公開時に、共通ワークフローが署名済み APK を検証して
`Xposed-Modules-Repo/<パッケージ名>` へ公開します。配布先の Actions は使いません。
登録内容と許可する署名証明書は [modules.json](modules.json) で管理します。

| モジュール | 配布元（Android-Mods-Tools） | パッケージ名 |
|---|---|---|
| Dark App Tools | [DarkAppTools](https://github.com/Android-Mods-Tools/DarkAppTools) | `net.ryuya_dev.darkapps` |
| Legacy Game Tools | [legacy-game-tools](https://github.com/Android-Mods-Tools/legacy-game-tools) | `net.ryuya_dev.legacygametools` |
| Package Installer Compatibility | [package-installer-compat](https://github.com/Android-Mods-Tools/package-installer-compat) | `net.ryuya_dev.packageinstallercompat` |
| Profile Tools | [ProfileTools](https://github.com/Android-Mods-Tools/ProfileTools) | `net.ryuya_dev.profiletools` |
| Speaker Sound Tools | [SpeakerSoundTools](https://github.com/Android-Mods-Tools/SpeakerSoundTools) | `net.ryuya_dev.speakersoundtools` |

最新安定版と、それより `versionCode` が大きい最新プレリリースが対象です。
旧パッケージのプレリリースは除外します。公開済みの同一 APK は再送せず、
空の下書きや同じ APK の下書きは再利用します。既存の APK が異なる場合は上書きせず停止します。

## 初回設定とトークン更新

1. 配布先に書き込めるアカウントで [GitHub のトークン設定](https://github.com/settings/tokens) を開き、期限を設定して発行します。
   - 配布先の外部コラボレーターは Fine-grained PAT の所有者に `Xposed-Modules-Repo` を選べないため、**Classic PAT の `public_repo`** を使います（OneUI-Mods の中央同期と同じ方式で、実際に公開できることを確認済みです）。対象を 5 件に限定できない点に注意してください。必要な場合は SSO を承認します。
   - 組織のメンバーなどで所有者に `Xposed-Modules-Repo` を選べる場合だけ Fine-grained PAT も使えます。配布先 5 件だけを選択し、権限は **Contents → Read and write** と自動付与の Metadata 読み取りだけにします。組織の承認が必要なら承認後に使います。
   - リポジトリの `permissions.push` はトークンではなくユーザー本人の権限なので、PAT が書き込めなくても `true` になります。`--check-auth` は副作用のない `releases/generate-notes` で実際の書き込み権限を確かめ、公開前の「配布先の書き込み権限を確認」で失敗として検出します。
2. [Android-Mods-Tools の組織設定](https://github.com/organizations/Android-Mods-Tools/settings/secrets/actions) で **New organization secret** を選び、名前を `VECTOR_SYNC_TOKEN` にします。**Selected repositories** で `.github` と表の配布元 5 件にだけ共有してください。各リポジトリで Issues を有効にします。
3. 期限前に新しい PAT を発行し、同じ組織シークレットの値を更新します。同名のリポジトリシークレットがある場合はそちらが優先されます。新たに全件の通常実行を開始して権限と同期結果を確認し、旧 PAT を失効させます。検証のみの実行では PAT を使用しません。

[トークンの制約](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)・[リリースの権限](https://docs.github.com/en/rest/releases/releases#create-a-release)・[組織シークレットの管理](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets)

## 配布元からの呼び出し

配布元のワークフロー例です。`package` は表の値に置き換えてください。
手動実行では **Actions → Vector 同期 → Run workflow** で検証のみか公開かを選べます。

```yaml
name: Vector 同期
on:
  release:
    types: [published]
  workflow_dispatch:
    inputs:
      dry_run:
        description: 検証のみ
        type: boolean
        default: true

permissions:
  contents: read
  issues: write

jobs:
  sync:
    uses: Android-Mods-Tools/.github/.github/workflows/vector-sync-reusable.yml@main
    with:
      package: net.ryuya_dev.darkapps
      dry_run: ${{ github.event_name == 'workflow_dispatch' && inputs.dry_run }}
    secrets:
      VECTOR_SYNC_TOKEN: ${{ secrets.VECTOR_SYNC_TOKEN }}
```

## 定期検査と障害対応

`.github` は 6 時間ごと（UTC 0・6・12・18 時の 17 分）に検査し、未同期なら修復後に再検査します。
[手動実行画面](https://github.com/Android-Mods-Tools/.github/actions/workflows/vector-sync-reconcile.yml) の **Run workflow** で
`module` にパッケージ名を指定します。空欄なら全件です。`dry_run` をオンにすると検査と警告だけを行います。オフの場合は同期済みでも PAT の権限を確認します。

通常実行で未設定、失効、権限不足、検証・修復失敗が起きると、実行元の `vector-sync-alert` Issue に通知します。
既存の未解決 Issue があればコメントを追加します。実行サマリーを確認し、原因を直して通常実行をやり直すと、成功時に復旧コメントとともに自動で閉じます。
署名やアセットの不一致は配布元と配布先のハッシュ、署名、タグを確認してください。公開済みファイルは上書きしません。

## ローカル実行

Python 3.11 以上、認証済みの `gh`、Java、Android SDK が必要です。
`ANDROID_HOME` 配下の Build Tools 36.1.0 を優先し、見つからない場合は利用できる最新の正式版を探します。
リポジトリのルートで実行します。

```bash
python3 distribution/vector/sync.py --module net.ryuya_dev.darkapps
python3 distribution/vector/sync.py --all --check-drift --summary-out report.md --json-out report.json

# 書き込み用 PAT を安全に GH_TOKEN に設定してから実行
python3 distribution/vector/sync.py --all --check-auth
python3 distribution/vector/sync.py --module net.ryuya_dev.darkapps --publish
```

`--module` は複数指定できます。`--publish` を付けた場合だけ公開します。
`--check-drift` の終了コードは一致が 0、処理失敗が 1、未同期が 2 です。
`--build-tools` でツールのディレクトリ、`--wait-asset-seconds` で APK の待機秒数（既定 30 秒）を変更できます。
