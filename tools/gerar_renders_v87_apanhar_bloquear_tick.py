#!/usr/bin/env python3
"""Renders-espelho 0.87.0 APANHAR/BLOQUEAR TICK A
TICK (329-331). Sprites reais de gfx/ nos
frames/escalas das tabelas CLIP_APANHAR_TICK_Q e
CLIP_BLOQUEAR_TICK_Q -- NAO e captura do 3DS,
guardados (regra 3 imagens/3h). Recombinacao sobre
poses aprovadas, nao desenho a mao KOF 2002."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
# (frame, escX, escY, dy, rotulo) das tabelas novas
APANHAR = [(40, 97, 101, 1, "q0 impacto"),
           (52, 96, 102, 2, "q2 meio"),
           (20, 95, 102, 3, "q4 fundo"),
           (52, 97, 101, 2, "q7 volta"),
           (6, 97, 101, 1, "q8 guarda3"),
           (30, 98, 101, 1, "q9 idle2"),
           (46, 99, 100, 0, "q11 meio"),
           (0, 100, 100, 0, "q19 assenta")]
BLOQUEAR = [(6, 99, 100, 0, "q0 entrada"),
            (53, 98, 99, 1, "q1 meio"),
            (41, 98, 99, 1, "q2 block2"),
            (22, 96, 98, 2, "q5 fundo"),
            (41, 97, 98, 2, "q7 volta"),
            (53, 98, 99, 1, "q8 meio"),
            (6, 99, 100, 0, "q12 guarda3"),
            (46, 100, 100, 0, "q15 assenta")]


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
    d.rectangle([180, 112, 780, 116], fill=(147, 82, 255))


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


# 329: apanhar tick a tick, destaques dos 20 tempos
im, d = fundo()
titulo(d, "APANHAR: 20 TEMPOS PELO TOTAL REAL",
       "leve mostra o impacto, pesado não congela nele")
fileira(im, d, APANHAR[:4], 262, 185)
# fantasma baixo do tempo seguinte atras do fundo q4
sprite(im, "darkness", 21, 115 + 2 * 230 + 16, chao=262,
       alt=185, escx=96, escy=102, dy=2, alfa=55)
sprite(im, "darkness", 20, 115 + 2 * 230, chao=262,
       alt=185, escx=95, escy=102, dy=3)
fileira(im, d, APANHAR[4:], 472, 162, passo=225, x0=128)
im.save(OUT / "329-apanhar-20-tempos-darkness.png")

# 330: bloquear tick a tick, destaques dos 16 tempos
im, d = fundo()
titulo(d, "BLOQUEAR: 16 TEMPOS PELO TOTAL REAL",
       "defesa perfeita entra, absorve e assenta")
fileira(im, d, BLOQUEAR[:4], 262, 185)
# arco de guarda atras do fundo q5
d.arc([115 + 3 * 230 - 70, 262 - 150, 115 + 3 * 230 + 70,
       262 + 10], start=300, end=60,
      fill=(196, 132, 255), width=5)
sprite(im, "darkness", 22, 115 + 3 * 230, chao=262,
       alt=185, escx=96, escy=98, dy=2)
fileira(im, d, BLOQUEAR[4:], 472, 162, passo=225, x0=128)
im.save(OUT / "330-bloquear-16-tempos-darkness.png")

# 331: elenco no fundo do apanhar q4 + Assombrado
im, d = fundo()
titulo(d, "TODO MUNDO APANHA NO FUNDO",
       "q4 fundo do apanhar-tick nos 6 — Assombrado silhueta")
elenco = ["darkness", "batuta", "nuscas", "piu",
          "mushi", "alex"]
for k, lut in enumerate(elenco):
    cx = 88 + k * 128
    sombra_chao(d, cx, 430, 54)
    sprite(im, lut, 20, cx, chao=430, alt=205, escx=95,
           escy=102, dy=3)
    d.text((cx, 462), lut.capitalize(), font=font(15),
           fill=(235, 230, 250), anchor="mm")
cx = 88 + 6 * 128
sombra_chao(d, cx, 430, 54)
sprite(im, "darkness", 20, cx, chao=430, alt=205,
       escx=95, escy=102, dy=3, sombra=True)
for dx in (-48, -36):
    d.ellipse([cx + dx - 3, 326, cx + dx + 3, 332],
              fill=(255, 60, 60))
d.text((cx, 462), "Assombrado", font=font(15),
       fill=(248, 113, 113), anchor="mm")
d.text((480, 508), "caixa idêntica à de antes tick a tick; "
       "painel mostra apanhar-tick qX/20",
       font=font(16, False), fill=(190, 180, 215),
       anchor="mm")
im.save(OUT / "331-apanhar-elenco-fundo.png")
print("renders 329-331 ok")
