#!/usr/bin/env python3
"""Renders-espelho 0.115.0 MUSHI: POSTURA DE JUDO
QUE RESPEITA + GOLPES TICK A TICK (413-415).
Sprites reais de gfx/ + placas com os numeros do
main.c -- NAO e captura do 3DS, guardados (regra
3 imagens/3h)."""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
OURO = (255, 220, 60)
VERMELHO = (235, 60, 60)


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


def rotulo(d, x, y, txt, cor=(235, 230, 250)):
    d.text((x, y), txt, font=font(15), fill=cor, anchor="mm")


def caixa(d, x0, y0, x1, y1, txt, cor=(250, 204, 21)):
    d.rounded_rectangle([x0, y0, x1, y1], 10,
                        fill=(24, 10, 46, 215),
                        outline=OURO, width=2)
    d.text(((x0 + x1) // 2, (y0 + y1) // 2), txt,
           font=font(15), fill=cor, anchor="mm")


def anel(d, cx, cy=300, raio=105):
    d.ellipse([cx - raio, cy - raio, cx + raio, cy + raio],
              outline=OURO + (220,), width=4)
    d.ellipse([cx - raio + 14, cy - raio + 14,
               cx + raio - 14, cy + raio - 14],
              outline=(255, 200, 80, 120), width=2)


def tremor(d, cx, cy=440):
    for k in range(4):
        x = cx - 45 + k * 30
        d.arc([x, cy - 26, x + 34, cy + 10], 180, 360,
              fill=OURO + (255,), width=5)
    d.line([(cx - 60, cy + 4), (cx + 60, cy + 4)],
           fill=OURO + (255,), width=3)


def faisca(d, cx, cy):
    for ang in range(0, 360, 45):
        r = math.radians(ang)
        d.line([(cx + 10 * math.cos(r), cy + 10 * math.sin(r)),
                (cx + 34 * math.cos(r), cy + 34 * math.sin(r))],
               fill=OURO + (255,), width=5)
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9],
              fill=(255, 255, 255, 255))


def linhas_info(d, linhas, x0=650, x1=920, y0=190):
    for i, (a, b) in enumerate(linhas):
        y = y0 + i * 62
        d.rounded_rectangle([x0, y - 24, x1, y + 24], 10,
                            fill=(24, 10, 46, 215),
                            outline=OURO, width=2)
        d.text((x0 + 18, y), a, font=font(15),
               fill=(248, 246, 255), anchor="lm")
        d.text((x1 - 18, y), b, font=font(14, False),
               fill=OURO, anchor="rm")


# 413: postura respeita estados (antes/depois)
im, d = fundo()
titulo(d, "POSTURA DE JUDÔ QUE RESPEITA",
       "empurrão 14 · mesmo contrato da Guarda do Batuta (0.99.0)")
anel(d, 240)
sprite(im, "mushi", 19, 240, alt=300)
faisca(d, 385, 300)
sprite(im, "darkness", 21, 520, alt=290, virar=True)
rotulo(d, 200, 478, "Postura trás+X = 19")
rotulo(d, 500, 478, "invuln./caído/K.O.: não consome")
linhas_info(d, [("antes", "empurrava tudo, sem som"),
                ("postura × postura", "segura"),
                ("no ar", "impulso vx, sem teleporte"),
                ("no chão", "14px + faísca/poeira/som")],
            x0=640, x1=935, y0=185)
caixa(d, 60, 494, 900, 530,
      "bug anotado desde a 0.99.0 · frame data/dano intactos")
im.save(OUT / "413-postura-mushi-respeita-estados.png")

# 414: soco/chute/tremor tick a tick
im, d = fundo()
titulo(d, "GOLPES DO MUSHI TICK A TICK",
       "base firme e baixa · ativo sem quicar · volta assentando")
sprite(im, "mushi", 15, 180, alt=300)
rotulo(d, 180, 478, "Soco 5/3/9 = 17")
sprite(im, "mushi", 17, 480, alt=300)
rotulo(d, 480, 478, "Chute 8/4/14 = 26")
sprite(im, "mushi", 19, 770, alt=300)
tremor(d, 850)
rotulo(d, 770, 478, "Tremor X 12/1/20 = 33")
caixa(d, 110, 494, 850, 530,
      "camiseta vermelha · sem avental · caixa idêntica tick a tick")
im.save(OUT / "414-golpes-mushi-soco-chute-tremor.png")

# 415: arremesso/agarrao/postura + super
im, d = fundo()
titulo(d, "JUDÔ QUE JOGA LONGE + SEQUÊNCIA SDM",
       "super 12/6/30 = 48 · sequência 12/42/30 = 84 · 5 impactos")
sprite(im, "mushi", 19, 230, chao=438, alt=310)
sprite(im, "darkness", 24, 480, chao=400, alt=260,
       virar=True)
rotulo(d, 230, 478, "Arremesso 30 · Agarrão 24 · Postura 19")
linhas_info(d, [("carga", "base funda, sem quicar"),
                ("impactos", "12/21/30/39/48"),
                ("lançamento", "escX 107, incl 17"),
                ("custo", "70 energia (canônico)")],
            x0=620, x1=920, y0=190)
caixa(d, 110, 494, 850, 530,
      "281 subquadros novos · clips 4997 → 5278 · nenhum PNG novo")
im.save(OUT / "415-super-mushi-judo-que-joga-longe.png")
print("renders 413-415 ok")
