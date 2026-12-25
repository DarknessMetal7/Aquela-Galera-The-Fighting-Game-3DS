# Aquela Galera - The Fighting Game — pacote de upload 3DS 0.152.0

Preparado localmente; NÃO subir este manifesto. Subir em bloco, nesta
ordem, com o workflow por ÚLTIMO (não disparar CI com pacote incompleto).
Sem link de teste pro Guigo antes de CI verde + conferência + teste/
zerar/aprovação conforme as Regras. Substitui o manifesto 0.151.0.

## Ordem exata (11 arquivos)

1. `source/main.c` — 1546957 bytes (0.152.0: paridade fina) — sha256 50d5de5df1c3cf9cccbf60d88d89724b3ab8f3923d804b9f07047364e1749091
2. `source/audio.c` — 87834 bytes — sha256 8e3b21ac19a54b301dc7c14d7b00d3c6db46e91ce5089142790cbff820ebd6cb
3. `source/audio.h` — 9939 bytes — sha256 f1d084611f9bd0e7ca32223890e2f9ec59d4f9a562f638e09d3689330e50e821
4. `gfx.zip` — 16244763 bytes, 569 entradas (gfx/ 565 = 535 PNG + 30 .t3s; raiz icon/banner/banner.wav/rsf), íntegro e igual ao disco — sha256 1dbf0a2734ac70d7fcab5f9ff89419ad35b1168afd631a44b7cb8e37f27a6452
5. `Makefile` — 4259 bytes — sha256 7f6b22a87a090ad46bbb75dd006acfff8b207459a10341cdc3f3386528f4b9c1
6. `RealFighters3DS.rsf` — 1656 bytes, SystemMode 64MB — sha256 e7fddc9613aa95f91ff9a89d3c9f5b0d10c8e5f60d7bfa6afc8f677b0c22df54
7. `icon.png` — 4835 bytes, 48x48 — sha256 0c81751f2a8ba41a6037fe63fecc5620a1c19e6b22714e34b691406817fbf212
8. `banner.png` — 57509 bytes, 256x128 — sha256 3947693ae998a17712bc1b3d274fe70da5514e6c3299aedca33eb144c8cc5108
9. `banner.wav` — 493960 bytes, stereo 44100 Hz 16-bit, 2,80 s — sha256 44c6dff0fba16d8549accc71c66af25ce526a9dec76eaf912b62bd9cc6a74171
10. `README.md` — 466361 bytes, topo 0.152.0 — sha256 2f2da2ac0201536422d497c547297114820f15cb0d2ec3a62bf91c401e6c3e25
11. `.github/workflows/build.yml` — 4636 bytes — POR ÚLTIMO — sha256 aaeb237914d096651427dd4d987ab158ab35b737078f570d7f1877410b92f8e3

## O que mudou desde a subida anterior

- `source/main.c` 0.152.0 (paridade fina Mobile 0.157.0/R36S
  v2.33.0; durante a leva o Mobile foi pra 0.158.0 e o R36S pra
  v2.34.0 em paralelo — pinos do marcador atualizados):
  (1) vitória limpa nas telas — vitória/time/Sobrevivência/
  ending desenhavam `FR_VITORIA` direto e o Nuscas aparecia com
  a janela verde de computador e o Mushi com o raio azul do
  f28; `frameVitoriaTela`/`frameVitoriaEnding` usam
  `FR_VITORIA2`/`FR_TAUNT2` limpos pra eles, alternância do
  ending preservada pros outros quatro. (2) Sombra troca de
  estilo com clip de transição de 18f (R36S v2.32.0) derivado
  dos primeiros 18f do aviso que já viaja no snapshot PvP v3
  (sem campo novo, `SNAP_TAM 201`): escX aperta até 0,72 no
  meio, ghost roxo dos dois lados, assenta; só desenho.
  (3) Batuta f23/f38/f49 harmonizados pra paleta aprovada
  (sat 0,50–0,52/lum 75–78 → 0,37/48–53, guarda 0,35/48),
  mesmo canvas/alfa/silhueta. Frame data/dano/caixas/super 70/
  HUD retrato A/logo/save 3 slots + desbloqueio global/
  autosave/PvP/sons intactos; todos os modelos 3DS, sem
  New-only/3D, pt-BR, Sombra D, uma skin, sem raposa.
- `gfx.zip` 569 igual em contagem (3 PNG do Batuta
  recoloridos, nenhum arquivo novo), textura empacotada
  estimada 30,4/32 MB (LB 30,4 MB).
- `README.md` topo 0.152.0.

## NÃO subir neste bloco

- `gfx/` solto: já vai dentro do `gfx.zip`; o workflow descompacta
  o zip na raiz antes do `make`.
- `tools/` (backups/testes/scripts/manifesto): o workflow usa
  `tools/` como cache do bannertool/makerom.
- `renders/`: renders-espelho 497–499 guardados e conferidos,
  não entram no build e não foram mostrados ao Guigo.
- Este manifesto.

## Verificação local feita (2026-12-20)

- `sh tools/check_syntax.sh`: OK (gcc -fsyntax-only com stubs).
- Suíte completa `tools/test_*.py`: **117/117 OK** (116 na
  rodada cheia + `test_marcador_espelho.py` verde após pino
  R36S v2.34.0), incluindo o novo `tools/test_paridade_v152.py`
  (helpers de vitória simulados pros 7, escX 1,00→0,72→1,00
  em 18f, Batuta sat/lum + alfa/canvas iguais ao backup, CQ
  idênticos ao backup 0.151.0, `gfx.zip` 569 íntegro) e
  `test_orcamento_textura` (LB 30,4 MB, empacotado 30,4/32 MB).
- Honestidade: paridade fina de desenho/código; não é desenho
  à mão quadro a quadro padrão KOF 2002, não é 100% nem igual
  ao vídeo ainda. Faltam vozes reais, subir em bloco, CI verde,
  teste no 3DS real, zerar início/meio/fim e aprovação.
- Sem devkitARM local: `.3dsx`/`.cia` só no CI + 3DS real.
  Ainda não é a vez do Guigo testar. Nada subido ao GitHub.
