#!/usr/bin/env python3
"""Renders-espelho 0.114.0 PIU: NOTA QUE ENCONTRA
DE VERDADE (410-412).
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
AZUL = (56, 189, 248)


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


def nota(d, cx, cy, esc=1.0, cor=(56, 189, 248)):
    d.ellipse([cx - 13 * esc, cy - 9 * esc,
               cx + 13 * esc, cy + 9 * esc],
              fill=cor + (255,))
    d.rectangle([cx + 10 * esc, cy - 44 * esc,
                 cx + 15 * esc, cy], fill=cor + (255,))
    d.polygon([(cx + 15 * esc, cy - 44 * esc),
               (cx + 34 * esc, cy - 34 * esc),
               (cx + 15 * esc, cy - 22 * esc)],
              fill=cor + (255,))


def rotulo(d, x, y, txt, cor=(235, 230, 250)):
    d.text((x, y), txt, font=font(15), fill=cor, anchor="mm")


def caixa(d, x0, y0, x1, y1, txt, cor=(250, 204, 21)):
    d.rounded_rectangle([x0, y0, x1, y1], 10,
                        fill=(24, 10, 46, 215),
                        outline=AZUL, width=2)
    d.text(((x0 + x1) // 2, (y0 + y1) // 2), txt,
           font=font(15), fill=cor, anchor="mm")



def tremor(d, cx, cy=440):
    for k in range(4):
        x = cx - 45 + k * 30
        d.arc([x, cy - 26, x + 34, cy + 10], 180, 360,
              fill=(250, 204, 21, 255), width=5)
    d.line([(cx - 60, cy + 4), (cx + 60, cy + 4)],
           fill=(250, 204, 21, 255), width=3)


def faisca(d, cx, cy):
    for ang in range(0, 360, 45):
        r = math.radians(ang)
        d.line([(cx + 10 * math.cos(r), cy + 10 * math.sin(r)),
                (cx + 34 * math.cos(r), cy + 34 * math.sin(r))],
               fill=(56, 189, 248, 255), width=5)
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9],
              fill=(255, 255, 255, 255))


# 410: nota x tremor baixo passam um pelo outro
im, d = fundo()
titulo(d, "NOTA DO PIU SÓ CANCELA ENCOSTANDO",
       "caixas ±13 sobrepostas na vertical · |dy| < 26")
sprite(im, "piu", 15, 210, alt=300)
nota(d, 430, 330, 1.1)
d.rectangle([430 - 31, 330 - 31, 430 + 31, 330 + 31],
            outline=(56, 189, 248, 200), width=2)
rotulo(d, 430, 282, "nota y 52 · caixa 39–65", AZUL)
tremor(d, 640)
d.rectangle([640 - 31, 416, 640 + 31, 452],
            outline=(250, 204, 21, 200), width=2)
rotulo(d, 640, 392, "tremor y 16 · caixa 3–29",
       (250, 204, 21))
sprite(im, "mushi", 19, 830, alt=300, virar=True)
caixa(d, 60, 462, 470, 502,
      "antes: |dx|<18 sem altura apagava o tremor")
caixa(d, 490, 462, 900, 502,
      "agora: passam um pelo outro, defende baixo")
rotulo(d, 480, 524, "render-espelho · não é captura do 3DS",
       (216, 180, 254))
im.save(OUT / "410-nota-piu-tremor-passa.png")

# 411: nota x media cancela com assinatura dele
im, d = fundo()
titulo(d, "NOTA × PROJÉTIL MÉDIO: CANCELA NO BEAT",
       "mesma altura encosta · faísca azul + guizo aparado")
sprite(im, "piu", 15, 220, alt=300)
nota(d, 420, 330, 1.0)
faisca(d, 520, 330)
for k in range(4):
    x = 590 + k * 32
    d.ellipse([x - 14, 316 - k * 2, x + 14, 344 - k * 2],
              fill=(170, 90, 255, 90 + k * 35))
sprite(im, "darkness", 19, 800, alt=300, virar=True)
caixa(d, 60, 462, 470, 502,
      "nota × nota/média: cancela como sempre")
caixa(d, 490, 462, 900, 502,
      "host e convidado ouvem o guizo dele")
rotulo(d, 480, 524, "render-espelho · não é captura do 3DS",
       (216, 180, 254))
im.save(OUT / "411-nota-piu-cancela-media.png")

# 412: CPU nao responde tremor com nota + convidado
im, d = fundo()
titulo(d, "CPU DO PIU NÃO GASTA NOTA NO TREMOR",
       "só projétil na altura dela (26 < y < 78) vira leitura")
sprite(im, "piu", 27, 240, alt=300)
nota(d, 150, 190, 0.8)
tremor(d, 330)
rotulo(d, 240, 500, "Piu · azul detalhado · rap/rimas")
linhas = [("projétil médio vindo",
           "NOTA cancela no encontro"),
          ("tremor baixo vindo",
           "defesa baixa, sem gastar leitura"),
          ("nota aérea alta",
           "não apaga projétil no chão"),
          ("convidado/replay",
           "vê e ouve o cancelamento")]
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
im.save(OUT / "412-cpu-piu-nota-altura-convidado.png")
print("renders 410-412 ok")
