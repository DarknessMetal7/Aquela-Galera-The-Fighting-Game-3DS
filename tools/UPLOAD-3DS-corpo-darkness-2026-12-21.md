# Subida 3DS — Darkness corpo fora dos especiais (2026-12-21 noite, sem bump, 0.157.0)

Preparada localmente (subagente frente 3DS, sem navegador):
rodada da Nova Regra padrão profissional integral, letra
**D** do Guigo. A folha de coreografias dos especiais
A–E mostrada às 22:06 aguarda aprovação — **nenhuma pose
nova de especial/golpe entrou** (garra/treva/teleporte/
passo/super/MAX/soco/chute/entrada intocados). NÃO
subida; agente pai sobe em bloco com as outras levas
locais pendentes, workflow por último. Sem link pro
Guigo, sem imagem oficial nova (folha de contato interna
guardada, não é render oficial; regra 3 imagens/3h
intacta, última leva 22:06).

## Arquivos alterados nesta leva (subir nesta ordem)

| # | Arquivo no repo | Bytes | sha256 |
|---|---|---|---|
| 1 | `source/main.c` | 1592064 | `7cb05d12d184a6677abd96020d552ec85a461ccb4c115d5fd2c3be4d24b48e19` |
| 2 | `gfx.zip` (1006 entradas, CRC íntegro) | 19838617 | `47db68ecf5d3fc891a1868972f473dd45c1441c837c7c76ac1849a9c7f671d88` |
| 3 | `README.md` | 491286 | `1853ad561b3f2cb8188e1de45dcbd1b10cbb02037c6e8f5e3462a703d3cd4cda` |
| 4 | `.github/workflows/build.yml` (POR ÚLTIMO, sem mudança de conteúdo) | 4658 | `4d511e1fbea19747ca16d5eb6f89285f7cfb1b455ff44ee53a87cb147d52770d` |

Os 8 PNGs novos (`darkness_f187`–`f194`) vão dentro do
`gfx.zip` (998→1006; entradas antigas byte a byte
idênticas, mesma ordem relativa, só o `darkness6.t3s`
reordenado pra prateleira). Makefile intocado (pega
`gfx/*.t3s` por wildcard). Não subir `tools/` nem
`renders/` (backup datado, scripts, teste novo, pinos e
folha de contato ficam locais).

## Conta de heap que autorizou (prova local)

- `darkness6` 8→16 quadros 168px RGBA5551, área
  245.448→452.424 px; prateleira manual cabe em
  1024×512 (fileiras 918/984/791, 3×168≤512) =
  **1,00 MB residente, o mesmo pior caso já orçado**
  na expansão.
- **Gate de conjunto intacto:** `darkness6` só carrega
  na luta solo/seleção; turma/título/intro/ending/menu
  e time 3v3 chamam `garantirDark6(0)` e caem no frame
  equivalente (`DARK6_EQ` de 16). Residente dos piores
  conjuntos (turma 28,5 / ending 29,5 / time 30,5 MB de
  textura) **idêntico** ao de antes.
- Mesmo se o tex3ds empacotar 1024×1024 (2,00 MB), só
  o par solo pagaria: 13,75+2,00+áudio ~3,65+
  cmdbuf ~0,6 = 20,0 MB de heap linear contra ~37 MB
  estimados no Old (margem ~17 MB). Heap comum/malloc
  intocado, nenhuma textura nova, nenhum malloc novo.
- Custo embutido: gfx.zip +257.317 B.
- Empacotamento real do tex3ds e fragmentação do
  linear só CI + Old real provam.

## O que mudou

- **8 quadros distintos novos f187–f194 de corpo**:
  cruzado respirando 2, passagem-andar, agachado fundo,
  bloquear impacto, pular subida, tonto balanço,
  rolamento giro, levantar impulso. Deformação alinhada
  faixa a faixa, fonte única (técnica dos meios
  f66–f71) + acabamento D (mechas/dobras só sobre
  cabelo/casaco). Magrinho, cabelão cacheado roxo, rosto
  limpo, mãos em garra, uma skin, sem projétil;
  aprovados e todos os PNGs existentes intocados. Folha
  conferida visualmente um a um (sem corpo duplo, alfa
  médio 228–245).
- **34 subquadros de corpo religados** só pelo token do
  frame (ticks/dx/dy/escala/inclinação/smear/hurt/hit
  idênticos): idle distintas 5→6, taunt 9→10, vitória
  11→12, andar 7→8, agachar 7→8, bloquear-agachado
  5→6, apanhar-agachado 5→6, virar-agachado 4→5,
  esquiva 12→14, bloquear 8→9, pular 8→9,
  apanhar-no-ar 7→9, recuperação-aérea 8→9, tonto 8→9,
  rolamento 6→7, cair-chão 6→7, queda-pendente 5→6,
  dash-trás 8→9, levantar 11→12.
- Intocados: especiais/golpes/entrada (aguardando a
  folha A–E), frame data/dano/caixas/balanceamento,
  super 70, save 3 slots + autosave + "Carregar jogo
  salvo", Sombra só após zerar (forma-Darkness herda os
  quadros novos pelo `quem==0`), Terror só do Sombra,
  SOCD última apertada, PvP/replay, narrador pt-BR,
  nome oficial Aquela Galera - The Fighting Game.

## Testes locais (sem devkitARM — CI e aparelho provam)

- Novo `tools/test_darkness_corpo_2026_12_21.py`:
  **47/47** (inclui prova de nenhum especial tocado,
  prateleira 1024×512, gate, CRC, sintaxe).
- Suíte completa `tools/test_*.py`: **131/132** (pinos
  atualizados em
  `tools/atualizar_pinos_darkness_corpo_2026_12_21.py`;
  única falha pré-existente:
  `test_marcador_espelho.py`, pino de versão do R36S
  2.39.0, fora do escopo 3DS).
- `tools/check_syntax.sh`: OK (gcc -fsyntax-only + stubs).

## Bloqueios exatos / falta depois

1. Darkness NÃO fechou: são 16 intermediários distintos
   derivados da folha D no darkness6 (8 de
   especiais/MAX/entrada/cair-K.O./idle + 8 de corpo),
   não as ~123 poses novas (teto) da auditoria nem
   desenho à mão quadro a quadro completo. Os quadros
   de corpo restantes (correr/dash-frente/virar em pé/
   pouso/apanhar em pé etc.) e qualquer pose nova de
   especial dependem da aprovação da folha A–E das
   22:06. Por isso o Batuta não começou nesta frente.
2. Subir em bloco (workflow por último), CI verde nas
   três versões (conferir no log o tamanho real do
   `darkness6.t3x`: 1024×512 ou 1024×1024), teste
   Old/New desinstalando o .cia antigo e instalando o
   novo (heap/áudio no Old, luta solo × time × turma),
   Darkness zerar ~3x conferindo antes de avisar a vez
   do Guigo.
3. Paridade Mobile/R36S dos quadros novos é das outras
   frentes; aqui só 3DS. No time 3v3 e na turma os
   quadros novos não aparecem (fallback equivalente) —
   decisão de heap documentada acima, revisável se o
   aparelho provar margem.
