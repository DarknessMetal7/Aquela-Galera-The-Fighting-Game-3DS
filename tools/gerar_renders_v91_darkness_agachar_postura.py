#!/usr/bin/env python3
"""Renders-espelho 0.91.0 DARKNESS: AGACHAR +
POSTURA + IDLE/MAX/TONTO TICK (341-343).
Sprites reais de gfx/ nos frames/escalas/dy das
tabelas novas lidas do source/main.c -- NAO e
captura do 3DS, guardados (regra 3 imagens/3h).
Recombinacao sobre poses aprovadas, nao desenho
a mao nem bracos cruzados inventados."""
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
D = (BASE / "source/main.c").read_text()
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

FRAMES = {nome: int(n) for nome, n in
          re.findall(r"(FR_\w+)=(\d+)", D)}


def ler_clip(nome, n):
    m = re.search(rf"{nome}\[{n}\]=\{{(.*?)\}};", D, re.S)
    linhas = re.findall(
        r"CQ\((\w+),(\d+),(-?\d+),(-?\d+),(\d+),(\d+),"
        r"(-?\d+),(\d+),", m.group(1))
    assert len(linhas) == n, nome
    return [(FRAMES[q[0]], int(q[4]), int(q[5]),
             int(q[3])) for q in linhas]  # frame,escX,escY,dy


AGACHAR = ler_clip("CLIP_DARK_AGACHAR_TICK_Q", 30)
TROCA = ler_clip("CLIP_DARK_BLOQ_TROCA_TICK_Q", 7)
IDLE = ler_clip("CLIP_DARK_IDLE_TICK_Q", 44)
MAXC = ler_clip("CLIP_DARK_MAX_TICK_Q", 20)
TONTO = ler_clip("CLIP_DARK_TONTO_TICK_Q", 36)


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


def fileira(im, d, itens, chao, alt=140, passo=152, x0=104):
    for k, (clip, qi, nome) in enumerate(itens):
        fr, ex, ey, dy = clip[qi]
        cx = x0 + k * passo
        sombra(d, cx, chao)
        sprite(im, "darkness", fr, cx, chao=chao, alt=alt,
               escx=ex, escy=ey, dy=dy)
        d.text((cx, chao + 24), nome, font=font(14),
               fill=(235, 230, 250), anchor="mm")


# 341: descer/subir por blend + segurado respirando
im, d = fundo()
titulo(d, "DARKNESS: AGACHAR ↔ EM PÉ",
       "22 tempos pelo blend real + segurado respirando (antes congelava)")
fileira(im, d, [(AGACHAR, 0, "q0 guarda"),
                (AGACHAR, 4, "q4 meio"),
                (AGACHAR, 8, "q8 fundo"),
                (AGACHAR, 12, "q12 assenta"),
                (AGACHAR, 17, "q17 quase"),
                (AGACHAR, 21, "q21 baixo")], 268)
fileira(im, d, [(AGACHAR, 22, "segurado q22"),
                (AGACHAR, 24, "q24 respira"),
                (AGACHAR, 26, "q26 volta"),
                (AGACHAR, 28, "q28 respira"),
                (IDLE, 0, "idle q0"),
                (IDLE, 14, "idle q14 pico")], 478)
im.save(OUT / "341-agachar-darkness-blend-respirando.png")

# 342: troca de postura defendendo + idle/max/tonto
im, d = fundo()
titulo(d, "DEFENDENDO: TROCA DE POSTURA",
       "em pé → baixo em 6 ticks no blockstun · volta igual no mixup")
fileira(im, d, [(TROCA, 0, "em pé q0"),
                (TROCA, 1, "q1"),
                (TROCA, 2, "q2 guarda3"),
                (TROCA, 3, "q3 meio"),
                (TROCA, 5, "q5 fundo"),
                (TROCA, 6, "baixo q6")], 268)
fileira(im, d, [(MAXC, 0, "MAX q0 carga"),
                (MAXC, 10, "MAX q10 pico"),
                (MAXC, 19, "MAX q19 pronta"),
                (TONTO, 0, "tonto q0"),
                (TONTO, 18, "tonto q18"),
                (IDLE, 33, "idle q33 vale")], 478)
im.save(OUT / "342-postura-darkness-blockstun-max-tonto.png")

# 343: luta — Darkness trocando pra baixo vs Alex
im, d = fundo()
titulo(d, "MIXUP: DARKNESS DESCE DEFENDENDO",
       "painel do treino mostra dark-bloq-troca q3/7 · caixa igual")
sombra(d, 330, 452, 110)
sombra(d, 640, 452, 110)
fr, ex, ey, dy = TROCA[4]
sprite(im, "darkness", fr, 330 - 14, chao=452, alt=300,
       escx=ex, escy=ey, dy=dy, alfa=32)
fr, ex, ey, dy = TROCA[3]
sprite(im, "darkness", fr, 330, chao=452, alt=300,
       escx=ex, escy=ey, dy=dy)
sprite(im, "alex", 15, 640, chao=452, alt=300,
       escx=104, escy=99, dy=0, virar=True)
d.text((485, 250), "DEFESA!", font=font(54),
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
im.save(OUT / "343-postura-darkness-luta-alex.png")
print("renders 341-343 ok")
