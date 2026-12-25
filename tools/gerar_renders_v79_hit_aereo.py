#!/usr/bin/env python3
"""Renders-espelho 0.79.0 CLIP DO HIT AEREO (305-307).
Le CLIP_APANHAR_AEREO_Q do main.c e desenha os sprites
reais de gfx/ com dx/dy/esc/incl de cada subquadro --
NAO e captura do 3DS, guardados (regra 3 imagens/3h)."""
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SRC = (BASE / "source/main.c").read_text()

FRAMES = {"FR_HIT3": 40, "FR_APANHAR_MEIO": 52,
          "FR_CAIR2": 43, "FR_PULAR2": 36,
          "FR_PULO_MEIO": 51, "FR_PULAR_B": 12,
          "FR_PULAR": 11, "FR_IDLE2": 30}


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


AEREO = ler_clip("CLIP_APANHAR_AEREO_Q", 14)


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


# 305: tira de filme do hit aereo -- 14 subquadros
im, d = fundo()
titulo(d, "HIT AÉREO: 14 TEMPOS",
       "snap igual · tomba pra trás (cair2) · abre em pose aérea")
for k, q in enumerate(AEREO):
    cx = 44 + k * 67
    sprite_clip(im, "darkness", q, cx, chao=388, alt=148)
    d.text((cx, 408), "%d" % k, font=font(15),
           fill=(125, 211, 252), anchor="mm")
    d.text((cx, 426), "dy %d" % q["dy"], font=font(12, False),
           fill=(216, 180, 254), anchor="mm")
    d.text((cx, 442), "incl %d" % q["incl"],
           font=font(12, False), fill=(216, 180, 254),
           anchor="mm")
d.rectangle([40, 478, 920, 492], fill=(52, 32, 92))
d.text((480, 485),
       "dx/esc/hurtbox de cada tick iguais aos do apanhar de chão",
       font=font(15), fill=(235, 230, 250), anchor="mm")
d.text((480, 518), "antes: apanhar de chão no ar — agora juggle "
       "se lê no corpo", font=font(17, False),
       fill=(235, 230, 250), anchor="mm")
im.save(OUT / "305-hit-aereo-clip-14-tempos.png")

# 306: juggle -- Alex soca, Darkness tomba no ar (tick 6)
im, d = fundo()
titulo(d, "HIT AÉREO!",
       "tombando pra trás no ar, sem pé plantado")
sprite_parado(im, "alex_f15.png", 640, alt=310, espelho=True)
for t, alfa in ((4, 45), (5, 75)):
    sprite_clip(im, "darkness", AEREO[t],
                430 - (6 - t) * 46, chao=340, alt=300,
                alfa=alfa)
sprite_clip(im, "darkness", AEREO[6], 430, chao=340, alt=300)
# estrela de impacto no contato
cx0, cy0 = 528, 214
for a in range(8):
    import math
    ang = a * math.pi / 4
    d.line([(cx0, cy0),
            (cx0 + 34 * math.cos(ang), cy0 + 34 * math.sin(ang))],
           fill=(250, 204, 21), width=5)
d.ellipse([cx0 - 9, cy0 - 9, cx0 + 9, cy0 + 9],
          fill=(255, 240, 200))
d.text((480, 500), "tick 6 de 14: fundo do tombo (dy -10, "
       "incl -25), fantasmas atrás",
       font=font(20), fill=(125, 211, 252), anchor="mm")
im.save(OUT / "306-hit-aereo-juggle-alex.png")

# 307: saida em pose aerea no elenco (ticks 9/11/13)
im, d = fundo()
titulo(d, "SAÍDA EM POSE AÉREA",
       "abre no pular ainda inclinado, sem guarda em pé")
for quem, tick, cx in (("batuta", 9, 200), ("piu", 11, 480),
                       ("mushi", 13, 760)):
    sprite_clip(im, quem, AEREO[tick], cx, chao=392, alt=272)
    d.text((cx, 486), "%s · tick %d" % (quem.upper(), tick),
           font=font(17), fill=(125, 211, 252), anchor="mm")
    d.text((cx, 512), "incl %d · dy %d" %
           (AEREO[tick]["incl"], AEREO[tick]["dy"]),
           font=font(15, False), fill=(216, 180, 254),
           anchor="mm")
im.save(OUT / "307-hit-aereo-saida-elenco.png")
print("renders 305-307 ok")
