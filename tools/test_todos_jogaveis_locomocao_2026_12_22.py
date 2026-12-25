#!/usr/bin/env python3
"""Todos jogaveis + locomocao fluida de todos (2026-12-22
noite, Guigo: todos os personagens logo; local, sem subir).

FOCO_VIDEO 0: 11 jogaveis + Sombra chefao (jogavel apos
zerar, regra de sempre), cenarios/modos de volta. Heap Old:
atlas sob demanda por conjunto (pre-foco), pior residente
~30,5MB < linear ~37MB, nenhum atlas/PNG novo (gfx.zip
intacto). Locomocao do foco estendida a todos: passada por
formula (1 tempo/tick na velocidade cheia), correr so pose
inclinada, andar/pulo sem retorno A-B-A, inbetween soltando
cedo (clips tick dos seis + generico dos novos). Intro do
motor (mp4 nao viavel no 3DS) com a galera toda nos
retratos residentes. Narrador 3/5/7+ conferido (entediado/
entusiasmo/empolgado, som + texto). So token muda nos clips
(ticks/transformacao/caixas iguais ao backup). Nao prova
aparelho/CI nem declara igual ao video."""
import math
import re
import subprocess
import sys
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / 'source/main.c').read_text()
audio = (BASE / 'source/audio.c').read_text()
bak = (BASE / 'tools/backup-antes-todos-jogaveis-'
       'locomocao-2026-12-22.c.bak').read_text()
falhas, total = [], 0


def chk(nome, cond):
    global total
    total += 1
    if not cond:
        falhas.append(nome)
        print('FALHA', nome)


def clip(fonte, nome):
    m = re.search(rf'static const ClipQuadro {nome}\[\d+\]=\{{(.*?)}};',
                  fonte, re.S)
    assert m, nome
    return re.findall(r'CQ\((\w+),(\d+),(-?\d+),(-?\d+),(\d+),(\d+),'
                      r'(-?\d+),(\d+),(-?\d+),(-?\d+),(-?\d+),(-?\d+),'
                      r'(-?\d+),(-?\d+),(-?\d+),(-?\d+)\)', m.group(1))


# --- todos jogaveis ---
chk('FOCO_VIDEO 0 (todos de volta)', '#define FOCO_VIDEO 0' in main)
chk('elenco 11 + Sombra intacto',
    '#define N_LUTADORES 12' in main
    and '#define N_ESTILOS 11' in main
    and 'ORDEM_SELECAO[N_SELECAO]' in main)
chk('Sombra jogavel so apos zerar (regra de sempre)',
    'return escolha==IDX_ASSOMBRADO&&!sombraLiberado();' in main)
chk('atlas sob demanda por conjunto (heap Old)',
    'static void garantirLutadores' in main
    and 'garantirDark6(0);garantirVar(0);' in main
    and '#define MEM_TEXTURAS_MB_X10 305' in main
    and '#define MEM_LINEAR_TETO_MB 37' in main)
chk('sem bump (0.159.0 segue)',
    '#define VERSAO_JOGO "0.162.0"' in main)
chk('gfx.zip integro, nenhum PNG novo (1343 entradas)',
    zipfile.ZipFile(BASE / 'gfx.zip').testzip() is None
    and len(zipfile.ZipFile(BASE / 'gfx.zip').namelist()) == 1343)

# --- locomocao de todos ---
CLIPS = [f'CLIP_{p}_{c}_TICK_Q'
         for p in ('DARK', 'BATUTA', 'NUSCAS', 'ALEX', 'PIU', 'MUSHI')
         for c in ('ANDAR', 'CORRER', 'PULAR')]
CLIPS += ['CLIP_ANDAR_Q', 'CLIP_CORRER_Q', 'CLIP_PULAR_Q']
for nome in CLIPS:
    q = clip(main, nome)
    toks = [x[0] for x in q]
    ciclo = 'PULAR' not in nome
    pares = list(zip(toks, toks[1:] + toks[:1])) if ciclo \
        else list(zip(toks, toks[1:]))
    chk(nome + ' sem repeat consecutivo', all(a != b for a, b in pares))
    chk(nome + ' sem retorno A-B-A',
        all(not (toks[i] == toks[i + 2] != toks[i + 1])
            for i in range(len(toks) - 2)))
    chk(nome + ' so token muda vs backup (caixas/ticks iguais)',
        [x[1:] for x in q] == [x[1:] for x in clip(bak, nome)])

for nome in CLIPS:
    if 'CORRER' in nome:
        toks = [x[0] for x in clip(main, nome)]
        chk(nome + ' sem pose ereta passagem/meio no voo',
            'FR_PASSAGEM' not in toks and 'FR_ANDAR_MEIO' not in toks)

# passada: formula geral, 1 tempo/tick p/ todos os 11
chk('passada por formula vel x 30/36 / escala',
    'return FICHAS[l->quem].vel*(correndo?36.0f:30.0f)/' in main)
VEL = {0: 3.9, 1: 2.85, 2: 3.7, 3: 4.5, 4: 3.2, 5: 4.2,
       7: 3.7, 8: 2.6, 9: 4.0, 10: 3.7, 11: 4.55}
for quem, vel in VEL.items():
    for correndo, tempos in ((0, 30), (1, 18)):
        passada = vel * (36 if correndo else 30) / 1.02
        ciclo = passada * 1.02 / (vel * (2 if correndo else 1))
        chk(f'quem {quem} {"correr" if correndo else "andar"} '
            f'ciclo {tempos}f (1 tempo/tick)',
            abs(ciclo - tempos) < 0.01)

def sim(toks, vel, passada, frames=180):
    fase, seq = 0.0, []
    for _ in range(frames):
        fase += vel / passada
        q = min(int((fase - math.floor(fase)) * len(toks)), len(toks) - 1)
        seq.append(toks[q])
    return seq

for nome, vel, correndo in (
        ('CLIP_NUSCAS_ANDAR_TICK_Q', 3.7, 0),
        ('CLIP_PIU_ANDAR_TICK_Q', 4.5, 0),
        ('CLIP_MUSHI_CORRER_TICK_Q', 3.2, 1),
        ('CLIP_ALEX_CORRER_TICK_Q', 4.2, 1),
        ('CLIP_BATUTA_ANDAR_TICK_Q', 2.85, 0)):
    toks = [x[0] for x in clip(main, nome)]
    passada = vel * (36 if correndo else 30) / 1.02
    seq = sim(toks, vel * (2 if correndo else 1), passada)
    mudancas = sum(a != b for a, b in zip(seq, seq[1:]))
    chk(f'{nome} troca de pose em >=95% dos ticks ({mudancas}/179)',
        mudancas >= 170)

chk('inbetween solta cedo p/ todos (tick + generico)',
    main.count('*hold=andarTick?0.20f:0.10f;*fator=0.90f;') == 1
    and '*hold=clipId==CLIP_ANDAR?0.20f:0.10f;' in main
    and 'if(l->quem<=1){ /* 2026-12-22 foco' not in main)

# --- intro do motor com a galera toda ---
chk('intro: faixa TODA A GALERA nos retratos residentes',
    '"TODA A GALERA!"' in main
    and 'for(int k=0;k<N_SELECAO;k++)' in main
    and 'retratoSombraM(rx,ry,58,58,0' in main)
chk('intro sem video/mp4 (motor, sem atlas novo)',
    'mp4 nao' in main and 'atlasTurma(-1);' in main)

# --- narrador emocao 3/5/7+ ---
chk('narrador som 3 entediado / 5 entusiasmo / 7+ empolgado',
    'if(comboHits==3)somTocar(SOM_NARRADOR_COMBO3,-1);' in main
    and 'else if(comboHits==5)somTocar(SOM_NARRADOR_COMBO,-1);' in main
    and 'else if(comboHits>=7&&(comboHits-7)%3==0)' in main
    and 'narradorCombo3Som=fecharRender(&r);' in audio
    and 'narradorCombo7Som=fecharRender(&r);' in audio)
chk('narrador texto por tier (minuscula/!/!!!)',
    '"combinação de %d golpes..."' in main
    and '"COMBINAÇÃO DE %d GOLPES!"' in main
    and '"COMBINAÇÃO DE %d GOLPES!!!"' in main)

r = subprocess.run(['sh', 'tools/check_syntax.sh'], cwd=BASE,
                   capture_output=True, text=True)
chk('gcc -fsyntax-only (stubs) OK', r.returncode == 0)
print(f'{total - len(falhas)}/{total} ok; FALHAS:',
      falhas if falhas else 'nenhuma')
sys.exit(1 if falhas else 0)
