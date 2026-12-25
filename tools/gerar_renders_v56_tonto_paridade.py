#!/usr/bin/env python3
"""Renders-espelho 233-235 (3DS 0.56.0, leva 19:04).

GUARDADOS pra leva das 21:04 -- nao mostrar ainda.
Espelho dos sprites reais do gfx/; nao e captura do 3DS.
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX, OUT = BASE / 'gfx', BASE / 'renders'
assert '#define VERSAO_JOGO "0.56.0"' in (BASE / 'source/main.c').read_text()
BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
OURO, BRANCO, LAV = (250, 204, 21), (248, 246, 255), (216, 180, 254)

def fonte(t):
    return ImageFont.truetype(BOLD, t)

def sprite(nome, frame, altura, espelho=False):
    im = Image.open(GFX / f'{nome}_f{frame:02d}.png').convert('RGBA')
    im = im.resize((max(1, round(im.width * altura / im.height)),
                    altura), Image.LANCZOS)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if espelho else im

def tela():
    im = Image.open(GFX / 'cenario_bar.png').convert('RGBA')
    im = im.resize((960, 540), Image.LANCZOS)
    im.alpha_composite(Image.new('RGBA', (960, 540), (8, 4, 22, 175)))
    return im

def texto(d, x, y, s, cor=BRANCO, tam=24, ancora='la'):
    d.text((x + 2, y + 2), s, font=fonte(tam), fill=(0, 0, 0), anchor=ancora)
    d.text((x, y), s, font=fonte(tam), fill=cor, anchor=ancora)

def selo(d):
    s = 'ESPELHO · GUARDADO pra leva das 21:04'
    d.rectangle([14, 502, 14 + 11 * len(s), 532],
                fill=(0, 0, 0, 190), outline=OURO, width=2)
    texto(d, 22, 508, s, OURO, 17)

def colar(im, sp, cx, pes):
    im.alpha_composite(sp, (round(cx - sp.width / 2), pes - sp.height))

def estrelas(d, cx, cy, fase=0.0):
    for k in range(4):
        a = fase + k * 1.57
        ex, ey = cx + math.cos(a) * 40, cy + math.sin(a) * 10
        d.polygon([(ex, ey - 10), (ex + 7, ey), (ex, ey + 10),
                   (ex - 7, ey)], fill=OURO)

TEMPOS = [(21, 'HIT2', 5), (20, 'HIT', 4), (31, 'IDLE3', 5),
          (30, 'IDLE2', 4), (31, 'IDLE3', 5), (20, 'HIT', 4),
          (21, 'HIT2', 5), (20, 'HIT', 4)]

# 233: 8 tempos do Darkness
im, d = tela(), None
d = ImageDraw.Draw(im)
texto(d, 30, 24, 'TONTO EM 8 TEMPOS — 3DS 0.56.0', BRANCO, 34)
texto(d, 30, 66, 'CLIP_TONTO: ciclo de 36 ticks (5/4/5/4/5/4/5/4), '
      'frames aprovados', LAV, 20)
for i, (f, nome, ticks) in enumerate(TEMPOS):
    cx = 68 + i * 118
    colar(im, sprite('darkness', f, 250), cx, 452)
    estrelas(d, cx, 178, fase=i * 0.8)
    texto(d, cx, 458, f'{i+1} {nome} {ticks}t', BRANCO, 16, 'ma')
selo(d)
im.convert('RGB').save(OUT / '233-tonto-8-tempos-darkness.png')

# 234: paridade canonica
im = tela(); d = ImageDraw.Draw(im)
texto(d, 30, 24, 'PARIDADE DA TONTURA — valores canônicos', BRANCO, 32)
colar(im, sprite('batuta', 21, 300), 170, 470)
estrelas(d, 170, 148, fase=0.5)
linhas = [('MASH DA CPU: 18f Fácil · 12f Normal', BRANCO),
          ('8f Difícil · 8f Chefão (antes 14/9/6 aqui)', OURO),
          ('acorda em 116 / 112 / 104f', BRANCO),
          ('', BRANCO),
          ('ARMADURA DO BATUTA enche a tontura', BRANCO),
          ('pelo dano aplicado, sem contra-ataque', BRANCO),
          ('ganho clamp(round(aplicado×1,35),3,20)', LAV)]
y = 130
for txt, cor in linhas:
    if txt:
        texto(d, 330, y, txt, cor, 25)
    y += 44
selo(d)
im.convert('RGB').save(OUT / '234-paridade-tontura-mash-armadura.png')

# 235: luta espelho Alex tonto
im = tela(); d = ImageDraw.Draw(im)
texto(d, 30, 24, 'TONTURA! — balanço novo na luta (espelho)', BRANCO, 32)
colar(im, sprite('darkness', 30, 330), 260, 480)
colar(im, sprite('alex', 20, 330, espelho=True), 700, 480)
estrelas(d, 700, 128, fase=1.1)
texto(d, 480, 120, 'TONTURA!', OURO, 46, 'ma')
# barrinhas de tontura
for x0, frac in ((40, 0.25), (560, 1.0)):
    d.rectangle([x0, 84, x0 + 360, 94], fill=(60, 50, 20))
    d.rectangle([x0, 84, x0 + 360 * frac, 94], fill=OURO)
selo(d)
im.convert('RGB').save(OUT / '235-tontura-luta-balanco-alex.png')
print('renders 233-235 guardados')
