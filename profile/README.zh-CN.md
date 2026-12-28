# Android Mods Tools

[日本語](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.md) · [English](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.en.md) · [한국어](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.ko.md) · 简体中文 · [繁體中文](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.zh-TW.md) · [Русский](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.ru.md) · [Português (Brasil)](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.pt-BR.md) · [Bahasa Indonesia](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.id.md) · [Türkçe](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.tr.md) · [Español](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.es.md)

发布不局限于单一厂商或系统 UI 的 Android 非官方工具与模块，涵盖界面定制、开发与连接辅助、安装兼容性、游戏与应用兼容性改进、配置文件管理及音频控制等方向，可按需选择。

[统一管理应用](https://github.com/Android-Mods-Tools/AndroidModsManager/releases/latest) · [全部仓库](https://github.com/orgs/Android-Mods-Tools/repositories) · [姊妹项目：OneUI Mods](https://github.com/OneUI-Mods)

## 快速开始

通过 [Android Mods Manager](https://github.com/Android-Mods-Tools/AndroidModsManager) 可一站式查看应用目录、安装状态以及各仓库的 GitHub Releases，支持稳定版/测试版切换、安装器选择（默认 / Shizuku / root / Sui / 第三方安装器）、更新日志查看及 APK 下载更新。管理应用本身无需 root 或 Vector。

如需单独安装，请先查阅对应应用的 README 了解环境要求与配置步骤，再从 Releases 获取签名 release APK。

## 显示与界面

| 应用 | 功能简介 |
| --- | --- |
| [Dark App Tools](https://github.com/Android-Mods-Tools/DarkAppTools) | 为 Sesame、povo、UgreenConnect 提供深色外观（支持 WebView 背景与状态栏联动） |

## 连接、开发与配置文件

| 应用 | 功能简介 |
| --- | --- |
| [Tail ADB](https://github.com/Android-Mods-Tools/tail-adb) | 基于 Tailscale 的安全 ADB 连接与主机权限管理 |
| [Profile Tools](https://github.com/Android-Mods-Tools/ProfileTools) | Dhizuku 环境下的 Android 配置文件创建控制 |

## 安装与兼容性

| 应用 | 功能简介 |
| --- | --- |
| [Package Installer Compatibility](https://github.com/Android-Mods-Tools/package-installer-compat) | 控制原生安装器的低 target SDK、降级、签名变更等兼容性限制 |
| [App Isolation Tools](https://github.com/Android-Mods-Tools/AppIsolationTools) | Zygisk Next / OnyxZygisk 环境下的应用级 StrictClean 挂载命名空间隔离（引擎源码：[app-isolation-engine](https://github.com/Android-Mods-Tools/app-isolation-engine)） |
| [Legacy Game Tools](https://github.com/Android-Mods-Tools/legacy-game-tools) | 改善受支持老旧体验版游戏的启动兼容性 |
| [Rain Compatibility Tools](https://github.com/Android-Mods-Tools/rain-compatibility-tools) | 诊断 Rain 启动失败、修补缺失资源并整理后台内存 |

## 音频

| 应用 | 功能简介 |
| --- | --- |
| [Speaker Sound Tools](https://github.com/Android-Mods-Tools/SpeakerSoundTools) | 面向 arrows 设备的扬声器专用 Dolby 控制与自定义配置保持 |

## 支持语言

全部 9 款应用（`Android Mods Manager` + 上述 8 款工具）均支持全部 10 种语言，并支持 Android 13 及以上系统的“应用语言”设置（`android:localeConfig`）；`Tail ADB` 还内置了应用内语言选择器。

日本語 · English · 한국어 · 简体中文 · 繁體中文 · Русский · Português (Brasil) · Bahasa Indonesia · Türkçe · Español

## 姊妹项目（OneUI Mods）

面向 Samsung Galaxy / One UI 的定制应用与模块发布于 [OneUI Mods](https://github.com/OneUI-Mods)，可通过 [OneUI Mods Manager](https://github.com/OneUI-Mods/OneUIModsManager) 统一管理。

## 分发渠道与系统要求

- **GitHub Releases**：发布各应用的更新日志与签名 release APK。
- **Android Mods Manager**：从[公开目录](https://github.com/Android-Mods-Tools/AndroidModsManager/blob/main/catalog/apps.json)拉取清单并直接检查各仓库的发布版本。

各应用支持的 Android 版本有所不同：

- **Android 11（API 30）及以上**：`Tail ADB`（支持至 Android 18+）
- **Android 15（API 35）及以上**：`Android Mods Manager`、`Dark App Tools`、`Package Installer Compatibility`、`App Isolation Tools`、`Profile Tools`
- **Android 16（API 36）及以上**：`Legacy Game Tools`、`Rain Compatibility Tools`、`Speaker Sound Tools`

具体支持的目标应用以及 root、Vector、Shizuku、Dhizuku 等前置条件请参阅各应用 README。

## 问题反馈与开发

反馈问题或提出建议请前往对应仓库的 Issues，附上应用版本、设备型号、Android 版本与复现步骤将更便于定位。

源码与许可证均公开于各仓库。开发与维护：ryuya0124。本项目为非官方项目。
