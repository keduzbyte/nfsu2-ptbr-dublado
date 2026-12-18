# 📱 Instalar 100% pelo celular (sem PC)

Guia passo a passo para quem **não tem PC**: dá para baixar, extrair e jogar
usando só o celular Android. Sem PC, sem ADB, sem root.

![Launcher com Modo Deus](screenshots/01_launcher_modo_deus.jpg)

## Antes de começar — o que você precisa

| Item | Detalhe |
|---|---|
| 📱 **Celular** | Android 10 ou mais novo, **ARM64** (qualquer celular atual), com **Vulkan 1.1**. Testado no **moto g54 5G** e **moto g47 5G**. |
| 💾 **Espaço livre** | **~7 GB** (2,6 GB do download + 3,3 GB extraído + 76 MB do APK). |
| 📶 **Internet** | Wi-Fi (são ~2,7 GB de download). |
| 🗜️ **App para extrair .7z** | **ZArchiver** (grátis na Play Store) — ou RAR/7-Zip. |
| ⏱️ **Tempo** | ~10–20 min (depende da velocidade da internet). |

> ⚠️ **Importante:** o APK usa os dados da versão **PC** do NFSU2 (pasta com
> `SPEED2.EXE`). A ISO de PS2 do Google Drive **não** funciona neste APK — ela
> é só para emulador/console (PCSX2/OPL).

---

## Passo 1 — Baixar e instalar o APK

1. Abra no navegador do celular:
   **<https://github.com/keduzbyte/nfsu2-ptbr-dublado/releases/download/v2.3/NFSU2-PTBR-v2.3.apk>**
   (ou entre em <https://github.com/keduzbyte/nfsu2-ptbr-dublado/releases/tag/v2.3>
   e toque em `NFSU2-PTBR-v2.3.apk`).
2. Aguarde o download terminar (76 MB) e toque no arquivo baixado (barra de
   notificações ou app **Arquivos/Downloads**).
3. O Android vai pedir permissão para instalar apps desconhecidos:
   - toque em **Configurações** (ou **Permitir**) → ative **“Permitir de
     fontes desconhecidas / Instalar apps desconhecidos”** para o navegador ou
     para o gerenciador de arquivos → volte e toque em **Instalar**.
4. Se aparecer o aviso do **Play Protect** (“A verificação do app é
   recomendada…”), toque em **Mais detalhes** → **Instalar sem análise**.
5. Abra o app **NFSU2 PT-BR** uma vez — ele pede acesso aos arquivos (passo 4).
   Pode fechar por enquanto.

> Dica: se o botão “Instalar” não aparecer, verifique em
> **Configurações → Apps → Acesso especial → Instalar apps desconhecidos**.

---

## Passo 2 — Baixar os dados do jogo (NFSU2 PC dublado PT-BR, ~2,6 GB)

Escolha **uma** das opções (todas são o mesmo pacote PC dublado/legendado em
português, arquivo `.7z` com senha **`NFS`**):

- **Opção 1 — MEGA (2,63 GB):**
  **<https://mega.nz/file/0aRTkYaS#aSLpdsmj_6-as42h3h2EFUfOr5eoiOGnrKxE-fFw7_8>**
  - Baixe pelo navegador do celular ou pelo app **MEGA** (Play Store).
  - O MEGA pode pedir login grátis ou esperar alguns minutos entre downloads.
- **Opção 2 — PortalPower / MediaFire (Dublagem 3.0 PTBR para PC):**
  <https://portalpower.com.br/download/dublagem3-0-ptbr-nfsu2-pc/>
  → botão de download (MediaFire).
- **Página de referência (KingTecnologia):**
  <https://www.kingtecnologia.com/download-need-for-speed-underground-2-pc-legendado-e-dublado-em-portugues/>

O arquivo baixado tem nome parecido com `NFSU2 Dublado 3.0.7z` /
`NFSU2_PC_Dublado_PTBR.7z` / `Need for Speed Underground 2.7z` (~2,6 GB).

> Se o navegador reclamar de espaço ou o download falhar, use o app **MEGA** e
> confira se há ~7 GB livres em **Configurações → Armazenamento**.

---

## Passo 3 — Extrair e colocar os arquivos em `/sdcard/nfsu2`

1. Instale o **ZArchiver** (Play Store).
2. Abra o ZArchiver → pasta **Download** → toque no arquivo `.7z` baixado.
3. Toque em **Extrair aqui** (ou “Extrair para…” → escolha `Download`).
   - Quando pedir a senha, digite **`NFS`** (maiúsculo).
   - Pode haver **dois níveis**: o primeiro `.7z` contém outro `.7z`
     (`Need for Speed Underground 2.7z`). Extraia também, com a senha `NFS`.
4. Você vai ficar com uma pasta chamada **`Need for Speed - Underground 2`**
   (ou parecida), contendo **`SPEED2.EXE`**, `GLOBAL/`, `LANGUAGES/`,
   `FRONTEND/`, `CARS/`, `TRACKS/`, `SOUND/`, `MOVIES/`, etc.
5. Crie a pasta **`nfsu2`** na raiz do armazenamento interno
   (`/storage/emulated/0/nfsu2`). No ZArchiver, o caminho é
   `/storage/emulated/0/` → **Nova pasta** → `nfsu2`.
6. **Abra** a pasta `Need for Speed - Underground 2`, selecione **tudo** o que
   está dentro dela (ícone de selecionar tudo) → **Copiar** → volte até
   `/storage/emulated/0/nfsu2` → **Colar**.

No final a estrutura **precisa** ficar assim:

```text
/storage/emulated/0/nfsu2/
├── SPEED2.EXE            ← tem que estar aqui na raiz da nfsu2
├── GLOBAL/
├── LANGUAGES/
├── FRONTEND/
├── CARS/
├── TRACKS/
├── SOUND/
├── MOVIES/
└── ...
```

> **Errado:** `/storage/emulated/0/nfsu2/Need for Speed - Underground 2/SPEED2.EXE`
> (uma pasta a mais). Se ficar assim, o launcher mostra “SPEED2.EXE não
> encontrado”.

---

## Passo 4 — Dar permissão ao app e abrir o launcher

1. Abra o app **NFSU2 PT-BR**.
2. Toque em **“Alterar pasta do jogo”** (ou **“Escolher pasta do jogo”**).
3. O Android abre a tela **“Acesso a todos os arquivos”** →
   ative **“Permitir acesso para gerenciar todos os arquivos”**.
4. Volte para o app. Deve aparecer:
   - **“Jogo pronto em /storage/emulated/0/nfsu2”**
   - o preset **Modo Deus** já selecionado (toast “Modo Deus ativado: 60% de
     resolução, LOD mínimo…”)
   - o launcher instala sozinho o **datafix 2.3** (texto PT-BR legível, sem seta
     de mouse) e os scripts na pasta do jogo.

![Launcher](screenshots/01_launcher_modo_deus.jpg)

---

## Passo 5 — Jogar

1. Toque em **JOGAR** (verde). O jogo carrega (THX/EA/abertura) — leva ~15 s.
2. Segure **PULAR CUTSCENE** (pill no topo) por ~0,5 s para pular os vídeos de
   abertura. Repita 2–3 vezes até aparecer **“Pressione Enter”**.
3. Toque em **OK** (canto inferior direito) → menu principal (**Corrida
   Rápida**).
4. Toque em **OK** para avançar: **Circuito** → **pista (Resort Loop)** →
   **opções** → **carro**.
5. Na caixinha **Transmissão: Manual / Automática**, dê um **toque rápido**
   (encostar e soltar rápido, <0,1 s) na opção **Automática** — toque
   rápido na tela = clique do mouse para os menus do jogo.
6. Aguarde **CARREGANDO** (uns 10 s) → contagem 3‑2‑1 → **segure GAS** (pedal
   direito) para acelerar.
7. Quer ver o FPS? Toque no botão **FPS** no canto superior direito — o chip
   “● NN FPS” aparece logo abaixo.
8. Para mexer nos botões (mover, tamanho, opacidade): toque em **☰** (canto
   superior direito) → editor → **SAVE**.

![Título PT-BR](screenshots/02_titulo_ptbr.jpg)
![Corrida](screenshots/03_corrida_g54_powervr.jpg)

---

## Problemas comuns (sem PC)

| Situação | O que fazer |
|---|---|
| **“SPEED2.EXE não encontrado em …”** | Os arquivos ficaram numa subpasta. O `SPEED2.EXE` precisa estar em `/storage/emulated/0/nfsu2/SPEED2.EXE` (passo 3.6) ou o app está sem “Acesso a todos os arquivos” (passo 4). |
| **“A verificação do app é recomendada”** | Play Protect: **Mais detalhes → Instalar sem análise**. |
| **Não consigo instalar o APK** | Configurações → Apps → Acesso especial → **Instalar apps desconhecidos** → permita para o navegador/Arquivos. |
| **Falta espaço** | Libere ~7 GB (apague vídeos/downloads); depois de extrair e copiar, pode apagar o `.7z` baixado. |
| **Texto dos menus em blocos/estranho** | O datafix é aplicado pelo launcher na 1ª abertura com permissão (marcador `.datafix_2.3`). Se não aplicou, feche o app e abra de novo com o acesso concedido. |
| **Aparece “Deseja criar um Novo Perfil?”** | É opcional: toque em **BACK** — o menu principal abre normal. |
| **Não consigo escolher “Automática” na transmissão** | Use **toque rápido** (<0,1 s) em cima da opção. Toque longo é interpretado como arrastar. |
| **Jogo lento / FPS baixo** | Confirme o preset **Modo Deus** no launcher e feche outros apps abertos. |
| **Botões fora do lugar** | Toque em **☰** → editor de layout → arraste e **SAVE** (ou **RESET**). |
| **Sample/ISO do Google Drive** | A ISO do Google Drive é de **PS2** (emulador) — não serve para este APK. Use o pacote **PC** do passo 2. |

## Resumo em 6 linhas

1. Baixe o **APK** na Release e instale (permita fonte desconhecida).
2. Baixe o pacote **PC dublado** (MEGA/MediaFire, senha `NFS`).
3. Extraia com **ZArchiver** e copie o conteúdo para `/storage/emulated/0/nfsu2/`
   (com `SPEED2.EXE` na raiz).
4. Abra o app e conceda **Acesso a todos os arquivos**.
5. Confirme “Jogo pronto” + **Modo Deus** → **JOGAR**.
6. **PULAR CUTSCENE** (segurar) → **OK** → Corrida Rápida → toque rápido em
   **Automática** → segure **GAS**. 🏁
