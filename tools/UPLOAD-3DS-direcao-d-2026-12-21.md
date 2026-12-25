# Subida 3DS — Darkness direção D (2026-12-21, sem bump, 0.157.0)

Preparada localmente (subagente frente 3DS, sem navegador):
folha A-E mostrada fora da janela com autorização do Guigo,
letra **D** escolhida (sombreado aprovado com mais contraste
de movimento). NÃO subida; agente pai sobe em bloco com as
outras levas locais pendentes, workflow por último. Sem link
pro Guigo, sem imagem oficial nova (folha de contato interna
guardada, não é render oficial).

## Arquivos alterados nesta leva (subir nesta ordem)

| # | Arquivo no repo | Bytes | sha256 |
|---|---|---|---|
| 1 | `source/main.c` | 1587493 | `887ff98bb06a26f3a0f90123fb396e50fae1cfbcea35e3b86435331540019406` |
| 2 | `gfx.zip` (989 entradas, CRC íntegro) | 19288288 | `2285f095b140cf37995eaa09e3bd3be3c59ca541d3af7e04de1671a9f532758c` |
| 3 | `README.md` | 486965 | `bf50277a216456eb6a005890b445696541e995448db55f5d37fb56916012ae64` |
| 4 | `.github/workflows/build.yml` (POR ÚLTIMO) | 4658 | `4d511e1fbea19747ca16d5eb6f89285f7cfb1b455ff44ee53a87cb147d52770d` |

Os 9 PNGs repintados vão dentro do `gfx.zip` (mesma ordem/
contagem): darkness_f69/f70/f15/f37/f46/f57/f58/f54/f167.
Não subir `tools/` nem `renders/` (backup datado, scripts,
teste novo, pinos e folha de contato ficam locais).

## O que mudou

- **Acabamento D dentro do alfa** (canvas/máscara exatos,
  heap do Old intacto, sem atlas/textura nova): mechas do
  cabelão cacheado roxo + dobras do casaco nos meios do
  avanço (f69/f70), soco fallback (f15/f37), idle-meio
  (f46), taunt/vitória-meio só tronco (f57/f58, rosto/pernas
  rígidos de f44/f45 preservados) e cair/K.O. (f54/f167).
  Rosto limpo, mãos em garra, magrinho, uma skin, sem
  projétil roxo; aprovados f60-f65 intocados; f14/f18
  intocados (base rígida dos meios f48/f50).
- **36 subquadros religados** pra meios distintos da família
  D, só o token do frame (ticks/dx/dy/escala/inclinação/
  smear/hurt/hit idênticos): garra1/2/3 distintas 7->8,
  treva 7->8, teleporte 6->8, passo 7->8, super 7->10,
  super sequencial 7->8, soco 8->10, chute 7->8, entrada
  11->12, taunt 8->9, vitória 10->11, K.O. 6->7.
- **Correção pequena**: SMDH do .cia com o hífen do nome
  oficial ("Aquela Galera - The Fighting Game"; Mobile e
  R36S já estavam certos — defeito era só do 3DS).
- Intocados: frame data/dano/caixas/balanceamento, super
  70, save 3 slots + autosave + "Carregar jogo salvo",
  Sombra só após zerar, Terror só do Sombra, SOCD última
  apertada, PvP/replay, narrador pt-BR.

## Testes locais (sem devkitARM — CI e aparelho provam)

- Novo `tools/test_darkness_direcao_d_2026_12_21.py`: **29/29**.
- Suíte completa `tools/test_*.py`: **129/130**; única falha
  pré-existente `test_marcador_espelho.py` (pino de versão
  do R36S 2.39.0, fora do escopo 3DS).
- `tools/check_syntax.sh`: OK (gcc -fsyntax-only + stubs).
- Heap: pico malloc ~5,58 MB < 8 MB; linear estimado Old
  ~37,0 MB, margem ~2,4 MB; residente luta ~13,75 MB
  (test_orcamento_textura/test_heap_linear_v155 verdes).

## Bloqueios exatos / falta depois

1. Darkness NÃO fechou: isto é acabamento D + religação de
   meios existentes, não as ~123 poses novas (teto) da
   auditoria. Sem slot livre no atlas dele (f19/f39 já
   usados na leva anterior); poses novas de verdade exigem
   entradas/atlas novos com prova de heap (CI + Old real) e
   paridade Mobile/R36S — decisão/ordem do pai com o Guigo.
   Por isso o Batuta não começou nesta frente.
2. Subir em bloco (workflow por último), CI verde nas três
   versões, teste Old/New desinstalando o .cia antigo e
   instalando o novo (heap/áudio no Old), Darkness zerar
   ~3x conferindo antes de avisar a vez do Guigo.
3. Paridade da direção D no Mobile/R36S (versões iguais
   exceto controle) é das outras frentes; aqui só 3DS.
