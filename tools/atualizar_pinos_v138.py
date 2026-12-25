#!/usr/bin/env python3
"""Pinos da suite 0.137.0 -> 0.138.0 (CPU le a
propria vida por nivel, paridade R36S v2.18.0) +
titulo do topo do README. Sem PNG novo: gfx.zip
423 e hashes intactos."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

trocas = [
    ('#define VERSAO_JOGO \\"0.137.0\\"', '#define VERSAO_JOGO \\"0.138.0\\"'),
    ('#define VERSAO_JOGO "0.137.0"', '#define VERSAO_JOGO "0.138.0"'),
    ('> **0.137.0 ', '> **0.138.0 '),
    ('chk("README topo 0.137.0"', 'chk("README topo 0.138.0"'),
    ('chk("versao 0.137.0"', 'chk("versao 0.138.0"'),
    ('chk("README 0.137.0 no topo"', 'chk("README 0.138.0 no topo"'),
    ('(pino 0.137.0)', '(pino 0.138.0)'),
    ('"(NUSCAS 3/6: DESENHO NOVO"', '"(CPU LÊ A PRÓPRIA VIDA"'),
    ('"(NUSCAS 3/6: DESENHO NOVO OPCAO D"',
     '"(CPU LE A PROPRIA VIDA POR NIVEL"'),
]

especificos = {
    # 0.138.0 vida propria envolve as cadeias da
    # guarda (strings ganham a camada cpuVidaAjusta)
    "test_cpu_guarda_nivel.py": [
        ('"dif,2,-2,70)+" in D)',
         '"dif,2,-2,70),vidaCuidado,dif,-2,70)+" in D)'),
        ('"0,guardaCuidado,difCpu,0,3,85))" in D',
         '"0,guardaCuidado,difCpu,0,3,85)," in D'),
        ('"0,guardaCuidado,dif,0,3,88);" in D',
         '"0,guardaCuidado,dif,0,3,88)," in D'),
        ('"2*guardaCuidado,dif)){" in D',
         '"2*guardaCuidado+" in D'),
        ('"6*guardaCuidado,dif)&&" in D',
         '"6*guardaCuidado+" in D'),
        ('and "6*guardaCuidado,dif)){" in D',
         'and "6*guardaCuidado+" in D'),
        ('"cpuRelogioEscala(4*guardaCuidado,dif)-" in D)',
         '"cpuRelogioEscala(4*guardaCuidado+" in D)'),
        ('"guardaPressao,guardaCuidado,difCpu,3,-2,75))"',
         '"guardaPressao,guardaCuidado,difCpu,3,-2,75),"'),
        ('"guardaPressao,guardaCuidado,dif,2,-2,88);" in D)',
         '"guardaPressao,guardaCuidado,dif,2,-2,88)," in D)'),
        ('"regime<0?-1:-2,97);" in D',
         '"regime<0?-1:-2,97)," in D'),
        ('"regime<0?-1:-2,96);" in D',
         '"regime<0?-1:-2,96)," in D'),
        ('"regime<0?-1:(l->quem==3?-1:-2),94);" in D',
         '"regime<0?-1:(l->quem==3?-1:-2),94)," in D'),
        ('"3*guardaCuidado-3*guardaPressao,dif):0);" in D)',
         '"3*guardaCuidado-3*guardaPressao+" in D)'),
        ('"guardaPressao,guardaCuidado,dif,1,-2,50)){" in D',
         '"guardaPressao,guardaCuidado,dif,1,-2,50)," in D'),
        ('"0,guardaCuidado,dif,0,-2,36)){" in D',
         '"0,guardaCuidado,dif,0,-2,36)," in D'),
        ('"2*guardaPressao-2*guardaCuidado,dif)&&" in D',
         '"2*guardaPressao-2*guardaCuidado-" in D'),
        ('D.count("-2*guardaCuidado,dif)&&") == 6',
         'D.count("-2*guardaCuidado-2*vidaCuidado,dif)&&") == 3'),
        ('"4*guardaCuidado,dif);" in D',
         '"4*guardaCuidado+" in D'),
        ('"8*guardaPressao+8*guardaCuidado,dif):0)||" in D)',
         '"8*guardaPressao+8*guardaCuidado+" in D)'),
    ],
    "test_marcador_espelho.py": [
        # leva paralela: Mobile 0.144.0 code 203
        ('Mobile versao 0.143.0', 'Mobile versao 0.144.0'),
        ('VERSAO_JOGO = "0.143.0"', 'VERSAO_JOGO = "0.144.0"'),
        ('Mobile gradle 0.143.0 code 202',
         'Mobile gradle 0.144.0 code 203'),
        ('"versionCode = 202"', '"versionCode = 203"'),
        ('versionName = "0.143.0"', 'versionName = "0.144.0"'),
        # leva paralela: R36S 2.20.0
        ('R36S versao 2.19.0', 'R36S versao 2.20.0'),
        ('#define VERSAO "2.19.0"', '#define VERSAO "2.20.0"'),
    ],
}

total = 0
for p in sorted((BASE / "tools").glob("test_*.py")):
    if p.name == "test_cpu_vida_propria.py":
        continue
    s = p.read_text()
    orig = s
    for velho, novo in trocas:
        s = s.replace(velho, novo)
    for velho, novo in especificos.get(p.name, []):
        if novo in s:
            continue
        assert velho in s, (p.name, velho[:50])
        s = s.replace(velho, novo)
    if s != orig:
        p.write_text(s)
        total += 1
        print("pinos:", p.name)
print("arquivos atualizados:", total)
