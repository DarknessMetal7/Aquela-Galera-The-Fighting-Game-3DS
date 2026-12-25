#!/usr/bin/env python3
"""Renders-espelho 0.108.0 ALEX: CPU USA O KIT
DE SUMICO LENDO A SITUACAO (392-394). Sprites
reais de gfx/ + placas/faixas com as faixas do
main.c -- NAO e captura do 3DS, guardados
(regra 3 imagens/3h)."""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
AZUL = (59, 130, 246)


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
    d.rectangle([180, 108, 780, 112], fill=AZUL)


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


def fumaca_cortes(d, cx, topo, alt):
    for k in range(5):
        x = cx - 70 + k * 35
        y = topo + alt - 30 - (k % 2) * 26
        d.ellipse([x - 34, y - 20, x + 34, y + 20],
                  fill=(148, 163, 196, 70))
    for k in range(6):
        am = k * 6.2832 / 6 + 0.5
        px = cx + math.cos(am) * 92
        py = topo + alt / 2 + math.sin(am) * (alt / 2)
        d.line([(px - 30, py + 18), (px + 30, py - 18)],
               fill=(96, 165, 250, 235), width=5)
        d.line([(px - 30, py + 18), (px + 30, py - 18)],
               fill=(219, 234, 254, 255), width=2)


def rotulo(d, x, y, txt, cor=(235, 230, 250)):
    d.text((x, y), txt, font=font(15), fill=cor, anchor="mm")


def caixa(d, x0, y0, x1, y1, txt, cor=(250, 204, 21)):
    d.rounded_rectangle([x0, y0, x1, y1], 10,
                        fill=(24, 10, 46, 215),
                        outline=AZUL, width=2)
    d.text(((x0 + x1) // 2, (y0 + y1) // 2), txt,
           font=font(15), fill=cor, anchor="mm")


# 392: CPU le o projetil vindo (Recuo / Sumico)
im, d = fundo()
titulo(d, "CPU DO ALEX LÊ O PROJÉTIL VINDO",
       "decisão espaçada 270–450f · chance 12/32/55% · nunca sempre")
sprite(im, "alex", 15, 300, alt=300)
fumaca_cortes(d, 300, 152, 300)
for k in range(5):
    x = 520 + k * 34
    d.ellipse([x - 16, 316 - k * 2, x + 16, 348 - k * 2],
              fill=(170, 90, 255, 90 + k * 30))
d.polygon([(486, 332), (516, 318), (516, 346)],
          fill=(216, 180, 254, 255))
sprite(im, "darkness", 19, 800, alt=300, virar=True)
caixa(d, 70, 462, 470, 502,
      "55–130px: SUMIÇO pras costas (20)")
caixa(d, 490, 462, 890, 502,
      "colado <55px: SUMIR RECUANDO invuln.")
rotulo(d, 300, 524, "render-espelho · não é captura do 3DS",
       (216, 180, 254))
im.save(OUT / "392-cpu-alex-le-projetil-sumico-recuo.png")

# 393: CPU ataca pelas costas / pune / cancela pro kit
im, d = fundo()
titulo(d, "CPU DO ALEX: COSTAS, PUNIÇÃO E CANCELAMENTO",
       "defendendo não está seguro — ele aparece atrás de você")
sprite(im, "darkness", 21, 520, alt=300, virar=True)
sprite(im, "alex", 19, 700, alt=300, virar=True)
fumaca_cortes(d, 700, 152, 300)
for k in range(4):
    x = 580 + k * 26
    d.line([(x, 300 - k * 8), (x + 34, 268 - k * 8)],
           fill=(96, 165, 250, 230), width=5)
caixa(d, 60, 462, 460, 502,
      "defendendo 40–140px: GOLPE NAS COSTAS")
caixa(d, 480, 462, 900, 502,
      "recuperação longa: pune pelas costas")
rotulo(d, 480, 524,
       "render-espelho · cancelou: Costas · Sumiço · Avanço",
       (216, 180, 254))
im.save(OUT / "393-cpu-alex-costas-punicao-cancel.png")

# 394: CPU adversaria respeita o sumico/recuo dele
im, d = fundo()
titulo(d, "CPU ADVERSÁRIA RESPEITA O SUMIÇO DELE",
       "sem punir o recuo invulnerável, sem projétil no sumiço")
sprite(im, "alex", 17, 240, alt=300)
fumaca_cortes(d, 240, 152, 300)
rotulo(d, 240, 500, "Alex Freire · bandana azul")
linhas = [("Sumir Recuando invuln.",
           "não pune: espera acabar"),
          ("sumiço invulnerável",
           "não joga projétil no vazio"),
          ("golpe pelas costas",
           "troca a guarda 25/55/85%"),
          ("sorteio genérico dele",
           "sem whiff certo de energia")]
for i, (a, b) in enumerate(linhas):
    y = 170 + i * 68
    d.rounded_rectangle([420, y - 26, 900, y + 26], 10,
                        fill=(24, 10, 46, 215),
                        outline=AZUL, width=2)
    d.text((445, y), a, font=font(16),
           fill=(248, 246, 255), anchor="lm")
    d.text((900 - 18, y), b, font=font(15, False),
           fill=(250, 204, 21), anchor="rm")
rotulo(d, 660, 524, "render-espelho · não é captura do 3DS",
       (216, 180, 254))
im.save(OUT / "394-cpu-adversaria-respeita-sumico-alex.png")
print("renders 392-394 ok")
