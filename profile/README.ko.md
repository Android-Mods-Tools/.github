# Android Mods Tools

[日本語](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.md) · [English](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.en.md) · 한국어 · [简体中文](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.zh-CN.md) · [繁體中文](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.zh-TW.md) · [Русский](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.ru.md) · [Português (Brasil)](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.pt-BR.md) · [Bahasa Indonesia](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.id.md) · [Türkçe](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.tr.md) · [Español](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.es.md)

특정 제조사나 UI에 한정되지 않는 Android용 비공식 도구 및 모듈을 공개하고 있습니다. 화면 커스터마이징, 개발·연결 지원, 설치 호환성, 게임·앱 호환성 개선, 프로필 관리, 오디오 제어 등 목적에 맞게 필요한 앱을 선택할 수 있습니다.

[앱 일괄 관리](https://github.com/Android-Mods-Tools/AndroidModsManager/releases/latest) · [전체 저장소](https://github.com/orgs/Android-Mods-Tools/repositories) · [자매 프로젝트: OneUI Mods](https://github.com/OneUI-Mods)

## 시작하기

[Android Mods Manager](https://github.com/Android-Mods-Tools/AndroidModsManager)에서 앱 목록, 설치 상태, 각 저장소의 GitHub Releases를 확인할 수 있습니다. 안정판·실험판 전환, 설치 프로그램 선택(기본/Shizuku/root/Sui/서드파티), 변경 내역 확인, APK 다운로드 및 업데이트를 지원하며 관리 앱 자체에는 root나 Vector가 필요하지 않습니다.

개별 설치할 경우 각 앱의 README에서 지원 환경과 설치 절차를 확인한 뒤 Releases에서 서명된 release APK를 다운로드하세요.

## 화면 및 UI

| 앱 | 기능 |
| --- | --- |
| [Dark App Tools](https://github.com/Android-Mods-Tools/DarkAppTools) | Sesame, povo, UgreenConnect 다크 모드 적용(WebView 배경 및 상태 표시줄 연동 포함) |

## 연결·개발·프로필

| 앱 | 기능 |
| --- | --- |
| [Tail ADB](https://github.com/Android-Mods-Tools/tail-adb) | Tailscale 경유 보안 ADB 연결 및 권한 관리 |
| [Profile Tools](https://github.com/Android-Mods-Tools/ProfileTools) | Dhizuku 환경에서 Android 프로필 생성 제어 |

## 설치 및 호환성

| 앱 | 기능 |
| --- | --- |
| [Package Installer Compatibility](https://github.com/Android-Mods-Tools/package-installer-compat) | 기본 설치 프로그램의 낮은 target SDK·다운그레이드·서명 변경 등 호환성 제어 |
| [App Isolation Tools](https://github.com/Android-Mods-Tools/AppIsolationTools) | Zygisk Next / OnyxZygisk 환경에서 앱 단위 StrictClean 마운트 분리(엔진 소스: [app-isolation-engine](https://github.com/Android-Mods-Tools/app-isolation-engine)) |
| [Legacy Game Tools](https://github.com/Android-Mods-Tools/legacy-game-tools) | 지원하는 구형 체험판 게임의 시작 호환성 개선 |
| [Rain Compatibility Tools](https://github.com/Android-Mods-Tools/rain-compatibility-tools) | Rain 시작 실패 진단, 리소스 복구 및 대기 시 메모리 정리 |

## 오디오

| 앱 | 기능 |
| --- | --- |
| [Speaker Sound Tools](https://github.com/Android-Mods-Tools/SpeakerSoundTools) | arrows 기기용 스피커 전용 Dolby 제어 및 사용자 프로필 유지 |

## 지원 언어

전체 9개 앱(`Android Mods Manager` + 위 8개 도구) 모두 10개 언어를 지원하며 Android 13 이상 OS의 **앱 언어** 설정(`android:localeConfig`)에서 앱별로 언어를 전환할 수 있습니다(`Tail ADB`는 앱 내 언어 선택기도 제공합니다).

日本語 · English · 한국어 · 简体中文 · 繁體中文 · Русский · Português (Brasil) · Bahasa Indonesia · Türkçe · Español

## 자매 프로젝트(OneUI Mods)

Samsung Galaxy / One UI 중심의 커스터마이징 앱·모듈은 [OneUI Mods](https://github.com/OneUI-Mods)에서 공개하며 [OneUI Mods Manager](https://github.com/OneUI-Mods/OneUIModsManager)로 일괄 관리할 수 있습니다.

## 배포 및 지원 환경

- **GitHub Releases**: 각 앱의 변경 내역과 서명된 release APK를 제공합니다.
- **Android Mods Manager**: [공개 카탈로그](https://github.com/Android-Mods-Tools/AndroidModsManager/blob/main/catalog/apps.json)에서 목록을 가져와 각 저장소의 릴리스를 직접 확인합니다.

지원 Android 버전은 앱마다 다릅니다:

- **Android 11(API 30) 이상**: `Tail ADB`(Android 18+까지 지원)
- **Android 15(API 35) 이상**: `Android Mods Manager`, `Dark App Tools`, `Package Installer Compatibility`, `App Isolation Tools`, `Profile Tools`
- **Android 16(API 36) 이상**: `Legacy Game Tools`, `Rain Compatibility Tools`, `Speaker Sound Tools`

대상 앱과 root, Vector, Shizuku, Dhizuku 등의 설치 조건은 각 앱의 README를 확인하세요.

## 버그 제보 및 개발

버그나 기능 제안은 해당 저장소의 Issues에 등록해 주세요. 앱 버전, 기기 모델, Android 버전, 재현 단계를 함께 알려 주시면 조사에 도움이 됩니다.

소스 코드와 라이선스는 각 저장소에 공개되어 있습니다. 개발 및 관리: ryuya0124. 비공식 프로젝트입니다.
