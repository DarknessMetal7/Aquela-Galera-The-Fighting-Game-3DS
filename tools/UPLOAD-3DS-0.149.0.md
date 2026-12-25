# Aquela Galera - The Fighting Game — pacote de upload 3DS 0.149.0

Preparado localmente; NÃO subir este manifesto. Subir em bloco, nesta
ordem, com o workflow por ÚLTIMO (não disparar CI com pacote incompleto).
Sem link de teste pro Guigo antes de CI verde + conferência + teste/
zerar/aprovação conforme as Regras. Substitui o manifesto 0.148.0
(main.c/README atuais; os demais arquivos não mudaram).

## Ordem exata (11 arquivos)

1. `source/main.c` — 1522355 bytes (0.149.0: Sombra global) — sha256 8f95b0b0c41333a16336c3fa945777861a16a18608a0e9f7dbeeb6dea28f3815
2. `source/audio.c` — 87834 bytes — sha256 8e3b21ac19a54b301dc7c14d7b00d3c6db46e91ce5089142790cbff820ebd6cb
3. `source/audio.h` — 9939 bytes — sha256 f1d084611f9bd0e7ca32223890e2f9ec59d4f9a562f638e09d3689330e50e821
4. `gfx.zip` — 13371347 bytes, 468 entradas (gfx/ 464 = 438 PNG + 26 .t3s; raiz icon/banner/banner.wav/rsf), integro e .t3s igual ao disco — sha256 7fdf771c5d60675b492f4ae98c2b4085966fdfc0941bc8fc5efa648047e283ea
5. `Makefile` — 4259 bytes — sha256 7f6b22a87a090ad46bbb75dd006acfff8b207459a10341cdc3f3386528f4b9c1
6. `RealFighters3DS.rsf` — 1656 bytes, SystemMode 64MB — sha256 e7fddc9613aa95f91ff9a89d3c9f5b0d10c8e5f60d7bfa6afc8f677b0c22df54
7. `icon.png` — 4835 bytes, 48x48 — sha256 0c81751f2a8ba41a6037fe63fecc5620a1c19e6b22714e34b691406817fbf212
8. `banner.png` — 57509 bytes, 256x128 — sha256 3947693ae998a17712bc1b3d274fe70da5514e6c3299aedca33eb144c8cc5108
9. `banner.wav` — 493960 bytes, stereo 44100 Hz 16-bit, 2,80 s — sha256 44c6dff0fba16d8549accc71c66af25ce526a9dec76eaf912b62bd9cc6a74171
10. `README.md` — 459739 bytes, topo 0.149.0 — sha256 2a047d855c46889b2b5d02578220643cf2739dded44b44df85f7bd069d14f369
11. `.github/workflows/build.yml` — 4636 bytes — POR ÚLTIMO — sha256 aaeb237914d096651427dd4d987ab158ab35b737078f570d7f1877410b92f8e3

Total do pacote: 16018069 bytes (~15.3 MiB), dominado pelo gfx.zip.

## O que mudou desde a subida anterior

- `source/main.c` 0.149.0: Sombra GLOBAL (esclarecimento do Guigo,
  igual Mobile/R36S) — desbloqueio/contador de zeradas global e
  monotônico (maior `RFZE1` entre os 3 slots e a sessão, nunca
  relocka trocando pra slot vazio nem com arquivo `zeradas=0`/
  corrompido), gravação no arquivo do slot ativo com o valor
  global, placar/desafios/recorde de Sobrevivência seguem por
  slot, UI (ajuda das Opções/menu/pontuações/avisos) mostra
  zeradas (geral) + liberado pra sempre. Nenhum formato novo:
  migração sem perder (save com `zeradas>=1` em qualquer slot já
  libera global).
- `README.md` topo 0.149.0.
- `gfx.zip` inalterado (468 entradas, mesmo sha256 da 0.148.0).

## NÃO subir neste bloco

- `gfx/` solto: já vai dentro do `gfx.zip`; o workflow descompacta
  o zip na raiz antes do `make`.
- `tools/` (backups/testes/scripts): o workflow usa `tools/` como
  cache do bannertool/makerom.
- `renders/`: renders-espelho locais, não entram no build.
- Este manifesto.

## Verificação local feita (2026-12-20)

- `sh tools/check_syntax.sh`: OK (gcc -fsyntax-only com stubs).
- Suíte completa `tools/test_*.py`: 114/114 OK, incluindo o novo
  `tools/test_sombra_global_slots.py` (harness C: nunca zerou
  bloqueia em todo slot, zerou no slot 2 libera nos slots vazios
  sem criar arquivo de zeradas neles, placar/desafios/recorde por
  slot mantidos, maior zeradas entre slots/migração, `zeradas=0`/
  corrompido não relocka, SD falhando com/sem zerada não gravada)
  e os atualizados `tools/test_slots_save.py`,
  `tools/test_sombra_desbloqueio.py` e
  `tools/test_salvar_carregar_jogo.py` pra semântica global.
- Sem devkitARM local: `.3dsx`/`.cia` só no CI + 3DS real.
