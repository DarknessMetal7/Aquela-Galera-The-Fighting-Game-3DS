#!/usr/bin/env python3
"""Renders-espelho 0.78.0 CLIPS DASH TRAS + SKID (302-304).
Le CLIP_DASH_TRAS_Q + CLIP_SKID_Q do main.c e desenha os
sprites reais de gfx/ com dx/dy/esc/incl de cada
subquadro -- NAO e captura do 3DS, guardados (regra
3 imagens/3h)."""
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SRC = (BASE / "source/main.c").read_text()

FRAMES = {"FR_IDLE2": 30, "FR_AGACHAR2": 42, "FR_LEVANTAR": 26,
          "FR_CAIR2": 43, "FR_PULAR2": 36, "FR_ANDAR2": 32,
          "FR_PASSAGEM": 9, "FR_ANDAR_MEIO": 47, "FR_PASSO2": 5,
          "FR_ANDAR3": 33, "FR_GUARDA3": 6, "FR_IDLE_MEIO": 46}


def ler_clip(nome, n):
    m = re.search(rf"{nome}\[{n}\]=\{{(.*?)\}};", SRC, re.S)
    clip = []
    for q in re.findall(
            r"CQ\((\w+),1,(-?\d+),(-?\d+),(\d+),(\d+),(-?\d+),0,"
            r"(-?\d+),(-?\d+),(\d+),(\d+),0,0,0,0\)", m.group(1)):
        clip.append(dict(frame=q[0], dx=int(q[1]), dy=int(q[2]),
                         escx=int(q[3]), escy=int(q[4]),
                         incl=int(q[5]),
                         hurt=tuple(int(v) for v in q[6:])))
    assert len(clip) == n, (nome, len(clip))
    return clip


DASH = ler_clip("CLIP_DASH_TRAS_Q", 12)
SKID = ler_clip("CLIP_SKID_Q", 8)


def font(n, bold=True):
    return ImageFont.truetype(F if bold else FR, n)


def fundo():
    im = Image.new("RGB", (960, 540), (16, 10, 34))
    d = ImageDraw.Draw(im)
    for i in range(18):
        f = i / 17
        d.rectangle([0, i * 30, 960, i * 30 + 31],
                    fill=(16 + int(30 * f), 10,
                          34 + int(40 * (1 - f))))
    d.polygon([(0, 540), (960, 540), (960, 452), (0, 452)],
              fill=(38, 26, 58))
    d.line([(0, 452), (960, 452)], fill=(147, 82, 255),
           width=3)
    return im, d


def titulo(d, txt, sub):
    d.text((480, 42), txt, font=font(36),
           fill=(248, 246, 255), anchor="mm")
    d.text((480, 82), sub, font=font(18, False),
           fill=(216, 180, 254), anchor="mm")
    d.rectangle([180, 102, 780, 106], fill=(147, 82, 255))


def sprite_clip(im, quem, q, cx, chao=452, alt=300, alfa=255,
                espelho=False):
    """Espelho do desenho: frame/dx/dy/esc do subquadro;
    incl vira inclinacao em torno do centro (aprox.)."""
    sp = Image.open(BASE / "gfx" /
                    ("%s_f%02d.png" % (quem, FRAMES[q["frame"]]))
                    ).convert("RGBA")
    if espelho:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    h = int(alt * q["escy"] / 100)
    w = int(sp.width * alt / sp.height * q["escx"] / 100)
    sp = sp.resize((w, h), Image.NEAREST)
    if alfa < 255:
        a = sp.getchannel("A").point(lambda v: v * alfa // 255)
        sp.putalpha(a)
    ang = q["incl"] * 0.6 * (-1 if espelho else 1)
    if ang:
        sp = sp.rotate(ang, resample=Image.BILINEAR, expand=True)
    bob = -q["dy"] * 2.25 * alt / 354
    desl = q["dx"] * 2.4 * alt / 354 * (-1 if espelho else 1)
    centro_y = chao - bob - alt / 2
    im.paste(sp, (int(cx + desl - sp.width / 2),
                  int(centro_y - sp.height / 2)), sp)


def sprite_parado(im, nome, cx, chao=452, alt=300, espelho=False):
    sp = Image.open(BASE / "gfx" / nome).convert("RGBA")
    larg = int(sp.width * alt / sp.height)
    sp = sp.resize((larg, alt), Image.NEAREST)
    if espelho:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    im.paste(sp, (cx - larg // 2, chao - alt), sp)


# 302: tira de filme do dash tras -- 12 subquadros
im, d = fundo()
titulo(d, "DASH TRÁS: 12 TEMPOS",
       "agacha no impulso · salta inclinado · pousa na guarda")
for k, q in enumerate(DASH):
    cx = 48 + k * 78
    sprite_clip(im, "darkness", q, cx, chao=398, alt=196)
    d.text((cx, 424), "%d" % k, font=font(16),
           fill=(125, 211, 252), anchor="mm")
    d.text((cx, 442), "dy %d" % q["dy"], font=font(13, False),
           fill=(216, 180, 254), anchor="mm")
d.rectangle([40, 478, 280, 492], fill=(14, 60, 90))
d.rectangle([280, 478, 920, 492], fill=(52, 32, 92))
d.text((160, 485), "caixa A (1º quarto)", font=font(15),
       fill=(186, 230, 253), anchor="mm")
d.text((600, 485), "caixa B — hurtbox de cada tick igual à de antes",
       font=font(15), fill=(235, 230, 250), anchor="mm")
d.text((480, 518), "antes: passinho do andar em 4 tempos — "
       "agora salto evasivo", font=font(17, False),
       fill=(235, 230, 250), anchor="mm")
im.save(OUT / "302-dash-tras-clip-12-tempos.png")

# 303: topo do salto fugindo do soco do Alex
im, d = fundo()
titulo(d, "DASH TRÁS!",
       "o salto evasivo se lê no corpo, inclinado pra trás")
sprite_parado(im, "alex_f15.png", 640, alt=310, espelho=True)
for t, alfa in ((4, 45), (5, 75)):
    sprite_clip(im, "darkness", DASH[t], 452 - (6 - t) * 52,
                alt=300, alfa=alfa)
sprite_clip(im, "darkness", DASH[6], 452, alt=300)
for i in range(6):
    d.ellipse([300 + i * 26, 438 - (i % 2) * 8,
               322 + i * 26, 452 - (i % 2) * 8],
              fill=(150, 130, 170))
d.text((480, 500), "tick 6 de 12: topo do salto (dy -16), "
       "fantasmas do caminho atrás",
       font=font(20), fill=(125, 211, 252), anchor="mm")
im.save(OUT / "303-dash-tras-salto-alex.png")

# 304: tira do skid/freio do Batuta -- 8 subquadros
im, d = fundo()
titulo(d, "SKID: 8 TEMPOS",
       "passo estendido freando · tronco pra frente · guarda")
for k, q in enumerate(SKID):
    cx = 80 + k * 114
    sprite_clip(im, "batuta", q, cx, chao=398, alt=210)
    d.text((cx, 424), "%d" % k, font=font(16),
           fill=(125, 211, 252), anchor="mm")
    d.text((cx, 442), "incl %d" % q["incl"], font=font(13, False),
           fill=(216, 180, 254), anchor="mm")
d.rectangle([40, 478, 260, 492], fill=(14, 60, 90))
d.rectangle([260, 478, 920, 492], fill=(52, 32, 92))
d.text((150, 485), "caixa A (1º quarto)", font=font(15),
       fill=(186, 230, 253), anchor="mm")
d.text((590, 485), "caixa B — hurtbox de cada tick igual à de antes",
       font=font(15), fill=(235, 230, 250), anchor="mm")
d.text((480, 518), "antes: 4 tempos do andar — agora freio "
       "com clip próprio", font=font(17, False),
       fill=(235, 230, 250), anchor="mm")
im.save(OUT / "304-skid-clip-8-tempos.png")
print("renders 302-304 ok")
