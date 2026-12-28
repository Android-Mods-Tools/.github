# Android Mods Tools

[日本語](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.md) · [English](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.en.md) · [한국어](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.ko.md) · [简体中文](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.zh-CN.md) · [繁體中文](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.zh-TW.md) · [Русский](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.ru.md) · [Português (Brasil)](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.pt-BR.md) · [Bahasa Indonesia](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.id.md) · Türkçe · [Español](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.es.md)

Tek bir üretici arayüzüne bağlı olmayan resmi olmayan Android araçları ve modülleri. Görünüm özelleştirme, geliştirici bağlantısı, kurulum uyumluluğu, oyun ve uygulama uyumluluğu, profil yönetimi ve ses kontrolleri için ihtiyacınız olan uygulamaları seçebilirsiniz.

[Uygulamaları yönet](https://github.com/Android-Mods-Tools/AndroidModsManager/releases/latest) · [Tüm depolar](https://github.com/orgs/Android-Mods-Tools/repositories) · [İlgili proje: OneUI Mods](https://github.com/OneUI-Mods)

## Başlangıç

[Android Mods Manager](https://github.com/Android-Mods-Tools/AndroidModsManager) uygulama kataloğunu, kurulum durumunu ve her deponun GitHub Releases sürümlerini gösterir. Kararlı ve ön sürüm kanallarını, yükleyici seçimini (varsayılan, Shizuku, root, Sui ve üçüncü taraf), sürüm notlarını, APK indirme ve güncellemelerini destekler. Yönetici uygulamasının kendisi root veya Vector gerektirmez.

Bir uygulamayı tekil olarak kurmak için ilgili README dosyasındaki gereksinimleri ve kurulum adımlarını inceleyip Releases bölümünden imzalı release APK'yı indirin.

## Görünüm ve UI

| Uygulama | Ne yapar |
| --- | --- |
| [Dark App Tools](https://github.com/Android-Mods-Tools/DarkAppTools) | Sesame, povo ve UgreenConnect için koyu görünüm (WebView ve durum çubuğu renk uyumu dahil) |

## Bağlantı, geliştirici araçları ve profiller

| Uygulama | Ne yapar |
| --- | --- |
| [Tail ADB](https://github.com/Android-Mods-Tools/tail-adb) | Erişim denetimli, Tailscale üzerinden güvenli ADB bağlantıları |
| [Profile Tools](https://github.com/Android-Mods-Tools/ProfileTools) | Dhizuku cihazları için Android profil oluşturma kontrolleri |

## Kurulum ve uyumluluk

| Uygulama | Ne yapar |
| --- | --- |
| [Package Installer Compatibility](https://github.com/Android-Mods-Tools/package-installer-compat) | Stok yükleyicide eski target SDK, sürüm düşürme ve imza değişikliği için uyumluluk kontrolleri |
| [App Isolation Tools](https://github.com/Android-Mods-Tools/AppIsolationTools) | Zygisk Next ve OnyxZygisk için uygulama bazlı StrictClean mount ad alanı yalıtımı (motor: [app-isolation-engine](https://github.com/Android-Mods-Tools/app-isolation-engine)) |
| [Legacy Game Tools](https://github.com/Android-Mods-Tools/legacy-game-tools) | Desteklenen eski oyun demolarının başlatma uyumluluğunu iyileştirir |
| [Rain Compatibility Tools](https://github.com/Android-Mods-Tools/rain-compatibility-tools) | Rain başlangıç hatalarını tanılar, eksik kaynakları kurtarır ve arka plan belleğini düzenler |

## Ses

| Uygulama | Ne yapar |
| --- | --- |
| [Speaker Sound Tools](https://github.com/Android-Mods-Tools/SpeakerSoundTools) | arrows telefonlar için yalnızca hoparlöre özel Dolby kontrolü ve özel profil koruma |

## Desteklenen diller

9 uygulamanın tamamı (`Android Mods Manager` + yukarıdaki 8 araç) 10 dilin tamamını destekler ve Android 13+ işletim sisteminin uygulama bazlı dil ayarlarıyla (`android:localeConfig`) uyumludur. `Tail ADB` ayrıca uygulama içi dil seçici sunar.

日本語 · English · 한국어 · 简体中文 · 繁體中文 · Русский · Português (Brasil) · Bahasa Indonesia · Türkçe · Español

## İlgili proje: OneUI Mods

Samsung Galaxy / One UI odaklı özelleştirme uygulamaları ve modülleri [OneUI Mods](https://github.com/OneUI-Mods) altında yayınlanır ve [OneUI Mods Manager](https://github.com/OneUI-Mods/OneUIModsManager) ile topluca yönetilebilir.

## Dağıtım ve gereksinimler

- **GitHub Releases:** her uygulama için sürüm notları ve imzalı release APK'lar yayınlanır.
- **Android Mods Manager:** [genel kataloğu](https://github.com/Android-Mods-Tools/AndroidModsManager/blob/main/catalog/apps.json) alır ve her deponun sürümlerini doğrudan kontrol eder.

Desteklenen Android sürümleri uygulamaya göre değişir:

- **Android 11 (API 30) ve üzeri:** `Tail ADB` (Android 18+'a kadar destekler)
- **Android 15 (API 35) ve üzeri:** `Android Mods Manager`, `Dark App Tools`, `Package Installer Compatibility`, `App Isolation Tools`, `Profile Tools`
- **Android 16 (API 36) ve üzeri:** `Legacy Game Tools`, `Rain Compatibility Tools`, `Speaker Sound Tools`

Desteklenen hedef uygulamalar ile root, Vector, Shizuku veya Dhizuku gibi gereksinimler için ilgili uygulamanın README dosyasına bakın.

## Hata bildirimi ve geliştirme

Hata bildirimlerini ve özellik önerilerini ilgili deponun Issues bölümüne iletin; uygulama sürümü, cihaz modeli, Android sürümü ve yeniden oluşturma adımlarını eklemeniz incelemeyi kolaylaştırır.

Kaynak kod ve lisanslar her depoda yayınlanmıştır. ryuya0124 tarafından resmi olmayan bir proje olarak geliştirilmekte ve sürdürülmektedir.
