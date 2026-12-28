# Android Mods Tools

[日本語](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.md) · [English](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.en.md) · [한국어](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.ko.md) · [简体中文](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.zh-CN.md) · [繁體中文](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.zh-TW.md) · Русский · [Português (Brasil)](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.pt-BR.md) · [Bahasa Indonesia](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.id.md) · [Türkçe](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.tr.md) · [Español](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.es.md)

Неофициальные инструменты и модули для Android, не привязанные к одной оболочке производителя. Выбирайте нужные приложения для настройки внешнего вида, подключения и разработки, совместимости установки, совместимости игр и приложений, управления профилями и аудио.

[Управлять приложениями](https://github.com/Android-Mods-Tools/AndroidModsManager/releases/latest) · [Все репозитории](https://github.com/orgs/Android-Mods-Tools/repositories) · [Связанный проект: OneUI Mods](https://github.com/OneUI-Mods)

## С чего начать

[Android Mods Manager](https://github.com/Android-Mods-Tools/AndroidModsManager) отображает каталог приложений, статус установки и GitHub Releases каждого репозитория. Поддерживаются стабильный и тестовый каналы, выбор установщика (стандартный, Shizuku, root, Sui, сторонние), просмотр изменений, загрузка и обновление APK. Самому менеджеру root или Vector не требуются.

Для отдельной установки ознакомьтесь с требованиями и инструкцией в README нужного приложения и скачайте подписанный release APK из раздела Releases.

## Внешний вид и UI

| Приложение | Назначение |
| --- | --- |
| [Dark App Tools](https://github.com/Android-Mods-Tools/DarkAppTools) | Тёмная тема для Sesame, povo и UgreenConnect (включая WebView и строку состояния) |

## Подключение, разработка и профили

| Приложение | Назначение |
| --- | --- |
| [Tail ADB](https://github.com/Android-Mods-Tools/tail-adb) | Безопасное подключение ADB через Tailscale с управлением правами |
| [Profile Tools](https://github.com/Android-Mods-Tools/ProfileTools) | Управление созданием профилей Android на устройствах с Dhizuku |

## Установка и совместимость

| Приложение | Назначение |
| --- | --- |
| [Package Installer Compatibility](https://github.com/Android-Mods-Tools/package-installer-compat) | Управление ограничениями штатного установщика: старый target SDK, понижение версии, смена подписи и др. |
| [App Isolation Tools](https://github.com/Android-Mods-Tools/AppIsolationTools) | Поприложная изоляция пространств имён монтирования StrictClean для Zygisk Next и OnyxZygisk (движок: [app-isolation-engine](https://github.com/Android-Mods-Tools/app-isolation-engine)) |
| [Legacy Game Tools](https://github.com/Android-Mods-Tools/legacy-game-tools) | Исправление запуска поддерживаемых старых демоверсий игр |
| [Rain Compatibility Tools](https://github.com/Android-Mods-Tools/rain-compatibility-tools) | Диагностика сбоев запуска Rain, восстановление ресурсов и очистка памяти в фоне |

## Аудио

| Приложение | Назначение |
| --- | --- |
| [Speaker Sound Tools](https://github.com/Android-Mods-Tools/SpeakerSoundTools) | Управление Dolby только для динамиков и сохранение пользовательских профилей на устройствах arrows |

## Поддерживаемые языки

Все 9 приложений (`Android Mods Manager` + 8 инструментов выше) поддерживают все 10 языков и работают с системной настройкой языка приложений Android 13+ (`android:localeConfig`). В `Tail ADB` также доступен встроенный выбор языка.

日本語 · English · 한국어 · 简体中文 · 繁體中文 · Русский · Português (Brasil) · Bahasa Indonesia · Türkçe · Español

## Связанный проект: OneUI Mods

Приложения и модули для Samsung Galaxy / One UI публикуются в [OneUI Mods](https://github.com/OneUI-Mods) и управляются через [OneUI Mods Manager](https://github.com/OneUI-Mods/OneUIModsManager).

## Распространение и требования

- **GitHub Releases:** журнал изменений и подписанные release APK каждого приложения.
- **Android Mods Manager:** загружает [открытый каталог](https://github.com/Android-Mods-Tools/AndroidModsManager/blob/main/catalog/apps.json) и напрямую проверяет релизы каждого репозитория.

Поддерживаемые версии Android различаются в зависимости от приложения:

- **Android 11 (API 30) и выше:** `Tail ADB` (поддержка до Android 18+)
- **Android 15 (API 35) и выше:** `Android Mods Manager`, `Dark App Tools`, `Package Installer Compatibility`, `App Isolation Tools`, `Profile Tools`
- **Android 16 (API 36) и выше:** `Legacy Game Tools`, `Rain Compatibility Tools`, `Speaker Sound Tools`

Поддерживаемые целевые приложения и требования (root, Vector, Shizuku, Dhizuku и т. д.) указаны в README каждого приложения.

## Сообщения об ошибках и разработка

Ошибки и предложения направляйте в Issues соответствующего репозитория. Укажите версию приложения, модель устройства, версию Android и шаги воспроизведения.

Исходный код и лицензии открыты в каждом репозитории. Разработка и поддержка: ryuya0124. Неофициальный проект.
