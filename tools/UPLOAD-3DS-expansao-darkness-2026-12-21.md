# Subida 3DS — Darkness expansão (2026-12-21, sem bump, 0.157.0)

Preparada localmente (subagente frente 3DS, sem navegador):
2ª rodada da Nova Regra, letra **D** do Guigo (sombreado
aprovado, mais contraste de movimento). NÃO subida; agente
pai sobe em bloco com as outras levas locais pendentes,
workflow por último. Sem link pro Guigo, sem imagem oficial
nova (folha de contato interna guardada, não é render
oficial; regra 3 imagens/3h intacta).

## Arquivos alterados nesta leva (subir nesta ordem)

| # | Arquivo no repo | Bytes | sha256 |
|---|---|---|---|
| 1 | `source/main.c` | 1590275 | `dbed0e6863932c1aeff4dd648c99b9ec4306efc7612daa4e439a83820ef304cb` |
| 2 | `gfx.zip` (998 entradas, CRC íntegro) | 19581300 | `6fc7b34b9fc1beebc73abc1890deaed7614b3db019f6ae76285a2efb5058c8d0` |
| 3 | `README.md` | 488942 | `cfab6fd6fb728aa0f2e9597ae2ad9e9c80f97810a42d1bc8feadc3575ab831e9` |
| 4 | `.github/workflows/build.yml` (POR ÚLTIMO, sem mudança de conteúdo) | 4658 | `4d511e1fbea19747ca16d5eb6f89285f7cfb1b455ff44ee53a87cb147d52770d` |

Os 8 PNGs novos (`darkness_f179`–`f186`) e o
`darkness6.t3s` vão dentro do `gfx.zip` (989→998; entradas
antigas byte a byte idênticas, mesma ordem relativa).
Makefile intocado (pega `gfx/*.t3s` por wildcard).
Não subir `tools/` nem `renders/` (backup datado, scripts,
teste novo, pinos, stub e folha de contato ficam locais).

## Conta de heap que autorizou (prova local)

- Sem slot livre nos atlas existentes (simulação maxrects:
  só `darkness3` aceitaria +1 quadro 148×168 na classe
  1024×512; os outros, nenhum) → atlas novo `darkness6`.
- `darkness6`: 8 quadros 168px RGBA5551, área 245.448 px;
  prateleira manual cabe em 512×512 (0,50 MB), simulação
  maxrects do projeto estima 1024×512 → orçamento pelo
  **pior caso 1,00 MB residente**.
- **Gate de conjunto:** `darkness6` só carrega na luta
  solo/seleção (`garantirDark6(!ehTime())`/`garantirDark6(1)`);
  turma/título/intro/ending/menu e time 3v3 chamam
  `garantirDark6(0)` e caem no frame equivalente
  (`DARK6_EQ`). Residente dos piores conjuntos
  (turma 28,5 / ending 29,5 / time 30,5 MB de textura)
  **idêntico** ao de antes.
- Luta solo pior par: 13,75 → ≤14,75 MB de textura;
  + áudio residente ~3,65 + cmdbuf/buffers ~0,6 =
  ≤19,0 MB de heap linear contra ~37 MB estimados no
  Old (margem ≥18 MB). Heap comum/malloc intocado
  (pico ~5,58 MB < 8 MB).
- Custo embutido: gfx.zip +293.012 B; t3x zlib estimado
  +107.807 B na imagem do executável.
- Sem o gate, +1,00 MB nos piores conjuntos comeria a
  margem estimada de ~2,4 MB sem prova — por isso o gate.
  Fragmentação do linear e empacotamento real do tex3ds
  só CI + Old real provam.

## O que mudou

- **8 quadros distintos novos f179–f186** (especiais/MAX/
  entrada/cair-K.O./idle primeiro): avanço-meio, avanço
  sustentado, garras baixando, agachado varrendo, cruzado
  respirando, abrindo-meio, chão assentando, tombando-meio.
  Deformação alinhada faixa a faixa, fonte única (técnica
  dos meios f66–f71) + acabamento D (mechas/dobras só sobre
  cabelo/casaco). Magrinho, cabelão cacheado roxo, rosto
  limpo, mãos em garra, uma skin, sem projétil; aprovados
  f60–f65 e todos os PNGs existentes intocados. Folha
  conferida visualmente um a um (sem corpo duplo, alfa
  médio 227–242).
- **60 subquadros religados** só pelo token do frame
  (ticks/dx/dy/escala/inclinação/smear/hurt/hit idênticos):
  garra1/2/3 distintas 8→10, treva 8→10, teleporte 8→10,
  passo 8→9, super 10→12, super sequencial 8→10,
  MAX 10→12, entrada 12→16, cair-chão 4→6, K.O. 7→9,
  idle 4→5, soco 10→11.
- Intocados: frame data/dano/caixas/balanceamento, super
  70, save 3 slots + autosave + "Carregar jogo salvo",
  Sombra só após zerar (forma-Darkness herda os quadros
  novos pelo `quem==0`), Terror só do Sombra, SOCD última
  apertada, PvP/replay, narrador pt-BR.

## Testes locais (sem devkitARM — CI e aparelho provam)

- Novo `tools/test_darkness_expansao_2026_12_21.py`: **41/41**.
- Suíte completa `tools/test_*.py`: **130/131**; única falha
  pré-existente `test_marcador_espelho.py` (pino de versão
  do R36S 2.39.0, fora do escopo 3DS).
- `tools/check_syntax.sh`: OK (gcc -fsyntax-only + stubs,
  stub novo `tools/stubs/darkness6_t3x.h`).
- Orçamento: total empacotado 36,5 MB (sob demanda),
  residente luta ≤14,75 MB; modelo do ending no teste é
  conservador (30,50 MB contando o darkness6 que o gate
  não carrega lá; real 29,5 MB).

## Bloqueios exatos / falta depois

1. Darkness NÃO fechou: são 8 intermediários distintos
   derivados da folha D, não as ~123 poses novas (teto) da
   auditoria nem desenho à mão quadro a quadro completo.
   Expansões seguintes podem reusar o mesmo gate
   (darkness6 tem folga de área até ~16 quadros em
   1024×512; frame é unsigned char, teto 255).
   Por isso o Batuta não começou nesta frente.
2. Subir em bloco (workflow por último), CI verde nas três
   versões (conferir no log o tamanho real do
   `darkness6.t3x`: 512×512 ou 1024×512), teste Old/New
   desinstalando o .cia antigo e instalando o novo
   (heap/áudio no Old, luta solo × time × turma),
   Darkness zerar ~3x conferindo antes de avisar a vez
   do Guigo.
3. Paridade Mobile/R36S dos quadros novos é das outras
   frentes; aqui só 3DS. No time 3v3 e na turma os
   quadros novos não aparecem (fallback equivalente) —
   decisão de heap documentada acima, revisável se o
   aparelho provar margem.
