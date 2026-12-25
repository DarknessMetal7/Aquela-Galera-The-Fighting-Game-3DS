# Aquela Galera - The Fighting Game — pacote de upload 3DS 0.150.0

Preparado localmente; NÃO subir este manifesto. Subir em bloco, nesta
ordem, com o workflow por ÚLTIMO (não disparar CI com pacote incompleto).
Sem link de teste pro Guigo antes de CI verde + conferência + teste/
zerar/aprovação conforme as Regras. Substitui o manifesto 0.149.0.

## Ordem exata (11 arquivos)

1. `source/main.c` — 1535954 bytes (0.150.0: Sombra letra D corpo inteiro) — sha256 7e973bdae06598b6baa7345f9147ee4ccdb09e2725fa92acd79e8521c0e3338f
2. `source/audio.c` — 87834 bytes — sha256 8e3b21ac19a54b301dc7c14d7b00d3c6db46e91ce5089142790cbff820ebd6cb
3. `source/audio.h` — 9939 bytes — sha256 f1d084611f9bd0e7ca32223890e2f9ec59d4f9a562f638e09d3689330e50e821
4. `gfx.zip` — 14371326 bytes, 499 entradas (gfx/ 495 = 465 PNG + 30 .t3s; raiz icon/banner/banner.wav/rsf), íntegro e igual ao disco — sha256 e24affa20b938a72fcc595bcb859fe03714fe69011f0eda22dd7ea22caf90f20
5. `Makefile` — 4259 bytes — sha256 7f6b22a87a090ad46bbb75dd006acfff8b207459a10341cdc3f3386528f4b9c1
6. `RealFighters3DS.rsf` — 1656 bytes, SystemMode 64MB — sha256 e7fddc9613aa95f91ff9a89d3c9f5b0d10c8e5f60d7bfa6afc8f677b0c22df54
7. `icon.png` — 4835 bytes, 48x48 — sha256 0c81751f2a8ba41a6037fe63fecc5620a1c19e6b22714e34b691406817fbf212
8. `banner.png` — 57509 bytes, 256x128 — sha256 3947693ae998a17712bc1b3d274fe70da5514e6c3299aedca33eb144c8cc5108
9. `banner.wav` — 493960 bytes, stereo 44100 Hz 16-bit, 2,80 s — sha256 44c6dff0fba16d8549accc71c66af25ce526a9dec76eaf912b62bd9cc6a74171
10. `README.md` — 461971 bytes, topo 0.150.0 — sha256 c647c6bd1ac21dece026a64deef71099c977b7a1d05d41c35a8b95a2951db5df
11. `.github/workflows/build.yml` — 4636 bytes — POR ÚLTIMO — sha256 aaeb237914d096651427dd4d987ab158ab35b737078f570d7f1877410b92f8e3

## O que mudou desde a subida anterior

- `source/main.c` 0.150.0: Sombra letra D (aprovada pelo Guigo em
  2026-12-20) corpo inteiro — 27 frames `sombra_f132-f158` no atlas
  próprio `sombra` (guarda/guarda2 D, assinatura/meio, andar x3,
  correr x3/dash, pular subir/topo/cair, apanhar x2, cair x2/chão/
  deitado/levantar/levantar2, agachar/esquiva, bloquear, virar de
  costas, tonto, garra/retorno D); forma padrão e retrato novos
  pelo frame do estado, fallback procedural sem o atlas, golpe
  segue silhueta do estilo copiado; split `piu2`/`nuscas2`/`alex2`
  após o f34 (`piu5`/`nuscas5`/`alex5`, mesmos PNGs) pra textura
  caber (~30,4/32 MB empacotado estimado). Frame data/dano/caixas/
  super 70/PvP v3 (`SNAP_TAM 201`)/save slots+global intactos.
- `gfx.zip` 468 → 499 (27 PNG do Sombra + 4 `.t3s` novos:
  `sombra`, `piu5`, `nuscas5`, `alex5`; `piu2`/`nuscas2`/`alex2`
  divididos sem tocar pixel).
- `README.md` topo 0.150.0.

## NÃO subir neste bloco

- `gfx/` solto: já vai dentro do `gfx.zip`; o workflow descompacta
  o zip na raiz antes do `make`.
- `tools/` (backups/testes/scripts): o workflow usa `tools/` como
  cache do bannertool/makerom.
- `renders/`: renders-espelho locais (491–493 do Sombra D
  guardados), não entram no build.
- Este manifesto.

## Verificação local feita (2026-12-20)

- `sh tools/check_syntax.sh`: OK (gcc -fsyntax-only com stubs,
  incluindo stubs novos `sombra/piu5/nuscas5/alex5_t3x.h`).
- Suíte completa `tools/test_*.py`: **115/115 OK**, incluindo o
  novo `tools/test_sombra_desenho_d.py` (frames/olhos vermelhos,
  skyline do atlas sombra 812/1024, split sem tocar PNG, forma
  padrão/fallback/retrato, golpe copiado, FRAMES/FICHAS/CLIPS
  intactos vs backup, gfx.zip 499) e `test_orcamento_textura`
  (empacotado ~30,4/32 MB).
- Sem devkitARM local: `.3dsx`/`.cia` só no CI + 3DS real.
  Ainda não é a vez do Guigo testar.
