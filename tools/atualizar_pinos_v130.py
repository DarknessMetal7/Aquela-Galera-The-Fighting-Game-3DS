#!/usr/bin/env python3
"""Pinos de versao da suite 0.129.0 -> 0.130.0 (CPU
le a ameaca) + strings que a leva mudou de proposito
(fatia unico/teleporte encolhe com a ameaca)."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
trocas = [
    ('#define VERSAO_JOGO \\"0.129.0\\"', '#define VERSAO_JOGO \\"0.130.0\\"'),
    ('#define VERSAO_JOGO "0.129.0"', '#define VERSAO_JOGO "0.130.0"'),
    ('> **0.129.0 ', '> **0.130.0 '),
    ('chk("README topo 0.129.0"', 'chk("README topo 0.130.0"'),
    ('chk("versao 0.129.0"', 'chk("versao 0.130.0"'),
    ('chk("README 0.129.0 no topo"', 'chk("README 0.130.0 no topo"'),
    ('(pino 0.129.0)', '(pino 0.130.0)'),
    # fatias que encolhem com a ameaca (0.130.0)
    ('"r<92-(canto>0?cpuRelogioEscala(6,dif):0)&&"',
     '"r<92-(canto>0?cpuRelogioEscala(6,dif):0)-\\n"'),
    ('"r<82-(canto>0?cpuRelogioEscala(6,dif):0)&&"',
     '"r<82-(canto>0?cpuRelogioEscala(6,dif):0)-\\n"'),
    ('"r<77-(canto>0?cpuRelogioEscala(4,dif):0)&&"',
     '"r<77-(canto>0?cpuRelogioEscala(4,dif):0)-\\n"'),
    ('"       r<77-(canto>0?cpuRelogioEscala(4,dif):0)&&"',
     '"       r<77-(canto>0?cpuRelogioEscala(4,dif):0)-\\n"'),
    # nota: o agarrao do Batuta (r<80) so aparece na
    # assercao historica "antes" do castigo/oki: nao mexer
    # titulo do topo do README da leva anterior
    ('"(ESTADO DA LUTA NÃO VAZA"', '"(CPU LÊ A AMEAÇA"'),
    # strings envolvidas pelo ajuste de ameaca
    ('"regime,dif,-18,6,97),canto,dif,4,2,97);"',
     '"regime,dif,-18,6,97),canto,dif,4,2,97),"'),
    ('"regime,dif,-14,10,95),canto,dif,6,4,96);"',
     '"regime,dif,-14,10,95),canto,dif,6,4,96),"'),
    ('"regime,dif,8,-6,24),canto,dif,-6,-4,24);"',
     '"regime,dif,8,-6,24),canto,dif,-6,-4,24),"'),
    ('"regime,dif,-16,12,92),canto,dif,8,4,94);"',
     '"regime,dif,-16,12,92),canto,dif,8,4,94),"'),
    ('"regime,dif,8,-8,26),canto,dif,-10,-6,26);"',
     '"regime,dif,8,-8,26),canto,dif,-10,-6,26),"'),
    ('"canto<0?-cpuRelogioEscala(4,dif):0)&&"',
     '"canto<0?-cpuRelogioEscala(4,dif):0)+"'),
    ('"regime,dif,-8,10,45),canto,dif,-12,8,50)){"',
     '"regime,dif,-8,10,45),canto,dif,-12,8,50),"'),
    ('"canto,difCpu,10,0,75))"',
     '"canto,difCpu,10,0,75),"'),
    ('"chance=cpuRelogioAjusta(chance,regime,dif,5,-3,88);"',
     '"cpuRelogioAjusta(chance,regime,dif,5,-3,88),"'),
    ('"int recuaLonge=canto>0?0:(regime>0&&"',
     '"int recuaLonge=canto>0?0:(l->x>70&&"'),
    ('"l->quem==1?8:-10,12,72))&&"',
     '"l->quem==1?8:-10,12,72)),"'),
]
total = 0
for p in sorted((BASE / "tools").glob("test_*.py")):
    if p.name == "test_cpu_ameaca.py":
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
