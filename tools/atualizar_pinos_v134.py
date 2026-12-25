#!/usr/bin/env python3
"""Pinos de versao da suite 0.133.0 -> 0.134.0 (CPU
le a guarda por nivel) + titulo do topo do README +
strings envolvidas pelo ajuste de guarda + levas
paralelas Mobile 0.140.0 code 199 e R36S 2.16.0
(so pino, sem atropelar)."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
trocas = [
    ('#define VERSAO_JOGO \\"0.133.0\\"', '#define VERSAO_JOGO \\"0.134.0\\"'),
    ('#define VERSAO_JOGO "0.133.0"', '#define VERSAO_JOGO "0.134.0"'),
    ('> **0.133.0 ', '> **0.134.0 '),
    ('chk("README topo 0.133.0"', 'chk("README topo 0.134.0"'),
    ('chk("versao 0.133.0"', 'chk("versao 0.134.0"'),
    ('chk("README 0.133.0 no topo"', 'chk("README 0.134.0 no topo"'),
    ('(pino 0.133.0)', '(pino 0.134.0)'),
    ('"(CPU LÊ O PLACAR"', '"(CPU LÊ A GUARDA POR NÍVEL"'),
    ('"(CPU LE O PLACAR"', '"(CPU LE A GUARDA POR NIVEL"'),
    # strings envolvidas pelo ajuste de guarda
    ('"placarPressao,placarCuidado,dif,4,2,72))"',
     '"placarPressao,placarCuidado,dif,4,2,72),"'),
    ('"0,placarCuidado,difCpu,0,3,85))"',
     '"0,placarCuidado,difCpu,0,3,85),"'),
    ('"0,placarCuidado,dif,0,3,88);"',
     '"0,placarCuidado,dif,0,3,88),"'),
    ('"2*placarCuidado,dif)){"', '"2*placarCuidado+"'),
    ('"3*placarCuidado,dif)&&"', '"3*placarCuidado+"'),
    ('"6*placarCuidado,dif)){"', '"6*placarCuidado+"'),
    ('"placarPressao,placarCuidado,difCpu,3,-2,75))"',
     '"placarPressao,placarCuidado,difCpu,3,-2,75),"'),
    ('"placarPressao,placarCuidado,dif,2,1,88);"',
     '"placarPressao,placarCuidado,dif,2,1,88),"'),
    ('D.count("0.133.0 placar no kit") == 6',
     'D.count("guardaPressao:0") == 6'),
    ('"placarPressao,placarCuidado,dif,2,-2,97);"',
     '"placarPressao,placarCuidado,dif,2,-2,97),"'),
    ('"placarPressao,placarCuidado,dif,3,-2,96);"',
     '"placarPressao,placarCuidado,dif,3,-2,96),"'),
    ('"l->quem==3?2:3,l->quem==3?-1:-2,94);"',
     '"l->quem==3?2:3,l->quem==3?-1:-2,94),"'),
    ('"3*placarCuidado-3*placarPressao,dif):0);"',
     '"3*placarCuidado-3*placarPressao+"'),
    ('"placarPressao,placarCuidado,dif,2,-3,50)){"',
     '"placarPressao,placarCuidado,dif,2,-3,50),"'),
    ('"placarPressao,placarCuidado,dif,1,-2,36)){"',
     '"placarPressao,placarCuidado,dif,1,-2,36),"'),
    ('"(l->quem==3||l->quem==5)?-1:-2,72)&&"',
     '"(l->quem==3||l->quem==5)?-1:-2,72),"'),
    ('"dif,3,2,70)+"', '"dif,3,2,70),"'),
    ('D.count("2*placarPressao-2*placarCuidado,dif)&&") == 4',
     'D.count("2*placarPressao-2*placarCuidado+") == 3'),
    ('D.count("2*placarPressao-2*placarCuidado+") == 2',
     'D.count("2*placarPressao-2*placarCuidado+") == 3'),
    ('if(defendendo||encurralado||o->guarda<30){',
     'guardaPressao>=2){'),
    ('2*placarPressao-2*placarCuidado,dif)&&',
     '2*placarPressao-2*placarCuidado+'),
    ('"placarPressao-placarCuidado),dif)&&"',
     '"placarPressao-placarCuidado+"'),
    ('"3*recursoPressao+3*placarPressao,dif)+"',
     '"3*recursoPressao+3*placarPressao+"'),
    ('"4*placarCuidado,dif);"', '"4*placarCuidado+"'),
    ('"8*placarPressao+4*placarCuidado,dif):0)||"',
     '"8*placarPressao+4*placarCuidado-"'),
    ('"(canto<0?20:0)){ /* 0.127.0 encurralada:"',
     '"(canto<0?20:0)){ /* 0.134.0 foge descendo;"'),
    # entrada do README ficou longa: honestidade alem
    # dos 5000 primeiros caracteres
    ('"não desenho à mão quadro a quadro" in R[:5000]',
     '"não desenho à mão quadro a quadro" in R[:9000]'),
    ('"ainda não é a vez do Guigo testar" in R[:5000])',
     '"não é a vez do Guigo" in R[:9000])'),
    # levas paralelas: Mobile 0.140.0 code 199, R36S 2.16.0
    ('Mobile versao 0.139.0', 'Mobile versao 0.140.0'),
    ('VERSAO_JOGO = "0.139.0"', 'VERSAO_JOGO = "0.140.0"'),
    ('Mobile gradle 0.139.0 code 198', 'Mobile gradle 0.140.0 code 199'),
    ('"versionCode = 198"', '"versionCode = 199"'),
    ('versionName = "0.139.0"', 'versionName = "0.140.0"'),
    ('R36S versao 2.14.0', 'R36S versao 2.16.0'),
    ('#define VERSAO \\"2.14.0\\"', '#define VERSAO \\"2.16.0\\"'),
    ('#define VERSAO "2.14.0"', '#define VERSAO "2.16.0"'),
]
total = 0
for p in sorted((BASE / "tools").glob("test_*.py")):
    if p.name == "test_cpu_guarda_nivel.py":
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
