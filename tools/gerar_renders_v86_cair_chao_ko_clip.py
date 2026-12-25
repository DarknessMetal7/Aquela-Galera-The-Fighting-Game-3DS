#!/usr/bin/env python3
"""Renders-espelho 0.86.0 CAIR NO CHAO + K.O. (326-328).
Sprites reais de gfx/ nos frames/escalas das tabelas
CLIP_CAIR_CHAO_Q/CLIP_CAIR_KO_Q -- NAO e captura do
3DS, guardados (regra 3 imagens/3h). Recombinacao
sobre poses aprovadas, nao desenho a mao KOF 2002."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
# (frame, escX, escY, dy, rotulo) das tabelas novas
CHAO = [(43, 102, 94, 3, "q0 impacto"),
        (54, 103, 93, 3, "q4 assenta"),
        (25, 104, 92, 4, "q8 chão"),
        (43, 103, 96, 1, "q12 rebote"),
        (25, 104, 93, 4, "q15 2º pouso"),
        (25, 102, 96, 3, "q22 respiro"),
        (25, 101, 97, 4, "q29 mexe"),
        (25, 101, 97, 4, "q37 prepara")]
KO = [(40, 95, 104, -4, "q0 tomba"),
      (43, 98, 100, 0, "q4 cair2"),
      (54, 100, 98, 1, "q7 meio"),
      (24, 102, 95, 3, "q11 cair"),
      (25, 104, 92, 4, "q15 chão"),
      (43, 103, 95, 1, "q18 rebote"),
      (25, 100, 98, 4, "q37 parado")]


def font(n, bold=True):
    return ImageFont.truetype(F if bold else FR, n)


def fundo():
    im = Image.new("RGB", (960, 540), (16, 10, 34))
    d = ImageDraw.Draw(im)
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
    d.text((480, 42), txt, font=font(36),
           fill=(248, 246, 255), anchor="mm")
    d.text((480, 82), sub, font=font(18, False),
           fill=(216, 180, 254), anchor="mm")
    d.rectangle([180, 102, 780, 106], fill=(147, 82, 255))


def sprite(im, lut, frame, cx, chao=452, alt=300,
           escx=100, escy=100, dy=0, sombra=False, alfa=255):
    sp = Image.open(BASE / "gfx" /
                    ("%s_f%02d.png" % (lut, frame))
                    ).convert("RGBA")
    a = int(alt * escy / 100 * sp.height / 208)
    larg = int(sp.width * a / sp.height * escx / 100)
    sp = sp.resize((max(larg, 1), max(a, 1)), Image.NEAREST)
    if sombra:
        sil = Image.new("RGBA", sp.size, (7, 4, 14, 255))
        sil.putalpha(sp.getchannel("A"))
        sp = sil
    if alfa < 255:
        canal = sp.getchannel("A").point(lambda v: v * alfa // 255)
        sp.putalpha(canal)
    im.paste(sp, (cx - larg // 2, chao - a + dy * 2), sp)
    return larg


def sombra_chao(d, cx, chao=452, larg=64):
    d.ellipse([cx - larg, chao - 10, cx + larg, chao + 11],
              fill=(10, 6, 22))


def fileira(im, d, clip, chao, alt, passo=230, x0=115):
    for k, (fr, ex, ey, dy, nome) in enumerate(clip):
        cx = x0 + k * passo
        sombra_chao(d, cx, chao, 78)
        sprite(im, "darkness", fr, cx, chao=chao, alt=alt,
               escx=ex, escy=ey, dy=dy)
        d.text((cx, chao + 26), nome, font=font(15),
               fill=(235, 230, 250), anchor="mm")


# 326: cair no chao, destaques dos 38 tempos (Darkness)
im, d = fundo()
titulo(d, "CAIR NO CHÃO: 38 TEMPOS",
       "impacto, rebote, respiro e prepara o levantar")
fileira(im, d, CHAO[:4], 262, 185)
# fantasma baixo do tempo seguinte atras do rebote q12
sprite(im, "darkness", 43, 115 + 3 * 230 + 16, chao=262,
       alt=185, escx=103, escy=95, dy=2, alfa=55)
sprite(im, "darkness", 43, 115 + 3 * 230, chao=262,
       alt=185, escx=103, escy=96, dy=1)
fileira(im, d, CHAO[4:], 472, 162, passo=225, x0=128)
im.save(OUT / "326-cair-chao-38-tempos-darkness.png")

# 327: queda do K.O. ate parar no chao
im, d = fundo()
titulo(d, "CAIR DO K.O.: 38 TEMPOS",
       "tomba, bate, rebate, respira fraco e para")
fileira(im, d, KO[:4], 272, 162)
fileira(im, d, KO[4:], 465, 162, x0=230)
d.text((480, 522), "caixa idêntica à de antes tick a tick; "
       "painel mostra cair-ko qX/38",
       font=font(16, False), fill=(190, 180, 215),
       anchor="mm")
im.save(OUT / "327-cair-ko-38-tempos-darkness.png")

# 328: elenco no rebote q12 + Assombrado
im, d = fundo()
titulo(d, "TODO MUNDO REBATE NO CHÃO",
       "q12 rebote do cair-chao nos 6 — Assombrado silhueta")
elenco = ["darkness", "batuta", "nuscas", "piu",
          "mushi", "alex"]
for k, lut in enumerate(elenco):
    cx = 88 + k * 128
    sombra_chao(d, cx, 430, 54)
    sprite(im, lut, 43, cx, chao=430, alt=205, escx=103,
           escy=96, dy=1)
    d.text((cx, 462), lut.capitalize(), font=font(15),
           fill=(235, 230, 250), anchor="mm")
cx = 88 + 6 * 128
sombra_chao(d, cx, 430, 54)
sprite(im, "darkness", 43, cx, chao=430, alt=205,
       escx=103, escy=96, dy=1, sombra=True)
for dx in (-48, -36):
    d.ellipse([cx + dx - 3, 326, cx + dx + 3, 332],
              fill=(255, 60, 60))
d.text((cx, 462), "Assombrado", font=font(15),
       fill=(248, 113, 113), anchor="mm")
d.text((480, 508), "PvP e replay sem campo novo; "
       "tropeço do Piu entra no tempo 10",
       font=font(16, False), fill=(190, 180, 215),
       anchor="mm")
im.save(OUT / "328-cair-chao-elenco-rebote.png")
print("renders 326-328 ok")
