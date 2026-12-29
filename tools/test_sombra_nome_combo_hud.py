#!/usr/bin/env python3
"""Teste focado (2026-12-22): nome visivel do chefao e
SOMBRA (nunca o nome antigo) na grade/selecao e em todo
literal de tela, mantendo ID interno/save/PvP
(IDX_ASSOMBRADO=6); HUD do narrador de combo so a
partir de 3 golpes (marcos 3/5/7), sem faixa/texto de
combinacao com 2 golpes, e o painel do treino usa
contador neutro em 1-2 golpes. Nao substitui build
verde nem teste no 3DS real.

Atualizado 2026-12-26 (3 falhas eram teste obsoleto, nao
defeito): a grade limpa 0.177.0 rotula por nomeCurto[quemSel]
(nome curto por celula, "SOMBRA" no indice 6, sem sobrepor);
a ORDEM_SELECAO tem 11 (Jhonatan fora do jogavel aguardando
foto boa) com o Sombra (6) por ultimo; e o som do narrador
virou voz TTS embutida via somNarradorCombo(marco), chamada
so nos marcos 3/5/7/10/13... (local e convidado PvP). As
assercoes novas travam exatamente esse comportamento."""
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


# --- nome visivel: SOMBRA, ID interno intacto ---
chk("IDX_ASSOMBRADO continua 6 (save/PvP/replay)",
    "#define IDX_ASSOMBRADO 6" in D)
chk("ficha do chefao rotula SOMBRA / SOMBRA, O CHEFAO",
    '{"SOMBRA","Copia o Estilo de Todos","O Chefão",'
    '"SOMBRA, O CHEFÃO"' in D)
chk("grade rotula por nomeCurto[quemSel], SOMBRA no idx 6",
    '"DARKNESS","BATUTA","NUSCAS","PIU","MUSHI","ALEX",'
    in D
    and '"SOMBRA","JÃO","JHONATAN","RAFAEL","GIL","PV"};'
    in D
    and "textoM(nomeCurto[quemSel],x+29,y0+84,12," in D)
chk("Sombra por ultimo na grade de 11 (sem Jhonatan=8)",
    "0,1,2,3,4,5,7,9,10,11,6};" in D)
sem_comentario = re.sub(
    r"/\*.*?\*/",
    lambda m: "\n" * m.group(0).count("\n"), D, flags=re.S)
literais = re.findall(r'"([^"\\]*(?:\\.[^"\\]*)*)"',
                      sem_comentario)
chk("nenhum literal visivel com o nome antigo",
    not any(re.search(r"assombr", s, re.I) for s in literais))
# 2026-12-22 Guigo: nao aparece escrito o que copiou
chk("avisos visiveis usam SOMBRA (venceu/bloqueado, sem copia)",
    '"SOMBRA COPIA' not in D and '"SOMBRA VENCEU"' in D
    and '"SOMBRA BLOQUEADO' in D)

# --- HUD do narrador: so marcos 3/5/7 ---
chk("faixa do narrador so com comboHits>=3",
    "if(comboHits>=3&&comboTimer>0)" in D
    and "if(comboHits>=2&&comboTimer>0)" not in D)
chk("tier sem ramo -1 (2 golpes nao cai no texto de 5)",
    "int tierCombo=comboHits>=7?2:comboHits>=5?1:0;" in D)
chk("textos do narrador 3 entediado/5 video/7+ empolgado",
    '"combinação de %d golpes..."' in D
    and '"COMBINAÇÃO DE %d GOLPES!"' in D
    and '"COMBINAÇÃO DE %d GOLPES!!!"' in D)
chk("som do narrador so nos marcos 3/5/7+ (voz embutida)",
    "if(comboHits==3||comboHits==5||" in D
    and "(comboHits>=7&&(comboHits-7)%3==0))" in D
    and "somNarradorCombo(comboHits);" in D
    and "SOM_NARRADOR_COMBO" not in D)
chk("convidado PvP ouve so o maior marco cruzado 3/5/7+",
    "int marcoN=comboHits>=7?7+(comboHits-7)/3*3:" in D
    and "comboHits>=5?5:comboHits>=3?3:0;" in D
    and "if(marcoN>marcoA)" in D
    and "somNarradorCombo(marcoN);" in D)
chk("treino: combinacao so >=3, 1-2 contador neutro",
    "if(treinoUltimoHits>=3)snprintf" in D
    and '"Última sequência: %d golpe%s' in D)
chk("snapshot PvP do combo intacto",
    "put8(comboHits);put16(comboTimer);put8(comboDono);" in D)

# simulacao da regra do HUD (espelho do gate/tier acima)
def hud(hits):
    if hits < 3:
        return None
    tier = 2 if hits >= 7 else 1 if hits >= 5 else 0
    return {0: "entediado", 1: "video", 2: "empolgado"}[tier]


chk("simulacao: 1-2 sem HUD, 3/4, 5/6, 7+ nos tiers",
    hud(1) is None and hud(2) is None
    and hud(3) == hud(4) == "entediado"
    and hud(5) == hud(6) == "video"
    and hud(7) == hud(10) == "empolgado")

print("FALHAS:", falhas if falhas else "nenhuma")
sys.exit(1 if falhas else 0)
