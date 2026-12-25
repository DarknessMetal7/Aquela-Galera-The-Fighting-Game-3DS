#!/usr/bin/env python3
"""Renders-espelho 0.109.0 ALEX: SUMICO/GOLPE NAS
COSTAS NO CANTO (395-397). Sprites reais de gfx/
+ placas com a geometria do main.c -- NAO e
captura do 3DS, guardados (regra 3 imagens/3h)."""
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


def fundo(parede=None):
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
    if parede == "esq":
        d.rectangle([0, 120, 46, 452], fill=(52, 36, 84))
        d.line([(46, 120), (46, 452)], fill=AZUL, width=4)
    if parede == "dir":
        d.rectangle([914, 120, 960, 452], fill=(52, 36, 84))
        d.line([(914, 120), (914, 452)], fill=AZUL, width=4)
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


# 395: canto esquerdo -- Alex atras, defensor cede
im, d = fundo("esq")
titulo(d, "SUMIÇO NO CANTO: AGORA CONECTA ATRÁS",
       "rival encostado na parede não salva mais do golpe")
sprite(im, "alex", 19, 170, alt=300)
fumaca_cortes(d, 170, 152, 300)
sprite(im, "darkness", 21, 420, alt=300)
for k in range(4):
    x = 280 + k * 26
    d.line([(x, 300 - k * 8), (x + 34, 268 - k * 8)],
           fill=(96, 165, 250, 230), width=5)
d.line([(120, 470), (420, 470)], fill=AZUL, width=3)
rotulo(d, 270, 492, "Alex na parede · defensor cede a separação")
caixa(d, 520, 462, 900, 502,
      "antes: whiff de costas, punível")
rotulo(d, 710, 524, "render-espelho · não é captura do 3DS",
       (216, 180, 254))
im.save(OUT / "395-sumico-alex-canto-esquerdo.png")

# 396: canto direito espelhado + guarda
im, d = fundo("dir")
titulo(d, "CANTO DIREITO TAMBÉM, GUARDA JUSTA",
       "CPU só sorteia trocar a guarda atrás de verdade")
sprite(im, "mushi", 21, 540, alt=300, virar=True)
sprite(im, "alex", 19, 790, alt=300, virar=True)
fumaca_cortes(d, 790, 152, 300)
for k in range(4):
    x = 680 - k * 26
    d.line([(x, 268 - k * 8), (x - 34, 300 - k * 8)],
           fill=(96, 165, 250, 230), width=5)
caixa(d, 60, 462, 460, 502,
      "frente+X (20) e cima+X: atrás sempre")
caixa(d, 480, 462, 900, 502,
      "troca de guarda 25/55/85% só nas costas")
rotulo(d, 480, 524, "render-espelho · não é captura do 3DS",
       (216, 180, 254))
im.save(OUT / "396-sumico-alex-canto-direito-guarda.png")

# 397: convidado/replay ve a chegada + estados
im, d = fundo()
titulo(d, "CONVIDADO VÊ A CHEGADA DO SUMIÇO",
       "faísca azul derivada da borda do startup, sem campo novo")
sprite(im, "alex", 17, 240, alt=300)
fumaca_cortes(d, 240, 152, 300)
rotulo(d, 240, 500, "Alex Freire · bandana azul")
linhas = [("chegada no convidado/replay",
           "faísca azul no destino"),
          ("defensor no ar/caído/esquiva",
           "ninguém deslocado"),
          ("fora do canto exato",
           "igual a antes, pixel a pixel"),
          ("frame data/dano/custos",
           "intactos · SNAP_TAM 201")]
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
im.save(OUT / "397-convidado-alex-chegada-sumico.png")
print("renders 395-397 ok")
