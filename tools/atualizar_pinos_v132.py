#!/usr/bin/env python3
"""Pinos de versao da suite 0.131.0 -> 0.132.0 (CPU
le o recurso proprio) + titulo do topo do README."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
trocas = [
    ('#define VERSAO_JOGO \\"0.131.0\\"', '#define VERSAO_JOGO \\"0.132.0\\"'),
    ('#define VERSAO_JOGO "0.131.0"', '#define VERSAO_JOGO "0.132.0"'),
    ('> **0.131.0 ', '> **0.132.0 '),
    ('chk("README topo 0.131.0"', 'chk("README topo 0.132.0"'),
    ('chk("versao 0.131.0"', 'chk("versao 0.132.0"'),
    ('chk("README 0.131.0 no topo"', 'chk("README 0.132.0 no topo"'),
    ('(pino 0.131.0)', '(pino 0.132.0)'),
    ('"(CPU LÊ A TONTURA"', '"(CPU LÊ O RECURSO PRÓPRIO"'),
    ('"(CPU LE A TONTURA"', '"(CPU LE O RECURSO PROPRIO"'),
    # strings envolvidas pelo ajuste de recurso
    ('"tonturaCuidado,difCpu,3,-2,80);"',
     '"tonturaCuidado,difCpu,3,-2,80);"'),
    ('"tonturaCuidado,difCpu,4,-2,72);"',
     '"tonturaCuidado,difCpu,4,-2,72);"'),
    ('"tonturaPressao,tonturaCuidado,difCpu,3,-3,75))"',
     '"tonturaPressao,tonturaCuidado,difCpu,3,-3,75),"'),
    ('"0,tonturaCuidado,difCpu,0,3,85))"',
     '"0,tonturaCuidado,difCpu,0,3,85),0,"'),
    ('"tonturaPressao,tonturaCuidado,dif,2,-2,97);"',
     '"tonturaPressao,tonturaCuidado,dif,2,-2,97),"'),
    ('"tonturaPressao,tonturaCuidado,dif,3,-3,96);"',
     '"tonturaPressao,tonturaCuidado,dif,3,-3,96),"'),
    ('"l->quem==3?2:4,l->quem==3?-2:-4,94);"',
     '"l->quem==3?2:4,l->quem==3?-2:-4,94),"'),
    ('"canto>0?0:tonturaCuidado,dif,\\n     -4,5,26);"',
     '"canto>0?0:tonturaCuidado,dif,\\n     -4,5,26),"'),
    ('"tonturaPressao,tonturaCuidado,dif,4,-4,70)+"',
     '"tonturaPressao,tonturaCuidado,dif,4,-4,70),"'),
    ('"cpuRelogioEscala(2*tonturaPressao-\\n"',
     '"cpuRelogioEscala(2*tonturaPressao-\\n"'),
    ('"cpuRelogioEscala(3*tonturaPressao,dif)+"',
     '"cpuRelogioEscala(3*tonturaPressao+"'),
    ('"cpuRelogioEscala(tonturaCuidado,dif)&&"',
     '"cpuRelogioEscala(tonturaCuidado+"'),
    ('"8*ameacaRespeito+8*tonturaCuidado-"',
     '"8*ameacaRespeito+8*tonturaCuidado-"'),
    ('"        2*tonturaCuidado,dif)&&"',
     '"        2*tonturaCuidado+2*recursoPressao,dif)&&"'),
    ('D.count("cpuRelogioEscala(2*tonturaCuidado,dif)&&")\n    == 4)',
     'D.count("2*tonturaCuidado+") == 4)'),
    # levas paralelas: Mobile 0.138.0 code 197, R36S 2.14.0
    ('Mobile versao 0.137.0', 'Mobile versao 0.138.0'),
    ('VERSAO_JOGO = "0.137.0"', 'VERSAO_JOGO = "0.138.0"'),
    ('Mobile gradle 0.137.0 code 196',
     'Mobile gradle 0.138.0 code 197'),
    ('"versionCode = 196"', '"versionCode = 197"'),
    ('versionName = "0.137.0"', 'versionName = "0.138.0"'),
    ('R36S versao 2.13.0', 'R36S versao 2.14.0'),
    ('#define VERSAO "2.13.0"', '#define VERSAO "2.14.0"'),
]
total = 0
for p in sorted((BASE / "tools").glob("test_*.py")):
    if p.name == "test_cpu_recurso.py":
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
