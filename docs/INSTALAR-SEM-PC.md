# 📱 Instalar 100% pelo celular (sem PC) — guia validado no aparelho

Guia passo a passo para quem **não tem PC**: dá para baixar, extrair e jogar
usando só o celular Android. Sem PC, sem ADB, sem root.

> ✅ **Este guia foi testado de verdade do zero no moto g54 5G (Android 15,
> PowerVR):** apagamos o app e a pasta do jogo, baixamos o APK pelo Chrome,
> baixamos os dados pelo Chrome (Archive.org), extraímos com o app RAR, montamos
> `/storage/emulated/0/nfsu2` só pelo celular, concedemos a permissão pela tela
> do Android e entramos numa corrida (Resort Loop). Os diálogos e nomes de
> botões abaixo são os que apareceram na tela.

## Antes de começar — o que você precisa

| Item | Detalhe |
|---|---|
| 📱 **Celular** | Android 10 ou mais novo, **ARM64**, com **Vulkan 1.1**. Testado no **moto g54 5G** e **moto g47 5G**. |
| 💾 **Espaço livre** | **~12 GB** durante a instalação (2,8 GB do `.7z` + ~2,6 GB extraídos + 3,2 GB do jogo + 0,8 GB da dublagem). No fim dá para apagar os arquivos de download e ficar só com ~4 GB em `nfsu2`. |
| 📶 **Internet** | Wi-Fi (~2,9 GB de downloads: 76 MB do APK + 2,81 GB do jogo). |
| 🗜️ **App para extrair** | **RAR** (RARLAB, grátis na Play Store). O **ZArchiver** *não* aparece como compatível no Android 15 (Play Store diz “criado para uma versão mais antiga do Android”); o RAR extrai `.7z` com senha normalmente. |
| ⏱️ **Tempo** | ~30–60 min (o download de 2,81 GB é a parte mais demorada). |

> ⚠️ **Importante:** o APK usa os dados da versão **PC** do NFSU2 (pasta com
> `SPEED2.EXE`). A ISO de PS2 do Google Drive **não** funciona neste APK — é só
> para emulador/console (PCSX2/OPL).

---

## Passo 1 — Baixar e instalar o APK (pelo Chrome do celular)

1. Abra no Chrome do celular:
   **<https://github.com/keduzbyte/nfsu2-ptbr-dublado/releases/download/v2.4/NFSU2-PTBR-v2.4.apk>**
   (ou entre em <https://github.com/keduzbyte/nfsu2-ptbr-dublado/releases/latest>
   e toque em `NFSU2-PTBR-v2.4.apk`).
2. O Chrome pergunta:
   **“O arquivo pode ser nocivo — Quer baixar ‘NFSU2-PTBR-v2.4.apk’ (75,93 MB)
   de github.com mesmo assim?”** → toque em **Baixar mesmo assim**.
3. Quando terminar, o Chrome abre a lista **Transferências** (ou você abre
   **⋮ → Transferências**). Toque em **NFSU2-PTBR-v2.4.apk**.
4. Vai abrir **“NFSU2 PT-BR — Quer instalar esse app?”** → toque em **Instalar**.
5. Vem o aviso do **Google Play Protect**: **“A verificação do app é
   recomendada”**:
   - toque em **Mais detalhes**;
   - **role a caixinha para cima** (o texto expande);
   - aparecem **Instalar sem análise**, **Verificar app** e **Não instalar
     app** → toque em **Instalar sem análise**.

   ![Play Protect — Instalar sem análise](screenshots/10_playprotect_instalar_sem_analise.jpg)
6. Aguarde **“App instalado”**. Não precisa abrir ainda (o app vai pedir a
   permissão de arquivos no passo 4).

> Não apareceu pedido de “instalar apps desconhecidos”? No Android 15 o
> instalador do Chrome já abre “Quer instalar esse app?” direto. Se aparecer
> “Por segurança, seu telefone não tem permissão…”, vá em
> **Configurações → Apps → Acesso especial → Instalar apps desconhecidos** e
> libere para o **Chrome**.

---

## Passo 2 — Baixar os dados do jogo (NFSU2 PC dublado PT-BR, 2,81 GB)

O arquivo certo é o **`(2004) Need for Speed Underground 2.7z`** (2.806.816.362
bytes; senha interna **`NFS`**). Ele contém o jogo PC completo **e** a pasta
opcional de dublagem IA em português.

### Opção recomendada — Archive.org (sem cota, retomável) ✅

1. Abra no Chrome do celular:
   **<https://archive.org/download/nfsunderground2-dublado-ptbr/%282004%29%20Need%20for%20Speed%20Underground%202.7z>**
   O download começa na hora (**“Baixando o arquivo…”**; não pede login nem
   cota).
2. O arquivo vai para `/storage/emulated/0/Download/(2004) Need for Speed
   Underground 2.7z` (2,81 GB).
3. **Se ficar lento** (ex.: “40+ minutos restantes”): abra **⋮ →
   Transferências**, toque em **pausar (❚❚)** e depois em **retomar (▶)** — o
   Chrome abre uma conexão nova e a velocidade melhora (no teste, de ~0,3 MB/s
   para ~3–5 MB/s). Em Wi-Fi bom o download sai em ~10–20 min; no teste demorou
   ~45 min com pausas/retomadas.
4. Esse arquivo é exatamente o mesmo pacote validado neste projeto
   (MD5 `d639426f6694578a10e5d47c76a68040`).

### Opção alternativa — MEGA (2,63 GB) — precisa do app MEGA e tem cota grátis

1. Abra no Chrome:
   <https://mega.nz/file/0aRTkYaS#aSLpdsmj_6-as42h3h2EFUfOr5eoiOGnrKxE-fFw7_8>
   No celular o MEGA **não baixa pelo navegador**: toque em **“Abrir no
   aplicativo”** → Play Store → instale o **MEGA** (grátis) → abra o link no
   app.
2. No app: **Fazer download** → permita notificações → **Começar a fazer o
   download**.
3. **Escolher a pasta:** o app recusa a raiz e a pasta Download (“Não é possível
   usar essa pasta”) → toque em **CRIAR NOVA PASTA** → digite `MEGA` →
   confirme → **USAR ESTA PASTA** → **PERMITIR** → **Sempre fazer o download
   aqui**.
4. ⚠️ **Cota:** no teste o MEGA grátis parou em ~1,5 GB com **“Cota de
   transferência excedida”**. Se acontecer, espere a cota renovar (algumas
   horas) ou use a opção do **Archive.org** acima. O arquivo do MEGA chama
   `Need for Speed Underground 2 Dublado e Legendado.rar` (2,63 GB).

### Não serve como jogo completo

- **PortalPower / MediaFire “Dublagem 3.0”** (1,1 GB): é só o **patch de
  dublagem** (pastas MOVIES/LANGUAGES/SPEECH…), **não** o jogo inteiro.
- **Google Drive (ISO PS2)**: é a ISO de PS2 (emulador/console), **não** é
  usada por este APK.

---

## Passo 3 — Extrair e montar `/storage/emulated/0/nfsu2` (app RAR)

1. Instale o **RAR** (RARLAB) pela Play Store e abra. Na primeira vez ele pede
   **“Acesso a todos os arquivos”**: ative a chave **“Acesso para gerenciar
   todos os arquivos”**. Se aparecer “Apoie o desenvolvimento do RAR” →
   **RECUSAR**.
2. No RAR, abra a pasta **Download** e toque em
   **`(2004) Need for Speed Underground 2.7z`**.
3. Com o arquivo aberto, toque no ícone de **extrair** (caixa com seta ↗, no
   topo à direita) → **OK** (o destino padrão é
   `Download/(2004) Need for Speed Underground 2`). Esse 7z externo **não** pede
   senha.
4. Volte (**Um nível acima**) e abra a pasta criada
   **`(2004) Need for Speed Underground 2`** → toque em
   **`Need for Speed - Underground 2.7z`** (1,84 GB) → ícone de **extrair** →
   **OK**.
5. Vai aparecer **“Digite a senha”** (arquivo com dados criptografados):
   digite **`NFS`** (maiúsculo) → **OK**.

   ![RAR — senha NFS](screenshots/11_rar_senha_nfs.jpg)

   A extração leva alguns minutos (3,15 GB). No fim, o jogo fica em:
   `Download/(2004) Need for Speed Underground 2/Need for Speed - Underground 2/Need for Speed - Underground 2/`
6. Crie a pasta **`nfsu2`** na raiz do armazenamento interno
   (`/storage/emulated/0/nfsu2`).
7. **Mova (ou copie) todo o conteúdo** da pasta mais interna
   (`.../Need for Speed - Underground 2/Need for Speed - Underground 2/` —
   a que tem `SPEED2.EXE`) para dentro de `/storage/emulated/0/nfsu2/`.
   Dica: no gerenciador de arquivos, selecione tudo dentro dessa pasta →
   **Mover/Copiar** → cole em `nfsu2`.
8. **Dublagem PT-BR:** copie também o **conteúdo** da pasta
   `(2004) Need for Speed Underground 2/(Opcional) 'Dublagem' por I.A`
   (as pastas `MOVIES` e `SPEECH`) para `/storage/emulated/0/nfsu2/`,
   **substituindo** os arquivos existentes. É isso que troca as vozes para
   português (sem esse passo o jogo roda, mas com áudio em inglês).

No final a estrutura **precisa** ficar assim:

```text
/storage/emulated/0/nfsu2/
├── SPEED2.EXE              ← tem que estar aqui na raiz da nfsu2
├── GLOBAL/  LANGUAGES/  FRONTEND/  CARS/  TRACKS/  SOUND/  MOVIES/  ...
├── SPEECH/
│   ├── NISAUDIO.BIG
│   └── UG2_SPEECH.BIG      ← veio da dublagem (vozes PT-BR)
└── scripts/  (criado/atualizado pelo app)
```

> **Errado:** `/storage/emulated/0/nfsu2/Need for Speed - Underground 2/SPEED2.EXE`
> (uma pasta a mais). Se ficar assim, o launcher mostra “SPEED2.EXE não
> encontrado”.

> 📌 **Sobre o `SDATA/profile.txt`:** o jogo exige que exista
> `/storage/emulated/0/nfsu2/SDATA/profile.txt` (conteúdo `ok`). Sem isso ele
> fecha com **“Cannot read game directory: …/SDATA”** (pasta não existe) ou
> **“Empty game directory: …/SDATA”** (pasta vazia). **No APK v2.4 o launcher
> cria isso sozinho** na primeira abertura com permissão. (Se você instalou a
> v2.3 ou anterior, crie a pasta `SDATA` dentro de `nfsu2` e um arquivo
> `profile.txt` com a palavra `ok`.)

---

## Passo 4 — Dar permissão ao app e abrir o launcher

1. Abra o app **NFSU2 PT-BR**.
2. O launcher mostra **“SPEED2.EXE não encontrado em /storage/emulated/0/nfsu2”**
   e o botão **“Permitir acesso ao armazenamento”** — toque nele.
3. O Android abre a tela **“Acesso a todos os arquivos”** → ative a chave
   **“Acesso para gerenciar todos os arquivos”** → volte (**←**).
4. Volte ao app. Deve aparecer:
   - **“Jogo pronto em /storage/emulated/0/nfsu2”**
   - o preset **Modo Deus** já selecionado (toast “Modo Deus ativado: 60% de
     resolução, LOD mínimo…”)
   - o launcher instala sozinho o **datafix 2.3** (texto PT-BR legível, sem seta
     de mouse), os scripts e o **SDATA/profile.txt**.

   ![Launcher pronto](screenshots/12_launcher_jogo_pronto_sem_pc.jpg)

---

## Passo 5 — Jogar

1. Toque em **JOGAR**. O jogo carrega (THX/EA/abertura) — leva uns 15 s.
2. Segure **PULAR CUTSCENE** (pill no topo) por ~0,5 s para pular os vídeos.
   Repita 3–5 vezes até aparecer **“Pressione Enter”**.
3. Toque em **OK** (canto inferior direito). Se aparecer **“Salvar/Carregar —
   Deseja criar um Novo Perfil?”**, toque em **BACK**; o menu principal abre
   com **Corrida Rápida** selecionada.
4. Toque em **OK** para avançar: **Circuito** → **pista (Resort Loop)** →
   **opções** → **carro**.
5. Na caixinha **Transmissão: Manual / Automática**, dê um **toque rápido**
   (encostar e soltar rápido, <0,1 s) na opção **Automática**.
6. Aguarde **CARREGANDO** (~10 s) → contagem → **VAI!** → **segure GAS**
   (pedal direito) para acelerar.

   ![Corrida](screenshots/13_corrida_sem_pc_arcade.jpg)

7. **Se o jogo abrir no free roam da carreira** (carro parado na cidade, HUD com
   “Banco: …”, sem menu de corrida): o botão para entrar na corrida é o
   **START** (pill à esquerda, acima das setas — envia Enter). Ele abre o
   celular/SMS com a oferta de evento (ex.: *De: Scott — Assunto: Circuito*).
   Dê um **toque rápido** em **Aceitar** (fica verde; o D-pad também alterna
   entre Aceitar/Não aceitar) e confirme com **OK** (canto inferior direito).
   O jogo mostra **CARREGANDO** e entra na corrida. O botão **⏩** do topo e o
   **OK** mandam o mesmo Enter; o **M** (mapa, 5º ícone do topo) abre o mapa
   mundial. Também dá para dirigir até um marcador de evento no mapa.
8. Quer ver o FPS? Toque no botão **FPS** no canto superior direito — o chip
   “● NN FPS” aparece logo abaixo.
9. Para mexer nos botões (mover, tamanho, opacidade): toque em **☰** → editor
   → **SAVE**.
10. Depois de tudo funcionando, você pode **apagar** de `Download` o `.7z`, a
   pasta extraída e a pasta `MEGA` (se usou) para liberar ~7 GB — o jogo usa só
   `/storage/emulated/0/nfsu2` (~4 GB com a dublagem).

---

## Problemas comuns (com o que realmente aparece na tela)

| Situação | O que fazer |
|---|---|
| **“Cannot read game directory: …/SDATA”** ou **“Empty game directory: …/SDATA”** | O app precisa da pasta `SDATA` com `profile.txt` (conteúdo `ok`). O APK **v2.4** cria sozinho ao abrir o launcher com permissão. Na v2.3 ou anterior: crie `nfsu2/SDATA/profile.txt` com `ok`. |
| **“SPEED2.EXE não encontrado em …”** | Os arquivos ficaram numa subpasta. O `SPEED2.EXE` precisa estar em `/storage/emulated/0/nfsu2/SPEED2.EXE` (passo 3.7) ou o app está sem “Acesso a todos os arquivos” (passo 4). |
| **“O arquivo pode ser nocivo”** (Chrome) | Toque em **Baixar mesmo assim** (é o APK do GitHub). |
| **“A verificação do app é recomendada”** (Play Protect) | **Mais detalhes** → **role para cima** → **Instalar sem análise**. |
| **Play Store não deixa instalar o ZArchiver** | Use o **RAR** (RARLAB) — extrai `.7z` com senha igual. |
| **RAR pede senha** | Digite **`NFS`** (maiúsculo). O 7z externo não pede senha; o interno (`Need for Speed - Underground 2.7z`) pede. |
| **“Não é possível usar essa pasta”** (MEGA) | Crie uma pasta nova pelo botão **CRIAR NOVA PASTA** (ex.: `MEGA`) e use ela. |
| **“Cota de transferência excedida”** (MEGA) | Cota grátis do MEGA estourou (~1,5 GB no teste). Espere renovar ou baixe pelo **Archive.org**. |
| **Download do Archive.org lento** | **⋮ → Transferências** → pausar (❚❚) e retomar (▶); repita se precisar. |
| **Texto dos menus em blocos/estranho** | O datafix é aplicado pelo launcher na 1ª abertura com permissão (marcador `.datafix_2.3`). Feche e abra o app de novo com o acesso concedido. |
| **Aparece “Deseja criar um Novo Perfil?”** | É opcional: toque em **BACK** — o menu principal abre normal. |
| **Não consigo escolher “Automática” na transmissão** | Use **toque rápido** (<0,1 s) em cima da opção. Toque longo é interpretado como arrastar. |
| **Vozes em inglês** | Faltou copiar `(Opcional) 'Dublagem' por I.A` (MOVIES + SPEECH) por cima da pasta do jogo (passo 3.8). |
| **Jogo lento / FPS baixo** | Confirme o preset **Modo Deus** no launcher e feche outros apps abertos. |
| **“Session Interrupted — Android OS paused the graphics pipeline…”** (aparece ao voltar de tela desligada ou de outro app) | **Não é erro nem crash** — é o diálogo de recuperação do app, porque o Android pode pausar a “pipeline” gráfica quando o jogo fica em segundo plano. Toque em **Try Resume** para continuar de onde estava (testado: a corrida seguiu do mesmo ponto, ~52 FPS); se a tela ficar preta/travada o app reinicia sozinho em ~1 s. **Quick Restart** recarrega o jogo desde o começo (abertura); **Exit to Launcher** volta ao launcher. |
| **Botões fora do lugar** | Toque em **☰** → editor de layout → arraste e **SAVE** (ou **RESET**). |

## Resumo em 6 linhas

1. Baixe o **APK v2.4** na Release pelo Chrome e instale (Play Protect →
   *Mais detalhes → rolar → Instalar sem análise*).
2. Baixe o **`(2004) Need for Speed Underground 2.7z`** pelo Archive.org
   (2,81 GB; se lento, pause/retome em Transferências).
3. Instale o **RAR**, extraia o 7z externo (sem senha) e o interno
   (`Need for Speed - Underground 2.7z`, senha **`NFS`**).
4. Copie o conteúdo da pasta mais interna para `/storage/emulated/0/nfsu2/`
   e a dublagem `(Opcional) 'Dublagem' por I.A` (MOVIES + SPEECH) por cima.
5. Abra o app → **Permitir acesso ao armazenamento** → ative **Acesso para
   gerenciar todos os arquivos** → confirme “Jogo pronto” + **Modo Deus**.
6. **JOGAR** → **PULAR CUTSCENE** (segurar) → **OK** → Corrida Rápida → toque
   rápido em **Automática** → **VAI!** → segure **GAS**. 🏁
