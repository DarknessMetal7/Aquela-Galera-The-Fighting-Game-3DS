#!/usr/bin/env python3
"""Renders-espelho 0.100.0 NUSCAS: GOLPES TICK A
TICK (368-370). Sprites reais de gfx/ + placas com
as formulas do main.c -- NAO e captura do 3DS,
guardados (3 img/3h, sem apresentar)."""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
VERDE = (74, 222, 128)


def font(n, bold=True):
    return ImageFont.truetype(F if bold else FR, n)


def fundo():
    im = Image.new("RGB", (960, 540), (16, 10, 34))
    d = ImageDraw.Draw(im, "RGBA")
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
    d.text((480, 42), txt, font=font(29),
           fill=(248, 246, 255), anchor="mm")
    d.text((480, 80), sub, font=font(18, False),
           fill=(216, 180, 254), anchor="mm")
    d.rectangle([180, 108, 780, 112], fill=VERDE)


def sprite(im, lut, frame, cx, chao=452, alt=300,
           virar=False):
    sp = Image.open(BASE / "gfx" /
                    ("%s_f%02d.png" % (lut, frame))
                    ).convert("RGBA")
    if virar:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    a = int(alt * sp.height / 208)
    larg = int(sp.width * a / sp.height)
    sp = sp.resize((max(larg, 1), max(a, 1)), Image.NEAREST)
    im.paste(sp, (cx - larg // 2, chao - a), sp)


def rastros(d, cx, cy, raio=105):
    for k in range(3):
        a0 = 0.6 + k * 2.09
        for j in range(7):
            a = a0 - j * 0.16
            px = cx + math.cos(a) * raio
            py = cy + math.sin(a) * raio * 0.82
            r = 13 - j * 1.6
            d.ellipse([px - r, py - r * 0.5, px + r,
                       py + r * 0.5],
                      fill=VERDE + (215 - j * 28,))


def rotulo(d, x, y, txt, cor=(235, 230, 250)):
    d.text((x, y), txt, font=font(15), fill=cor, anchor="mm")


def caixa(d, x0, y0, x1, y1, txt, cor=(250, 204, 21)):
    d.rounded_rectangle([x0, y0, x1, y1], 10,
                        fill=(24, 10, 46, 215),
                        outline=VERDE, width=2)
    d.text(((x0 + x1) // 2, (y0 + y1) // 2), txt,
           font=font(15), fill=cor, anchor="mm")


# 368: soco/chute/giro tick a tick
im, d = fundo()
titulo(d, "NUSCAS: SOCO, CHUTE E GIRO SAMAMBAIA TICK A TICK",
       "1 tempo por tick · fundo enrolando · ativo girando · volta desenrolando")
sprite(im, "nuscas", 15, 190, alt=290)
rotulo(d, 190, 478, "soco 4/3/8 = 15")
sprite(im, "nuscas", 17, 480, chao=430, alt=290)
rotulo(d, 480, 478, "chute 7/4/12 = 23 (sobe girando)")
rastros(d, 770, 330, 92)
sprite(im, "nuscas", 15, 770, alt=290)
rotulo(d, 770, 478, "Giro Samambaia 8/8/12 = 28")
caixa(d, 130, 494, 830, 530,
      "caixa idêntica tick a tick: a base genérica manda")
im.save(OUT / "368-golpes-nuscas-soco-chute-giro.png")

# 369: agarrão / chute giratório / recuo
im, d = fundo()
titulo(d, "NUSCAS: AGARRÃO, CHUTE GIRATÓRIO E RECUO",
       "frente+X sobe girando · cima+X puxa girando · trás+X gira pra trás")
sprite(im, "nuscas", 37, 200, alt=290)
sprite(im, "batuta", 21, 360, alt=270, virar=True)
rotulo(d, 260, 478, "Agarrão Giratório 7/6/12 = 25")
rastros(d, 610, 300, 88)
sprite(im, "nuscas", 17, 610, chao=400, alt=290)
rotulo(d, 610, 478, "Chute Giratório 6/6/10 = 22")
sprite(im, "nuscas", 18, 845, alt=290, virar=True)
rotulo(d, 845, 478, "Recuo 4/1/10 = 15")
caixa(d, 130, 494, 830, 530,
      "camiseta verde/oliva · sem casaco/touca · sem computador")
im.save(OUT / "369-golpes-nuscas-agarrao-chutegir-recuo.png")

# 370: super + sequência + bug dos rastros
im, d = fundo()
titulo(d, "GIRO SAMAMBAIA TOTAL + SEQUÊNCIA SDM",
       "super 12/6/30 = 48 · sequência 12/42/30 = 84 · 5 impactos girando")
rastros(d, 280, 320, 110)
sprite(im, "nuscas", 15, 280, alt=310)
sprite(im, "darkness", 21, 560, alt=290, virar=True)
linhas = [("carga", "enrola escX 92"),
          ("impactos", "12/21/30/39/48"),
          ("bug", "rastro só no ativo"),
          ("antes", "rastro por 11 ticks")]
for i, (a, b) in enumerate(linhas):
    y = 190 + i * 62
    d.rounded_rectangle([650, y - 24, 920, y + 24], 10,
                        fill=(24, 10, 46, 215),
                        outline=VERDE, width=2)
    d.text((668, y), a, font=font(15),
           fill=(248, 246, 255), anchor="lm")
    d.text((902, y), b, font=font(14, False),
           fill=(250, 204, 21), anchor="rm")
caixa(d, 110, 494, 850, 530,
      "260 subquadros novos · clips 2283 → 2543 · nenhum PNG novo")
im.save(OUT / "370-super-nuscas-giro-samambaia-total.png")
print("renders 368-370 ok")
