#!/usr/bin/env python3
"""Renders-espelho 0.83.0 VIRAR CONTEXTUAL (317-319).
Sprites reais de gfx/ nos frames/escalas das tabelas
CLIP_VIRAR_ANDAR/CORRER/AGACHADO_Q -- NAO e captura
do 3DS, guardados (regra 3 imagens/3h). Recombinacao
sobre poses aprovadas, nao desenho a mao KOF 2002."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
# (frame, escX, escY, dy) das tabelas novas
ANDAR = [(4, 97, 99, -1), (9, 93, 100, -3),
         (47, 91, 100, -2), (5, 94, 100, -2),
         (33, 97, 100, -1), (32, 98, 101, -4)]
CORRER = [(8, 100, 97, -2), (9, 96, 99, -6),
          (35, 93, 98, -4), (10, 96, 99, -5),
          (47, 99, 99, -5), (34, 100, 100, -7)]
AGACH = [(56, 100, 95, 2), (42, 97, 94, 2),
         (23, 95, 96, 2), (42, 97, 97, 2),
         (56, 100, 98, 2), (42, 102, 100, 1)]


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
           escx=100, escy=100, dy=0, sombra=False):
    sp = Image.open(BASE / "gfx" /
                    ("%s_f%02d.png" % (lut, frame))
                    ).convert("RGBA")
    # FR_FRAC do jogo: altura pela fracao do canvas/208
    a = int(alt * escy / 100 * sp.height / 208)
    larg = int(sp.width * a / sp.height * escx / 100)
    sp = sp.resize((max(larg, 1), a), Image.NEAREST)
    if sombra:
        alfa = sp.getchannel("A")
        sil = Image.new("RGBA", sp.size, (7, 4, 14, 255))
        sil.putalpha(alfa)
        sp = sil
    im.paste(sp, (cx - larg // 2, chao - a + dy * 2), sp)
    return larg


def sombra_chao(d, cx, chao=452, larg=64):
    d.ellipse([cx - larg, chao - 10, cx + larg, chao + 11],
              fill=(10, 6, 22))


def fileira(im, d, clip, nomes, chao, alt, rotulo=None):
    for k, (fr, ex, ey, dy) in enumerate(clip):
        cx = 105 + k * 150
        sombra_chao(d, cx, chao, 56)
        sprite(im, "darkness", fr, cx, chao=chao, alt=alt,
               escx=ex, escy=ey, dy=dy)
        d.text((cx, chao + 26), "q%d %s" % (k, nomes[k]),
               font=font(14), fill=(235, 230, 250),
               anchor="mm")
        if k < 5:
            d.text((cx + 75, chao - alt // 2), "›",
                   font=font(32), fill=(147, 82, 255),
                   anchor="mm")
    if rotulo:
        d.text((8, chao - alt // 2), rotulo, font=font(14),
               fill=(216, 180, 254), anchor="lm")


# 317: virar agachado, 6 tempos (Darkness)
im, d = fundo()
titulo(d, "VIRAR AGACHADO: 6 TEMPOS",
       "clip próprio — gira sem levantar pra guarda")
fileira(im, d, AGACH,
        ["agach-meio", "agachar2", "agachar", "agachar2",
         "agach-meio", "agachar2"], 430, 285)
d.text((480, 505), "fundo do giro no q2 (escX 95), "
       "sempre baixo — escY 94 a 100",
       font=font(16, False), fill=(190, 180, 215),
       anchor="mm")
im.save(OUT / "317-virar-agachado-6-tempos-darkness.png")

# 318: virar andando x correndo
im, d = fundo()
titulo(d, "VIRAR ANDANDO × CORRENDO",
       "cada estado gira no próprio ritmo, sem frear")
fileira(im, d, ANDAR,
        ["passo1", "passagem", "andar-meio", "passo2",
         "andar3", "andar2"], 262, 138, "ANDAR")
fileira(im, d, CORRER,
        ["correr-b", "passagem", "correr3", "correr-c",
         "andar-meio", "correr2"], 472, 138, "CORRER")
im.save(OUT / "318-virar-andar-correr-darkness.png")

# 319: elenco no fundo do giro agachado + Assombrado
im, d = fundo()
titulo(d, "TODO MUNDO GIRA AGACHADO",
       "q2 nos 6 — Assombrado não gira, sombra intacta")
elenco = ["darkness", "batuta", "nuscas", "piu",
          "mushi", "alex"]
for k, lut in enumerate(elenco):
    cx = 82 + k * 128
    sombra_chao(d, cx, 430, 54)
    sprite(im, lut, 23, cx, chao=430, alt=260, escx=95,
           escy=96, dy=2)
    d.text((cx, 462), lut.capitalize(), font=font(15),
           fill=(235, 230, 250), anchor="mm")
cx = 82 + 6 * 128
sombra_chao(d, cx, 430, 54)
sprite(im, "darkness", 0, cx, chao=430, alt=260,
       sombra=True)
for dx in (6, 18):
    d.ellipse([cx + dx - 3, 230, cx + dx + 3, 236],
              fill=(255, 60, 60))
d.text((cx, 462), "Assombrado", font=font(15),
       fill=(248, 113, 113), anchor="mm")
d.text((480, 508), "caixa real no quadro base de sempre; "
       "PvP e replay sem campo novo",
       font=font(16, False), fill=(190, 180, 215),
       anchor="mm")
im.save(OUT / "319-virar-agachado-elenco-fundo.png")
print("renders 317-319 ok")
