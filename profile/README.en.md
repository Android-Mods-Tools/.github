# Android Mods Tools

[日本語](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.md) · English · [한국어](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.ko.md) · [简体中文](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.zh-CN.md) · [繁體中文](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.zh-TW.md) · [Русский](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.ru.md) · [Português (Brasil)](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.pt-BR.md) · [Bahasa Indonesia](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.id.md) · [Türkçe](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.tr.md) · [Español](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.es.md)

Unofficial Android tools and modules not tied to a single OEM skin. Choose the apps you need for appearance, developer connectivity, installer compatibility, game and app compatibility, profile management, and audio controls.

[Manage the apps](https://github.com/Android-Mods-Tools/AndroidModsManager/releases/latest) · [All repositories](https://github.com/orgs/Android-Mods-Tools/repositories) · [Related project: OneUI Mods](https://github.com/OneUI-Mods)

## Getting started

[Android Mods Manager](https://github.com/Android-Mods-Tools/AndroidModsManager) shows the app catalog, installation status, and each repository's GitHub Releases. It supports stable and prerelease channels, selectable installers (default, Shizuku, root, Sui, and third-party installers), release notes, APK downloads, and updates. The manager itself does not require root or Vector.

To install an app individually, check its README for requirements and setup instructions, then download its signed release APK from Releases.

## Appearance and UI

| App | What it does |
| --- | --- |
| [Dark App Tools](https://github.com/Android-Mods-Tools/DarkAppTools) | Dark appearance for Sesame, povo, and UgreenConnect (including WebView and status-bar color matching) |

## Connectivity, developer tools, and profiles

| App | What it does |
| --- | --- |
| [Tail ADB](https://github.com/Android-Mods-Tools/tail-adb) | Secure ADB connections over Tailscale with access controls |
| [Profile Tools](https://github.com/Android-Mods-Tools/ProfileTools) | Android profile creation controls for Dhizuku devices |

## Installer and compatibility

| App | What it does |
| --- | --- |
| [Package Installer Compatibility](https://github.com/Android-Mods-Tools/package-installer-compat) | Compatibility controls for older target SDKs, downgrades, and signature changes in the stock installer |
| [App Isolation Tools](https://github.com/Android-Mods-Tools/AppIsolationTools) | Per-app StrictClean mount namespace isolation for Zygisk Next and OnyxZygisk (engine source: [app-isolation-engine](https://github.com/Android-Mods-Tools/app-isolation-engine)) |
| [Legacy Game Tools](https://github.com/Android-Mods-Tools/legacy-game-tools) | Improve startup compatibility for supported old game trials |
| [Rain Compatibility Tools](https://github.com/Android-Mods-Tools/rain-compatibility-tools) | Diagnose Rain startup failures, recover missing resources, and trim background graphics/heap memory |

## Audio

| App | What it does |
| --- | --- |
| [Speaker Sound Tools](https://github.com/Android-Mods-Tools/SpeakerSoundTools) | Speaker-only Dolby controls and custom profile retention for arrows phones |

## Supported languages

All 9 apps (`Android Mods Manager` + the 8 tools above) support all 10 languages and integrate with Android 13+ per-app language settings (`android:localeConfig`). `Tail ADB` also includes an in-app language picker.

日本語 · English · 한국어 · 简体中文 · 繁體中文 · Русский · Português (Brasil) · Bahasa Indonesia · Türkçe · Español

## Related project: OneUI Mods

Customization apps and modules focused on Samsung Galaxy / One UI are published under [OneUI Mods](https://github.com/OneUI-Mods) and can be managed together through [OneUI Mods Manager](https://github.com/OneUI-Mods/OneUIModsManager).

## Distribution and requirements

- **GitHub Releases:** each app publishes its release notes and signed release APKs.
- **Android Mods Manager:** fetches the [public catalog](https://github.com/Android-Mods-Tools/AndroidModsManager/blob/main/catalog/apps.json) and checks each repository's releases directly.

Supported Android versions vary by app:

- **Android 11 (API 30) and later:** `Tail ADB` (supports up to Android 18+)
- **Android 15 (API 35) and later:** `Android Mods Manager`, `Dark App Tools`, `Package Installer Compatibility`, `App Isolation Tools`, `Profile Tools`
- **Android 16 (API 36) and later:** `Legacy Game Tools`, `Rain Compatibility Tools`, `Speaker Sound Tools`

Check each app's README for supported target apps and setup requirements such as root, Vector, Shizuku, or Dhizuku.

## Issues and development

Report bugs and feature suggestions in the relevant repository's Issues. Include the app version, device model, Android version, and reproduction steps when available.

Source and licenses are published in each repository. Developed and maintained by ryuya0124 as an unofficial project.
