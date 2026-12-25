#!/usr/bin/env python3
"""Renders-espelho 0.118.0 MUSHI: CPU USA O KIT
DE JUDO LENDO A SITUACAO (422-424). Sprites
reais de gfx/ (sem f19/f39/f28: raio azul nao
entra) + placas/faixas com as faixas do
main.c -- NAO e captura do 3DS, guardados
(regra 3 imagens/3h)."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
OURO = (255, 220, 60)
VERMELHO = (220, 60, 60)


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
    d.rectangle([180, 108, 780, 112], fill=OURO)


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


def tatame(d, cx, chao=452, esc=1.0):
    for k in range(3):
        w = (120 - k * 26) * esc
        d.ellipse([cx - w, chao - 14 + k * 4,
                   cx + w, chao + 8 - k * 2],
                  outline=OURO + (200 - k * 45,), width=3)
    for k in range(6):
        x = cx - 90 * esc + k * 36 * esc
        d.line([(x, chao + 4), (x + 18 * esc, chao - 8)],
               fill=OURO + (150,), width=3)


def pegada(d, cx, cy, esc=1.0):
    d.ellipse([cx - 16 * esc, cy - 12 * esc,
               cx + 16 * esc, cy + 12 * esc],
              outline=OURO + (255,), width=4)
    for k in range(4):
        x = cx - 18 * esc + k * 12 * esc
        d.ellipse([x - 5 * esc, cy - 26 * esc,
                   x + 5 * esc, cy - 14 * esc],
                  fill=OURO + (255,))


def rotulo(d, x, y, txt, cor=(235, 230, 250)):
    d.text((x, y), txt, font=font(15), fill=cor, anchor="mm")


def caixa(d, x0, y0, x1, y1, txt, cor=(250, 204, 21)):
    d.rounded_rectangle([x0, y0, x1, y1], 10,
                        fill=(24, 10, 46, 215),
                        outline=OURO, width=2)
    d.text(((x0 + x1) // 2, (y0 + y1) // 2), txt,
           font=font(15), fill=cor, anchor="mm")


# 422: CPU le projetil/pressao (Postura) e longe (Tremor)
im, d = fundo()
titulo(d, "CPU DO MUSHI LÊ O PROJÉTIL E A PRESSÃO",
       "decisão espaçada 270–450f · chance 12/32/55% · nunca sempre")
tatame(d, 300)
sprite(im, "mushi", 22, 300, alt=300)
pegada(d, 405, 250, 0.9)
for k in range(4):
    x = 560 + k * 36
    d.ellipse([x - 15, 316 - k * 2, x + 15, 346 - k * 2],
              fill=(255, 150, 50, 90 + k * 35))
d.polygon([(526, 331), (554, 318), (554, 344)],
          fill=(255, 190, 90, 255))
sprite(im, "batuta", 18, 810, alt=300, virar=True)
caixa(d, 60, 462, 470, 502,
      "projétil ≤130px: POSTURA segura sem chip")
caixa(d, 490, 462, 900, 502,
      "pressão ≤85px: POSTURA · longe: TREMOR")
rotulo(d, 480, 524, "render-espelho · não é captura do 3DS",
       (216, 180, 254))
im.save(OUT / "422-cpu-mushi-le-projetil-postura.png")

# 423: agarrao/arremesso no defensor, punicao e cancel
im, d = fundo()
titulo(d, "CPU DO MUSHI: AGARRÃO, PUNIÇÃO E CANCELAMENTO",
       "quem defende na frente dele vai pro tatame")
tatame(d, 330)
sprite(im, "mushi", 15, 330, alt=300)
pegada(d, 475, 255, 1.0)
pegada(d, 545, 225, 0.7)
for k in range(5):
    x = 440 + k * 30
    d.line([(x, 330 - k * 8), (x + 36, 312 - k * 8)],
           fill=OURO + (220,), width=5)
sprite(im, "alex", 22, 720, alt=300, virar=True)
caixa(d, 60, 462, 470, 502,
      "defendendo 55–95px: AGARRÃO fura a defesa")
caixa(d, 490, 462, 900, 502,
      "defendendo <55px: ARREMESSO lança pra cima")
rotulo(d, 480, 524,
       "render-espelho · puniu/cancelou: Arremesso · Agarrão · Tremor",
       (216, 180, 254))
im.save(OUT / "423-cpu-mushi-agarrao-punicao-cancel.png")

# 424: CPU adversaria respeita a Postura dele
im, d = fundo()
titulo(d, "CPU ADVERSÁRIA RESPEITA A POSTURA DO MUSHI",
       "sem socar o escudo, sem projétil no vazio")
tatame(d, 240)
sprite(im, "mushi", 22, 240, alt=300)
pegada(d, 345, 250, 0.9)
rotulo(d, 240, 500, "Mushi · camiseta vermelha · judô")
linhas = [("Postura ativa (72f)",
           "recua e defende, não soca"),
          ("Postura segurando",
           "não joga projétil nela"),
          ("Mushi caído/invulnerável",
           "não joga projétil no vazio"),
          ("sorteio genérico dele",
           "sem whiff certo de energia")]
for i, (a, b) in enumerate(linhas):
    y = 170 + i * 68
    d.rounded_rectangle([420, y - 26, 900, y + 26], 10,
                        fill=(24, 10, 46, 215),
                        outline=OURO, width=2)
    d.text((445, y), a, font=font(16),
           fill=(248, 246, 255), anchor="lm")
    d.text((900 - 18, y), b, font=font(15, False),
           fill=(250, 204, 21), anchor="rm")
rotulo(d, 660, 524, "render-espelho · não é captura do 3DS",
       (216, 180, 254))
im.save(OUT / "424-cpu-adversaria-respeita-postura-mushi.png")
print("renders 422-424 ok")
