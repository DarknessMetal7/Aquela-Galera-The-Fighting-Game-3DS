# Manifesto de upload — Aquela Galera - The Fighting Game 3DS 0.156.2

- **Repositório:** `DarknessMetal7/Aquela-Galera-The-Fighting-Game-3DS`
- **Versão:** 0.156.2 (local, ainda NÃO subida; CI verde anterior é o 0.156.1 run #55, artefato `Aquela-Galera-The-Fighting-Game-3DS` de 15,9 MB)
- **Preparado em:** 2026-12-20 16:29 -03 (America/Sao_Paulo)
- **Estado:** nada foi subido por esta frente; sem link de teste; ainda não é a vez do Guigo testar (falta CI desta leva + aparelho real Old/New desinstalando o .cia antigo + Darkness zerar ~3x e aprovar no padrão do vídeo). Progresso segue em uns 92%, faltam uns 8% — sem declarar 100%.

## O que muda nesta leva

1. **Morph fantasma antigo do Darkness fora:** os intermediários `darkness_f66`–`f71` da folha D aprovada (poses `f60`–`f65` intocadas, sha256 conferidos) ainda eram a fusão 50/50 da 0.126.0 — em `f69` (agachado→avanço) e `f70` (avanço→cruzados) apareciam dois corpos translúcidos sobrepostos (alfa médio 145/141; `f66`–`f68`/`f71` 204–222, contra ~238 das poses). Regerados por deformação alinhada faixa a faixa, fonte única, a técnica dos outros cinco (`tools/gerar_frames_darkness_meios_v1562.py`, local, não sobe): um corpo só, opaco (alfa médio 233–239), mãos em garra, mesmo canvas e mesma posição de cada meio. Atlas `darkness3`, empacotamento, heap linear e offsets dos clips idênticos; nenhum PNG novo (`gfx.zip` segue 569 entradas, só os 6 PNGs de meio mudam de bytes).
2. **Agachar-meio do Alex:** `FR_AGACHAR_MEIO` dele recombinava o `f42` (mesmo desenho do `FR_AGACHAR2`, sem meio de verdade); agora lê o `alex_f160` (agachar-início da 0.151.0, meio-agachado aprovado, 90×168 igual ao `f42` 89×168) no atlas `alex3` existente (`MEIO58` código 3, índice 13; fallback sem atlas = `f23`). Sem PNG novo nem heap maior. Taunt/vitória/tonto-meio genéricos do Alex seguem recombinando `f44`/`f45`/`f40` (clips próprios já usam os meios da assinatura D; sem candidato existente na altura 208 dos genéricos sem PNG novo/heap maior — resto anotado).
3. `source/main.c`: cabeçalho da leva, `VERSAO_JOGO` 0.156.1 → 0.156.2, comentário do enum e tabelas `MEIO58_SHEET/IDX` (só a célula do Alex agachar). `README.md`: parágrafo da 0.156.2 no topo.

Sem tocar frame data/dano/caixas/timing/super 70/PvP v3 (`SNAP_TAM 201`)/save 3 slots + autosave + "Carregar jogo salvo" (slot vazio não relocka o Sombra)/folhas aprovadas (Darkness D, Batuta D, Nuscas D, Alex D, Piu C cordão reto, Mushi E, Sombra D)/Praça da Roldão/narrador "Combinação de N golpes!"/Darkness penúltimo + Sombra chefão. **Honestidade:** folha gerada na direção aprovada + intermediário derivado por deformação — não é desenho à mão quadro a quadro padrão KOF 2002, não é 100% nem igual ao vídeo ainda.

## Arquivos pra subir, nesta ordem (só os alterados)

| Ordem | Arquivo (caminho no repo) | Bytes | sha256 |
|---|---|---:|---|
| 1 | `source/main.c` | 1557628 | `403d5740ff85ab20083e3f5eb904411d1988abd62469732ff351a339751acaee` |
| 2 | `gfx.zip` | 16175699 | `3d56107f6d4a1f3449b16f48e4ecd37fd6babe755ea996a92a7ff51854fb0756` |
| 3 | `README.md` | 477211 | `c907e174b4a5f3dea0113f1a1f8b9f8f17b8995d119a08ebf11baee52aed05bc` |

Workflow **não mudou** nesta leva (não precisa subir; se um dia mudar, sobe por último).

## Conferidos e NÃO alterados (não precisam subir)

| Arquivo | Bytes | sha256 |
|---|---:|---|
| `.github/workflows/build.yml` | 4656 | `068203153841f968ac14da4be084df50e6f374ccfba5e12a4710dad5e1660fcc` |
| `Makefile` | 4259 | `7f6b22a87a090ad46bbb75dd006acfff8b207459a10341cdc3f3386528f4b9c1` |
| `RealFighters3DS.rsf` | 1656 | `e7fddc9613aa95f91ff9a89d3c9f5b0d10c8e5f60d7bfa6afc8f677b0c22df54` |

- `gfx.zip` íntegro: `testzip` sem erro, **569 entradas** (537 PNG + 30 `.t3s` + `banner.wav` + `RealFighters3DS.rsf`), sem duplicados; todas as entradas batem byte a byte com o disco. `gfx/` solto não sobe (já vai dentro do `gfx.zip`; o workflow descompacta).
- `RealFighters3DS.rsf`: `Title: "Aquela Galera - The Fighting Game"`, `SystemMode: 64MB` (Old 3DS incluso, sem recurso só do New, sem 3D).

## Backups locais (NÃO subir)

| Backup | Bytes | sha256 |
|---|---:|---|
| `tools/main-antes-v1562-morph-darkness.c.bak` | 1555473 | `78805d96003e4ae11e9cd4ec8f097648cf611b86cb7bdc8fdec7ed01102d6b47` |
| `tools/README-antes-v1562-morph-darkness.md.bak` | 475049 | `0f4a3e78b291ab5951f4a422058223560ff8b5747149cedda22cfe0a3166b87f` |
| `tools/sprites-antes-v1562-morph-darkness.zip` | 290498 | `f64aa92628974175789067b02edf399b93a77e546a018fccda7edb37027e5b25` |

## Provas locais

- Suíte completa `tools/test_*.py`: **123/123** verdes (69,8 s), 0 falhas — inclui o teste novo `tools/test_morph_darkness_v1562.py` (poses `f60`–`f65` byte a byte, meios mesmo canvas/opacos/um corpo só, Alex agachar-meio = `alex_f160`, `gfx.zip` 569 íntegro igual ao disco, sintaxe com stubs).
- Heap Old estimado inalterado (`tools/test_heap_linear_v155.py` + `tools/test_orcamento_textura.py`): textura ~30,38 MB + áudio residente ~3,65 MB + buffers ~0,60 MB ≈ 34,63 MB, abaixo do linear conservador estimado de ~37,0 MB no Old (margem ~2,4 MB). Nenhum canvas/atlas mudou de tamanho. Estimativa local — só CI + 3DS real provam.
- Pinos locais atualizados (`tools/atualizar_pinos_v1562.py`, 118 testes: versão, topo do README, sha do `gfx.zip`) + ajustes semânticos em `test_atlas_dividido.py`, `test_inbetween.py`, `test_auditoria_crash_perf.py`, `test_praca_roldao.py`, testes de desenho D/C/E e `test_darkness_corpo_d.py` (exclusão dos 6 meios regerados) e pinos cruzados Mobile/R36S do `test_marcador_espelho.py` (0.161.2/2.37.2, deriva das outras frentes). `tools/` não sobe.
- Sem devkitARM local: `.cia`/`.3dsx` desta leva só saem no CI; teste em aparelho real segue pendente.

## Restos conhecidos

- Alex taunt/vitória/tonto-meio genéricos seguem recombinando `f44`/`f45`/`f40` (ver item 2).
- Vozes reais, rastreador/espaços, subir em bloco/CI verde, aparelho real Old/New, Darkness zerar ~3x conferindo e aprovar no padrão do vídeo antes do link e do aviso da vez do Guigo.
