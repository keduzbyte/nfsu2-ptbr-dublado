# NFSU2 PT-BR Dublado — APK nativo Android ARM64

![NFSU2 PT-BR Dublado — banner](docs/banner.jpg)

<p align="center">
  <img alt="Versão" src="https://img.shields.io/badge/vers%C3%A3o-2.4--ptbr-c8e04a?style=flat-square">
  <img alt="Android" src="https://img.shields.io/badge/Android-10%2B%20(arm64--v8)-3ddc84?style=flat-square&logo=android&logoColor=white">
  <img alt="GPU" src="https://img.shields.io/badge/PowerVR%20%E2%9C%93%20%C2%B7%20Mali%20%E2%9C%93-7aa2ff?style=flat-square">
  <img alt="APK" src="https://img.shields.io/badge/APK-76%20MB%20%C2%B7%20sem%20emulador-ff9f43?style=flat-square">
  <a href="../../releases/latest"><img alt="Release" src="https://img.shields.io/badge/release-v2.4-c8e04a?style=flat-square"></a>
</p>

> **APK pronto para baixar:** [`apk/NFSU2-PTBR-v2.4.apk`](apk/NFSU2-PTBR-v2.4.apk)
> (76 MB, `versionName 2.4-ptbr`, `versionCode 240`) ou direto na
> [Release v2.4](../../releases/tag/v2.4).
> Roda no **moto g54 5G (PowerVR)** e no **moto g47 5G (Mali)** — testado do zero
> (desinstalar → instalar APK → jogar).

> 📱 **Não tem PC?** Tem um guia passo a passo só para celular (baixar o APK,
> baixar e extrair os dados com o app RAR, dar a permissão e jogar, sem ADB):
> **[docs/INSTALAR-SEM-PC.md](docs/INSTALAR-SEM-PC.md)**.

Port nativo do **Need for Speed: Underground 2** (recompilação estática do
`SPEED2.EXE` PC, projeto open-source
[`mininxd/NFSU2-Revived-Android`](https://github.com/mininxd/NFSU2-Revived-Android))
com **dados dublados PT-BR**, launcher e controles touch customizados em pt-BR.
**Sem emulador, sem Wine — APK nativo ARM64.**

---

## 🎮 Demonstração

![Gameplay no moto g54 5G (PowerVR) — corrida Resort Loop](docs/demo.gif)

*Corrida Resort Loop rodando no moto g54 5G (PowerVR BXM-8-256, 1440×648 → 2400×1080),
com os controles touch NFS U2 e o HUD do jogo.*

## ✨ Destaques desta customização

| Recurso | O que faz |
|---|---|
| 🟢 **Fix PowerVR (moto g54 5G)** | Patch binário no DXVK embutido (`build/patch_dxvk_powervr.py`) que elimina o `SIGSEGV` do driver Vulkan PowerVR em `vkCreateGraphicsPipelines` (bug de `VK_ATTACHMENT_UNUSED`). |
| 📦 **Datafix embutido no APK** | Os 6 arquivos corrigidos (~17 MB) vão em `assets/datafix/` e o launcher copia para `/sdcard/nfsu2` na 1ª execução — texto PT-BR legível, sem cursor de mouse, fontes/texturas US. |
| ⚡ **Modo Deus** (ativado no 1º uso) | Render 60% (1440×648), LOD mínimo no registro do jogo, sem crowd/reflexos/partículas, `dxvk.conf` tunado, boost de CPU/GPU com watchdog de 300 ms. |
| 🔤 **Dublagem + texto PT-BR** | Vozes dubladas PT-BR (`English.bin` traduzido + áudio dublado IA) e interface toda em português. |
| 🎛️ **Controles NFS U2** | Carbono/cromo/lime, GAS/BRAKE/N₂O, setas, freio de mão desenhado (alavanca), **opacidade inteligente** (100% quando importa, 44% só em movimento). |
| 📈 **Botão + contador de FPS** | Botão `FPS` no canto superior direito (ao lado do `☰`) e chip em tempo real (verde ≥55, amarelo 45–54, vermelho <45). |
| ⏭️ **PULAR CUTSCENE** | Pill no topo: pula a abertura (THX/EA/intro) com toque longo (~0,5 s). |
| 🚀 **N₂O acelera junto** | Segurar N₂O mantém o acelerador pressionado (inclusive parado). |
| 🖱️ **Cliques em diálogos** | Toque rápido (<100 ms) na tela = clique do ponteiro do jogo (ex.: escolher “Automática” na transmissão). |

## 📸 Capturas de tela

| Launcher (Modo Deus) | Título PT-BR |
|---|---|
| ![Launcher](docs/screenshots/01_launcher_modo_deus.jpg) | ![Título](docs/screenshots/02_titulo_ptbr.jpg) |
| **Corrida no moto g54 (PowerVR)** | **Free roam no moto g54 (PowerVR)** |
| ![Corrida](docs/screenshots/03_corrida_g54_powervr.jpg) | ![Free roam](docs/screenshots/04_free_roam_g54_powervr.jpg) |
| **Grade de largada (Resort Loop)** | **Moto g47 5G (Mali)** |
| ![Grid](docs/screenshots/06_grid_largada_g54.jpg) | ![g47](docs/screenshots/05_moto_g47_mali.jpg) |

| Contador de FPS | Freio de mão desenhado | PULAR CUTSCENE |
|---|---|---|
| ![FPS](docs/screenshots/07_fps_ligado.jpg) | ![Handbrake](docs/screenshots/08_handbrake_botao.jpg) | ![Skip](docs/screenshots/09_pular_cutscene.jpg) |

---

## 📥 Download dos dados do jogo

O APK **não distribui os arquivos do jogo** (direitos autorais da EA). Você precisa
de uma cópia do **NFSU2 para PC dublado PT-BR** em `/sdcard/nfsu2/` do celular.
O APK aplica as correções por cima automaticamente (datafix).

O pacote é o **`(2004) Need for Speed Underground 2.7z`** — 2.806.816.362 bytes,
MD5 `d639426f6694578a10e5d47c76a68040`, senha interna **`NFS`**. Contém o jogo
PC completo **e** a pasta `(Opcional) 'Dublagem' por I.A` (vozes PT-BR):

- **Opção 1 (recomendada) — Archive.org** (download direto, sem cota, retomável):
  <https://archive.org/download/nfsunderground2-dublado-ptbr/%282004%29%20Need%20for%20Speed%20Underground%202.7z>
- **Opção 2 — MEGA** (2,63 GB, `.rar`, *Need for Speed Underground 2 Dublado e
  Legendado*): <https://mega.nz/file/0aRTkYaS#aSLpdsmj_6-as42h3h2EFUfOr5eoiOGnrKxE-fFw7_8>
  — no celular só baixa pelo app **MEGA**, e a cota grátis pode estourar
  (*Cota de transferência excedida*) em ~1,5 GB; se acontecer, use o Archive.org.
- **Página de referência (KingTecnologia):**
  <https://www.kingtecnologia.com/download-need-for-speed-underground-2-pc-legendado-e-dublado-em-portugues/>
- **Tradução/dublagem (MixMods):**
  <https://www.mixmods.com.br/2015/09/nfsu2-traducao-pt-br-nova/>

> ⚠️ **Não é o jogo completo:** o arquivo “Dublagem 3.0 PTBR para PC” do
> PortalPower/MediaFire (1,1 GB) é só o **patch de dublagem** (MOVIES/SPEECH…),
> para quem já tem o NFSU2 PC.

**ISO PS2 dublada PT-BR (Google Drive — PortalPower)** — mesma dublagem, para
emulador/console (PCSX2/OPL); **não é usada por este APK**, fica como referência:

- 🔗 **Google Drive:** <https://drive.google.com/file/d/1wM6wRjrhmSXG7KkTfBfV6iHZ-zWtw4O5/view>
- Arquivo: `SLUS_210.65.NFS UND 2 DUB I.A.iso` · 2.874.605.568 bytes
- SHA-256: `a5fb9f5cf40f9c351fd0c28ef1d8fd17265523a674f657eb4072e078b47061ec`

Depois de extrair, copie o **conteúdo** da pasta do jogo (a que tem `SPEED2.EXE`)
para `/sdcard/nfsu2/` (~3,2 GB) **e** o conteúdo de `(Opcional) 'Dublagem' por
I.A` (MOVIES + SPEECH) por cima, substituindo (~0,8 GB).

## 📲 Como instalar — passo a passo

### Opção A — pelo celular (sem PC)

> 📖 **Guia completo, com todos os detalhes e solução de problemas:**
> **[docs/INSTALAR-SEM-PC.md](docs/INSTALAR-SEM-PC.md)**

Resumo:

1. Baixe o APK pelo Chrome: [Release v2.4](../../releases/tag/v2.4) →
   `NFSU2-PTBR-v2.4.apk` (link direto:
   <https://github.com/keduzbyte/nfsu2-ptbr-dublado/releases/download/v2.4/NFSU2-PTBR-v2.4.apk>).
   No aviso “O arquivo pode ser nocivo” → **Baixar mesmo assim**; depois
   **Instalar**; no Play Protect → **Mais detalhes** → rolar → **Instalar sem
   análise**.
2. Baixe o pacote PC (seção [Download dos dados do jogo](#-download-dos-dados-do-jogo),
   Archive.org, 2,81 GB; se lento, pause/retome em Transferências).
3. Instale o **RAR** (RARLAB) e extraia: o 7z externo (sem senha) e depois
   `Need for Speed - Underground 2.7z` (senha **`NFS`**).
4. Copie o conteúdo da pasta mais interna para **`/storage/emulated/0/nfsu2/`**
   (com `SPEED2.EXE` na raiz) e a dublagem `(Opcional) 'Dublagem' por I.A`
   (MOVIES + SPEECH) por cima.
5. Abra o app → **“Permitir acesso ao armazenamento”** → ative **“Acesso para
   gerenciar todos os arquivos”** → volte. O launcher mostra **“Jogo pronto em
   /storage/emulated/0/nfsu2”**, instala o *datafix* + scripts + `SDATA/profile.txt`
   e deixa o **Modo Deus** selecionado.
6. Toque em **JOGAR** → **PULAR CUTSCENE** (segure ~0,5 s) → **OK** no título →
   Corrida Rápida → toque rápido em **Automática** → **VAI!** → segure **GAS**.

### Opção B — pelo PC via ADB

```bash
ADB=~/.local/opt/platform-tools/adb        # ou "adb" no PATH
SERIAL=SEU_SERIAL                           # veja em: adb devices

# 1) instalar o APK
$ADB -s $SERIAL install --no-incremental apk/NFSU2-PTBR-v2.4.apk

# 2) permissão de leitura de todos os arquivos (equivale a conceder nas Configurações)
$ADB -s $SERIAL shell appops set io.mininxd.nfsu2 MANAGE_EXTERNAL_STORAGE allow

# 3) copiar os dados do jogo (só se ainda não estiverem no celular; ~3,3 GB)
$ADB -s $SERIAL push "pc/game/Need for Speed - Underground 2/." /sdcard/nfsu2/

# 4) abrir o launcher
$ADB -s $SERIAL shell am start -n io.mininxd.nfsu2/.LauncherActivity
```

> **Dica:** se o `adb install` reclamar de verificação, rode antes
> `adb shell settings put global verifier_verify_adb_installs 0` e depois
> `adb shell settings delete global verifier_verify_adb_installs`.

### Primeiro uso

- **Launcher:** “Jogo pronto em /storage/emulated/0/nfsu2” · presets
  (Desempenho / Equilibrado / Original / Personalizar / **Modo Deus**) · opções
  (resolução, FPS, idioma, distância de renderização, servidor online).
- **JOGAR** → abertura (THX/EA/intro) → **PULAR CUTSCENE** (segure) → título
  “Pressione Enter” → **OK** → **Corrida Rápida** (Circuito → pista →
  opções → carro → transmissão). No diálogo “Transmissão”, dê um **toque
  rápido** em **Automática** (tap curto = clique do mouse).

## 🕹️ Controles

| Botão / gesto | Ação |
|---|---|
| **GAS** (pedal direito) | Acelerar (segurar). |
| **BRAKE** (pedal esquerdo) | Frear / ré. |
| **N₂O** | Nitro + acelerador automático enquanto segura. |
| **Seta esquerda/direita** e **setas ↑/↓** | Direção / troca de marcha (manual) ou olhar. |
| **Freio de mão** (ícone de alavanca) | Handbrake (`DIK 0x39`). |
| **PULAR CUTSCENE** (topo) | Pula vídeos/cutscenes (toque longo ~0,5 s). |
| **FPS** (topo direito) | Liga/desliga o contador em tempo real. |
| **☰** (topo direito) | Abre o editor de layout dos botões (mover, tamanho, opacidade). |
| **OK / BACK** (direita) | Confirmar / voltar (Enter / Esc do jogo). |
| **Toque rápido na tela** (<100 ms) | Clique do ponteiro do jogo em menus/diálogos. |
| **Arrastar** (>105 ms) | Gira câmera/olhar no modo livre (direção analógica). |
| **Barra superior de ícones** | Pause (Esc), câmera, olhar para trás, reset, mapa, mensagens, dyno, estatísticas, garagem, corrida rápida, música. |

**Opacidade inteligente:** botões ficam 100% em menus/cutscenes, ao tocar, ao
segurar qualquer botão, nos 4,5 s iniciais, com o carro parado (<6 km/h) ou em
drift; só caem para 44% quando o carro está em movimento e sem toque por 2,6 s.

## 📊 Desempenho medido

| Cenário | moto g54 5G (PowerVR BXM-8-256) | moto g47 5G (Mali-G57 MC2) |
|---|---|---|
| Launcher / título / menus / filmes | ~58–60 FPS | ~60 FPS |
| Free roam na cidade | ~42–54 FPS | ~52–60 FPS |
| Corrida (Resort Loop, 3 voltas, 20–38 mil chamadas D3D9/frame) | ~36–47 FPS | ~37–55 FPS |

- O gargalo é o **thread do guest** (recompilação single-thread) + **bridge
  DXVK** (~6–8 ms/frame). No g54 os 2× Cortex-A78 ficam limitados a
  1,65–1,85 GHz pelo sistema (escrever 2,2 GHz é rejeitado mesmo com root).
- Modo Deus reduz a resolução para 60% (1440×648) e o LOD para o mínimo, o que
  alivia a GPU/ponte e dá folga para o FPS.

## 🛠️ Solução de problemas

| Problema | Solução |
|---|---|
| Crash `SIGSEGV` em `vulkan.mtk.so`/`vkCreateGraphicsPipelines` no moto g54 | **Resolvido na v2.3** pelo patch DXVK (`build/patch_dxvk_powervr.py`). Use o APK v2.4 ou mais novo. |
| “Cannot read game directory: …/SDATA” ou “Empty game directory: …/SDATA” | O core exige `nfsu2/SDATA/profile.txt` (conteúdo `ok`). O **APK v2.4** cria sozinho no launcher; na v2.3 ou anterior crie a pasta `SDATA` e o arquivo `profile.txt` com `ok`. |
| Texto dos menus em blocos/corrompido | O datafix 2.3 corrige `GLOBALA.BUN`, `LanguageTextures.bin` etc. Verifique se `/sdcard/nfsu2/.datafix_2.3` existe e se o app tem “Acesso a todos os arquivos”. |
| Seta de mouse aparecendo | Idem: datafix zera a textura `PC_CURSOR` em `GLOBALB.BUN`, `GlobalB.lzc` e `FrontB.lzc`. |
| Launcher mostra “SPEED2.EXE não encontrado” | Os dados precisam estar em `/sdcard/nfsu2/SPEED2.EXE`; use “Escolher pasta do jogo” ou conceda acesso a todos os arquivos. |
| Diálogo “Deseja criar um Novo Perfil?” não avança | Ele é opcional: toque em **BACK** — o menu principal (`Corrida Rápida`) abre normalmente. Para escolher opções, use **toque rápido** (<100 ms) na tela. |
| Botões concentrados no canto ou fora do lugar | Toque em **☰** → editor de layout → arraste/redimensione e **SAVE**. |
| Quero reativar o “Modo Deus” | Launcher → preset **Modo Deus** (reaplica 60%, LOD mínimo, dxvk.conf, boost). |
| Jogo abriu sem o chip de FPS | Toque no botão **FPS** no canto superior direito. |
| FPS baixo em corrida | Use **Modo Deus**, feche apps em segundo plano; o limite é a CPU do guest (não a GPU). |
| “Session Interrupted — Android OS paused the graphics pipeline…” ao voltar de tela desligada/app em segundo plano | Não é crash: é o diálogo de recuperação do app (`GameActivity.showRecoveryDialog`). **Try Resume** continua de onde estava (testado: corrida seguiu em ~52 FPS; se o loop estiver realmente parado o app chama o restart sozinho em 850 ms); **Quick Restart** recarrega o jogo do início; **Exit to Launcher** volta ao launcher. |

## 🧠 Como funciona por dentro

![Arquitetura](docs/architecture.svg)

### 1. O port
O `SPEED2.EXE` (x86-32) foi **recompilado estaticamente** para C99 ARM64
(27.742 funções → `libnfsu2_android.so`), com runtime Android (AAudio,
DirectInput, DirectSound) e **DXVK Native 1.9.2b** traduzindo Direct3D 9 para
Vulkan. O APK adiciona o launcher, os controles touch e o Modo Deus em Java.

### 2. Correção do crash no PowerVR (moto g54 5G / MT6855 / BXM-8-256)

O `SIGSEGV` dentro de `vkCreateGraphicsPipelines` (`vulkan.mtk.so`, driver
PowerVR B-Series 1.15@6133110) é o item 3 do relatório da Imagination
(*“SIGSEGV in vkCreateGraphicsPipelines with a trailing VK_ATTACHMENT_UNUSED
colour reference”*). O DXVK 1.9.2b sempre gera `colorAttachmentCount = 8` no
subpass (`DxvkRenderPass::createRenderPass`) e `attachmentCount = 8` no blend
state (`DxvkGraphicsPipeline::createPipeline`), com referências
`VK_ATTACHMENT_UNUSED` sobrando no fim — o driver PowerVR lê fora do array e
derruba o processo.

**Patch binário** (`build/patch_dxvk_powervr.py`, aplicado ao
`libnfsu2_android.so`; endereços = RVA no `.so`):

| Endereço | Função | Original | Patch |
|---|---|---|---|
| `0x576d3c` | `DxvkRenderPass::createRenderPass` | `mov w8, #8` | `bl cave_a` (`0x842310c`) |
| `0x55daa8` | `DxvkGraphicsPipeline::createPipeline` | `mov w9, #8` | `bl cave_b` (`0x842314c`) |

- `cave_a` percorre `m_format.color[0..7]` (`this+0x14`, stride 8) e devolve em
  `w8` o índice após a última cor não-`UNDEFINED` (0 se nenhuma).
- `cave_b` calcula a mesma contagem a partir do `renderPass` salvo em
  `[sp, #0x10]` e devolve em `w9`, **preservando `w11`** (multiplicador
  `0xaaaaaaab` usado logo depois para calcular `stageCount` — se ele for
  corrompido, o driver lê 48 estágios e volta a crashear).
- Resultado: `subpass.colorAttachmentCount == cbInfo.attachmentCount == nº real
  de anexos` (regra de arrays mais curtos do Vulkan). Inofensivo em Mali.

### 3. Datafix embutido (`assets/datafix/`)

| Arquivo | Correção |
|---|---|
| `GLOBAL/GLOBALA.BUN` | fontes/FFN originais US (texto legível) |
| `LANGUAGES/LanguageTextures.bin` | atlas de texturas US (texto legível) |
| `GLOBAL/GLOBALB.BUN`, `GLOBAL/GlobalB.lzc`, `FRONTEND/FrontB.lzc` | texturas US + `PC_CURSOR` zerado (sem seta de mouse), JDLZ recompactado sem matches sobrepostos |
| `LANGUAGES/English.bin` | tradução PT-BR (281.321 bytes) |

O launcher copia os 6 arquivos para a pasta do jogo na 1ª execução (ou quando a
versão do datafix muda) e grava o marcador `.datafix_2.3`. Geradores dos
arquivos sem cursor: `build/make_globalb_nocursor.py`,
`build/make_frontb_nocursor_nooverlap.py`, `build/make_frontb_nocursor.py`.

### 4. Modo Deus
- Render 60% (1440×648) e FPS 60.
- Registro gráfico (`android_registry.dat`) no LOD mínimo: sem crowd, reflexos,
  partículas, motion blur, light streaks, glow, DOF, chuva, texturas animadas,
  `performancelevel 0`.
- `GodMode.tuneDxvkConf`: `numCompilerThreads=4`, buffers dinâmicos/write-only
  em cache, `allowDiscard`, `allowDoNotWait`, `maxFrameLatency=1`,
  `samplerAnisotropy=0`, `presentInterval=0`; no PowerVR também
  `useRawSsbo=False` e `numCompilerThreads=1`.
- `GpuClockGovernor` + watchdog de 300 ms, `setCrowdSuppression(true)`,
  `NFSU2_CROWD=0`, `NFSU2_ROAM_MAX_CARS=1`.

### 5. Estrutura do repositório

```
.
├── apk/
│   ├── NFSU2-PTBR-v2.4.apk          # APK final assinado (76 MB)
│   └── cover_archive.jpg
├── docs/
│   ├── INSTALAR-SEM-PC.md           # guia passo a passo só pelo celular
│   ├── banner.jpg  demo.gif  architecture.svg
│   └── screenshots/                 # launcher, título, corrida, free roam, FPS, handbrake…
├── build/
│   ├── patch_dxvk_powervr.py        # patch binário do DXVK (PowerVR fix)
│   ├── make_*_nocursor*.py          # geradores do datafix
│   └── NFSU2-Revived-Android/android/
│       ├── build.gradle  gradle/  gradlew   # módulo Gradle
│       └── app/
│           ├── build.gradle  release.jks    # assinatura
│           └── src/main/
│               ├── AndroidManifest.xml
│               ├── java/io/mininxd/nfsu2/   # LauncherActivity, GameActivity,
│               │                            # RacingControlsView, GodMode, …
│               ├── res/                     # ícones/tema
│               ├── assets/                  # datafix/, scripts/, config/
│               ├── jniLibs/arm64-v8a/       # .so (exceto o libnfsu2_android.so de 152 MB)
│               ├── cpp/  rust/              # fontes de apoio do app
├── README.md  README-PROJETO.md  LEIA-ME.txt
└── .gitignore
```

> O `libnfsu2_android.so` (152 MB) passa do limite de 100 MB do GitHub, por
> isso não fica no git — ele está **dentro do APK**. Para recompilar, extraia:
> ```bash
> unzip -p apk/NFSU2-PTBR-v2.4.apk lib/arm64-v8a/libnfsu2_android.so \
>   > build/NFSU2-Revived-Android/android/app/src/main/jniLibs/arm64-v8a/libnfsu2_android.so
> ```
> Ele já contém o patch PowerVR. Para partir do `.so` original do upstream,
> aplique `python3 build/patch_dxvk_powervr.py original.so patched.so`.

## 🔨 Compilar do código-fonte

Requisitos: JDK 21, Android SDK (platform 35 + build-tools) e o `libnfsu2_android.so`
(extraído do APK, veja acima). O Gradle wrapper baixa o Gradle 8.9 sozinho.

```bash
export JAVA_HOME=/caminho/para/jdk-21
export ANDROID_HOME=/caminho/para/android-sdk     # ou crie android/local.properties com sdk.dir=...
cd build/NFSU2-Revived-Android/android
./gradlew assembleRelease --no-daemon
# saída: app/build/outputs/apk/release/app-release.apk  (assinado com app/release.jks)
```

- Keystore de assinatura: `android/app/release.jks` (alias `nfsu2`, store/key
  `nfsu2release` — definido em `app/build.gradle`). Mantenha a mesma keystore
  para atualizar o app por cima (`adb install -r`); se trocar, desinstale antes.
- Versão atual: `versionCode 240`, `versionName 2.4-ptbr`.
- A pasta `assets/datafix/` já está no repositório (17 MB) — o build a inclui
  automaticamente. As fontes do jogo em si não estão aqui.
- Não é possível recompilar o guest (`SPEED2.EXE` → C99) sem o pipeline de
  recompilação do upstream (`mininxd/NFSU2-Revived-Android`); este repositório
  trabalha com o `libnfsu2_android.so` pré-compilado + patch + app Android.

## ❓ Perguntas frequentes

**Preciso de root?** Não. O app roda em celular normal (Android 10+ ARM64 com
Vulkan 1.1). Root só foi usado na investigação do driver PowerVR.

**Funciona em outros celulares Android?** Foi validado no moto g54 5G
(PowerVR) e moto g47 5G (Mali-G57 MC2). Outros ARM64 com Vulkan 1.1 devem
funcionar, mas não foram testados. Em GPUs menos potentes, use “Desempenho”.

**Por que o APK não tem o jogo dentro?** São ~3,3 GB com copyright da EA; o
repositório só distribui o port (código + patch + APK). Baixe os dados do jogo
na seção [Download dos dados do jogo](#-download-dos-dados-do-jogo) ou use sua
própria cópia original do NFSU2 PC.

**A ISO do Google Drive serve para este APK?** Não — a ISO é do PS2 (para
emulador/console). Este APK usa os dados da versão **PC** (`SPEED2.EXE`).

**O que é o “Modo Deus”?** Preset de desempenho máximo do launcher: 60% de
resolução, LOD mínimo, sem efeitos pesados, DXVK tunado e boost de CPU/GPU.

**O jogo tem multiplayer?** O core inclui o `libnfsu2_roam.so` (free roam
online via Prometheus Adhoc, `adhoc.eahub.eu`), configurável no launcher em
“Servidor online”.

**Posso jogar com controle USB/Bluetooth?** Sim, o app suporta gamepad
(DirectInput mapeado para o jogo) e tem opção de inclinar o celular para
direção.

## 🙏 Créditos e links

- **Base do port:** [`mininxd/NFSU2-Revived-Android`](https://github.com/mininxd/NFSU2-Revived-Android)
  — recompilação estática do SPEED2.EXE, runtime Android, DXVK Native, free
  roam online (MIT para as ferramentas).
- **Tradução PT-BR:** grupo TraduMix / MixMods — Fyro, Beater e Kerlyston F.
  (base 2015: Junior_Djjr, SideWinder, Elyzandro) —
  <https://www.mixmods.com.br/2015/09/nfsu2-traducao-pt-br-nova/>.
- **Dublagem PT-BR (IA):** ZANIT / PortalPower —
  <https://portalpower.com.br/need-for-speed-underground-2-dublado-ptbr-download/>.
- **Relatório do driver PowerVR (item 3):** fórum Imagination Technologies —
  *“PowerVR B-Series 1.15@6133110 on BXM-8-256: ten Vulkan driver issues with
  evidence”*.
- **Repositório deste projeto:** <https://github.com/keduzbyte/nfsu2-ptbr-dublado>

## ⚖️ Aviso legal

Need for Speed: Underground 2 © 2004 Electronic Arts Inc. Este é um projeto de
fã, sem fins comerciais, para uso pessoal com cópia própria do jogo. Nenhum
arquivo original do jogo (dados, áudio, vídeos, executável) é distribuído
neste repositório. A tradução e a dublagem por IA são obras de fãs de seus
respectivos autores. O patch DXVK e o código do app são fornecidos como estão,
sem garantias.

## 📜 Histórico de versões

- **v2.4-ptbr (240)** — cria automaticamente `nfsu2/SDATA/profile.txt` (sem isso o jogo fecha com “Cannot read game directory / Empty game directory” em instalação nova feita só com o APK); guia “sem PC” validado de ponta a ponta no celular (Chrome → RAR → permissão → corrida).
- **v2.3-ptbr (230)** — fix do crash PowerVR (patch binário DXVK), datafix 2.3
  embutido no APK, README/mídia/documentação, teste clean install nos dois
  celulares.
- **v2.2-ptbr (220)** — build com o patch DXVK (sem datafix embutido).
- **v2.1-ptbr (210)** — Modo Deus, opacidade inteligente, botão + contador de
  FPS, PULAR CUTSCENE, N₂O auto-acelerador, freio de mão desenhado, texto
  PT-BR corrigido, sem cursor de mouse.
