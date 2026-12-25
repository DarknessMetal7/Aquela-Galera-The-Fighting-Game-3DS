#!/usr/bin/env python3
"""Pinos de versao da suite 0.130.0 -> 0.131.0 (CPU
le a tontura) + strings que a leva mudou de proposito
(kits/defesa/neutro envolvidos pelo ajuste)."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
trocas = [
    ('#define VERSAO_JOGO \\"0.130.0\\"', '#define VERSAO_JOGO \\"0.131.0\\"'),
    ('#define VERSAO_JOGO "0.130.0"', '#define VERSAO_JOGO "0.131.0"'),
    ('> **0.130.0 ', '> **0.131.0 '),
    ('chk("README topo 0.130.0"', 'chk("README topo 0.131.0"'),
    ('chk("versao 0.130.0"', 'chk("versao 0.131.0"'),
    ('chk("README 0.130.0 no topo"', 'chk("README 0.131.0 no topo"'),
    ('(pino 0.130.0)', '(pino 0.131.0)'),
    # titulo do topo do README da leva anterior
    ('"(CPU LÊ A AMEAÇA"', '"(CPU LÊ A TONTURA"'),
    ('"(CPU LE A AMEACA"', '"(CPU LE A TONTURA"'),
    # strings envolvidas pelo ajuste de tontura
    ('"ameacaRespeito,difCpu,-3,75))"',
     '"ameacaRespeito,difCpu,-3,75),"'),
    ('"ameacaCpu,dif,3,88);"', '"ameacaCpu,dif,3,88),"'),
    ('"ameacaRespeito,dif,regime<0?-1:-2,97);"',
     '"ameacaRespeito,dif,regime<0?-1:-2,97),"'),
    ('"ameacaRespeito,dif,regime<0?-1:-3,96);"',
     '"ameacaRespeito,dif,regime<0?-1:-3,96),"'),
    ('"canto>0?0:ameacaRespeito,dif,regime<0?2:5,26);"',
     '"canto>0?0:ameacaRespeito,dif,regime<0?2:5,26),"'),
    ('"cpuRelogioEscala(4*ameacaRespeito,dif):0);"',
     '"cpuRelogioEscala(4*ameacaRespeito,dif)+"'),
    ('"ameacaRespeito,dif,-4,50)"',
     '"ameacaRespeito,dif,-4,50),"'),
    ('"ameacaRespeito,dif,-4,36)"',
     '"ameacaRespeito,dif,-4,36),"'),
    ('"cpuRelogioEscala(4*ameacaRespeito,dif);"',
     '"cpuRelogioEscala(4*ameacaRespeito,dif)-"'),
    ('"cpuRelogioEscala(ameacaRespeito,dif)&&"',
     '"cpuRelogioEscala(ameacaRespeito,dif)-"'),
    ('"8*ameacaRespeito,dif):0)||"',
     '"8*ameacaRespeito+8*tonturaCuidado-"'),
    # levas paralelas: Mobile 0.137.0 code 196,
    # R36S 2.13.0 (so o pino do marcador espelho)
    ('"regime<0?(l->quem==3?0:-1):(l->quem==3?-1:-3),94);"',
     '"regime<0?(l->quem==3?0:-1):(l->quem==3?-1:-3),94),"'),
    ('"(l->quem==3||l->quem==5)?-2:-4,72)"',
     '"(l->quem==3||l->quem==5)?-2:-4,72),"'),
    ('"ameacaRespeito,dif,-4,70)+"',
     '"ameacaRespeito,dif,-4,70),"'),
    ('"int chAa=cpuRelogioAjusta(chAA[dif],regime,dif,"',
     '"cpuRelogioAjusta(chAA[dif],regime,dif,7,-5,88),"'),
    ('Mobile versao 0.136.0', 'Mobile versao 0.137.0'),
    ('VERSAO_JOGO = "0.136.0"', 'VERSAO_JOGO = "0.137.0"'),
    ('Mobile gradle 0.136.0 code 195',
     'Mobile gradle 0.137.0 code 196'),
    ('"versionCode = 195"', '"versionCode = 196"'),
    ('versionName = "0.136.0"', 'versionName = "0.137.0"'),
    ('R36S versao 2.12.0', 'R36S versao 2.13.0'),
    ('#define VERSAO "2.12.0"', '#define VERSAO "2.13.0"'),
]
total = 0
for p in sorted((BASE / "tools").glob("test_*.py")):
    if p.name == "test_cpu_tontura.py":
        continue
    s = p.read_text()
    orig = s
    for velho, novo in trocas:
        s = s.replace(velho, novo)
    if s != orig:
        p.write_text(s)
        total += 1
        print("pinos:", p.name)
print("arquivos atualizados:", total)
