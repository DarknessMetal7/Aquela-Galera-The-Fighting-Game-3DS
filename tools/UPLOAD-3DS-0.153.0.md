# Aquela Galera - The Fighting Game — pacote de upload 3DS 0.153.0

Preparado localmente; NÃO subir este manifesto. Subir em bloco, nesta
ordem, com o workflow por ÚLTIMO (não disparar CI com pacote incompleto).
Sem link de teste pro Guigo antes de CI verde + conferência + teste/
zerar/aprovação conforme as Regras. Substitui o manifesto 0.152.0.

## Ordem exata (11 arquivos)

1. `source/main.c` — 1548140 bytes (0.153.0: Praça da Roldão) — sha256 d8b0d7c6df187f1557cde7473ff8c4229a18f8b2beecfd32b4f07fec6f4d3bff
2. `source/audio.c` — 87834 bytes — sha256 8e3b21ac19a54b301dc7c14d7b00d3c6db46e91ce5089142790cbff820ebd6cb
3. `source/audio.h` — 9939 bytes — sha256 f1d084611f9bd0e7ca32223890e2f9ec59d4f9a562f638e09d3689330e50e821
4. `gfx.zip` — 16244763 bytes, 569 entradas (gfx/ 565 = 535 PNG + 30 .t3s; raiz icon/banner/banner.wav/rsf), íntegro, igual ao disco e com o MESMO sha256 da 0.152.0 (nenhum PNG novo) — sha256 1dbf0a2734ac70d7fcab5f9ff89419ad35b1168afd631a44b7cb8e37f27a6452
5. `Makefile` — 4259 bytes — sha256 7f6b22a87a090ad46bbb75dd006acfff8b207459a10341cdc3f3386528f4b9c1
6. `RealFighters3DS.rsf` — 1656 bytes, SystemMode 64MB — sha256 e7fddc9613aa95f91ff9a89d3c9f5b0d10c8e5f60d7bfa6afc8f677b0c22df54
7. `icon.png` — 4835 bytes, 48x48 — sha256 0c81751f2a8ba41a6037fe63fecc5620a1c19e6b22714e34b691406817fbf212
8. `banner.png` — 57509 bytes, 256x128 — sha256 3947693ae998a17712bc1b3d274fe70da5514e6c3299aedca33eb144c8cc5108
9. `banner.wav` — 493960 bytes, stereo 44100 Hz 16-bit, 2,80 s — sha256 44c6dff0fba16d8549accc71c66af25ce526a9dec76eaf912b62bd9cc6a74171
10. `README.md` — 467939 bytes, topo 0.153.0 — sha256 58b0c81e2f005d946b629c14d57577e6722b86b608c94465af14585c71cf3e76
11. `.github/workflows/build.yml` — 4636 bytes — POR ÚLTIMO — sha256 aaeb237914d096651427dd4d987ab158ab35b737078f570d7f1877410b92f8e3

## O que mudou desde a subida anterior

- `source/main.c` 0.153.0 (PRAÇA DA ROLDÃO): o cenário
  jogável idx 4, antes Praça da Turma, muda de nome
  VISÍVEL em todas as telas — nome central do cenário
  (tela VS + canto da luta, via `nomeCenario`), faixa
  do coreto (placa no palco), Opções > Cenário, linha
  de Comandos e nome curto da lista de replays
  (Roldão, pra não encostar no selo FIXO). Só texto:
  ID 4, faixa do save 0..4, snapshot/COMECAR/replay
  aceitando 4, PvP v3 (`SNAP_TAM 201`), decisão do
  cenário (opção fixa/Sobrevivência 4-1/Arcade
  penúltima 4 e chefão 1/sorteio 1..4), tema musical
  4 (`MUSICA_PRACA=4`), palco por código/textura,
  frame data/dano/caixas/super 70/HUD retrato A/logo/
  save 3 slots + desbloqueio global/autosave/sons
  intactos. Save antigo e replay antigo abrem igual.
  O super BEAT FINAL DA TURMA fica intacto (não é o
  cenário). Todos os modelos 3DS, sem New-only/3D,
  pt-BR, Sombra D, uma skin, sem raposa.
- `gfx.zip` 569 idêntico ao da 0.152.0 (mesmo sha256,
  nenhum PNG novo), textura empacotada estimada
  30,4/32 MB igual.
- `README.md` topo 0.153.0.

## NÃO subir neste bloco

- `gfx/` solto: já vai dentro do `gfx.zip`; o workflow descompacta
  o zip na raiz antes do `make`.
- `tools/` (backups/testes/scripts/manifesto): o workflow usa
  `tools/` como cache do bannertool/makerom.
- `renders/`: render-espelho 500 guardado e conferido
  (nome cabe na faixa do coreto), não entra no build
  e não foi mostrado ao Guigo.
- Este manifesto.

## Verificação local feita (2026-12-20)

- `sh tools/check_syntax.sh`: OK (gcc -fsyntax-only com stubs).
- Suíte completa `tools/test_*.py`: **118/118 OK**,
  incluindo o novo
  `tools/test_praca_roldao.py` (33/33: nome novo nas
  5 superfícies visíveis, nenhum nome velho em string
  visível, super intacto, IDs/save/PvP/replay/tema
  intactos, diff contra o backup pré-0.153 só com
  versão + 5 linhas de nome, `gfx.zip` 569 mesmo sha).
- Honestidade: renomeação de texto visível; não é
  desenho à mão quadro a quadro padrão KOF 2002, não
  é 100% nem igual ao vídeo ainda. Faltam vozes reais,
  subir em bloco, CI verde, teste no 3DS real, zerar
  início/meio/fim e aprovação.
- Sem devkitARM local: `.3dsx`/`.cia` só no CI + 3DS real.
  Ainda não é a vez do Guigo testar. Nada subido ao GitHub.
