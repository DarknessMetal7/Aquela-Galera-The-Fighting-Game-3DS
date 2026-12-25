# Manifesto de upload — Aquela Galera - The Fighting Game 3DS 0.156.1

- **Repositório:** `DarknessMetal7/Aquela-Galera-The-Fighting-Game-3DS`
- **Versão:** 0.156.1 (local, ainda NÃO subida; CI verde antigo é o 0.156.0 run #52, artefato de 15,9 MB com nome antigo)
- **Preparado em:** 2026-12-20 15:48 -03 (America/Sao_Paulo)
- **Estado:** nada foi subido por esta frente; sem link de teste; ainda não é a vez do Guigo testar (falta CI desta leva + aparelho real).

## O que muda nesta leva

1. `source/main.c`: removido o array morto `CENARIOS[4]` (ninguém lia; estava errado — sem a Praça da Roldão e com "Treino" no lugar de "Prática"); `VERSAO_JOGO` 0.156.0 → 0.156.1 e cabeçalho. Quem manda nos nomes segue `nomeCenario()`/opções (0 Aleatório, 1 Usina do Metal, 2 Terror, 3 Prática, 4 Praça da Roldão).
2. `README.md`: parágrafo da 0.156.1 no topo, incluindo a correção do nome do artefato abaixo.
3. `.github/workflows/build.yml`: **só** o campo `name:` do `upload-artifact`: `RealFighters3DS` → `Aquela-Galera-The-Fighting-Game-3DS` (nome antigo visível na página do Actions). Não toca TARGET, RSF, Title ID, save nem conteúdo do pacote (`*.3dsx`/`*.smdh`/`*.cia` seguem os mesmos caminhos).

Sem tocar dano/caixas/super 70/save (3 slots + autosave + "Carregar jogo salvo", slot vazio não relocka o Sombra)/folhas aprovadas (Darkness D, Batuta D, Nuscas D, Alex D, Piu C cordão reto, Mushi E, Sombra D)/Praça da Roldão/narrador "Combinação de N golpes!"/Darkness penúltimo + Sombra chefão.

## Arquivos pra subir, nesta ordem (workflow por último)

| Ordem | Arquivo (caminho no repo) | Bytes | sha256 |
|---|---|---:|---|
| 1 | `source/main.c` | 1555473 | `78805d96003e4ae11e9cd4ec8f097648cf611b86cb7bdc8fdec7ed01102d6b47` |
| 2 | `README.md` | 475049 | `0f4a3e78b291ab5951f4a422058223560ff8b5747149cedda22cfe0a3166b87f` |
| 3 | `.github/workflows/build.yml` | 4656 | `068203153841f968ac14da4be084df50e6f374ccfba5e12a4710dad5e1660fcc` |

Subir o workflow **por último**: assim a leva fecha com o `build.yml` novo já com `main.c` e `README.md` da 0.156.1 no repo, e o artefato dessa run já nasce com o nome oficial.

## Conferidos e NÃO alterados (não precisam subir)

| Arquivo | Bytes | sha256 |
|---|---:|---|
| `gfx.zip` | 16244763 | `1dbf0a2734ac70d7fcab5f9ff89419ad35b1168afd631a44b7cb8e37f27a6452` |
| `Makefile` | 4259 | `7f6b22a87a090ad46bbb75dd006acfff8b207459a10341cdc3f3386528f4b9c1` |
| `RealFighters3DS.rsf` | 1656 | `e7fddc9613aa95f91ff9a89d3c9f5b0d10c8e5f60d7bfa6afc8f677b0c22df54` |

- `gfx.zip` íntegro: `testzip` sem erro, **569 entradas** (537 PNG + 30 `.t3s` + `banner.wav` + `RealFighters3DS.rsf`), sem duplicados; os 565 arquivos de `gfx/` batem byte a byte com o zip e `icon.png`/`banner.png`/`banner.wav`/`RealFighters3DS.rsf` da raiz idem.
- `Makefile`: `TARGET := RealFighters3DS` (identificador interno, compatibilidade com o CI) e `APP_TITLE := Aquela Galera - The Fighting Game`.
- `RealFighters3DS.rsf`: `Title: "Aquela Galera - The Fighting Game"`, `SystemMode: 64MB` (Old 3DS incluso).

## Backups locais (NÃO subir)

| Backup | Bytes | sha256 |
|---|---:|---|
| `tools/README-antes-v1561-artefato.md.bak` | 474806 | `55208f80211061b4de63a47e991cced1259e61b7967f4ae8f73e962465db9417` |
| `tools/README-antes-v1561-auditoria.md.bak` | 473812 | `7704286f07f844187f3b3f40d4f9494097c0044afd2fb5371b14e8ad1cdc4f81` |
| `tools/build-antes-v1561-artefato.yml.bak` | 4636 | `aaeb237914d096651427dd4d987ab158ab35b737078f570d7f1877410b92f8e3` |
| `tools/main-antes-v1561-auditoria.c.bak` | 1554703 | `d75cff7549c2a7d3a062eafbcb6b13f2d6d891f04b6fe5f24e3795b57d6a9422` |

## Provas locais

- Suíte completa `tools/test_*.py`: **122/122** antes da correção do artefato (74,3 s) e **122/122** depois dela (66,7 s), 0 falhas.
- YAML do workflow válido; o passo `upload-artifact` lê `name: Aquela-Galera-The-Fighting-Game-3DS`; nenhum dos 122 testes referencia `upload-artifact` nem o nome do artefato.
- Heap Old estimado (teste `tools/test_heap_linear_v155.py`): heap comum 8 MB, linear = todo o restante; textura 30,38 MB + áudio residente ~3,65 MB + buffers ~0,60 MB ≈ 34,63 MB, abaixo do linear conservador estimado de ~37,0 MB no Old (margem ~2,4 MB). Estimativa local — só CI + 3DS real provam.
- Sem devkitARM local: `.cia`/`.3dsx` desta leva só saem no CI; teste em aparelho real segue pendente.
