#!/usr/bin/env python3
"""Renders-espelho 0.103.0 NUSCAS: CPU USA O KIT
GIRATORIO DELE LENDO A SITUACAO (377-379).
Sprites reais de gfx/ + placas/faixas com as
faixas do main.c -- NAO e captura do 3DS,
guardados (regra 3 imagens/3h)."""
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


def folhas(d, cx, topo, alt, aceso=True):
    d.ellipse([cx - 88, topo - 16, cx + 88, topo + alt],
              fill=(74, 222, 128, 56 if aceso else 30))
    for k in range(8):
        am = k * 6.2832 / 8 + 0.4
        px = cx + math.cos(am) * 88
        py = topo + alt / 2 + math.sin(am) * (alt / 2 + 8)
        tx, ty = -math.sin(am), math.cos(am) * 0.55
        d.polygon([(px + tx * 26, py + ty * 26),
                   (px - tx * 26, py - ty * 26),
                   (px + math.cos(am) * 12,
                    py + math.sin(am) * 9)],
                  fill=(134, 239, 172, 235) if aceso
                  else (74, 222, 128, 200))
        d.line([(px + tx * 26, py + ty * 26),
                (px - tx * 26, py - ty * 26)],
               fill=(220, 252, 231, 255), width=4)


def rotulo(d, x, y, txt, cor=(235, 230, 250)):
    d.text((x, y), txt, font=font(15), fill=cor, anchor="mm")


def caixa(d, x0, y0, x1, y1, txt, cor=(250, 204, 21)):
    d.rounded_rectangle([x0, y0, x1, y1], 10,
                        fill=(24, 10, 46, 215),
                        outline=VERDE, width=2)
    d.text(((x0 + x1) // 2, (y0 + y1) // 2), txt,
           font=font(15), fill=cor, anchor="mm")


# 377: CPU le o projetil vindo (Recuo / Giro)
im, d = fundo()
titulo(d, "CPU DO NUSCAS LÊ O PROJÉTIL VINDO",
       "decisão espaçada 270–450f · chance 12/32/55% · nunca sempre")
sprite(im, "nuscas", 15, 300, alt=300)
folhas(d, 300, 152, 300, aceso=True)
for k in range(5):
    x = 520 + k * 34
    d.ellipse([x - 16, 316 - k * 2, x + 16, 348 - k * 2],
              fill=(170, 90, 255, 90 + k * 30))
d.polygon([(486, 332), (516, 318), (516, 346)],
          fill=(216, 180, 254, 255))
sprite(im, "darkness", 19, 800, alt=300, virar=True)
caixa(d, 70, 462, 470, 502,
      "55–130px: GIRO destrói o projétil")
caixa(d, 490, 462, 890, 502,
      "colado <55px: RECUO invuln. (20)")
rotulo(d, 300, 524, "render-espelho · não é captura do 3DS",
       (216, 180, 254))
im.save(OUT / "377-cpu-nuscas-le-projetil-giro-recuo.png")

# 378: CPU agarra defensor / pune / cancela pro kit
im, d = fundo()
titulo(d, "CPU DO NUSCAS: AGARRÃO, PUNIÇÃO E CANCELAMENTO",
       "defensor de perto não está seguro — o agarrão fura a defesa")
sprite(im, "nuscas", 37, 320, alt=300)
sprite(im, "alex", 1, 610, alt=300, virar=True)
for k in range(4):
    x = 440 + k * 26
    d.line([(x, 452), (x + 14, 452 - 18 - k * 6)],
           fill=(74, 222, 128, 220), width=4)
caixa(d, 60, 462, 460, 502,
      "defendendo ≤62px: AGARRÃO (20)")
caixa(d, 480, 462, 900, 502,
      "recuperação longa: pune de agarrão")
rotulo(d, 480, 524,
       "render-espelho · cancelou: Giro · Chute Gir. · Agarrão",
       (216, 180, 254))
im.save(OUT / "378-cpu-nuscas-agarrao-punicao-cancel.png")

# 379: CPU adversaria respeita o giro/recuo dele
im, d = fundo()
titulo(d, "CPU ADVERSÁRIA RESPEITA O GIRO DELE",
       "sem projétil no giro ativo, sem punir o recuo invulnerável")
sprite(im, "nuscas", 15, 240, alt=300)
folhas(d, 240, 152, 300, aceso=True)
rotulo(d, 240, 500, "Nuscas Samambaia")
linhas = [("projétil no giro ativo",
           "não joga: seria destruído"),
          ("recuo giratório invuln.",
           "não pune: espera acabar"),
          ("chute giratório 55–115px",
           "alto contra defesa baixa"),
          ("sorteio genérico dele",
           "sem whiff certo de energia")]
for i, (a, b) in enumerate(linhas):
    y = 170 + i * 68
    d.rounded_rectangle([420, y - 26, 900, y + 26], 10,
                        fill=(24, 10, 46, 215),
                        outline=VERDE, width=2)
    d.text((445, y), a, font=font(16),
           fill=(248, 246, 255), anchor="lm")
    d.text((900 - 18, y), b, font=font(15, False),
           fill=(250, 204, 21), anchor="rm")
rotulo(d, 660, 524, "render-espelho · não é captura do 3DS",
       (216, 180, 254))
im.save(OUT / "379-cpu-adversaria-respeita-giro-nuscas.png")
print("renders 377-379 ok")
