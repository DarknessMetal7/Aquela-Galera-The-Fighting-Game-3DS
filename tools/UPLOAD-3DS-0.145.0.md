# Aquela Galera - The Fighting Game — pacote de upload 3DS 0.145.0

Preparado localmente; NÃO subir este manifesto. Subir em bloco, nesta
ordem, com o workflow por ÚLTIMO (não disparar CI com pacote incompleto).
Sem link de teste pro Guigo antes de CI verde + conferência + teste/
zerar/aprovação conforme as Regras.

## Ordem exata (11 arquivos)

1. `source/main.c` — 1508495 bytes — sha256 ba7e52ed24b01a2fefdb73ec337b0d2d80463095fcac1e54883bd62b475434d7
2. `source/audio.c` — 87834 bytes — sha256 8e3b21ac19a54b301dc7c14d7b00d3c6db46e91ce5089142790cbff820ebd6cb
3. `source/audio.h` — 9939 bytes — sha256 f1d084611f9bd0e7ca32223890e2f9ec59d4f9a562f638e09d3689330e50e821
4. `gfx.zip` — 13370533 bytes, 463 entradas (gfx/ 459 = 438 PNG + 21 .t3s; raiz icon/banner/banner.wav/rsf), idêntico ao disco — sha256 4ca98e4bf89eed45cbca752fae63b9a46f90138ab1eff8642b1c7af90c3ef21f
5. `Makefile` — 4259 bytes — sha256 7f6b22a87a090ad46bbb75dd006acfff8b207459a10341cdc3f3386528f4b9c1
6. `RealFighters3DS.rsf` — 1656 bytes, SystemMode 64MB — sha256 e7fddc9613aa95f91ff9a89d3c9f5b0d10c8e5f60d7bfa6afc8f677b0c22df54
7. `icon.png` — 4835 bytes, 48x48 — sha256 0c81751f2a8ba41a6037fe63fecc5620a1c19e6b22714e34b691406817fbf212
8. `banner.png` — 57509 bytes, 256x128 — sha256 3947693ae998a17712bc1b3d274fe70da5514e6c3299aedca33eb144c8cc5108
9. `banner.wav` — 493960 bytes, stereo 44100 Hz 16-bit, 2,80 s — sha256 44c6dff0fba16d8549accc71c66af25ce526a9dec76eaf912b62bd9cc6a74171
10. `README.md` — 449648 bytes, topo 0.145.0 — sha256 83469e10775c247cc2a3b76d09801b1dabc57f68f072a78267d1eb646e5b9e61
11. `.github/workflows/build.yml` — 4636 bytes — sha256 aaeb237914d096651427dd4d987ab158ab35b737078f570d7f1877410b92f8e3 — POR ÚLTIMO

Total do pacote: 15977423 bytes (~15,2 MiB), dominado pelo gfx.zip.

## NÃO subir neste bloco

- `gfx/` solto (459 arquivos): já vai dentro do `gfx.zip`; o workflow
  descompacta o zip na raiz antes do `make`.
- `tools/` (858 arquivos, ~116 MB: 327 .py, 103 .bak, __pycache__,
  colhidos/folhas, zips de backup): o workflow usa `tools/` como cache
  do bannertool/makerom; subir a pasta local mistura cache com backup.
- `renders/` (479 PNG, ~112 MB): renders-espelho locais, não entram no build.
- Este manifesto.

## Verificação local feita

- `sh tools/check_syntax.sh`: OK (gcc -fsyntax-only com stubs).
- Suíte `tools/test_*.py`: 109/109 OK, nenhuma correção necessária;
  frame data/dano/caixas/super 70 intocados (nenhum arquivo do pacote
  foi editado nesta preparação).
- `tools/test_orcamento_textura.py`: empacotado ~30,8 MB < 32 MB,
  SystemMode 64MB, gfx.zip 463 íntegro e igual ao disco.
- 21 .t3s referenciam 438 PNG, nenhum faltando; includes *_t3x.h do
  main.c batem com os 21 atlas.
- Sem devkitARM local (DEVKITARM/DEVKITPRO vazios, sem
  arm-none-eabi-gcc/tex3ds): `make` para no erro esperado de
  DEVKITARM. .3dsx/.cia só no CI.
- Workspace não é repositório git local; nada foi enviado.

## O que falta pro CI verde (só o CI prova)

1. Subir os 11 na ordem acima, workflow por último, num bloco só.
2. CI (devkitpro/devkitarm): descompactar gfx.zip, `make` gerar
   .3dsx/.smdh/.elf (tex3ds nos 21 atlas + link citro2d/citro3d/ctru).
3. Cache/instalação de bannertool 1.2.2 + makerom (Project_CTR) em
   `tools/` e passo Build CIA (banner.wav validado no workflow).
4. Artefato com *.3dsx + *.smdh + *.cia; conferir no log banner/ícone/
   áudio empacotados e tamanhos, sem fallback silencioso.
5. Só depois: teste no 3DS real (desinstalar .cia antigo, instalar o
   novo), jogar início/meio/fim e aprovar — aí sim é a vez do Guigo.
