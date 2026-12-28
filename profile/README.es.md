# Android Mods Tools

[日本語](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.md) · [English](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.en.md) · [한국어](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.ko.md) · [简体中文](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.zh-CN.md) · [繁體中文](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.zh-TW.md) · [Русский](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.ru.md) · [Português (Brasil)](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.pt-BR.md) · [Bahasa Indonesia](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.id.md) · [Türkçe](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.tr.md) · Español

Herramientas y módulos no oficiales para Android sin depender de una única capa de fabricante. Elige las aplicaciones que necesites para apariencia, conectividad para desarrolladores, compatibilidad del instalador, compatibilidad de juegos y apps, gestión de perfiles y control de audio.

[Gestionar las apps](https://github.com/Android-Mods-Tools/AndroidModsManager/releases/latest) · [Todos los repositorios](https://github.com/orgs/Android-Mods-Tools/repositories) · [Proyecto relacionado: OneUI Mods](https://github.com/OneUI-Mods)

## Primeros pasos

[Android Mods Manager](https://github.com/Android-Mods-Tools/AndroidModsManager) muestra el catálogo de apps, el estado de instalación y los GitHub Releases de cada repositorio. Admite canales estable y preliminar, selección de instalador (predeterminado, Shizuku, root, Sui y terceros), notas de lanzamiento, descargas de APK y actualizaciones. El propio gestor no requiere root ni Vector.

Para instalar una app por separado, consulta sus requisitos e instrucciones en su README y descarga su release APK firmado desde Releases.

## Apariencia e interfaz

| App | Qué hace |
| --- | --- |
| [Dark App Tools](https://github.com/Android-Mods-Tools/DarkAppTools) | Aspecto oscuro para Sesame, povo y UgreenConnect (incluyendo WebView y barra de estado) |

## Conectividad, desarrollo y perfiles

| App | Qué hace |
| --- | --- |
| [Tail ADB](https://github.com/Android-Mods-Tools/tail-adb) | Conexiones ADB seguras mediante Tailscale con control de acceso |
| [Profile Tools](https://github.com/Android-Mods-Tools/ProfileTools) | Control de creación de perfiles de Android en dispositivos con Dhizuku |

## Instalación y compatibilidad

| App | Qué hace |
| --- | --- |
| [Package Installer Compatibility](https://github.com/Android-Mods-Tools/package-installer-compat) | Controles de compatibilidad en el instalador nativo para target SDK antiguo, degradación de versión y cambios de firma |
| [App Isolation Tools](https://github.com/Android-Mods-Tools/AppIsolationTools) | Aislamiento StrictClean de espacio de nombres de montaje por app para Zygisk Next y OnyxZygisk (motor: [app-isolation-engine](https://github.com/Android-Mods-Tools/app-isolation-engine)) |
| [Legacy Game Tools](https://github.com/Android-Mods-Tools/legacy-game-tools) | Mejora la compatibilidad de inicio para demos antiguas compatibles |
| [Rain Compatibility Tools](https://github.com/Android-Mods-Tools/rain-compatibility-tools) | Diagnostica fallos de inicio de Rain, recupera recursos faltantes y reduce memoria en segundo plano |

## Audio

| App | Qué hace |
| --- | --- |
| [Speaker Sound Tools](https://github.com/Android-Mods-Tools/SpeakerSoundTools) | Control Dolby exclusivo para altavoces y retención de perfil personalizado en teléfonos arrows |

## Idiomas compatibles

Las 9 aplicaciones (`Android Mods Manager` + las 8 herramientas anteriores) admiten los 10 idiomas y se integran con los ajustes de idioma por aplicación de Android 13+ (`android:localeConfig`). `Tail ADB` incluye además un selector de idioma dentro de la app.

日本語 · English · 한국어 · 简体中文 · 繁體中文 · Русский · Português (Brasil) · Bahasa Indonesia · Türkçe · Español

## Proyecto relacionado: OneUI Mods

Las aplicaciones y módulos centrados en Samsung Galaxy / One UI se publican en [OneUI Mods](https://github.com/OneUI-Mods) y pueden gestionarse en conjunto con [OneUI Mods Manager](https://github.com/OneUI-Mods/OneUIModsManager).

## Distribución y requisitos

- **GitHub Releases:** publica notas de versión y release APKs firmados de cada aplicación.
- **Android Mods Manager:** obtiene el [catálogo público](https://github.com/Android-Mods-Tools/AndroidModsManager/blob/main/catalog/apps.json) y comprueba directamente los lanzamientos de cada repositorio.

Las versiones de Android compatibles varían según la aplicación:

- **Android 11 (API 30) y superior:** `Tail ADB` (compatible hasta Android 18+)
- **Android 15 (API 35) y superior:** `Android Mods Manager`, `Dark App Tools`, `Package Installer Compatibility`, `App Isolation Tools`, `Profile Tools`
- **Android 16 (API 36) y superior:** `Legacy Game Tools`, `Rain Compatibility Tools`, `Speaker Sound Tools`

Consulta el README de cada app para ver las apps objetivo compatibles y requisitos como root, Vector, Shizuku o Dhizuku.

## Reporte de errores y desarrollo

Informa errores o sugerencias en Issues del repositorio correspondiente. Incluir versión de la app, modelo de dispositivo, versión de Android y pasos de reproducción facilita la investigación.

El código fuente y las licencias se publican en cada repositorio. Desarrollado y mantenido por ryuya0124 como proyecto no oficial.
