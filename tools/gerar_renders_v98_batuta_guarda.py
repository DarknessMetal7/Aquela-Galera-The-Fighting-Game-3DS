#!/usr/bin/env python3
"""Renders-espelho 0.98.0 BATUTA: GUARDA POTENTE
DE VERDADE (362-364). Sprites reais de gfx/ +
placas com as formulas do main.c -- NAO e
captura do 3DS, guardados (3 img/3h)."""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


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
    d.text((480, 42), txt, font=font(30),
           fill=(248, 246, 255), anchor="mm")
    d.text((480, 80), sub, font=font(18, False),
           fill=(216, 180, 254), anchor="mm")
    d.rectangle([180, 108, 780, 112], fill=(147, 82, 255))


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


def placas(d, cx, topo, alt, aceso=True):
    d.ellipse([cx - 88, topo - 16, cx + 88, topo + alt],
              fill=(249, 140, 50, 64 if aceso else 34))
    for k in range(6):
        am = k * 6.2832 / 6 + 0.52
        px = cx + math.cos(am) * 88
        py = topo + alt / 2 + math.sin(am) * (alt / 2 + 8)
        tx, ty = -math.sin(am), math.cos(am) * 0.55
        d.polygon([(px + tx * 30, py + ty * 30),
                   (px - tx * 30, py - ty * 30),
                   (px + math.cos(am) * 14,
                    py + math.sin(am) * 10)],
                  fill=(255, 190, 80, 240) if aceso
                  else (249, 115, 22, 205))
        d.line([(px + tx * 30, py + ty * 30),
                (px - tx * 30, py - ty * 30)],
               fill=(255, 240, 200, 255), width=5)


def rotulo(d, x, y, txt, cor=(235, 230, 250)):
    d.text((x, y), txt, font=font(17), fill=cor, anchor="mm")


# 362: Guarda segurando (antes lancava atraves)
im, d = fundo()
titulo(d, "BATUTA: GUARDA POTENTE SEGURA DE VERDADE",
       "Prensa · super · agarrão não lançam mais através da postura")
sprite(im, "batuta", 40, 330, alt=300)
placas(d, 330, 152, 300, aceso=True)
sprite(im, "darkness", 19, 640, alt=300, virar=True)
rotulo(d, 270, 500, "tocou, não conectou")
rotulo(d, 680, 500, "sem lançamento · sem cancelamento",
       (250, 204, 21))
im.save(OUT / "362-guarda-batuta-segura-sem-lancar.png")

# 363: postura termina ao atacar
im, d = fundo()
titulo(d, "BATUTA: POSTURA TERMINA AO ATACAR",
       "70f de postura defensiva — golpe/pulo/dash/provocação sai dela")
sprite(im, "batuta", 40, 250, alt=300)
placas(d, 250, 152, 300, aceso=False)
rotulo(d, 250, 500, "na postura: andar/recuar pode")
d.text((480, 300), "→", font=font(54),
       fill=(250, 204, 21), anchor="mm")
sprite(im, "batuta", 37, 720, alt=300)
rotulo(d, 720, 500, "atacou: escudo cai (sem super invulnerável)")
im.save(OUT / "363-guarda-batuta-postura-termina-atacar.png")

# 364: som do convidado/replay pelo total
im, d = fundo()
titulo(d, "BATUTA NO CONVIDADO/REPLAY: SOM PELO TOTAL",
       "o total já viajava no snapshot — sem campo novo no PvP v3")
sprite(im, "batuta", 0, 220, alt=300)
rotulo(d, 220, 500, "Batuta, O Barbudo")
linhas = [("Prensa Potente", "total 24", "direcional frente"),
          ("Agarrão Potente", "total 26", "único dele"),
          ("Guarda Potente", "total 19", "direcional trás"),
          ("Punho Sísmico", "total 32", "carga sísmica")]
for i, (a, b, c) in enumerate(linhas):
    y = 170 + i * 68
    d.rounded_rectangle([420, y - 26, 900, y + 26], 10,
                        fill=(24, 10, 46, 215),
                        outline=(249, 140, 50), width=2)
    d.text((445, y), a, font=font(19),
           fill=(248, 246, 255), anchor="lm")
    d.text((660, y), b, font=font(17),
           fill=(250, 204, 21), anchor="lm")
    d.text((775, y), c, font=font(16, False),
           fill=(216, 180, 254), anchor="lm")
im.save(OUT / "364-guarda-batuta-convidado-som-total.png")
print("renders 362-364 ok")
