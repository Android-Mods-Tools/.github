# Android Mods Tools

[日本語](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.md) · [English](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.en.md) · [한국어](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.ko.md) · [简体中文](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.zh-CN.md) · 繁體中文 · [Русский](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.ru.md) · [Português (Brasil)](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.pt-BR.md) · [Bahasa Indonesia](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.id.md) · [Türkçe](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.tr.md) · [Español](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.es.md)

公開不限於特定製造商或系統介面的 Android 非官方工具與模組，涵蓋外觀自訂、開發與連線輔助、安裝相容性、遊戲與應用程式相容性改善、設定檔管理及音訊控制等用途，可依需求選用。

[統一管理應用程式](https://github.com/Android-Mods-Tools/AndroidModsManager/releases/latest) · [全部儲存庫](https://github.com/orgs/Android-Mods-Tools/repositories) · [姊妹專案：OneUI Mods](https://github.com/OneUI-Mods)

## 快速開始

透過 [Android Mods Manager](https://github.com/Android-Mods-Tools/AndroidModsManager) 可一次查看應用程式清單、安裝狀態與各儲存庫的 GitHub Releases，支援穩定版／實驗版切換、安裝程式選擇（預設／Shizuku／root／Sui／第三方安裝程式）、更新內容檢視及 APK 下載與更新。管理應用程式本身不需 root 或 Vector。

若要個別安裝，請先查閱各應用程式 README 確認環境需求與步驟，再由 Releases 下載簽署的 release APK。

## 顯示與介面

| 應用程式 | 功能說明 |
| --- | --- |
| [Dark App Tools](https://github.com/Android-Mods-Tools/DarkAppTools) | 為 Sesame、povo、UgreenConnect 提供深色外觀（支援 WebView 背景與狀態列連動） |

## 連線、開發與設定檔

| 應用程式 | 功能說明 |
| --- | --- |
| [Tail ADB](https://github.com/Android-Mods-Tools/tail-adb) | 透過 Tailscale 建立安全的 ADB 連線與權限管理 |
| [Profile Tools](https://github.com/Android-Mods-Tools/ProfileTools) | Dhizuku 環境下的 Android 設定檔建立控制 |

## 安裝與相容性

| 應用程式 | 功能說明 |
| --- | --- |
| [Package Installer Compatibility](https://github.com/Android-Mods-Tools/package-installer-compat) | 控制原廠安裝程式的低 target SDK、降級、簽章變更等相容性限制 |
| [App Isolation Tools](https://github.com/Android-Mods-Tools/AppIsolationTools) | Zygisk Next / OnyxZygisk 環境下以應用程式為單位的 StrictClean 掛載命名空間隔離（引擎原始碼：[app-isolation-engine](https://github.com/Android-Mods-Tools/app-isolation-engine)） |
| [Legacy Game Tools](https://github.com/Android-Mods-Tools/legacy-game-tools) | 改善受支援舊款體驗版遊戲的啟動相容性 |
| [Rain Compatibility Tools](https://github.com/Android-Mods-Tools/rain-compatibility-tools) | 診斷 Rain 啟動失敗、修補缺失資源與整理待機記憶體 |

## 音訊

| 應用程式 | 功能說明 |
| --- | --- |
| [Speaker Sound Tools](https://github.com/Android-Mods-Tools/SpeakerSoundTools) | 面向 arrows 裝置的喇叭專用 Dolby 控制與自訂設定檔維持 |

## 支援語言

全部 9 款應用程式（`Android Mods Manager` + 上述 8 款工具）皆支援全部 10 種語言，並支援 Android 13 以上系統的「應用程式語言」設定（`android:localeConfig`）；`Tail ADB` 亦提供應用程式內語言選擇器。

日本語 · English · 한국어 · 简体中文 · 繁體中文 · Русский · Português (Brasil) · Bahasa Indonesia · Türkçe · Español

## 姊妹專案（OneUI Mods）

專為 Samsung Galaxy / One UI 打造的客製化應用程式與模組公開於 [OneUI Mods](https://github.com/OneUI-Mods)，可透過 [OneUI Mods Manager](https://github.com/OneUI-Mods/OneUIModsManager) 集中管理。

## 釋出管道與系統需求

- **GitHub Releases**：提供各應用程式的變更紀錄與簽署 release APK。
- **Android Mods Manager**：自[公開目錄](https://github.com/Android-Mods-Tools/AndroidModsManager/blob/main/catalog/apps.json)取得清單並直接檢查各儲存庫的釋出版本。

各應用程式支援的 Android 版本如下：

- **Android 11（API 30）以上**：`Tail ADB`（支援至 Android 18+）
- **Android 15（API 35）以上**：`Android Mods Manager`、`Dark App Tools`、`Package Installer Compatibility`、`App Isolation Tools`、`Profile Tools`
- **Android 16（API 36）以上**：`Legacy Game Tools`、`Rain Compatibility Tools`、`Speaker Sound Tools`

支援的目標應用程式及 root、Vector、Shizuku、Dhizuku 等導入條件，請參閱各應用程式 README。

## 問題回報與開發

錯誤回報或功能建議請提交至對應儲存庫的 Issues，附上應用程式版本、裝置型號、Android 版本與重現步驟將有助於調查。

原始碼與授權皆公開於各儲存庫。開發與維護：ryuya0124。本專案為非官方專案。
