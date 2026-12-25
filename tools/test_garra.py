#!/usr/bin/env python3
"""Confere a matematica das Garras das Trevas 0.23.0 nas
tabelas reais do main.c: totais distintos (convidado do PvP
deriva a etapa), emenda imediata liga no hitstun, defesa
imediata e blockstring, emenda tardia pode cair (janela),
dano total com escala de combo e hitbox da mao por etapa."""
import re
from pathlib import Path

src = (Path(__file__).resolve().parent.parent /
       "source" / "main.c").read_text()

m = re.search(r"static const GarraEtapa GARRA\[3\]=\{(.*?)\};",
              src, re.S)
assert m, "tabela GARRA nao achada"
etapas = []
for linha in m.group(1).splitlines():
    nums = re.findall(r"-?\d+\.?\d*", linha.split("/*")[0])
    if len(nums) >= 10:
        etapas.append([float(x) for x in nums[:10]])
assert len(etapas) == 3, etapas
# startup,active,recovery,hitstun,blockstun,push,dano,vel,dirMov,alcance
totais = [int(e[0] + e[1] + e[2]) for e in etapas]
assert totais == [18, 20, 26], totais
assert len(set(totais)) == 3
# soco normal do Darkness total 15: nao confunde com a garra
assert 15 not in totais

for i in range(2):
    atual, prox = etapas[i], etapas[i + 1]
    # emenda imediata (buffer): proximo startup cabe no hitstun
    assert prox[0] < atual[3], (i, "nao liga no combo")
    # defesa imediata: sem buraco (blockstring), mas a
    # recovery da etapa 3 e punivel se defender o gancho
    assert prox[0] < atual[4], (i, "buraco na defesa")
    # emenda no ultimo frame da janela pode cair: janela
    # premia apertar cedo, nao e combo automatico tardio
    ultimo_cancel = totais[i] - 2
    acerto_cedo = atual[0]  # acertou no 1o frame ativo
    assert ultimo_cancel + prox[0] > acerto_cedo + atual[3] - 6

# dano: 6+6+9 com escala 100/90/80 do combo = 6+5+7
dano = sum(int(e[6] * p / 100)
           for e, p in zip(etapas, (100, 90, 80)))
assert dano == 18, dano
# custo unico de 20 na primeira etapa (emenda sem custo)
assert "emendaGarra" in src and "l->energia-=20" in src
# hitbox da mao por etapa, gancho mais alto que o rasgo
m2 = re.search(r"GARRA_HIT\[3\]=\{(.*?)\};", src, re.S)
caixas = [[int(x) for x in re.findall(r"-?\d+", c)]
          for c in re.findall(r"\{([\d,]+)\}", m2.group(1))]
assert caixas == [[18, 56, 78, 108], [16, 54, 66, 102],
                  [14, 50, 58, 124]], caixas
assert caixas[2][3] > caixas[0][3] > caixas[1][3]
# expressao SO no sprite sutil: nenhum overlay por codigo
# sobre o rosto (rabisco removido); suor do Piu preservado
assert "desenharExpressaoM" not in src
assert "expressaoAtual" not in src and "EXPR_" not in src
assert "BOCA ORIGINAL" in src
assert "CORA(125,211,252,225)" in src  # gotas de suor do Piu
print("test_garra: OK totais", totais, "dano combo", dano)
