#!/usr/bin/env python3
"""Pinos da suite 0.139.0 -> 0.140.0 (CPU le a
vida do oponente por nivel) + titulo do topo do
README. Referencias historicas a 0.139.0 (Alex
D) ficam; gfx.zip segue 436 (nenhum PNG novo)."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

trocas = [
    ('#define VERSAO_JOGO \\"0.139.0\\"', '#define VERSAO_JOGO \\"0.140.0\\"'),
    ('#define VERSAO_JOGO "0.139.0"', '#define VERSAO_JOGO "0.140.0"'),
    ('> **0.139.0 ', '> **0.140.0 '),
    ('chk("README topo 0.139.0"', 'chk("README topo 0.140.0"'),
    ('chk("versao 0.139.0"', 'chk("versao 0.140.0"'),
    ('chk("README 0.139.0 no topo"', 'chk("README 0.140.0 no topo"'),
    ('(pino 0.139.0)', '(pino 0.140.0)'),
    ('"(ALEX 4/6: DESENHO NOVO"', '"(CPU LÊ A VIDA DO OPONENTE"'),
    # strings envolvidas pela leitura do oponente
    ('"vidaNivel,dif,3,72))" in D',
     '"vidaNivel,dif,3,72),1,dif," in D) # 0.140.0 gasto'),
    ('D.count("vidaNivel,dif,2,90))") == 6',
     'D.count("vidaNivel,dif,2,90),vidaOpFecha") == 6'),
    ('"canto>0?0:vidaCuidado,dif,3,24);" in D',
     '"canto>0?0:vidaCuidado,dif,3,24)," in D'),
    ('"canto>0?0:vidaCuidado,dif,3,26);" in D',
     '"canto>0?0:vidaCuidado,dif,3,26)," in D'),
    ('"vidaNivel==0&& /* 0.138.0 nem morrendo */" in D',
     '"vidaNivel==0&&vidaOpNivel==0&&" in D'),
    ('"vidaCuidado,difCpu,leituraP==4?2:-1,70)){" in D',
     '"vidaCuidado,difCpu,leituraP==4?2:-1,70)," in D'),
    ('"dif,2,-2,70),vidaCuidado,dif,-2,70)+" in D',
     '"dif,2,-2,70),vidaCuidado,dif,-2,70)," in D'),
    ('D.count("-2*guardaCuidado-2*vidaCuidado,dif)&&") == 3',
     'D.count("-2*guardaCuidado-2*vidaCuidado+") == 3'),
]

mudados = 0
for teste in sorted((BASE / "tools").glob("test_*.py")):
    if teste.name == "test_cpu_vida_oponente.py":
        continue
    texto = teste.read_text()
    novo = texto
    for velho, substituto in trocas:
        novo = novo.replace(velho, substituto)
    if novo != texto:
        teste.write_text(novo)
        mudados += 1
print(f"pinos 0.140.0 em {mudados} testes")
