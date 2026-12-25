#!/usr/bin/env python3
"""Paridade da tontura + clip do tonto 0.56.0 (3DS, leva 19:04).

Canonico nas 3 versoes: mash CPU 18/12/8/8f com primeiro
aperto imediato (acorda 116/112/104f); armadura do Batuta
enche pelo dano aplicado sem contra-ataque. CLIP_TONTO:
12 tempos (0.59.0, f59 tonto-meio), ciclo 36 ticks, sem hitbox.
"""
import pathlib, re, sys

BASE = pathlib.Path(__file__).resolve().parent.parent
main = (BASE / 'source/main.c').read_text()
falhas = []

def confere(nome, cond, detalhe=''):
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)

confere('versao 0.64.0', '#define VERSAO_JOGO "0.162.0"' in main)
confere('mash canonico 18/12/8 no update',
        '(optDificuldade==0?18:optDificuldade==1?12:8)' in main)
confere('primeiro aperto imediato (cd=1 no disparo)',
        'l->tonturaMashCd=1;' in main)
confere('sem resto 14/9/6', '?14:optDificuldade==1?9:6' not in main)
confere('armadura enche pelo aplicado sem contra',
        'aplicarTontura(idx,metade,0,altura)' in main)

ini = main.index('static const ClipQuadro CLIP_TONTO_Q[12]')
fim = main.index('};', ini)
trecho = main[ini:fim]
quadros = re.findall(r'CQ\((FR_\w+),(\d+),', trecho)
confere('CLIP_TONTO 12 tempos', len(quadros) == 12, str(quadros))
confere('frames do balanco com f59/f52/f46',
        [f for f, _ in quadros] == ['FR_HIT2',
        'FR_TONTO_MEIO', 'FR_APANHAR_FUNDO', 'FR_APANHAR_MEIO',  # 0.151.0
        'FR_IDLE3', 'FR_IDLE_MEIO', 'FR_IDLE2',
        'FR_IDLE_MEIO', 'FR_IDLE3', 'FR_APANHAR_MEIO',
        'FR_APANHAR_FUNDO', 'FR_TONTO_MEIO'])
confere('holds somam 36 ticks',
        [int(t) for _, t in quadros] ==
        [4, 3, 3, 3, 3, 2, 4, 2, 3, 3, 3, 3])
confere('sem hitbox (SEM_HIT em todos)',
        trecho.count(',0,0,0,0)') == 12)
confere('clip registrado loop', '{"tonto",CLIP_TONTO_Q,12,1}' in main)
confere('quadroAtual usa CLIP_TONTO no ciclo',
        'id=CLIP_TONTO;' in main
        and 'clipQuadroCiclo(&CLIPS[id],frameCena+idx*18,100)' in main)
confere('inbetween do ciclo do tonto',
        'else if(clipId==CLIP_TONTO){' in main)
for n in (233, 234, 235):
    confere(f'render {n} guardado existe',
            any((BASE / 'renders').glob(f'{n}-*.png')))
print(f'\n{len(falhas)} FALHA(S): {falhas}' if falhas else '\nTUDO OK')
sys.exit(1 if falhas else 0)
