#!/usr/bin/env python3
"""Pinos de versao da suite 0.132.0 -> 0.133.0 (CPU
le o placar) + titulo do topo do README + strings
envolvidas pelo ajuste de placar + Mobile paralelo
0.139.0 code 198 (leva paralela, so pino)."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
trocas = [
    ('#define VERSAO_JOGO \\"0.132.0\\"', '#define VERSAO_JOGO \\"0.133.0\\"'),
    ('#define VERSAO_JOGO "0.132.0"', '#define VERSAO_JOGO "0.133.0"'),
    ('> **0.132.0 ', '> **0.133.0 '),
    ('chk("README topo 0.132.0"', 'chk("README topo 0.133.0"'),
    ('chk("versao 0.132.0"', 'chk("versao 0.133.0"'),
    ('chk("README 0.132.0 no topo"', 'chk("README 0.133.0 no topo"'),
    ('(pino 0.132.0)', '(pino 0.133.0)'),
    ('"(CPU LÊ O RECURSO PRÓPRIO"', '"(CPU LÊ O PLACAR"'),
    ('"(CPU LE O RECURSO PROPRIO"', '"(CPU LE O PLACAR"'),
    # economia do recurso ganhou variavel eco (placar)
    ('"return l->energia-custo<SUPER_CUSTO?2:0;"',
     '"eco=l->energia-custo<SUPER_CUSTO?2:0;"'),
    ('"if(l->maxTimer>0)return 0;"',
     '"else if(l->maxTimer>0)return 0;"'),
    ('"return custo>=MAX_CUSTO?2:1;"',
     '"eco=custo>=MAX_CUSTO?2:1;"'),
    # harness do recurso: economia agora le o placar;
    # stub neutro (0-0) mantem os numeros da 0.132.0
    ('+ trecho("static int cpuRecursoPressao(int idx){",',
     '+ "__attribute__((unused)) static int "\n'
     '    "cpuPlacarPressao(int idx)"\n'
     '    "{(void)idx;return 0;}\\n"\n'
     '    "__attribute__((unused)) static int "\n'
     '    "cpuPlacarCuidado(int idx)"\n'
     '    "{(void)idx;return 0;}\\n"\n'
     '    + trecho("static int cpuRecursoPressao(int idx){",'),
    # defesa/perfeita/esquiva ganharam o cuidado do placar
    ('"0,tonturaCuidado,dif,0,3,88); "',
     '"0,tonturaCuidado,dif,0,3,88),"'),
    ('"cpuRelogioEscala(2*tonturaCuidado,dif)){"',
     '"cpuRelogioEscala(2*tonturaCuidado+"'),
    ('"cpuRelogioEscala(6*tonturaCuidado,dif)&&"',
     '"cpuRelogioEscala(6*tonturaCuidado+"'),
    ('"cpuRelogioEscala(8*tonturaCuidado,dif)){"',
     '"cpuRelogioEscala(8*tonturaCuidado+"'),
    # strings envolvidas pelo ajuste de placar
    ('"recursoPressao,0,difCpu,3,0,75))"',
     '"recursoPressao,0,difCpu,3,0,75),"'),
    ('"recursoPressao,0,dif,3,0,72))"',
     '"recursoPressao,0,dif,3,0,72),"'),
    ('D.count("0.132.0 recurso proprio") == 7',
     'D.count("0.133.0 placar no kit") == 6'),
    ('"recursoPressao,0,dif,2,0,97);"',
     '"recursoPressao,0,dif,2,0,97),"'),
    ('"recursoPressao,0,dif,3,0,96);"',
     '"recursoPressao,0,dif,3,0,96),"'),
    ('"recursoPressao,0,dif,l->quem==3?2:3,0,94);"',
     '"recursoPressao,0,dif,l->quem==3?2:3,0,94),"'),
    ('"3*tonturaPressao-3*recursoPressao,dif):0);"',
     '"3*tonturaPressao-3*recursoPressao+"'),
    ('"recursoPressao,0,dif,2,0,50)){"',
     '"recursoPressao,0,dif,2,0,50),"'),
    ('"(l->quem==3||l->quem==5)?1:2,0,72)&&"',
     '"(l->quem==3||l->quem==5)?1:2,0,72),"'),
    ('"dif,3,-6,70)+"', '"dif,3,-6,70),"'),
    ('"2*cpuRecursoEconomia(idx,25),dif)&&"',
     '"2*cpuRecursoEconomia(idx,25),dif)+"'),
    ('D.count("2*cpuRecursoEconomia(idx,20),dif)&&") == 3',
     'D.count("2*cpuRecursoEconomia(idx,20),dif)+") == 2'),
    ('"cpuRecursoEconomia(idx,20)),dif)&&"',
     '"cpuRecursoEconomia(idx,20)+"'),
    ('"2*tonturaCuidado+2*recursoPressao,dif)&&"',
     '"2*tonturaCuidado+2*recursoPressao+"'),
    ('"cpuRelogioEscala(2*recursoPressao,dif)&&"',
     '"cpuRelogioEscala(2*recursoPressao+"'),
    ('"r<80-cpuRelogioEscala(2*recursoPressao,dif)&&"',
     '"r<80-cpuRelogioEscala(2*recursoPressao+"'),
    ('"l->maxTimer==0&& /* 0.132.0 nao provoca no MAX */"',
     '"l->maxTimer==0&&placarPressao==0&&"'),
    ('"3*recursoPressao,dif)+"',
     '"3*recursoPressao+3*placarPressao,dif)+"'),
    ('"tonturaCuidado+\\n        recursoPressao,dif)&&"',
     '"recursoPressao+placarPressao+"'),
    ('"8*tonturaPressao-8*recursoPressao,dif):0)||"',
     '"8*tonturaPressao-8*recursoPressao-"'),
    ('D.count("2*tonturaCuidado+") == 4',
     'D.count("2*tonturaCuidado+") == 5'),
    ('2*tonturaCuidado+2*recursoPressao,dif)&&',
     '2*tonturaCuidado+2*recursoPressao+'),
    # levas paralelas: Mobile 0.139.0 code 198
    ('Mobile versao 0.138.0', 'Mobile versao 0.139.0'),
    ('VERSAO_JOGO = "0.138.0"', 'VERSAO_JOGO = "0.139.0"'),
    ('Mobile gradle 0.138.0 code 197',
     'Mobile gradle 0.139.0 code 198'),
    ('"versionCode = 197"', '"versionCode = 198"'),
    ('versionName = "0.138.0"', 'versionName = "0.139.0"'),
]
total = 0
for p in sorted((BASE / "tools").glob("test_*.py")):
    if p.name == "test_cpu_placar.py":
        continue
    s = p.read_text()
    orig = s
    for velho, novo in trocas:
        if "cpuPlacarPressao(int idx)" in novo and \
                "cpuPlacarPressao(int idx)" in s:
            continue  # stub ja inserido: idempotente
        s = s.replace(velho, novo)
    if s != orig:
        p.write_text(s)
        total += 1
        print("pinos:", p.name)
print("arquivos atualizados:", total)
