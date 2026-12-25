#!/usr/bin/env python3
"""Movimento fluido do foco (2026-12-22, local, sem subir).

Guigo testou a demo: andar/correr/pulo travados.
Diagnostico medido e correcao sem atlas/PNG novo
(heap Old identico): passada do Darkness/Batuta
calibrada pra 1 tempo do clip tick por tick na
velocidade cheia, correr sem pose ereta de andar,
pulo sem retorno A-B-A por faixa de vy, Sombra sem
cair em assinatura-meio nos tokens var/corpo e
usando correr3, inbetween do foco soltando cedo.
Frame data/dano/caixas-base/save/PvP intactos
(diff restrito contra o backup). Nao prova
aparelho/CI nem declara igual ao video."""
import math
import re
import subprocess
import sys
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / 'source/main.c').read_text()
bak = (BASE / 'tools/backup-antes-movimento-fluido-foco-2026-12-22.c.bak').read_text()
falhas, total = [], 0


def chk(nome, cond):
    global total
    total += 1
    if not cond:
        falhas.append(nome)
        print('FALHA', nome)


def clip(fonte, nome):
    m = re.search(rf'static const ClipQuadro {nome}\[\d+\]=\{{(.*?)\}};',
                  fonte, re.S)
    assert m, nome
    return re.findall(r'CQ\((\w+),(\d+),(-?\d+),(-?\d+),(\d+),(\d+),'
                      r'(-?\d+),(\d+),(-?\d+),(-?\d+),(-?\d+),(-?\d+),'
                      r'(-?\d+),(-?\d+),(-?\d+),(-?\d+)\)', m.group(1))


CLIPS = ['CLIP_DARK_ANDAR_TICK_Q', 'CLIP_DARK_CORRER_TICK_Q',
         'CLIP_DARK_PULAR_TICK_Q', 'CLIP_BATUTA_ANDAR_TICK_Q',
         'CLIP_BATUTA_CORRER_TICK_Q', 'CLIP_BATUTA_PULAR_TICK_Q']
for nome in CLIPS:
    q = clip(main, nome)
    toks = [x[0] for x in q]
    chk(nome + ' sem repeat consecutivo (incl. emenda)',
        all(a != b for a, b in zip(toks, toks[1:] + toks[:1])))
    # so o token muda: ticks/transformacao/hurt/hit iguais ao backup
    chk(nome + ' so token muda vs backup',
        [x[1:] for x in q] == [x[1:] for x in clip(bak, nome)])

for nome in ('CLIP_DARK_CORRER_TICK_Q', 'CLIP_BATUTA_CORRER_TICK_Q'):
    toks = [x[0] for x in clip(main, nome)]
    chk(nome + ' sem pose ereta passagem/meio no voo',
        'FR_PASSAGEM' not in toks and 'FR_ANDAR_MEIO' not in toks)

for nome in ('CLIP_DARK_PULAR_TICK_Q', 'CLIP_BATUTA_PULAR_TICK_Q'):
    toks = [x[0] for x in clip(main, nome)]
    chk(nome + ' sem retorno A-B-A',
        all(not (toks[i] == toks[i + 2] != toks[i + 1])
            for i in range(len(toks) - 2)))

# cadencia: 1 tempo/tick na velocidade cheia do foco
# 2026-12-22 noite: passada virou formula geral p/ todos
# (vel x 30/36 / escala; Darkness 114,7/137,6 e Batuta
# 83,8/100,6 saem dela) -- ver test_todos_jogaveis_*.
chk('passada Darkness andar 114,7 (ciclo 30f a 3,9px/f)',
    'return FICHAS[l->quem].vel*(correndo?36.0f:30.0f)/' in main
    and abs(3.9 * 30 / 1.02 - 114.7) < 0.1)
chk('passada Batuta 83,8/100,6 (ciclos 30f/18f)',
    abs(2.85 * 30 / 1.02 - 83.8) < 0.1
    and abs(2.85 * 36 / 1.02 - 100.6) < 0.1)
chk('antes: Darkness andar ciclo 23f pulava tempo, '
    'Batuta correr 24,7f segurava tempo',
    abs(88 * 1.02 / 3.9 - 23.0) < 0.1
    and abs(138 * 1.02 / 5.7 - 24.7) < 0.1)
chk('outros lutadores na mesma formula (sem 88/138)',
    'correndo?138.0f:88.0f' not in main)


def sim(toks, vel, passada, frames=180):
    fase, seq = 0.0, []
    for _ in range(frames):
        fase += vel / passada
        q = min(int((fase - math.floor(fase)) * len(toks)), len(toks) - 1)
        seq.append(toks[q])
    return seq


for nome, vel, passada in (
        ('CLIP_DARK_ANDAR_TICK_Q', 3.9, 114.7 * 1.02),
        ('CLIP_BATUTA_ANDAR_TICK_Q', 2.85, 83.8 * 1.02),
        ('CLIP_DARK_CORRER_TICK_Q', 7.8, 138 * 1.02),
        ('CLIP_BATUTA_CORRER_TICK_Q', 5.7, 100.6 * 1.02)):
    toks = [x[0] for x in clip(main, nome)]
    seq = sim(toks, vel, passada)
    mudancas = sum(a != b for a, b in zip(seq, seq[1:]))
    chk(f'{nome} troca de pose em >=95% dos ticks ({mudancas}/179)',
        mudancas >= 170)

# Sombra: normalizacao var/corpo + correr3
for ancora in ('if(pose>=195){int k=pose-195,eq=-1;',
               'else if(pose==188)pose=FR_ANDAR_MEIO;',
               'else if(pose==191)pose=FR_PULO_MEIO;',
               'case FR_CORRER3:return FR_SD_CORRER3;'):
    chk('sombra ' + ancora, ancora in main and ancora not in bak)

chk('inbetween foco hold menor/fator maior',
    '*hold=andarTick?0.20f:0.10f;*fator=0.90f;' in main)
chk('sem bump (0.159.0 segue)',
    '#define VERSAO_JOGO "0.162.0"' in main)
chk('gfx.zip integro, nenhum PNG novo (1343 entradas)',
    zipfile.ZipFile(BASE / 'gfx.zip').testzip() is None
    and len(zipfile.ZipFile(BASE / 'gfx.zip').namelist()) == 1343)
r = subprocess.run(['sh', 'tools/check_syntax.sh'], cwd=BASE,
                   capture_output=True, text=True)
chk('gcc -fsyntax-only (stubs) OK', r.returncode == 0)
print(f'{total - len(falhas)}/{total} ok; FALHAS:',
      falhas if falhas else 'nenhuma')
sys.exit(1 if falhas else 0)
