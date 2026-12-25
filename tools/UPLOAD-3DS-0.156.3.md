# Subida 3DS 0.156.3 — DECISÕES DO GUIGO 2026-12-20

Preparada localmente em 2026-12-20 (subagente, sem navegador):
**Terror vira cenário do chefão Sombra + SOCD última apertada
+ plateia genérica fica**. NÃO subida ainda; o agente pai sobe
nesta ordem. Sem link de teste pro Guigo (ainda não é a vez
dele; jogo em uns 92%, faltam uns 8%).

## Arquivos alterados (subir nesta ordem)

| # | Arquivo no repo | Bytes | sha256 |
|---|---|---|---|
| 1 | `source/main.c` | 1561780 | `c94dd9c510b73d42a866b04adfc119daf72292201e68bd30852da7c68a4b0152` |
| 2 | `README.md` | 479116 | `031cfd6bfd5abf82fecbf628dc8c111e260b6565be25fa57b304785a075eebe9` |

## Conferidos, NÃO alterados (não resubir)

| Arquivo | Bytes | sha256 |
|---|---|---|
| `gfx.zip` (569 entradas, mesmo da 0.156.2) | 16175699 | `3d56107f6d4a1f3449b16f48e4ecd37fd6babe755ea996a92a7ff51854fb0756` |
| `.github/workflows/build.yml` | — | não mudou nesta leva |
| `Makefile`, `RealFighters3DS.rsf` | — | não mudaram (heap comum 8 MB igual) |

## O que mudou

- **Corredor do Terror (cenário 2) fora dos comuns**: Opções
  cicla Aleatório → Usina do Metal → Sala de Prática → Praça
  da Roldão; sorteio, attract e PvP (host) só entre os 3
  comuns. A luta do chefão Sombra — etapa final do Arcade e
  onda do Sombra na Sobrevivência — é sempre no Terror,
  vencendo até a opção fixa. Penúltima (Darkness) no
  Aleatório segue na Praça da Roldão. Save antigo com Terror
  (2) na opção abre como Aleatório, sem crash; convidado/
  replay antigo com cenário 2 continua desenhando.
- **SOCD última apertada** (`resolverDirecoesSocd` com canal
  local/remoto; o oposto nasce da união D-pad + Circle Pad e
  de bits de convidado PvP antigo): vale a última apertada
  no eixo; soltar a última volta pra outra ainda segurada.
  Loop principal filtra o down pra vencedora; repetição de
  menu segue a vencedora; buffer do especial por eixo sem
  ressuscitar oposição (`socdUniaoAtual`); MAX sintético
  segue vencendo o cima. Dois lados no mesmo quadro:
  direita/baixo vencem (desempate determinístico).
- **Plateia genérica da Usina do Metal fica** (decisão do
  Guigo): desenho intocado, provado por hash da função
  contra o backup; nenhum asset novo no gfx.zip, margem de
  heap do Old 3DS inalterada (~2,4 MB estimados).
- COMANDOS: linha nova "Opostas: vale a última · Terror é o
  palco do chefão" (substituiu a linha OPÇÕES/REPLAYS).
- Intocados: personagens/folhas aprovadas, uma skin, dano/
  caixas/balanceamento, super canônico 70, narrador
  "Combinação de N golpes!", 3 slots + autosave + "Carregar
  jogo salvo", Sombra só após zerar.

## Testes locais (sem devkitARM — CI e aparelho provam)

- `tools/test_terror_socd_v1563.py` (novo): **50/50**.
- `tools/test_socd.py` (atualizado do neutro pra última
  apertada): **35/35**.
- `tools/test_praca_turma.py` e `tools/test_praca_roldao.py`
  (atualizados pra decisão nova + pinos): **80/80** e **33/33**.
- Suíte completa `tools/test_*.py` (124 arquivos, pinos
  atualizados por `tools/atualizar_pinos_v1563.py` em 116
  testes): 119 verdes de primeira; os 5 restantes
  (acessibilidade, biblioteca de replays, marcador espelho,
  PvP robusto, sons/attract) eram asserts da linha antiga de
  COMANDOS/attract/timeout e pinos cruzados — atualizados e
  verdes na re-execução. **124/124.**

## Não subir

`tools/` (backups `main-antes-v1563-terror-socd.c.bak`,
`README-antes-v1563-terror-socd.md.bak`,
`test_socd-antes-v1563.py.bak`, script
`aplicar_v1563_terror_socd.py`, testes, pinos e este
UPLOAD), `renders/`. Nenhuma imagem nova gerada nesta leva.

## Falta depois da subida

CI verde da 0.156.3 e teste em aparelho real (Old e New,
desinstalando o .cia antigo e instalando o novo; heap/áudio
no Old; Darkness zerar jogando e aprovar) antes de qualquer
link pro Guigo.
