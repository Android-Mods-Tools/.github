# Android Mods Tools

[日本語](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.md) · [English](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.en.md) · [한국어](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.ko.md) · [简体中文](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.zh-CN.md) · [繁體中文](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.zh-TW.md) · [Русский](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.ru.md) · Português (Brasil) · [Bahasa Indonesia](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.id.md) · [Türkçe](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.tr.md) · [Español](https://github.com/Android-Mods-Tools/.github/blob/main/profile/README.es.md)

Ferramentas e módulos não oficiais para Android sem vínculo a uma única interface de fabricante. Escolha os aplicativos de que precisa para aparência, conectividade e desenvolvimento, compatibilidade de instalação, compatibilidade de jogos e apps, gerenciamento de perfis e controle de áudio.

[Gerenciar os apps](https://github.com/Android-Mods-Tools/AndroidModsManager/releases/latest) · [Todos os repositórios](https://github.com/orgs/Android-Mods-Tools/repositories) · [Projeto relacionado: OneUI Mods](https://github.com/OneUI-Mods)

## Primeiros passos

O [Android Mods Manager](https://github.com/Android-Mods-Tools/AndroidModsManager) exibe o catálogo de apps, o status de instalação e os GitHub Releases de cada repositório. Suporta canais estável e pré-lançamento, escolha de instalador (padrão, Shizuku, root, Sui e terceiros), notas de versão, download e atualização de APKs. O gerenciador em si não requer root nem Vector.

Para instalar um app individualmente, verifique os requisitos e passos no README dele e baixe o release APK assinado na aba Releases.

## Aparência e UI

| Aplicativo | O que faz |
| --- | --- |
| [Dark App Tools](https://github.com/Android-Mods-Tools/DarkAppTools) | Tema escuro para Sesame, povo e UgreenConnect (com adaptação de WebView e barra de status) |

## Conectividade, desenvolvimento e perfis

| Aplicativo | O que faz |
| --- | --- |
| [Tail ADB](https://github.com/Android-Mods-Tools/tail-adb) | Conexões ADB seguras via Tailscale com controle de acesso |
| [Profile Tools](https://github.com/Android-Mods-Tools/ProfileTools) | Controle de criação de perfis Android para dispositivos com Dhizuku |

## Instalação e compatibilidade

| Aplicativo | O que faz |
| --- | --- |
| [Package Installer Compatibility](https://github.com/Android-Mods-Tools/package-installer-compat) | Controles de compatibilidade no instalador padrão para target SDK antigo, downgrade e mudança de assinatura |
| [App Isolation Tools](https://github.com/Android-Mods-Tools/AppIsolationTools) | Isolamento StrictClean de namespace de montagem por aplicativo para Zygisk Next e OnyxZygisk (motor: [app-isolation-engine](https://github.com/Android-Mods-Tools/app-isolation-engine)) |
| [Legacy Game Tools](https://github.com/Android-Mods-Tools/legacy-game-tools) | Melhora a compatibilidade de inicialização de demos antigas suportadas |
| [Rain Compatibility Tools](https://github.com/Android-Mods-Tools/rain-compatibility-tools) | Diagnostica falhas na abertura do Rain, recupera recursos ausentes e reduz memória em segundo plano |

## Áudio

| Aplicativo | O que faz |
| --- | --- |
| [Speaker Sound Tools](https://github.com/Android-Mods-Tools/SpeakerSoundTools) | Controle Dolby exclusivo para alto-falantes e preservação de perfil personalizado em celulares arrows |

## Idiomas suportados

Todos os 9 aplicativos (`Android Mods Manager` + as 8 ferramentas acima) suportam todos os 10 idiomas e integram-se às configurações de idioma por aplicativo do Android 13+ (`android:localeConfig`). O `Tail ADB` também inclui um seletor de idioma no próprio app.

日本語 · English · 한국어 · 简体中文 · 繁體中文 · Русский · Português (Brasil) · Bahasa Indonesia · Türkçe · Español

## Projeto relacionado: OneUI Mods

Aplicativos e módulos voltados para Samsung Galaxy / One UI são publicados em [OneUI Mods](https://github.com/OneUI-Mods) e podem ser gerenciados juntos pelo [OneUI Mods Manager](https://github.com/OneUI-Mods/OneUIModsManager).

## Distribuição e requisitos

- **GitHub Releases:** publica notas de versão e release APKs assinados de cada aplicativo.
- **Android Mods Manager:** obtém o [catálogo público](https://github.com/Android-Mods-Tools/AndroidModsManager/blob/main/catalog/apps.json) e verifica diretamente os lançamentos de cada repositório.

As versões suportadas do Android variam conforme o aplicativo:

- **Android 11 (API 30) ou superior:** `Tail ADB` (compatível até Android 18+)
- **Android 15 (API 35) ou superior:** `Android Mods Manager`, `Dark App Tools`, `Package Installer Compatibility`, `App Isolation Tools`, `Profile Tools`
- **Android 16 (API 36) ou superior:** `Legacy Game Tools`, `Rain Compatibility Tools`, `Speaker Sound Tools`

Consulte o README de cada app para verificar aplicativos-alvo suportados e requisitos como root, Vector, Shizuku ou Dhizuku.

## Relato de problemas e desenvolvimento

Relate bugs e sugestões nas Issues do repositório correspondente, incluindo versão do app, modelo do dispositivo, versão do Android e passos para reproduzir.

Código-fonte e licenças estão publicados em cada repositório. Desenvolvido e mantido por ryuya0124 como um projeto não oficial.
