#!/usr/bin/env python3
"""Renders-espelho 0.94.0 BATUTA: GOLPES TICK A
TICK (350-352). Sprites reais de gfx/ nos
frames/escalas/dy das tabelas novas
CLIP_BATUTA_*_TICK_Q -- NAO e captura do 3DS,
guardados (regra 3 imagens/3h). Recombinacao
sobre poses aprovadas, nao desenho a mao."""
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
    d.text((480, 42), txt, font=font(32),
           fill=(248, 246, 255), anchor="mm")
    d.text((480, 80), sub, font=font(18, False),
           fill=(216, 180, 254), anchor="mm")
    d.rectangle([180, 108, 780, 112], fill=(147, 82, 255))


def sprite(im, lut, frame, cx, chao=452, alt=300,
           escx=100, escy=100, dy=0, alfa=255, virar=False):
    sp = Image.open(BASE / "gfx" /
                    ("%s_f%02d.png" % (lut, frame))
                    ).convert("RGBA")
    if virar:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    a = int(alt * escy / 100 * sp.height / 208)
    larg = int(sp.width * a / sp.height * escx / 100)
    sp = sp.resize((max(larg, 1), max(a, 1)), Image.NEAREST)
    if alfa < 255:
        canal = sp.getchannel("A").point(
            lambda v: v * alfa // 255)
        sp.putalpha(canal)
    im.paste(sp, (cx - larg // 2, chao - a + dy * 3), sp)


def sombra(d, cx, chao, larg=58):
    d.ellipse([cx - larg, chao - 10, cx + larg, chao + 11],
              fill=(10, 6, 22))


def fileira(im, d, clip, chao, alt=140, passo=152, x0=104):
    for k, (fr, ex, ey, dy, nome) in enumerate(clip):
        cx = x0 + k * passo
        sombra(d, cx, chao)
        sprite(im, "batuta", fr, cx, chao=chao, alt=alt,
               escx=ex, escy=ey, dy=dy)
        d.text((cx, chao + 24), nome, font=font(14),
               fill=(235, 230, 250), anchor="mm")


# 350: soco/chute + Punho Sismico
im, d = fundo()
titulo(d, "BATUTA: SOCO · CHUTE · PUNHO SÍSMICO",
       "tick a tick — fundo agachado, impacto baixo e largo")
fileira(im, d, [(14, 99, 99, 1, "soco q0"),
                (37, 95, 97, 3, "q5 fundo"),
                (15, 108, 97, 2, "q7 socão!"),
                (16, 99, 98, 2, "chute q0"),
                (38, 94, 96, 4, "q9 fundo"),
                (17, 109, 96, 1, "q11 chute!")], 268)
fileira(im, d, [(18, 99, 99, 1, "punho q0"),
                (39, 93, 96, 4, "q10 junta a onda"),
                (19, 109, 98, 1, "q11 solta!"),
                (39, 103, 99, 2, "q15 volta"),
                (18, 101, 100, 1, "q23 exausto"),
                (46, 100, 100, 0, "q31 guarda")], 478)
im.save(OUT / "350-golpes-batuta-soco-chute-punho.png")

# 351: Prensa/Guarda/Agarrao + super sequencia
im, d = fundo()
titulo(d, "BATUTA: PRENSA · GUARDA · AGARRÃO · SUPER",
       "armadura sustentada · postura recuando · ONDA SÍSMICA GIGANTE")
fileira(im, d, [(39, 95, 97, 3, "prensa q6 fundo"),
                (19, 109, 96, 3, "q9 ombrada!"),
                (19, 103, 100, 1, "guarda q6 postura"),
                (39, 94, 96, 3, "agarrão q6 fundo"),
                (19, 108, 97, 2, "q8 agarra!"),
                (46, 100, 100, 0, "q25 guarda")], 268)
# guarda q6 tem incl -15 (recua): redesenha rotulo honesto
fileira(im, d, [(39, 91, 95, 5, "super q11 carga"),
                (19, 112, 99, 0, "q12 impacto!"),
                (19, 110, 98, 2, "seq q21"),
                (19, 110, 98, 1, "q39"),
                (19, 112, 98, 0, "q48 final!"),
                (46, 100, 100, 0, "q83 guarda")], 478)
im.save(OUT / "351-golpes-batuta-prensa-guarda-super.png")

# 352: luta — Batuta no impacto final do super vs Darkness
im, d = fundo()
titulo(d, "ONDA SÍSMICA GIGANTE: IMPACTO FINAL",
       "painel do treino mostra batuta-super-seq q48/84 · caixa igual")
sombra(d, 330, 452, 110)
sombra(d, 650, 452, 110)
sprite(im, "batuta", 50, 330 + 16, chao=452, alt=300,
       escx=104, escy=99, dy=1, alfa=32)
sprite(im, "batuta", 19, 330, chao=452, alt=300,
       escx=112, escy=98, dy=0)
# onda sismica pelo chao: arcos laranja crescentes
for k in range(5):
    cx = 430 + k * 52
    r = 26 + k * 13
    d.arc([cx - r, 452 - r, cx + r, 452 + r * 0.35],
          start=180, end=360, fill=(255, 150, 50), width=6)
    d.arc([cx - r + 8, 452 - r + 8, cx + r - 8,
           452 + r * 0.35 - 4], start=180, end=360,
          fill=(255, 214, 150), width=3)
sprite(im, "darkness", 20, 650, chao=452, alt=300,
       escx=95, escy=102, dy=3, virar=True)
for cx, nome, cor, retr in (
        (70, "BATUTA", (255, 150, 50), "retrato_batuta"),
        (890, "DARKNESS", (170, 90, 255), "retrato_darkness")):
    d.rectangle([cx - 34, 122, cx + 34, 190],
                fill=(24, 10, 46), outline=cor, width=3)
    d.text((cx, 206), nome, font=font(15),
           fill=(248, 246, 255), anchor="mm")
    r = Image.open(BASE / "gfx" / (retr + ".png")
                   ).convert("RGBA").resize((64, 64),
                                             Image.NEAREST)
    im.paste(r, (cx - 32, 124), r)
d.rectangle([112, 130, 430, 146], fill=(52, 211, 153))
d.rectangle([530, 130, 848, 146], fill=(120, 40, 60))
d.rectangle([530, 130, 640, 146], fill=(52, 211, 153))
d.text((480, 506), "super canônico 70 · congelada 30f · "
       "frame data e dano intactos",
       font=font(16, False), fill=(190, 180, 215),
       anchor="mm")
im.save(OUT / "352-super-batuta-luta-darkness.png")
print("renders 350-352 ok")
