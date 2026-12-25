#!/usr/bin/env python3
"""Renders-espelho 0.104.0 NUSCAS: GIRO QUEBRA
PROJETIL DE VERDADE + CONTATO + CONVIDADO
(380-382). Sprites reais de gfx/ + placas com
as regras do main.c -- NAO e captura do 3DS,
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


def projetil(d, x, y, cor=(170, 90, 255)):
    for k in range(4):
        d.ellipse([x + k * 30 - 14, y - 14,
                   x + k * 30 + 14, y + 14],
                  fill=cor + (90 + k * 40,))
    d.polygon([(x - 34, y), (x - 6, y - 13), (x - 6, y + 13)],
              fill=(216, 180, 254, 255))


# 380: giro quebra o que encosta; alto passa por cima
im, d = fundo()
titulo(d, "GIRO DO NUSCAS QUEBRA PROJÉTIL DE VERDADE",
       "mesma geometria do contato: caixa ±13 sobre a hurtbox dele")
sprite(im, "nuscas", 15, 280, alt=300)
folhas(d, 280, 152, 300, aceso=True)
# topo da hurtbox (138 sobre os pes, escala do render)
d.line([(150, 212), (430, 212)], fill=(250, 204, 21, 255),
       width=3)
rotulo(d, 290, 196, "topo da hurtbox dele (138)",
       (250, 204, 21))
projetil(d, 470, 330)            # medio: quebra
projetil(d, 470, 428, (255, 220, 60))  # tremor baixo: quebra
projetil(d, 470, 160)            # aereo alto: passa por cima
sprite(im, "darkness", 19, 820, alt=300, virar=True)
caixa(d, 60, 462, 460, 502,
      "médio (52) e tremor (16): QUEBRA")
caixa(d, 480, 462, 900, 502,
      "aéreo alto: passa por cima, sem sumir")
rotulo(d, 480, 524, "render-espelho · não é captura do 3DS",
       (216, 180, 254))
im.save(OUT / "380-giro-nuscas-quebra-projetil-altura.png")

# 381: convidado/replay ouve e ve; chute giratorio dele
im, d = fundo()
titulo(d, "CONVIDADO E REPLAY OUVEM O GIRO QUEBRAR",
       "derivado da borda que já viajava · sem campo novo no PvP")
sprite(im, "nuscas", 15, 240, alt=300)
folhas(d, 240, 152, 300, aceso=True)
rotulo(d, 240, 500, "Nuscas Samambaia")
linhas = [("projétil some no giro",
           "som de folha dele"),
          ("giro 28 · super 48 · seq. 84",
           "totais que já viajavam"),
          ("agarrão 25 · recuo 15",
           "não quebram: fora"),
          ("chute giratório (22)",
           "som direcional do host")]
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
im.save(OUT / "381-convidado-nuscas-giro-projetil.png")

# 382: contato do kit -- lancamentos com folha dele
im, d = fundo()
titulo(d, "CONTATO DO KIT GIRATÓRIO DO NUSCAS",
       "lançamento do chute e do agarrão com folha e poeira dele")
sprite(im, "nuscas", 38, 300, alt=300)
sprite(im, "alex", 24, 620, chao=380, alt=260, virar=True)
folhas_xy = [(425, 318, 18), (468, 288, -24),
             (505, 322, 40), (540, 272, -12),
             (575, 306, 26), (455, 352, -38),
             (600, 262, 14)]
for x, y, ang in folhas_xy:
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    vx, vy = -uy, ux
    d.polygon([(x + ux * 20, y + uy * 20),
               (x + vx * 8, y + vy * 8),
               (x - ux * 20, y - uy * 20),
               (x - vx * 8, y - vy * 8)],
              fill=(134, 239, 172, 235))
    d.line([(x - ux * 20, y - uy * 20),
            (x + ux * 20, y + uy * 20)],
           fill=(220, 252, 231, 255), width=3)
for k in range(5):
    x = 250 + k * 34
    d.ellipse([x - 22, 428, x + 22, 452],
              fill=(198, 178, 150, 110))
caixa(d, 60, 462, 460, 502,
      "CHUTE GIRATÓRIO alto: derruba + folhas")
caixa(d, 480, 462, 900, 502,
      "AGARRÃO GIRATÓRIO: gira, lança + folhas")
rotulo(d, 480, 524,
       "render-espelho · só feedback, dano igual",
       (216, 180, 254))
im.save(OUT / "382-contato-nuscas-chute-agarrao-folhas.png")
print("renders 380-382 ok")
