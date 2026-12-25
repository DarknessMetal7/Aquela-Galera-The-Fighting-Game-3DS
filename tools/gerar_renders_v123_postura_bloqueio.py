#!/usr/bin/env python3
"""Renders-espelho 0.123.0 POSTURA DE BLOQUEIO 6/6
(428-430). Sprites reais de gfx/ + placas com os
numeros do main.c -- NAO e captura do 3DS,
guardados (regra 3 imagens/3h)."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
ROXO = (168, 85, 247)
OURO = (255, 220, 60)


def font(n, bold=True):
    return ImageFont.truetype(F if bold else FR, n)


def fundo():
    im = Image.new("RGB", (960, 540), (14, 8, 30))
    d = ImageDraw.Draw(im, "RGBA")
    for i in range(18):
        f = i / 17
        d.rectangle([0, i * 30, 960, i * 30 + 31],
                    fill=(14 + int(26 * f), 8,
                          30 + int(44 * (1 - f))))
    d.polygon([(0, 540), (960, 540), (960, 452),
               (0, 452)], fill=(34, 22, 54))
    d.line([(0, 452), (960, 452)], fill=ROXO, width=3)
    d.ellipse([800, 30, 910, 140], fill=(235, 230, 250))
    d.ellipse([828, 22, 922, 132], fill=(20, 12, 40))
    return im, d


def titulo(d, txt, sub):
    d.text((430, 42), txt, font=font(27),
           fill=(248, 246, 255), anchor="mm")
    d.text((430, 80), sub, font=font(17, False),
           fill=(216, 180, 254), anchor="mm")
    d.rectangle([140, 108, 720, 112], fill=ROXO)


def sprite(im, lut, frame, cx, chao=452, alt=280,
           alpha=255, esc_y=1.0, sombra=False):
    sp = Image.open(BASE / "gfx" /
                    ("%s_f%02d.png" % (lut, frame))
                    ).convert("RGBA")
    a = int(alt * sp.height / 208 * esc_y)
    larg = int(sp.width * alt / 208)
    sp = sp.resize((max(larg, 1), max(a, 1)),
                   Image.NEAREST)
    if sombra:
        preto = Image.new("RGBA", sp.size, (8, 4, 18, 255))
        preto.putalpha(sp.split()[3])
        sp = preto
    if alpha < 255:
        sp.putalpha(sp.split()[3].point(
            lambda v: v * alpha // 255))
    im.paste(sp, (cx - larg // 2, chao - a), sp)
    return sp


def rotulo(d, x, y, txt, cor=(235, 230, 250)):
    d.text((x, y), txt, font=font(15), fill=cor,
           anchor="mm")


def caixa(d, x0, y0, x1, y1, txt, cor=(250, 204, 21)):
    d.rounded_rectangle([x0, y0, x1, y1], 10,
                        fill=(22, 10, 42, 220),
                        outline=ROXO, width=2)
    d.text(((x0 + x1) // 2, (y0 + y1) // 2), txt,
           font=font(15), fill=cor, anchor="mm")


# 428: Mushi troca de postura no blockstun (6 ticks)
im, d = fundo()
titulo(d, "MUSHI: POSTURA DE BLOQUEIO",
       "em pé → troca (7 tempos) → baixo · relógio de 6 ticks")
for cx, fr, txt in [(170, 22, "bloquear em pé · pos 0"),
                    (480, 56, "trocando · pos 0,5"),
                    (790, 23, "bloquear baixo · pos 1")]:
    sprite(im, "mushi", fr, cx, alt=270)
    rotulo(d, cx, 140, txt, (216, 180, 254))
caixa(d, 60, 462, 470, 502,
      "antes: pos herdada do lutador anterior")
caixa(d, 490, 462, 900, 502,
      "agora: 6/6 trocam igual · só desenho")
im.save(OUT / "428-mushi-postura-bloqueio-troca.png")

# 429: arco de guarda baixo + fantasma assentando
im, d = fundo()
titulo(d, "DARKNESS: ARCO BAIXO E FANTASMA",
       "defendendo baixo o arco desce · fantasma assenta agachado")
sprite(im, "darkness", 42, 300, alt=270, alpha=90)
sprite(im, "darkness", 23, 330, alt=270)
d.arc([250, 240, 440, 445], start=300, end=60,
      fill=(192, 132, 252, 255), width=7)
rotulo(d, 315, 140, "bloquear baixo dele", (216, 180, 254))
sprite(im, "darkness", 42, 690, alt=270, alpha=90)
sprite(im, "darkness", 23, 720, alt=270)
rotulo(d, 705, 140, "último tick: assenta agachado",
       (216, 180, 254))
caixa(d, 60, 462, 470, 502,
      "arco baixo também na troca (pos > 0,45)")
caixa(d, 490, 462, 900, 502,
      "fantasma: FR_AGACHAR2, não idle em pé")
im.save(OUT / "429-darkness-arco-baixo-fantasma.png")

# 430: sombra do Assombrado forma-Darkness agachada
im, d = fundo()
titulo(d, "ASSOMBRADO: SOMBRA AGACHADA",
       "forma-Darkness defendendo baixo abaixa ×0,80 igual às outras 5")
sprite(im, "darkness", 22, 280, alt=270, sombra=True)
rotulo(d, 280, 140, "em pé · altura cheia",
       (216, 180, 254))
sprite(im, "darkness", 23, 680, alt=270, sombra=True,
       esc_y=0.80)
rotulo(d, 680, 140, "agachado · silhueta ×0,80",
       (216, 180, 254))
caixa(d, 60, 462, 470, 502,
      "antes: forma-Darkness ficava alta")
caixa(d, 490, 462, 900, 502,
      "agora: 6/6 abaixam igual · só desenho")
im.save(OUT / "430-assombrado-sombra-agachada.png")

print("renders 428-430 gerados (guardados)")
