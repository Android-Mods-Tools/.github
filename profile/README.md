# Android Mods Tools

日本語 · [English](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.en.md) · [한국어](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.ko.md) · [简体中文](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.zh-CN.md) · [繁體中文](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.zh-TW.md) · [Русский](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.ru.md) · [Português (Brasil)](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.pt-BR.md) · [Bahasa Indonesia](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.id.md) · [Türkçe](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.tr.md) · [Español](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.es.md)

特定のメーカーや UI に限定されない、Android 向けの非公式ツール・モジュールを公開しています。表示カスタマイズ、開発・接続支援、インストール互換性、ゲーム・アプリの互換性改善、プロファイル管理、オーディオ調整など、目的に合わせて選べます。

[アプリをまとめて管理](https://github.com/Android-Mods-Tools/AndroidModsManager/releases/latest) · [全リポジトリ](https://github.com/orgs/Android-Mods-Tools/repositories) · [姉妹プロジェクト：OneUI Mods](https://github.com/OneUI-Mods)

## はじめに

[Android Mods Manager](https://github.com/Android-Mods-Tools/AndroidModsManager) から、アプリ一覧、インストール状況、各リポジトリの GitHub Release を確認できます。安定版・実験版の切り替え、インストーラーの選択（標準／Shizuku／root／Sui／サードパーティ製）、変更内容の確認、APK のダウンロードと更新に対応しています。管理アプリ自体に root・Vector は不要です。

個別に導入する場合は、各アプリの README で対応環境と導入手順を確認し、Releases から署名済み release APK を入手してください。

## 表示・UI

| アプリ | できること |
| --- | --- |
| [Dark App Tools](https://github.com/Android-Mods-Tools/DarkAppTools) | セサミ・povo・UgreenConnect のダーク表示（WebView 背景・ステータスバー連動対応） |

## 接続・開発・プロファイル

| アプリ | できること |
| --- | --- |
| [Tail ADB](https://github.com/Android-Mods-Tools/tail-adb) | Tailscale 経由の安全な ADB 接続と権限管理 |
| [Profile Tools](https://github.com/Android-Mods-Tools/ProfileTools) | Dhizuku 環境での Android プロファイル作成制御 |

## インストール・互換性

| アプリ | できること |
| --- | --- |
| [Package Installer Compatibility](https://github.com/Android-Mods-Tools/package-installer-compat) | 純正インストーラーでの古い target SDK・ダウングレード・署名変更等の互換性制御 |
| [App Isolation Tools](https://github.com/Android-Mods-Tools/AppIsolationTools) | Zygisk Next / OnyxZygisk 環境でのアプリ単位 StrictClean マウント分離（エンジンソース：[app-isolation-engine](https://github.com/Android-Mods-Tools/app-isolation-engine)） |
| [Legacy Game Tools](https://github.com/Android-Mods-Tools/legacy-game-tools) | 対応する古い体験版ゲームの起動互換性を改善 |
| [Rain Compatibility Tools](https://github.com/Android-Mods-Tools/rain-compatibility-tools) | Rain の起動失敗診断・リソース補修と待機時メモリ整理 |

## オーディオ

| アプリ | できること |
| --- | --- |
| [Speaker Sound Tools](https://github.com/Android-Mods-Tools/SpeakerSoundTools) | arrows 端末向けのスピーカー専用 Dolby 制御とカスタムプロファイル保持 |

## 対応言語

全 9 アプリ（`Android Mods Manager` + 上記 8 ツール）が全 10 言語に対応しています。Android 13 以降の OS「アプリの言語」設定（`android:localeConfig`）でアプリごとに言語を切り替えられます（`Tail ADB` はアプリ内の言語ピッカーにも対応しています）。

日本語 · English · 한국어 · 简体中文 · 繁體中文 · Русский · Português (Brasil) · Bahasa Indonesia · Türkçe · Español

## 姉妹プロジェクト（OneUI Mods）

Samsung Galaxy / One UI 向けのカスタマイズアプリ・モジュールは [OneUI Mods](https://github.com/OneUI-Mods) で公開しています。[OneUI Mods Manager](https://github.com/OneUI-Mods/OneUIModsManager) からまとめて管理できます。

## 配布と対応環境

- **GitHub Releases**：各アプリの変更内容と署名済み release APK を公開しています。
- **Android Mods Manager**：[公開カタログ](https://github.com/Android-Mods-Tools/AndroidModsManager/blob/main/catalog/apps.json)から一覧を取得し、各リポジトリのリリースを直接確認します。

対応 Android バージョンはアプリごとに異なります：

- **Android 11（API 30）以降**：`Tail ADB`（Android 18+ まで対応）
- **Android 15（API 35）以降**：`Android Mods Manager`、`Dark App Tools`、`Package Installer Compatibility`、`App Isolation Tools`、`Profile Tools`
- **Android 16（API 36）以降**：`Legacy Game Tools`、`Rain Compatibility Tools`、`Speaker Sound Tools`

対応アプリや root・Vector・Shizuku・Dhizuku などの導入条件は、各アプリの README を確認してください。

## 不具合報告・開発

不具合や機能の提案は、対象リポジトリの Issues へお願いします。アプリのバージョン、端末名、Android バージョン、再現手順があると調査しやすくなります。

ソースとライセンスは各リポジトリで公開しています。開発・管理：ryuya0124。非公式プロジェクトです。
