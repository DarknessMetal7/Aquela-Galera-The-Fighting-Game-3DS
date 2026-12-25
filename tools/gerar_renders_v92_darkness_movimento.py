#!/usr/bin/env python3
"""Renders-espelho 0.92.0 DARKNESS: ANDAR/CORRER/
PULO/POUSO/ROLAMENTO/REC. AEREA TICK (344-346).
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


ANDAR = ler_clip("CLIP_DARK_ANDAR_TICK_Q", 30)
CORRER = ler_clip("CLIP_DARK_CORRER_TICK_Q", 18)
PULAR = ler_clip("CLIP_DARK_PULAR_TICK_Q", 27)
POUSO = ler_clip("CLIP_DARK_POUSO_TICK_Q", 8)
ROL = ler_clip("CLIP_DARK_ROLAMENTO_TICK_Q", 18)
REC = ler_clip("CLIP_DARK_REC_AEREA_TICK_Q", 18)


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
    # item: (clip, qi, nome) ou (clip, qi, nome, altura_ar)
    for k, item in enumerate(itens):
        clip, qi, nome = item[:3]
        ar = item[3] if len(item) > 3 else 0
        fr, ex, ey, dy = clip[qi]
        cx = x0 + k * passo
        sombra(d, cx, chao)
        sprite(im, "darkness", fr, cx, chao=chao - ar,
               alt=alt, escx=ex, escy=ey, dy=dy)
        d.text((cx, chao + 24), nome, font=font(14),
               fill=(235, 230, 250), anchor="mm")


# 344: andar 30 tempos + correr 18 tempos
im, d = fundo()
titulo(d, "DARKNESS: ANDAR E CORRER",
       "30 tempos pela fase do passo · 18 tempos, 1 por tick correndo")
fileira(im, d, [(ANDAR, 0, "andar q0 contato"),
                (ANDAR, 4, "q4 passo"),
                (ANDAR, 7, "q7 alto"),
                (ANDAR, 10, "q10 passagem"),
                (ANDAR, 12, "q12 passo2"),
                (ANDAR, 22, "q22 outro pe")], 268)
fileira(im, d, [(CORRER, 0, "correr q0"),
                (CORRER, 3, "q3 smear"),
                (CORRER, 4, "q4 voo"),
                (CORRER, 5, "q5 passagem"),
                (CORRER, 8, "q8 smear"),
                (CORRER, 13, "q13 voo")], 478)
im.save(OUT / "344-andar-correr-darkness-tick.png")

# 345: pulo impulso -> subida -> apice -> queda -> pouso
im, d = fundo()
titulo(d, "DARKNESS: PULO E POUSO",
       "impulso 3 ticks · faixas de vy x3 · pouso com impacto fundo")
fileira(im, d, [(PULAR, 0, "impulso q0", 0),
                (PULAR, 2, "q2 fundo", 0),
                (PULAR, 3, "subida q3", 30),
                (PULAR, 9, "q9 subindo", 52),
                (PULAR, 12, "apice q12", 64),
                (PULAR, 15, "q15 virando", 60)], 292, alt=104)
fileira(im, d, [(PULAR, 18, "queda q18", 46),
                (PULAR, 21, "q21 caindo", 28),
                (PULAR, 24, "q24 smear", 12),
                (PULAR, 26, "q26 rapida", 4),
                (POUSO, 0, "pouso impacto", 0),
                (POUSO, 7, "pouso guarda", 0)], 492, alt=104)
im.save(OUT / "345-pulo-pouso-darkness-tick.png")

# 346: rolamento de recuperacao + recuperacao aerea
im, d = fundo()
titulo(d, "DARKNESS: ROLAMENTO E REC. AÉREA",
       "18 tempos cada, 1 por tick · caixa igual à base")
fileira(im, d, [(ROL, 0, "rolamento q0"),
                (ROL, 2, "q2 tuck"),
                (ROL, 4, "q4 volta"),
                (ROL, 7, "q7 girando"),
                (ROL, 10, "q10 tuck"),
                (ROL, 17, "q17 assenta")], 268, alt=96)
fileira(im, d, [(REC, 0, "rec. q0 recoil", 40),
                (REC, 3, "q3 tuck", 46),
                (REC, 5, "q5 abre", 50),
                (REC, 9, "q9 guarda ar", 44),
                (REC, 12, "q12 assentando", 32),
                (REC, 17, "q17 pronta", 18)], 478, alt=110)
im.save(OUT / "346-rolamento-rec-aerea-darkness-tick.png")
print("renders 344-346 ok")
