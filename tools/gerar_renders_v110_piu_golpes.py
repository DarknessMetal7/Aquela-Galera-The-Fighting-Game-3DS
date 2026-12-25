#!/usr/bin/env python3
"""Renders-espelho 0.110.0 PIU: GOLPES TICK A
TICK (398-400). Sprites reais de gfx/ + placas com
as formulas do main.c -- NAO e captura do 3DS,
guardados (3 img/3h, sem apresentar)."""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
AZUL = (56, 189, 248)  # azul detalhado do Piu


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


def nota(d, cx, cy, s=1.0):
    d.ellipse([cx - 11 * s, cy - 8 * s, cx + 11 * s,
               cy + 8 * s], fill=AZUL + (225,))
    d.line([(cx + 10 * s, cy), (cx + 10 * s, cy - 34 * s)],
           fill=AZUL + (225,), width=max(3, int(4 * s)))
    d.line([(cx + 10 * s, cy - 34 * s),
            (cx + 24 * s, cy - 26 * s)],
           fill=AZUL + (225,), width=max(3, int(4 * s)))


def rotulo(d, x, y, txt, cor=(235, 230, 250)):
    d.text((x, y), txt, font=font(15), fill=cor, anchor="mm")


def caixa(d, x0, y0, x1, y1, txt, cor=(250, 204, 21)):
    d.rounded_rectangle([x0, y0, x1, y1], 10,
                        fill=(24, 10, 46, 215),
                        outline=AZUL, width=2)
    d.text(((x0 + x1) // 2, (y0 + y1) // 2), txt,
           font=font(15), fill=cor, anchor="mm")


# 398: soco/chute/nota tick a tick
im, d = fundo()
titulo(d, "PIU: SOCO, CHUTE E NOTA TICK A TICK",
       "1 tempo por tick · fundo amassando · ativo quicando · volta assentando")
sprite(im, "piu", 15, 190, chao=440, alt=290)
rotulo(d, 190, 478, "soco 3/3/7 = 13 (rapidinho)")
sprite(im, "piu", 17, 480, chao=434, alt=290)
rotulo(d, 480, 478, "chute 6/3/11 = 20 (quica alto)")
nota(d, 835, 300, 1.2)
nota(d, 885, 255, 0.9)
sprite(im, "piu", 19, 740, chao=440, alt=290)
rotulo(d, 770, 478, "Nota X 9/3/14 = 26")
caixa(d, 130, 494, 830, 530,
      "caixa idêntica tick a tick: a base genérica manda")
im.save(OUT / "398-golpes-piu-soco-chute-nota.png")

# 399: rima / pandeiro / trompete
im, d = fundo()
titulo(d, "PIU: RIMA, PANDEIRO E TROMPETE",
       "rap/rimas/produtor · bobo saltitante · não é roqueiro")
nota(d, 285, 240, 1.0)
sprite(im, "piu", 27, 190, chao=436, alt=290)
rotulo(d, 205, 478, "Rima cima+X 5/1/11 = 17")
sprite(im, "darkness", 21, 610, alt=280, virar=True)
sprite(im, "piu", 15, 480, chao=440, alt=290)
rotulo(d, 520, 478, "Pandeiro frente+X 3/5/9 = 17")
nota(d, 770, 265, 1.1)
sprite(im, "piu", 19, 845, chao=440, alt=290, virar=True)
rotulo(d, 845, 478, "Trompete trás+X 4/4/8 = 16")
caixa(d, 130, 494, 830, 530,
      "azul detalhado · uma skin · tropeço cai depois do fim")
im.save(OUT / "399-golpes-piu-rima-pandeiro-trompete.png")

# 400: super + sequencia
im, d = fundo()
titulo(d, "BEAT FINAL DA TURMA + SEQUÊNCIA SDM",
       "super 12/6/30 = 48 · sequência 12/42/30 = 84 · 5 beats")
nota(d, 390, 230, 1.2)
nota(d, 440, 190, 0.9)
sprite(im, "piu", 19, 280, chao=438, alt=310)
sprite(im, "darkness", 21, 560, alt=290, virar=True)
linhas = [("carga", "conta o beat amassado"),
          ("beats", "12/21/30/39/48"),
          ("impacto", "quica escX 108, incl 19"),
          ("custo", "70 energia (canônico)")]
for i, (a, b) in enumerate(linhas):
    y = 190 + i * 62
    d.rounded_rectangle([650, y - 24, 920, y + 24], 10,
                        fill=(24, 10, 46, 215),
                        outline=AZUL, width=2)
    d.text((668, y), a, font=font(15),
           fill=(248, 246, 255), anchor="lm")
    d.text((902, y), b, font=font(14, False),
           fill=(250, 204, 21), anchor="rm")
caixa(d, 110, 494, 850, 530,
      "241 subquadros novos · clips 4108 → 4349 · nenhum PNG novo")
im.save(OUT / "400-super-piu-beat-final-da-turma.png")
print("renders 398-400 ok")
