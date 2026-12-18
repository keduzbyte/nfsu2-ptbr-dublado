# NFSU2 PT-BR Dublado — APK nativo Android (ARM64)

Port nativo (recompilação estática do `SPEED2.EXE` PC, projeto open-source
`mininxd/NFSU2-Revived-Android`) com dados do Need for Speed Underground 2
PC dublado PT-BR e launcher/controles customizados em pt-BR. **Sem emulador.**

## Arquivos principais

- `apk/NFSU2-PTBR-v2.4.apk` — APK final assinado (76 MB), `versionName 2.4-ptbr`,
  `versionCode 240`. **Funciona nos dois celulares** (moto g54 PowerVR e moto g47 Mali).
  A v2.4 cria automaticamente `nfsu2/SDATA/profile.txt` (exigido pelo core no boot).
- `pc/game/Need for Speed - Underground 2/` — dados do jogo já corrigidos
  (é o que vai para `/sdcard/nfsu2/` no celular).
- `build/NFSU2-Revived-Android/` — código-fonte do app Android usado no build.
- `build/patch_dxvk_powervr.py` — patch binário do DXVK embutido no
  `libnfsu2_android.so` que corrige o crash do driver Vulkan PowerVR (gerado a
  partir de `build/libnfsu2_android.so.orig`, saída `build/libnfsu2_android_patched.so`).
- `build/make_frontb_nocursor.py`, `build/make_frontb_nocursor_nooverlap.py`,
  `build/make_globalb_nocursor.py` — geradores dos arquivos sem cursor.
- `build/NFSU2-Revived-Android/android/app/src/main/java/io/mininxd/nfsu2/GodMode.java`
  — perfil "Modo Deus".
- `build/NFSU2-Revived-Android/android/app/src/main/java/io/mininxd/nfsu2/RacingControlsView.java`
  — controles touch estilo NFS U2, opacidade inteligente, botão/counter de FPS,
  PULAR CUTSCENE e auto-acelerador do N₂O.

## Correções nos dados do jogo (embutidas no APK v2.3 e em `pc/game/...`)

1. **Texto de menu corrompido (blocos)** — o pacote PT-BR tinha `GLOBALA.BUN`
   (fontes/ffn) e `LanguageTextures.bin` (atlas DXT3) incompatíveis com o core.
   Foram substituídos pelos originais US:
   - `GLOBAL/GLOBALA.BUN`
   - `LANGUAGES/LanguageTextures.bin`
   - `FRONTEND/FrontB.lzc`, `GLOBAL/GlobalB.lzc`, `GLOBAL/GLOBALB.BUN`
   Mantido o `LANGUAGES/English.bin` **traduzido PT-BR** (281.321 bytes).
2. **Seta de mouse removida para sempre** — a textura `PC_CURSOR` (32×32 DXT3)
   foi zerada (alpha 0) em `GLOBAL/GLOBALB.BUN`, `GLOBAL/GlobalB.lzc` e
   `FRONTEND/FrontB.lzc` (gerados por `make_globalb_nocursor.py` e
   `make_frontb_nocursor_nooverlap.py`; JDLZ recompactado sem matches
   sobrepostos, que o decoder do jogo não aceita).
3. **Instalação automática pelo APK**: os 6 arquivos corrigidos (~17 MB) vão
   dentro do APK em `assets/datafix/` e o launcher os copia para a pasta do jogo
   na primeira execução (marcador `.datafix_2.3`), mesmo que o celular tenha os
   arquivos originais do jogo PC. O APK vira autossuficiente: basta instalar.

## Correção do crash no PowerVR (moto g54 5G) — APK v2.3

O crash `SIGSEGV` dentro de `vkCreateGraphicsPipelines`
(`/vendor/lib64/hw/mt6855/vulkan.mtk.so`) ao criar pipelines DXVK no moto g54
(PowerVR B-Series BXM-8-256, driver 1.15@6133110) é um bug conhecido do driver
(relatado no fórum Imagination, item 3: "SIGSEGV in vkCreateGraphicsPipelines
with a trailing VK_ATTACHMENT_UNUSED colour reference"). O DXVK 1.9.2b sempre
gera `colorAttachmentCount = 8` (MaxNumRenderTargets) no subpass
(`DxvkRenderPass::createRenderPass`) e `attachmentCount = 8` no blend state
(`DxvkGraphicsPipeline::createPipeline`), com referências
`VK_ATTACHMENT_UNUSED` sobrando no fim — o driver PowerVR lê fora do array e
derruba o processo.

**Patch binário** (`build/patch_dxvk_powervr.py`, aplicado ao
`libnfsu2_android.so` antes do build do APK):

- `0x576d3c` (`DxvkRenderPass::createRenderPass`): `mov w8, #8` → `bl cave_a`.
  `cave_a` (`0x842310c`) varre `m_format.color[0..7]` (`this+0x14`, stride 8) e
  devolve em `w8` o índice após a última cor não-`UNDEFINED` (0 se nenhuma).
  Resultado: `subpass.colorAttachmentCount` = nº real de anexos de cor.
- `0x55daa8` (`DxvkGraphicsPipeline::createPipeline`): `mov w9, #8` → `bl cave_b`.
  `cave_b` (`0x842314c`) calcula a mesma contagem a partir do `renderPass`
  salvo em `[sp, #0x10]` e devolve em `w9` (`cbInfo.attachmentCount`),
  preservando `w11` (multiplicador 0xaaaaaaab usado logo depois para
  `stageCount`).
- Compatibilidade: a regra de arrays mais curtos do Vulkan permite que ambos
  os lados tenham exatamente a mesma contagem; o patch é inofensivo em Mali
  (moto g47) e foi validado nos dois aparelhos.

## APK v2.1/v2.2 — novidades mantidas na v2.3

- **Modo Deus** (preset no launcher, ativado por padrão uma vez): render 60%
  (1440×648), FPS 60, registro gráfico no LOD mínimo (sem crowd, reflexos,
  partículas, motion blur, light streaks, glow, DOF, chuva, animated textures,
  performancelevel 0), DXVK com 4 threads de compilação, `GpuClockGovernor`
  em modo gameplay, `setCrowdSuppression(true)` e `NFSU2_ROAM_MAX_CARS=1`.
- **Opacidade inteligente dos botões**: 100% em menus/cutscenes, ao tocar,
  ao segurar qualquer botão, nos 4,5 s iniciais de jogo, com o carro parado
  (< 6 km/h) ou em drift; só cai suavemente para 44% quando está em movimento
  e sem toque por 2,6 s; qualquer toque restaura 100% na hora.
- **Botão FPS** no canto superior direito, ao lado do botão de 3 traços:
  liga/desliga o contador em tempo real (chip logo abaixo, verde ≥55,
  amarelo 45–54, vermelho <45). Estado salvo nas preferências.
- **PULAR CUTSCENE** (pill no topo): envia Enter e pula filmes/cutscenes.
- **N₂O acelera junto sempre**: segurar N₂O mantém o acelerador pressionado
  (DIK c8 + 38 simultâneos), inclusive parado; soltar o N₂O solta o acelerador
  (se o pedal GAS não estiver sendo segurado).
- **Botão HAND BRAKE desenhado**: alavanca de freio de mão (base com pivô,
  haste inclinada, empunhadura com botão de destrave e duas linhas de
  movimento), no mesmo estilo carbono/cromo/lime e com o mesmo estado
  pressionado (ícone escuro sobre lima) dos demais botões redondos.
- Controles NFS U2 (chevrons, pedais trapezoidais, carbono/cromo/lime) e
  launcher pt-BR.

## Dois celulares (ADB) — os dois rodam a v2.3

- **moto g54 5G**: MT6855V/AZA (Dimensity 7020), **8 GB RAM**,
  PowerVR BXM-8-256, Android 15, Magisk root. Com o patch DXVK, roda o jogo:
  menus/título/filmes ~50–60 FPS; free roam ~42–54 FPS; corrida (Resort Loop,
  3 voltas, ~27–37 mil chamadas D3D9/frame) ~36–45 FPS. CPU: 2× Cortex-A78
  limitados a 1,85 GHz (scaling_max_freq do sistema) + 6× A55.
- **moto g47 5G**: MT6835, 4 GB RAM, Mali-G57 MC2, Android 16
  (sem root) — continua rodando normalmente com o patch (teste de fumaça v2.3
  OK: dados aplicados, Modo Deus ativo, boot até o THX ~50 FPS).
- `GodMode` ainda detecta PowerVR e grava os ajustes do bloco
  `isPowerVrGpu()` no `dxvk.conf` (herdado das tentativas anteriores de
  workaround; os únicos reconhecidos pelo DXVK 1.9.2b são
  `dxvk.numCompilerThreads=1` e `dxvk.useRawSsbo=False`), além do watchdog de
  boost a cada 300 ms.

## Instalação (testado do zero em ambos: desinstalar → instalar APK)

```bash
ADB=~/.local/opt/platform-tools/adb
SERIAL=SEU_SERIAL   # veja em: adb devices
$ADB -s $SERIAL shell settings put global verifier_verify_adb_installs 0
$ADB -s $SERIAL install --no-incremental apk/NFSU2-PTBR-v2.3.apk
$ADB -s $SERIAL shell settings delete global verifier_verify_adb_installs
# dados do jogo (3,3 GB) — só se ainda não estiverem no aparelho:
$ADB -s $SERIAL push "pc/game/Need for Speed - Underground 2/." /sdcard/nfsu2/
$ADB -s $SERIAL shell appops set io.mininxd.nfsu2 MANAGE_EXTERNAL_STORAGE allow
```

No launcher: **Modo Deus** já vem selecionado (migração única no 1º uso);
`JOGAR` → `PULAR CUTSCENE` pula a abertura; `FPS` liga o contador; `☰`
(3 traços) abre o editor dos botões. Cliques em diálogos do jogo (ex.:
"Transmissão: Automática") funcionam com toque rápido na tela (o overlay
converte tap <100 ms em clique do ponteiro do jogo).

## Observações

- O core nativo `libnfsu2_android.so` é pré-compilado (DXVK 1.9.2b); o modo
  OpenGL/GLES e as variáveis `NFSU2_DRAW_DISTANCE`/`NFSU2_CROWD` não são
  lidas por esse binário — por isso o Modo Deus atua via registro do jogo,
  resolução, dxvk.conf e APIs nativas disponíveis.
- FPS medido no g47: 60 fps em menus, título, filmes e trechos leves; ~52–60
  em free roam na cidade; em trechos muito densos a 121 mph pode haver quedas
  pontuais (o gargalo é o thread do guest a ~1,8 GHz + 23 mil chamadas D3D9/frame).
- FPS medido no g54 (v2.3, clean install): título ~58–60; free roam ~42–54;
  corrida Resort Loop ~36–45 FPS (gargalo: thread do guest em 2× A78 a
  1,65–1,85 GHz + bridge DXVK ~6–8 ms/frame). O scaling_max_freq do g54 fica
  limitado a 1,85 GHz pelo sistema (mesmo com root, escrever 2,2 GHz é
  rejeitado).
- O antigo APK v2.1 (`apk/NFSU2-PTBR-v2.1.apk`, 63 MB) e o v2.2 sem o
  datafix embutido ficam no repositório apenas como histórico.
