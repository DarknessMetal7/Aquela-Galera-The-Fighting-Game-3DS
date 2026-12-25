#!/usr/bin/env python3
"""Renders-espelho 0.97.0 BATUTA: EFEITOS SISMICOS
(359-361). Sprites reais de gfx/ + efeitos
desenhados com as MESMAS formulas dos helpers
novos do main.c (rachaduras/poeira/onda/placas)
-- NAO e captura do 3DS, guardados (3 img/3h)."""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FENDA = [((6, 0), (52, 3), (96, 1)),
         ((-4, 1), (-44, 4), (-80, 2)),
         ((18, 2), (58, 7), (88, 9)),
         ((-16, 2), (-52, 8), (-76, 11))]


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
    d.text((480, 42), txt, font=font(31),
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


def rachaduras(d, cx, pes, virado, forca, sdm=False):
    alfa = min(225, int(70 + 150 * forca))
    cor = (235, 60, 40, alfa) if sdm else (249, 140, 50, alfa)
    for fenda in FENDA:
        for seg in range(2):
            x1 = cx + virado * fenda[seg][0] * (0.45 + 0.55 * forca)
            y1 = pes + fenda[seg][1]
            x2 = cx + virado * fenda[seg + 1][0] * (0.45 + 0.55 * forca)
            y2 = pes + fenda[seg + 1][1]
            d.line([(x1, y1), (x2, y2)],
                   fill=(38, 20, 12, alfa), width=5)
            d.line([(x1, y1 - 1), (x2, y2 - 1)], fill=cor, width=2)


def poeira(d, cx, pes, virado, forca, frame=40, sdm=False):
    for k in range(6):
        ciclo = ((frame * 0.9 + k * 23) % 84) / 84
        px = cx + virado * ((k % 3) - 1) * 34 \
            + math.sin(frame * 0.11 + k * 2.1) * 7
        py = pes - 4 - ciclo * (34 + 30 * forca)
        w = (20 + 26 * ciclo) * (0.7 + 0.5 * forca)
        alfa = int((1 - ciclo) * (46 + 70 * forca))
        cor = (220, 150, 130, alfa) if sdm \
            else (198, 178, 150, alfa)
        d.ellipse([px - w / 2, py - w * 0.16,
                   px + w / 2, py + w * 0.16], fill=cor)


def onda(d, cx, pes, prog, sdm=False):
    for anel in range(2):
        pr = prog - anel * 0.28
        if pr <= 0:
            continue
        pr = min(pr, 1)
        raio = 26 + 118 * pr
        alfa = int(205 * (1 - pr * 0.75))
        cor = (235, 60, 40, alfa) if sdm \
            else (249, 140, 50, alfa)
        pts = [(cx + math.cos(k * 6.2832 / 24) * raio,
                pes + 2 + math.sin(k * 6.2832 / 24)
                * raio * 0.13) for k in range(25)]
        d.line(pts, fill=cor, width=max(2, int(4.5 - 2 * pr)))


def placas_guarda(d, cx, topo, alt, aceso=True):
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


def rotulo(d, x, y, txt):
    d.text((x, y), txt, font=font(17),
           fill=(235, 230, 250), anchor="mm")


# 359: idle + carga do Punho
im, d = fundo()
titulo(d, "BATUTA: IDLE SÍSMICO · CARGA DO PUNHO",
       "poeira/rachaduras nos pés e anéis no chão — sem chama genérica")
rachaduras(d, 240, 452, 1, 0.42)
poeira(d, 240, 452, 1, 0.35)
sprite(im, "batuta", 0, 240, alt=300)
rotulo(d, 240, 500, "idle: detalhe próprio dele")
onda(d, 700, 452, 0.95)
rachaduras(d, 700, 452, -1, 0.95)
poeira(d, 700, 452, -1, 0.9, frame=70)
sprite(im, "batuta", 19, 700, alt=300, virar=True)
d.ellipse([700 - 78, 452 - 205, 700 - 28, 452 - 155],
          fill=(249, 115, 22, 150))
d.ellipse([700 - 67, 452 - 194, 700 - 39, 452 - 166],
          fill=(255, 220, 130, 225))
rotulo(d, 700, 500, "carga do Punho Sísmico (startup)")
im.save(OUT / "359-efeitos-batuta-idle-carga-punho.png")

# 360: Guarda Potente + defesa baixa
im, d = fundo()
titulo(d, "BATUTA: GUARDA POTENTE · DEFESA BAIXA",
       "placas laranja segmentadas acendendo — arco desce na guarda baixa")
rachaduras(d, 260, 452, 1, 0.9)
poeira(d, 260, 452, 1, 0.55)
sprite(im, "batuta", 40, 260, alt=300)
placas_guarda(d, 260, 452 - 300, 300, aceso=True)
rotulo(d, 260, 500, "Guarda Potente segurando golpe")
sprite(im, "batuta", 23, 700, alt=270, virar=True)
for k in range(5):
    am = 1.99 + (4.29 - 1.99) * (k + 0.5) / 5
    px = 700 + math.cos(am) * 92
    py = 452 - 270 * 0.40 + math.sin(am) * 92 * 0.92
    d.polygon([(px, py - 24), (px - 17, py), (px, py + 24)],
              fill=(249, 115, 22, 225))
    d.line([(px, py - 24), (px - 17, py)],
           fill=(255, 230, 170, 240), width=4)
rotulo(d, 700, 500, "defesa baixa: placas no lugar certo")
im.save(OUT / "360-efeitos-batuta-guarda-defesa-baixa.png")

# 361: super/SDM onda no chao
im, d = fundo()
titulo(d, "BATUTA: ONDA SÍSMICA GIGANTE NO CHÃO",
       "super com onda/rachaduras/poeira — SDM avermelha")
onda(d, 300, 452, 0.9)
rachaduras(d, 300, 452, 1, 1.0)
poeira(d, 300, 452, 1, 1.0, frame=90)
sprite(im, "batuta", 37, 300, alt=320)
rotulo(d, 300, 500, "super (70 de energia)")
onda(d, 700, 452, 0.9, sdm=True)
rachaduras(d, 700, 452, -1, 1.0, sdm=True)
poeira(d, 700, 452, -1, 1.0, frame=90, sdm=True)
sprite(im, "batuta", 37, 700, alt=320, virar=True)
rotulo(d, 700, 500, "SDM (vida ≤ 25%, +35%)")
im.save(OUT / "361-efeitos-batuta-super-sdm-onda.png")
print("renders 359-361 ok")
