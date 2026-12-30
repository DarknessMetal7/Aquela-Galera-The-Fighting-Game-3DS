# Correção CI 3DS — 2026-12-29 (run 52618337383)

## Falha
`tex3ds`: `batuta2.t3s` → "No atlas solution found." (passo "Build 3DSX e SMDH",
exit 2). `gfx.zip` remontou ok (84.664.474 B); alex/alex2/alex3/alex5 geraram.

## Causa
O packer do tex3ds (devkitPro) tenta tamanhos potência-de-2 até 1024×1024,
ordenando as imagens por área e colocando a maior primeiro com score de
adjacência. O `batuta2` tinha 35 imagens / 766.082 px: área cabe em
1024×1024, mas a geometria (muitas alturas 168/208) não fecha em nenhuma
tentativa do algoritmo — ele é guloso, sem backtracking. Não é falta de
arquivo nem erro de C: `alex` (908.608 px) e `batuta` (798.791 px) empacotam,
`batuta2` (766.082 px) não.

Réplica fiel do algoritmo de `source/atlas.cpp` do tex3ds (mesma ordenação,
score, rotação e candidatos) rodada sobre os 313 `.t3s`: só `batuta2` falhava.

## Correção (0.588.0, local, sem subir)
Dividir o atlas no corte lógico 20, mesmo mecanismo já usado por
nuscas2/piu2/alex2 (`ATLAS_CORTE2`/`sheets5`):

- `gfx/batuta2.t3s`: 20 imagens (batuta_f30–f49), 429.368 px → 512×1024.
- `gfx/batuta5.t3s` (novo): 15 imagens (f50, f52–f55, f160, f162, f164,
  f166, f168, sombra_f170, f172–f175), 336.714 px → 512×1024.
- Memória de textura residente igual: 2×(512×1024) = 1×(1024×1024) RGBA5551.
- Nenhum PNG alterado, nenhuma pose perdida, ordem lógica idêntica.
- `source/main.c`: include `batuta5_t3x.h`; `ATLAS_N2[1]` 35→20,
  `ATLAS_N5[1]` 0→15, `ATLAS_CORTE2[1]` 99→20; carga de `sheets5[1]` em
  `carregarLutador(1)` (liberação já era genérica); tabelas que apontavam
  pra índices ≥20 do batuta2 reapontadas pra batuta5:
  REACAO (21–24→5:1–4), NOVO151 (25–29→5:5–9),
  SOMBRA151 (30–34→batuta5:10–14, nos dois usos).
  Cena parcial segue só com sheet1+sheet2 (f30–f49 cobertos; f50+ cai no
  equivalente, igual ao precedente nuscas/piu/alex).
- `gfx.zip` regenerado do disco (7.879 entradas, só `gfx/`),
  84.664.632 B, sha256
  `119a0cd939c7732de61efba7c15dc2d78493870f21d768a08c9c39c7f95a1c3b`,
  repartido em 4 partes de 21.166.158 B.
- `tools/remontar_gfx.py` e `.github/workflows/build.yml`: tamanho/sha/
  entradas novos. README topo 0.588.0.
- Pins de teste atualizados: `test_atlas_dividido.py` (N5 inclui batuta),
  `test_transicoes_v151.py` (sombra no batuta5),
  `test_orcamento_textura.py` (base do Batuta inclui batuta5).

## Validação local
- Réplica do packer tex3ds nos 314 `.t3s` atuais: **314 OK, 0 FAIL**
  (batuta2 512×1024, batuta5 512×1024).
- `python3 tools/remontar_gfx.py` + `cmp` com `gfx.zip`: idêntico,
  7.879 entradas, testzip limpo.
- Mapeamento conferido por script: batuta2+batuta5 = mesmos 35 PNGs na
  mesma ordem lógica; NOVO151/REACAO/SOMBRA151 resolvem pros PNGs certos.
- Testes legados `test_atlas_dividido`/`test_transicoes_v151`/
  `test_orcamento_textura` já falhavam antes por pins antigos
  (versão 0.156/0.158, 42 atlas, gfx.zip 1343) — não é regressão desta
  correção; só os pins tocados pelo split foram atualizados.
- Sem tex3ds/devkitARM local: compilação de verdade só no CI.

## Delta mínimo pra subir (nesta ordem, workflow por último)
Texto:
1. `source/main.c` — 2.394.250 B — sha256 `0af1c1d8e8bd851555146351c7ca36c182a8196d59add0e0109d7e7dcc75291f`
2. `README.md` — 638.575 B — sha256 `922e023d521bc3e62900cfdef15a6f0f8d11d36df5e14128aa3e72100a916127`
3. `tools/remontar_gfx.py` — 3.651 B — sha256 `4f525994be33cc39d939ccdccfa1d844e7c98cbf4d79918148fcde36d9a0579c`
4. `tools/test_atlas_dividido.py` — 10.418 B — sha256 `a72afbebcb6e7e24db78272bb42e020c62597cda59ed568a9a7f24b1c7ed5af8`
5. `tools/test_transicoes_v151.py` — 9.554 B — sha256 `c39b3bb4c82b082e3104b931951a299473f67cf518d06fed9b28e5df2b694fe5`
6. `tools/test_orcamento_textura.py` — 9.392 B — sha256 `856da86049261a7335f32a09abbf85de1e2385c42ebb119d0de050a649a8ac62`

Binários (um por vez, ~21 MB cada):
7. `tools/gfx.zip.parte1` — 21.166.158 B — sha256 `77382b9386c2f9ca89605100530fffefc2e2d75770043e1f097a59b023bef871`
8. `tools/gfx.zip.parte2` — 21.166.158 B — sha256 `ebc62b6c18d82fa8e758f65bce0c392ecaa6ae3900aa0e5b1ad55ccbb904b77b`
9. `tools/gfx.zip.parte3` — 21.166.158 B — sha256 `b15039b91e2dabc5bf530f2d25380a7333682618f38579e175cac195ff30a400`
10. `tools/gfx.zip.parte4` — 21.166.158 B — sha256 `f974e580c5c374b832ac04a672a37322d5dcb015bf4006e6e9a1fe7ee86d8d00`

Workflow por último:
11. `.github/workflows/build.yml` — 5.168 B — sha256 `ffe2c8a3f1a711e7451e523d60d6a8b03977170749f95d651871c5ff76996e18`

`gfx/batuta2.t3s`/`gfx/batuta5.t3s` vão dentro do `gfx.zip` (partes acima),
não soltos no repo. Actions já está reativado: cada push dispara CI; pra
uma compilação só, desativar Actions antes, subir tudo, reativar e disparar
uma vez (ou aceitar os runs intermediários vermelhos até o workflow final).
