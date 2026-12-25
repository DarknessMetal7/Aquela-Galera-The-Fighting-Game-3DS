#!/usr/bin/env python3
"""Renders-espelho 0.105.0 ALEX: GOLPES TICK A
TICK (383-385). Sprites reais de gfx/ + placas com
as formulas do main.c -- NAO e captura do 3DS,
guardados (3 img/3h, sem apresentar)."""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
VERDE = (255, 140, 60)  # laranja do Alex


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


def fumaca(d, cx, cy):
    for k in range(5):
        px = cx + ((k % 3) - 1) * 42
        py = cy - 30 - 46 * (k // 3) - 14 * (k % 3)
        d.ellipse([px - 38, py - 22, px + 38, py + 22],
                  fill=(200, 190, 220, 105 - k * 12))


def corte(d, cx, cy):
    for j in range(4):
        y = cy - 42 + j * 26
        d.line([(cx - 90 + j * 14, y + 18),
                (cx + 95, y - 12)],
               fill=(255, 220, 190, 235 - j * 45),
               width=5 - j)


def rotulo(d, x, y, txt, cor=(235, 230, 250)):
    d.text((x, y), txt, font=font(15), fill=cor, anchor="mm")


def caixa(d, x0, y0, x1, y1, txt, cor=(250, 204, 21)):
    d.rounded_rectangle([x0, y0, x1, y1], 10,
                        fill=(24, 10, 46, 215),
                        outline=VERDE, width=2)
    d.text(((x0 + x1) // 2, (y0 + y1) // 2), txt,
           font=font(15), fill=cor, anchor="mm")



# 383: soco/chute/avanco tick a tick
im, d = fundo()
titulo(d, "ALEX: SOCO, CHUTE E AVANÇO TICK A TICK",
       "1 tempo por tick · fundo agachando · corte rápido · volta assentando")
sprite(im, "alex", 15, 190, alt=290)
rotulo(d, 190, 478, "soco 3/3/8 = 14 (rapidinho)")
sprite(im, "alex", 17, 480, chao=438, alt=290)
rotulo(d, 480, 478, "chute 7/3/13 = 23 (fraco e rápido)")
corte(d, 735, 320)
sprite(im, "alex", 19, 770, alt=290)
rotulo(d, 770, 478, "Avanço X 7/6/12 = 25")
caixa(d, 130, 494, 830, 530,
      "caixa idêntica tick a tick: a base genérica manda")
im.save(OUT / "383-golpes-alex-soco-chute-avanco.png")

# 384: costas / sumico / recuo
im, d = fundo()
titulo(d, "ALEX: COSTAS, SUMIÇO E RECUO",
       "dissolve estreito no startup · reaparece atrás cortando")
sprite(im, "darkness", 21, 300, alt=280, virar=True)
corte(d, 215, 315)
sprite(im, "alex", 19, 205, alt=290)
rotulo(d, 250, 478, "Golpe nas Costas 6/5/11 = 22")
fumaca(d, 585, 400)
sprite(im, "alex", 19, 690, alt=290)
rotulo(d, 630, 478, "Sumiço pras Costas 8/5/11 = 24")
sprite(im, "alex", 23, 865, alt=250, virar=True)
rotulo(d, 865, 478, "Recuo 3/1/9 = 13")
caixa(d, 130, 494, 830, 530,
      "bandana azul · poser do rock · não musculoso · uma skin")
im.save(OUT / "384-golpes-alex-costas-sumico-recuo.png")

# 385: super + sequencia
im, d = fundo()
titulo(d, "CORTE PELAS COSTAS + SEQUÊNCIA SDM",
       "super 12/6/30 = 48 · sequência 12/42/30 = 84 · 5 cortes")
corte(d, 250, 310)
sprite(im, "alex", 19, 280, alt=310)
sprite(im, "darkness", 21, 560, alt=290, virar=True)
linhas = [("carga", "agacha/dissolve escX 92"),
          ("cortes", "12/21/30/39/48"),
          ("impacto", "escX 110, incl 18"),
          ("custo", "70 energia (canônico)")]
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
      "253 subquadros novos · clips 3207 → 3460 · nenhum PNG novo")
im.save(OUT / "385-super-alex-corte-pelas-costas.png")
print("renders 383-385 ok")
