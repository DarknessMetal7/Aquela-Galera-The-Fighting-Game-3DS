# Aquela Galera - The Fighting Game — pacote de upload 3DS 0.151.0

Preparado localmente; NÃO subir este manifesto. Subir em bloco, nesta
ordem, com o workflow por ÚLTIMO (não disparar CI com pacote incompleto).
Sem link de teste pro Guigo antes de CI verde + conferência + teste/
zerar/aprovação conforme as Regras. Substitui o manifesto 0.150.0.

## Ordem exata (11 arquivos)

1. `source/main.c` — 1543626 bytes (0.151.0: transições quadro a quadro que faltavam) — sha256 957508c7c403fd4427963a004046bed7be3102ebfa7bfba5ffec9912d08be022
2. `source/audio.c` — 87834 bytes — sha256 8e3b21ac19a54b301dc7c14d7b00d3c6db46e91ce5089142790cbff820ebd6cb
3. `source/audio.h` — 9939 bytes — sha256 f1d084611f9bd0e7ca32223890e2f9ec59d4f9a562f638e09d3689330e50e821
4. `gfx.zip` — 16247845 bytes, 569 entradas (gfx/ 565 = 535 PNG + 30 .t3s; raiz icon/banner/banner.wav/rsf), íntegro e igual ao disco — sha256 7fb1c85ab6d0feaf0c42e1e408e7763ea190ab58c3661ddcf250ff43b9b46aa8
5. `Makefile` — 4259 bytes — sha256 7f6b22a87a090ad46bbb75dd006acfff8b207459a10341cdc3f3386528f4b9c1
6. `RealFighters3DS.rsf` — 1656 bytes, SystemMode 64MB — sha256 e7fddc9613aa95f91ff9a89d3c9f5b0d10c8e5f60d7bfa6afc8f677b0c22df54
7. `icon.png` — 4835 bytes, 48x48 — sha256 0c81751f2a8ba41a6037fe63fecc5620a1c19e6b22714e34b691406817fbf212
8. `banner.png` — 57509 bytes, 256x128 — sha256 3947693ae998a17712bc1b3d274fe70da5514e6c3299aedca33eb144c8cc5108
9. `banner.wav` — 493960 bytes, stereo 44100 Hz 16-bit, 2,80 s — sha256 44c6dff0fba16d8549accc71c66af25ce526a9dec76eaf912b62bd9cc6a74171
10. `README.md` — 464307 bytes, topo 0.151.0 — sha256 f40e9037ca54cbf7d5233354dbaa72df07623ec6d60866af40256b0ab62f9e14
11. `.github/workflows/build.yml` — 4636 bytes — POR ÚLTIMO — sha256 aaeb237914d096651427dd4d987ab158ab35b737078f570d7f1877410b92f8e3

## O que mudou desde a subida anterior

- `source/main.c` 0.151.0: auditoria dos 7 (274 clips, 6105
  quadros, 3366 pares consecutivos com o mesmo frame só mudando
  offset/escala/inclinação; entrada 75t, super-seq 84t e cair-chão
  38t são holds de assinatura/deitado de propósito). As poses de
  transição das folhas aprovadas que nunca entraram agora são
  frames de verdade: 10 por lutador `f159-f168` (correr retorno,
  agachar início/retorno, bloquear início/retorno, pular preparo,
  pouso meio, apanhar fundo, cair tombando, levantar meio2 —
  folhas 0.144/0.145 nas direções aprovadas Darkness D, Batuta D,
  Nuscas D, Alex D, Piu C, Mushi E) e 10 do Sombra `f169-f178`
  (andar/correr meio, pular preparo, pouso meio, agachar/bloquear
  início/retorno, virar meio, apanhar meio2 — folhas D da 0.150.0,
  capuz/olhos vermelhos/garras, golpe segue silhueta do estilo
  copiado). 151 quadros dos clips genéricos e tick dos seis +
  `sombraFrameDoEstado` leem os frames novos nas transições
  (correr/dash/virar-correr, agachar, bloquear/troca, pular/pouso,
  apanhar/tonto, cair/queda/rec-aérea/rolamento, levantar,
  esquiva): só o frame do quadro muda, ticks/offset/escala/
  inclinação/smear/hurt/hit de cada CQ idênticos — frame data/
  dano/caixas/super 70 intactos por construção. Esquiva,
  rolamento, virar e tonto do Sombra deixam de ser um frame
  congelado. Textura: nenhum atlas novo, 70 PNGs na folga dos
  atlas existentes (`NOVO151_SHEET/IDX` + `SOMBRA151_SHEET/IDX`;
  Sombra dividido entre `sombra`/`batuta2`/`alex` porque o atlas
  dele cheio estourava área/skyline e atlas novo custava +1 MB),
  empacotado ~30,4/32 MB igual. HUD/logo/save slots+global/PvP v3
  (`SNAP_TAM 201`)/sons intactos.
- `gfx.zip` 499 → 569 (70 PNG novos `f159-f178` dos sete; nenhum
  `.t3s` novo, só entradas novas nos existentes).
- `README.md` topo 0.151.0.

## NÃO subir neste bloco

- `gfx/` solto: já vai dentro do `gfx.zip`; o workflow descompacta
  o zip na raiz antes do `make`.
- `tools/` (backups/testes/scripts/manifesto): o workflow usa
  `tools/` como cache do bannertool/makerom.
- `renders/`: renders locais 494–496 guardados e conferidos, não
  entram no build e não foram mostrados ao Guigo.
- Este manifesto.

## Verificação local feita (2026-12-20)

- `sh tools/check_syntax.sh`: OK (gcc -fsyntax-only com stubs).
- Suíte completa `tools/test_*.py`: **116/116 OK**, incluindo o
  novo `tools/test_transicoes_v151.py` (151 quadros mudados com o
  resto de cada CQ idêntico ao backup 0.150.0, tabelas
  `NOVO151_*`/`SOMBRA151_*` apontando pro PNG certo, nenhum atlas
  acima de 700k px/skyline 1024, `gfx.zip` 569 íntegro e igual ao
  disco) e `test_orcamento_textura` (LB 30,4 MB, empacotado
  30,4/32 MB).
- Honestidade: folhas geradas nas direções aprovadas com poses
  selecionadas/recortadas + transformação tick a tick nos holds;
  não é desenho à mão quadro a quadro padrão KOF 2002, não é 100%.
- Sem devkitARM local: `.3dsx`/`.cia` só no CI + 3DS real.
  Ainda não é a vez do Guigo testar.
