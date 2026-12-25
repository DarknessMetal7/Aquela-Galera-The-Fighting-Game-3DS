# Aquela Galera - The Fighting Game — pacote de upload 3DS 0.154.0

Preparado localmente; NÃO subir este manifesto. Subir em bloco, nesta
ordem, com o workflow por ÚLTIMO (não disparar CI com pacote incompleto).
Sem link de teste pro Guigo antes de CI verde + conferência + teste/
zerar/aprovação conforme as Regras. Substitui o manifesto 0.153.0
(main.c/audio.c/README mudaram na 0.154.0; gfx.zip é o mesmo).

## Ordem exata (11 arquivos)

1. `source/main.c` — 1549545 bytes (0.154.0: narrador do combo pt-BR) — sha256 a8f57b68940cc2a6fcef750f14d90b1b25928564da53418cc537113af8ac1d7f
2. `source/audio.c` — 88630 bytes (0.154.0: música sob demanda) — sha256 b85dc35c411ddc373b5006a537104570381fb1b70d7a9a1d8a5013f64190ec41
3. `source/audio.h` — 9939 bytes — sha256 f1d084611f9bd0e7ca32223890e2f9ec59d4f9a562f638e09d3689330e50e821
4. `gfx.zip` — 16244763 bytes, 569 entradas (gfx/ 565 = 535 PNG + 30 .t3s; raiz icon/banner/banner.wav/rsf), íntegro (testzip OK), MESMO sha256 da 0.152.0/0.153.0 (nenhum PNG novo) — sha256 1dbf0a2734ac70d7fcab5f9ff89419ad35b1168afd631a44b7cb8e37f27a6452
5. `Makefile` — 4259 bytes — sha256 7f6b22a87a090ad46bbb75dd006acfff8b207459a10341cdc3f3386528f4b9c1
6. `RealFighters3DS.rsf` — 1656 bytes, SystemMode 64MB — sha256 e7fddc9613aa95f91ff9a89d3c9f5b0d10c8e5f60d7bfa6afc8f677b0c22df54
7. `icon.png` — 4835 bytes, 48x48 — sha256 0c81751f2a8ba41a6037fe63fecc5620a1c19e6b22714e34b691406817fbf212
8. `banner.png` — 57509 bytes, 256x128 — sha256 3947693ae998a17712bc1b3d274fe70da5514e6c3299aedca33eb144c8cc5108
9. `banner.wav` — 493960 bytes, stereo 44100 Hz 16-bit, 2,80 s — sha256 44c6dff0fba16d8549accc71c66af25ce526a9dec76eaf912b62bd9cc6a74171
10. `README.md` — 469509 bytes, topo 0.154.0 — sha256 20353979a0dd3e061d53d4a81d1fcc250ffc1128366a53de241785b1735ea6ee
11. `.github/workflows/build.yml` — 4636 bytes — POR ÚLTIMO — sha256 aaeb237914d096651427dd4d987ab158ab35b737078f570d7f1877410b92f8e3

## O que mudou desde a subida anterior (0.153.0)

- `source/main.c` 0.154.0 (AUDITORIA): aviso do combo vira frase do
  narrador pt-BR "Combinação de %d golpes!" (luta + caixa do Treino),
  sem "ACERTOS/Combo" em inglês; "SOMBRA LIBERADO" consistente.
  Inclui a 0.153.0 Praça da Roldão (cenário idx 4, só nome visível;
  ID/save/PvP v3 SNAP_TAM 201/replay/tema intactos).
- `source/audio.c` 0.154.0: só a música atual fica no heap linear
  (renderiza ao trocar, libera a anterior; economia ~1,37MB).
- `gfx.zip` 569 idêntico ao da 0.152.0/0.153.0 (mesmo sha256).
- `README.md` topo 0.154.0.

## NÃO subir neste bloco

- `gfx/` solto: já vai dentro do `gfx.zip`; o workflow descompacta
  o zip na raiz antes do `make`.
- `tools/` (backups/testes/scripts/manifesto): o workflow usa
  `tools/` como cache do bannertool/makerom.
- `renders/`: renders-espelho guardados, não entram no build.
- Este manifesto.

## Verificação local feita (2026-12-20)

- `sh tools/check_syntax.sh`: OK (gcc -fsyntax-only com stubs).
- Suíte completa `tools/test_*.py`: **119/119 OK** (1ª passada
  118/119: `test_marcador_espelho.py` com pinos velhos das versões
  irmãs; corrigido localmente pra Mobile 0.160.0/code 219 e
  R36S 2.36.0 — arquivo de `tools/`, não sobe).
- Zerar simulado 3x (slots 1/2/3) em `test_auditoria_v154.py`:
  Sombra liberado, autosave ao voltar ao menu, carregar sem
  relock; harnesses de slots/autosave/desbloqueio/travessia/super
  verdes. Balanceamento Monte Carlo da fonte: banda 43,9–56,3%
  (exp.1,0), arquétipos ok, chefão intacto.
- **Risco de memória (honesto):** textura empacotada ~30,4MB +
  áudio sob demanda ~3,65MB + cmdbuf/buffers > heap linear padrão
  de 32MB. Ordem de carga põe textura antes do áudio: no aparelho
  os últimos sons podem nascer mudos (buf NULL guardado, sem
  crash). Correção (heap linear maior rebalanceado, atlas sob
  demanda ou compressão) é decisão pendente — só CI + 3DS real
  prova. Não é 100% nem igual ao vídeo ainda.
- Sem devkitARM local: `.3dsx`/`.cia` só no CI + 3DS real.
  Ainda não é a vez do Guigo testar, sem upload.
