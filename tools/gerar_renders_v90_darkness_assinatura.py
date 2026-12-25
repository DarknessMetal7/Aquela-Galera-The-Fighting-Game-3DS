#!/usr/bin/env python3
"""Renders-espelho 0.90.0 DARKNESS: ASSINATURA
TICK A TICK (338-340). Sprites reais de gfx/ nos
frames/escalas/dy das tabelas novas
CLIP_DARK_ENTRADA/TAUNT/VITORIA_TICK_Q -- NAO e
captura do 3DS, guardados (regra 3 imagens/3h).
Recombinacao sobre poses aprovadas, nao desenho
a mao nem bracos cruzados inventados."""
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
        sprite(im, "darkness", fr, cx, chao=chao, alt=alt,
               escx=ex, escy=ey, dy=dy)
        d.text((cx, chao + 24), nome, font=font(14),
               fill=(235, 230, 250), anchor="mm")


# 338: entrada 75t + taunt 28t / vitoria 27t
im, d = fundo()
titulo(d, "DARKNESS: ENTRADA · TAUNT · VITÓRIA",
       "assinatura tick a tick — 75/28/27 tempos, sem congelar")
fileira(im, d, [(6, 100, 100, 0, "entrada q0"),
                (57, 98, 102, -4, "q11 sobe"),
                (57, 98, 104, -8, "q23"),
                (44, 97, 106, -10, "q31 pico!"),
                (27, 98, 104, -7, "q40 desce"),
                (1, 100, 100, 0, "q67 guarda")], 268)
fileira(im, d, [(44, 100, 100, 0, "taunt q0"),
                (27, 98, 103, -6, "q8"),
                (44, 97, 105, -9, "q14 pico!"),
                (45, 100, 100, 0, "vitória q0"),
                (28, 98, 103, -8, "q8"),
                (45, 97, 105, -12, "q13 pico!")], 478)
im.save(OUT / "338-assinatura-darkness-entrada-taunt-vitoria.png")

# 339: pico da entrada respirando (antes 12t congelado)
im, d = fundo()
titulo(d, "ENTRADA: PICO RESPIRANDO",
       "q28–q39 mexendo todo tick · antes congelava 12 ticks")
fileira(im, d, [(44, 97, 105, -9, "q28"),
                (44, 97, 106, -10, "q31"),
                (44, 97, 105, -9, "q34"),
                (44, 96, 106, -10, "q37"),
                (57, 99, 103, -5, "q47 desce"),
                (1, 100, 100, 0, "q74 pronta")], 268)
fileira(im, d, [(44, 97, 104, -9, "taunt q13"),
                (44, 97, 105, -8, "q15"),
                (1, 100, 100, -1, "q27 guarda"),
                (45, 97, 105, -11, "vitória q12"),
                (45, 97, 105, -12, "q13"),
                (2, 100, 100, -1, "q26 emenda")], 478)
im.save(OUT / "339-entrada-darkness-pico-respirando.png")

# 340: luta — entrada do Darkness vs Alex, ASSALTO
im, d = fundo()
titulo(d, "ASSALTO: ENTRADA DO DARKNESS",
       "painel do treino mostra dark-entrada-tick q31/75 · caixa igual")
sombra(d, 330, 452, 110)
sombra(d, 640, 452, 110)
sprite(im, "darkness", 57, 330 - 14, chao=452, alt=300,
       escx=98, escy=104, dy=-8, alfa=32)
sprite(im, "darkness", 44, 330, chao=452, alt=300,
       escx=97, escy=106, dy=-10)
sprite(im, "alex", 6, 640, chao=452, alt=300,
       escx=100, escy=100, dy=0, virar=True)
d.text((485, 250), "ASSALTO 1", font=font(54),
       fill=(250, 204, 21), anchor="mm")
for cx, nome, cor, retr in (
        (70, "DARKNESS", (170, 90, 255), "retrato_darkness"),
        (890, "ALEX", (255, 90, 40), "retrato_alex")):
    d.rectangle([cx - 34, 122, cx + 34, 190],
                fill=(24, 10, 46), outline=cor, width=3)
    d.text((cx, 206), nome, font=font(15),
           fill=(248, 246, 255), anchor="mm")
    r = Image.open(BASE / "gfx" / (retr + ".png")
                   ).convert("RGBA").resize((64, 64),
                                             Image.NEAREST)
    im.paste(r, (cx - 32, 124), r)
d.rectangle([112, 130, 430, 146], fill=(52, 211, 153))
d.rectangle([530, 130, 848, 146], fill=(52, 211, 153))
d.text((480, 506), "mãos sempre em garra · sem bola roxa · "
       "frame data e dano intactos",
       font=font(16, False), fill=(190, 180, 215),
       anchor="mm")
im.save(OUT / "340-entrada-darkness-luta-alex.png")
print("renders 338-340 ok")
