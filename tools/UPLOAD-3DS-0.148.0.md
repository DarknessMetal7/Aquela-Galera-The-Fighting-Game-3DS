# Aquela Galera - The Fighting Game — pacote de upload 3DS 0.148.0

Preparado localmente; NÃO subir este manifesto. Subir em bloco, nesta
ordem, com o workflow por ÚLTIMO (não disparar CI com pacote incompleto).
Sem link de teste pro Guigo antes de CI verde + conferência + teste/
zerar/aprovação conforme as Regras. Substitui o manifesto 0.145.0
(main.c/gfx.zip/README atuais; os demais arquivos não mudaram).

## Ordem exata (11 arquivos)

1. `source/main.c` — 1518369 bytes (0.148.0: 3 slots de save + atlas divididos) — sha256 69e0948f27775ece6339b6fd734bb5c3b06ba79d56ed8e4b7369a2d7e2a0856c
2. `source/audio.c` — 87834 bytes — sha256 8e3b21ac19a54b301dc7c14d7b00d3c6db46e91ce5089142790cbff820ebd6cb
3. `source/audio.h` — 9939 bytes — sha256 f1d084611f9bd0e7ca32223890e2f9ec59d4f9a562f638e09d3689330e50e821
4. `gfx.zip` — 13371347 bytes, 468 entradas (gfx/ 464 = 438 PNG + 26 .t3s; raiz icon/banner/banner.wav/rsf), integro e .t3s igual ao disco — sha256 7fdf771c5d60675b492f4ae98c2b4085966fdfc0941bc8fc5efa648047e283ea
5. `Makefile` — 4259 bytes — sha256 7f6b22a87a090ad46bbb75dd006acfff8b207459a10341cdc3f3386528f4b9c1
6. `RealFighters3DS.rsf` — 1656 bytes, SystemMode 64MB — sha256 e7fddc9613aa95f91ff9a89d3c9f5b0d10c8e5f60d7bfa6afc8f677b0c22df54
7. `icon.png` — 4835 bytes, 48x48 — sha256 0c81751f2a8ba41a6037fe63fecc5620a1c19e6b22714e34b691406817fbf212
8. `banner.png` — 57509 bytes, 256x128 — sha256 3947693ae998a17712bc1b3d274fe70da5514e6c3299aedca33eb144c8cc5108
9. `banner.wav` — 493960 bytes, stereo 44100 Hz 16-bit, 2,80 s — sha256 44c6dff0fba16d8549accc71c66af25ce526a9dec76eaf912b62bd9cc6a74171
10. `README.md` — 457621 bytes, topo 0.148.0 — sha256 56114f1c322e25feabbbdbf3adf786a82c68a7834117fec609fba1fb0fc8ed07
11. `.github/workflows/build.yml` — 4636 bytes — POR ÚLTIMO — sha256 aaeb237914d096651427dd4d987ab158ab35b737078f570d7f1877410b92f8e3

Total do pacote: 16011965 bytes (~15.3 MiB), dominado pelo gfx.zip.

## O que mudou desde a subida anterior

- `source/main.c` 0.148.0: 3 slots de save (slot 1 = arquivos atuais
  sem sufixo na migração, slots 2/3 com sufixo -2/-3, slot ativo em
  RFSL1) + atlas divididos (darkness/darkness2/nuscas/piu/mushi em
  metades ~340-430k px, mesmos PNGs) corrigindo o "No atlas solution
  found" do tex3ds no CI run 50574656904.
- `gfx.zip` 463 -> 468 entradas (5 .t3s novos: darkness4, darkness5,
  nuscas4, piu4, mushi4; nenhum PNG novo).
- `README.md` topo 0.148.0.

## NÃO subir neste bloco

- `gfx/` solto: já vai dentro do `gfx.zip`; o workflow descompacta
  o zip na raiz antes do `make`.
- `tools/` (backups/testes/scripts): o workflow usa `tools/` como
  cache do bannertool/makerom.
- `renders/`: renders-espelho locais, não entram no build.
- Este manifesto.

## Verificação local feita (2026-12-20)

- `sh tools/check_syntax.sh`: OK (gcc -fsyntax-only com stubs).
- `tools/test_orcamento_textura.py`: OK — empacotado ~30,6 MB < 32 MB,
  SystemMode 64MB, gfx.zip 468 íntegro, .t3s do zip = disco.
- Suíte completa `tools/test_*.py`: 113/113 OK, incluindo os novos
  `tools/test_slots_save.py` (harness C: migração slot 1 sem perder
  desbloqueio, slot vazio bloqueado, zerar libera e fica, autosave
  no slot ativo, troca restaura cada slot, RFSL1 persiste, SD
  falhando cancela a troca) e `tools/test_atlas_dividido.py`
  (diagnóstico skyline do darkness antigo 1084/1024, nenhum atlas
  >700k px, cada frame 0-59 cai no mesmo PNG de antes).
- Sem devkitARM local: `.3dsx`/`.cia` só no CI + 3DS real.
