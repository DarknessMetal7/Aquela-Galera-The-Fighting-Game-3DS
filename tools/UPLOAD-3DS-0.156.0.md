# Aquela Galera - The Fighting Game — pacote de upload 3DS 0.156.0

Preparado localmente; NÃO subir este manifesto. Subir em bloco, nesta
ordem, com o workflow por ÚLTIMO (não disparar CI com pacote incompleto).
Sem link de teste pro Guigo antes de CI verde + conferência + teste/
zerar/aprovação conforme as Regras. Substitui os manifestos 0.154.0 e
o estado local 0.155.0 (heap linear, sem manifesto próprio; main.c e
README mudaram nas duas; gfx.zip é o mesmo desde a 0.152.0).

## Ordem exata (11 arquivos)

1. `source/main.c` — 1554703 bytes (0.156.0: animação limpa; inclui
   0.155.0 heap linear + 0.154.0 narrador do combo pt-BR) — sha256 d75cff7549c2a7d3a062eafbcb6b13f2d6d891f04b6fe5f24e3795b57d6a9422
2. `source/audio.c` — 88630 bytes (0.154.0: música sob demanda) — sha256 b85dc35c411ddc373b5006a537104570381fb1b70d7a9a1d8a5013f64190ec41
3. `source/audio.h` — 9939 bytes — sha256 f1d084611f9bd0e7ca32223890e2f9ec59d4f9a562f638e09d3689330e50e821
4. `gfx.zip` — 16244763 bytes, 569 entradas (gfx/ 565 = 535 PNG + 30 .t3s; raiz icon/banner/banner.wav/rsf), íntegro (testzip OK), MESMO sha256 da 0.152.0–0.155.0 (nenhum PNG novo) — sha256 1dbf0a2734ac70d7fcab5f9ff89419ad35b1168afd631a44b7cb8e37f27a6452
5. `Makefile` — 4259 bytes — sha256 7f6b22a87a090ad46bbb75dd006acfff8b207459a10341cdc3f3386528f4b9c1
6. `RealFighters3DS.rsf` — 1656 bytes, SystemMode 64MB — sha256 e7fddc9613aa95f91ff9a89d3c9f5b0d10c8e5f60d7bfa6afc8f677b0c22df54
7. `icon.png` — 4835 bytes, 48x48 — sha256 0c81751f2a8ba41a6037fe63fecc5620a1c19e6b22714e34b691406817fbf212
8. `banner.png` — 57509 bytes, 256x128 — sha256 3947693ae998a17712bc1b3d274fe70da5514e6c3299aedca33eb144c8cc5108
9. `banner.wav` — 493960 bytes, stereo 44100 Hz 16-bit, 2,80 s — sha256 44c6dff0fba16d8549accc71c66af25ce526a9dec76eaf912b62bd9cc6a74171
10. `README.md` — 473812 bytes, topo 0.156.0 — sha256 7704286f07f844187f3b3f40d4f9494097c0044afd2fb5371b14e8ad1cdc4f81
11. `.github/workflows/build.yml` — 4636 bytes — POR ÚLTIMO — sha256 aaeb237914d096651427dd4d987ab158ab35b737078f570d7f1877410b92f8e3

## O que mudou desde a subida anterior (0.153.0/0.154.0)

- `source/main.c` 0.156.0 (ANIMAÇÃO LIMPA): poses sujas antigas
  `FR_ESP`/`FR_ESP2`/`FR_VITORIA` (janela verde do Nuscas, teclado do
  Piu, chama do Alex, raio azul do Mushi) fora de todos os clips —
  especial genérico com fundo/ativo limpos, vitória genérica limpa,
  recuo do Nuscas na folha D; Sombra forma padrão lê guarda/
  assinatura/garra/retorno/agachado do desenho novo por pose. Só
  troca de token (12 subquadros), resto do CQ idêntico: frame data/
  dano/caixas/super 70/PvP v3 (`SNAP_TAM 201`)/save 3 slots +
  autosave/desbloqueio do Sombra/Praça da Roldão intactos. Inclui
  0.155.0 (heap linear rebalanceado: comum 8MB, linear = restante)
  e 0.154.0 (narrador "Combinação de N golpes!", "SOMBRA LIBERADO").
- `source/audio.c` 0.154.0: só a música atual fica no heap linear.
- `gfx.zip` 569 idêntico ao da 0.152.0–0.155.0 (mesmo sha256).
- `README.md` topo 0.156.0.

## NÃO subir neste bloco

- `gfx/` solto: já vai dentro do `gfx.zip`; o workflow descompacta
  o zip na raiz antes do `make`.
- `tools/` (backups/testes/scripts/manifesto): o workflow usa
  `tools/` como cache do bannertool/makerom.
- `renders/`: renders-espelho guardados (501–503 novos), não entram
  no build.
- Este manifesto.

## Verificação local feita (2026-12-20)

- `sh tools/check_syntax.sh`: OK (gcc -fsyntax-only com stubs).
- Suíte completa `tools/test_*.py`: **120/121 OK**. Única falha
  pré-existente e fora do escopo 3DS: `test_marcador_espelho.py`
  pina Mobile 0.160.0/code 219 e R36S 2.36.0, versões irmãs que já
  avançaram — atualizar o pino quando as irmãs forem o foco.
- Teste novo `tools/test_animacao_limpa_v156.py` verde (274 clips,
  6105 subquadros, zero pose suja, 12 tokens, resto do CQ idêntico
  ao backup 0.155.0, gfx.zip/heap/Praça/narrador intactos).
- Memória: textura empacotada ~30,38MB + áudio residente ~3,65MB +
  cmdbuf/buffers ~0,60MB ≈ 34,63MB no heap linear estimado
  conservador ~37,0MB no Old (margem ~2,4MB, `test_heap_linear_v155`).
  Só CI + 3DS real provam o tamanho final do heap.
- Renders-espelho internos 501–503 conferidos visualmente (recuo do
  Nuscas antes/depois, especial/vitória dos seis, Sombra idle/
  entrada; frames reais, não captura de aparelho), guardados sem
  apresentar pela regra de 3 imagens/3h.
- **Honestidade:** folha gerada na direção aprovada + intermediários
  derivados + transformação tick a tick nos holds; não é desenho à
  mão quadro a quadro padrão KOF 2002, não é 100% nem igual ao
  vídeo. Sem devkitARM local: `.cia` só no CI + teste no 3DS real —
  pela Regra, ainda não é a vez do Guigo testar, sem upload.
