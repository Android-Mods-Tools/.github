# Android Mods Tools

[日本語](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.md) · [English](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.en.md) · [한국어](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.ko.md) · [简体中文](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.zh-CN.md) · [繁體中文](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.zh-TW.md) · [Русский](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.ru.md) · [Português (Brasil)](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.pt-BR.md) · Bahasa Indonesia · [Türkçe](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.tr.md) · [Español](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.es.md)

Alat dan modul tidak resmi untuk Android yang tidak terbatas pada satu antarmuka pabrikan. Pilih aplikasi yang Anda butuhkan untuk kustomisasi tampilan, konektivitas pengembang, kompatibilitas pemasangan, kompatibilitas game dan aplikasi, pengelolaan profil, serta kontrol audio.

[Kelola semua aplikasi](https://github.com/Android-Mods-Tools/AndroidModsManager/releases/latest) · [Semua repositori](https://github.com/orgs/Android-Mods-Tools/repositories) · [Proyek terkait: OneUI Mods](https://github.com/OneUI-Mods)

## Memulai

[Android Mods Manager](https://github.com/Android-Mods-Tools/AndroidModsManager) menampilkan katalog aplikasi, status pemasangan, dan GitHub Releases setiap repositori. Mendukung saluran stabil dan prarilis, pilihan pemasang (bawaan, Shizuku, root, Sui, dan pihak ketiga), catatan rilis, unduhan APK, serta pembaruan. Manajer ini sendiri tidak memerlukan root atau Vector.

Untuk memasang secara terpisah, periksa persyaratan dan langkah pada README masing-masing aplikasi lalu unduh APK rilis bertanda tangan dari Releases.

## Tampilan dan UI

| Aplikasi | Kegunaan |
| --- | --- |
| [Dark App Tools](https://github.com/Android-Mods-Tools/DarkAppTools) | Tampilan gelap untuk Sesame, povo, dan UgreenConnect (termasuk WebView dan bilah status) |

## Konektivitas, pengembang, dan profil

| Aplikasi | Kegunaan |
| --- | --- |
| [Tail ADB](https://github.com/Android-Mods-Tools/tail-adb) | Koneksi ADB aman melalui Tailscale dengan kontrol akses |
| [Profile Tools](https://github.com/Android-Mods-Tools/ProfileTools) | Kontrol pembuatan profil Android untuk perangkat Dhizuku |

## Pemasangan dan kompatibilitas

| Aplikasi | Kegunaan |
| --- | --- |
| [Package Installer Compatibility](https://github.com/Android-Mods-Tools/package-installer-compat) | Kontrol kompatibilitas pemasang bawaan untuk target SDK lama, downgrade, dan perubahan tanda tangan |
| [App Isolation Tools](https://github.com/Android-Mods-Tools/AppIsolationTools) | Isolasi namespace mount StrictClean per aplikasi untuk Zygisk Next dan OnyxZygisk (mesin: [app-isolation-engine](https://github.com/Android-Mods-Tools/app-isolation-engine)) |
| [Legacy Game Tools](https://github.com/Android-Mods-Tools/legacy-game-tools) | Meningkatkan kompatibilitas startup untuk demo game lawas yang didukung |
| [Rain Compatibility Tools](https://github.com/Android-Mods-Tools/rain-compatibility-tools) | Mendiagnosis kegagalan startup Rain, memulihkan sumber daya hilang, dan memangkas memori latar belakang |

## Audio

| Aplikasi | Kegunaan |
| --- | --- |
| [Speaker Sound Tools](https://github.com/Android-Mods-Tools/SpeakerSoundTools) | Kontrol Dolby khusus speaker dan retensi profil kustom untuk ponsel arrows |

## Bahasa yang didukung

Seluruh 9 aplikasi (`Android Mods Manager` + 8 alat di atas) mendukung semua 10 bahasa dan terintegrasi dengan pengaturan bahasa per aplikasi Android 13+ (`android:localeConfig`). `Tail ADB` juga menyediakan pemilih bahasa di dalam aplikasi.

日本語 · English · 한국어 · 简体中文 · 繁體中文 · Русский · Português (Brasil) · Bahasa Indonesia · Türkçe · Español

## Proyek terkait: OneUI Mods

Aplikasi dan modul kustomisasi khusus Samsung Galaxy / One UI dipublikasikan di [OneUI Mods](https://github.com/OneUI-Mods) dan dapat dikelola bersama lewat [OneUI Mods Manager](https://github.com/OneUI-Mods/OneUIModsManager).

## Distribusi dan persyaratan

- **GitHub Releases:** mempublikasikan catatan rilis dan release APK bertanda tangan setiap aplikasi.
- **Android Mods Manager:** mengambil [katalog publik](https://github.com/Android-Mods-Tools/AndroidModsManager/blob/main/catalog/apps.json) dan memeriksa rilis tiap repositori secara langsung.

Versi Android yang didukung berbeda untuk tiap aplikasi:

- **Android 11 (API 30) atau lebih baru:** `Tail ADB` (mendukung hingga Android 18+)
- **Android 15 (API 35) atau lebih baru:** `Android Mods Manager`, `Dark App Tools`, `Package Installer Compatibility`, `App Isolation Tools`, `Profile Tools`
- **Android 16 (API 36) atau lebih baru:** `Legacy Game Tools`, `Rain Compatibility Tools`, `Speaker Sound Tools`

Periksa README masing-masing aplikasi untuk daftar aplikasi target dan persyaratan seperti root, Vector, Shizuku, atau Dhizuku.

## Laporan masalah dan pengembangan

Laporkan bug atau saran fitur melalui Issues pada repositori terkait dengan menyertakan versi aplikasi, model perangkat, versi Android, dan langkah reproduksi.

Kode sumber dan lisensi dipublikasikan di masing-masing repositori. Dikembangkan dan dikelola oleh ryuya0124 sebagai proyek tidak resmi.
