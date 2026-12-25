#!/usr/bin/env python3
"""Renders-espelho 0.117.0 MUSHI: SONS/EFEITOS DE
ASSINATURA + CONVIDADO (419-421). Sprites reais
de gfx/ nos frames dos clips tick dele + pegadas/
anel do tatame/tatame/guarda/carga por codigo
espelhando desenharPegadaMushiM/
desenharPegadasMushiM/desenharAnelTatameMushiM/
desenharTatameMushiM do main.c -- NAO e captura
do 3DS, guardados (regra 3 imagens/3h).
Recombinacao sobre poses aprovadas, nao desenho
a mao KOF 2002. Sem raio azul (f19/f39 fora)."""
import math
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
D = (BASE / "source/main.c").read_text()
CLIPS = {}
for m in re.finditer(
        r"static const ClipQuadro (CLIP_MUSHI_\w+_Q)\[\d+\]=\{"
        r"(.*?)\};", D, re.S):
    CLIPS[m.group(1)] = [
        (f, int(dx), int(dy), int(ex), int(ey))
        for f, dx, dy, ex, ey in re.findall(
            r"CQ\((FR_\w+),\d+,(-?\d+),(-?\d+),"
            r"(\d+),(\d+),", m.group(2))]
enum = re.search(r"enum \{ FR_IDLE=0,(.*?)\n\};", D, re.S)
FRAMES = {"FR_IDLE": 0}
n = 1
for nome in re.findall(r"(FR_\w+)(?:=(\d+))?", enum.group(1)):
    if nome[1]:
        n = int(nome[1])
    FRAMES[nome[0]] = n
    n += 1
DOURADO = (255, 220, 60)
CREME = (255, 246, 220)
VERMELHO = (220, 60, 50)
TATAME = (217, 164, 65)


def font(n_, bold=True):
    return ImageFont.truetype(F if bold else FR, n_)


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
    d.line([(0, 452), (960, 452)], fill=(255, 140, 60),
           width=3)
    return im, d


def titulo(d, txt, sub):
    d.text((480, 42), txt, font=font(32),
           fill=(248, 246, 255), anchor="mm")
    d.text((480, 80), sub, font=font(18, False),
           fill=(216, 180, 254), anchor="mm")
    d.rectangle([180, 108, 780, 112], fill=(255, 140, 60))


def sprite(im, lut, frame, cx, chao=452, alt=300,
           escx=100, escy=100, dy=0, virar=False):
    assert frame not in (19, 39), "frame com raio azul"
    sp = Image.open(BASE / "gfx" /
                    ("%s_f%02d.png" % (lut, frame))
                    ).convert("RGBA")
    if virar:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    a = int(alt * escy / 100 * sp.height / 208)
    larg = int(sp.width * a / sp.height * escx / 100)
    sp = sp.resize((max(larg, 1), max(a, 1)), Image.NEAREST)
    im.paste(sp, (cx - larg // 2, chao - a + dy * 3), sp)


def sombra(d, cx, chao, larg=58):
    d.ellipse([cx - larg, chao - 10, cx + larg, chao + 11],
              fill=(10, 6, 22))


def tempo(clip, qi):
    f, dx, dy, ex, ey = CLIPS[clip][qi]
    return (FRAMES[f], ex, ey, dy)


def pegada(d, cx, cy, virado=1, tam=22, sdm=False):
    cor = VERMELHO if sdm else DOURADO
    a0, a1 = (-1.15, 1.15) if virado > 0 else (1.99, 4.29)
    for k in range(3):
        am0 = a0 + (a1 - a0) * k / 3
        am1 = a0 + (a1 - a0) * (k + .82) / 3
        d.line([(cx + math.cos(am0) * tam,
                 cy + math.sin(am0) * tam * .92),
                (cx + math.cos(am1) * tam,
                 cy + math.sin(am1) * tam * .92)],
               fill=cor, width=5)
    d.line([(cx - virado * tam * .55, cy),
            (cx + virado * tam * .55, cy)],
           fill=CREME, width=3)


def pegadas_orbita(d, cx, pes, alt, n=6, sdm=False,
                   fase=0.0):
    for k in range(n):
        ciclo = (fase + k / n) % 1.0
        ang = fase * 9 + k * 6.2832 / n
        raio = alt * 0.38
        px = cx + math.cos(ang) * raio
        py = pes - alt * (0.14 + 0.68 * ciclo)
        pegada(d, px, py, 1, 20, sdm)


def anel_tatame(d, cx, pes, prog=0.6, sdm=False):
    raio = 30 + 150 * prog
    cor = VERMELHO if sdm else DOURADO
    for k in range(12):
        a1 = k * 6.2832 / 12
        a2 = (k + 1) * 6.2832 / 12
        d.line([(cx + math.cos(a1) * raio,
                 pes + 2 + math.sin(a1) * raio * .13),
                (cx + math.cos(a2) * raio,
                 pes + 2 + math.sin(a2) * raio * .13)],
               fill=cor, width=5)


def tatame(d, cx, pes, forca=0.8, sdm=False):
    cor = VERMELHO if sdm else TATAME
    for k in range(3):
        larg = (52 + k * 26) * (0.55 + 0.45 * forca)
        d.line([(cx - larg, pes + 3 + k * 5),
                (cx + larg, pes + 3 + k * 5)],
               fill=cor, width=3)
        d.line([(cx + larg * .45, pes + 1 + k * 5),
                (cx + larg * .45, pes + 7 + k * 5)],
               fill=(146, 104, 52), width=2)
    for k in range(4):
        px = cx + ((k % 3) - 1) * 36
        py = pes - 8 - k * 7
        d.ellipse([px - 16, py - 5, px + 16, py + 5],
                  fill=(226, 204, 170))


def cena(im, d, cx, clip, qi, nome, chao=452, alt=270):
    sombra(d, cx, chao, 80)
    fr, ex, ey, dy = tempo(clip, qi)
    sprite(im, "mushi", fr, cx, chao=chao, alt=alt,
           escx=ex, escy=ey, dy=dy)
    d.text((cx, chao + 34), nome, font=font(15),
           fill=(235, 230, 250), anchor="mm")


# 419: whiff/impacto/defesa/guarda baixa
im, d = fundo()
titulo(d, "MUSHI: WHIFF · IMPACTO · DEFESA · GUARDA",
       "baque de tatame + pegada · esforço falante · guarda desce na baixa")
tatame(d, 150, 452, 0.6)
cena(im, d, 150, "CLIP_MUSHI_SOCO_TICK_Q", 6,
     "whiff soco pegada")
for k in range(6):
    a = k * 1.05
    d.line([(390 + math.cos(a) * 30, 300 + math.sin(a) * 30),
            (390 + math.cos(a) * 62, 300 + math.sin(a) * 62)],
           fill=DOURADO, width=5)
tatame(d, 390, 452, 0.9)
cena(im, d, 390, "CLIP_MUSHI_AGARRAO_TICK_Q", 4,
     "impacto baque no tatame")
for k in range(5):
    am = -1.15 + 2.3 * (k + .5) / 5
    pegada(d, 640 + math.cos(am) * 92,
           452 - 270 * .52 + math.sin(am) * 85, 1, 20)
cena(im, d, 640, "CLIP_MUSHI_BLOQUEAR_TICK_Q", 4,
     "defesa pegada aparada")
for k in range(5):
    am = -1.15 + 2.3 * (k + .5) / 5
    pegada(d, 850 + math.cos(am) * 80,
           452 - 270 * .40 + math.sin(am) * 74, 1, 18)
cena(im, d, 850, "CLIP_MUSHI_BLOQUEAR_AGACH_TICK_Q", 4,
     "guarda baixa desce", alt=230)
im.save(OUT / "419-sons-mushi-whiff-impacto-defesa.png")

# 420: super/SDM/MAX/esquiva
im, d = fundo()
titulo(d, "MUSHI: SUPER · SDM · MAX · ESQUIVA",
       "5 baques de tatame na grade · SDM vermelho · ukemi com pegadas")
anel_tatame(d, 170, 452, 0.65)
pegadas_orbita(d, 170, 452, 270, n=6, fase=0.35)
cena(im, d, 170, "CLIP_MUSHI_SUPER_TICK_Q", 26,
     "JUDÔ QUE JOGA LONGE")
anel_tatame(d, 430, 452, 0.8, sdm=True)
pegadas_orbita(d, 430, 452, 270, n=6, sdm=True, fase=0.6)
cena(im, d, 430, "CLIP_MUSHI_SUPER_SEQ_TICK_Q", 60,
     "SDM bla-bla + birra")
pegadas_orbita(d, 670, 452, 270, n=5, fase=0.15)
cena(im, d, 670, "CLIP_MUSHI_MAX_TICK_Q", 10,
     "MAX bla-bla subindo")
pegadas_orbita(d, 870, 452, 240, n=5, fase=0.5)
tatame(d, 870, 452, 0.6)
cena(im, d, 870, "CLIP_MUSHI_ESQUIVA_TICK_Q", 13,
     "esquiva ukemi", alt=240)
im.save(OUT / "420-sons-mushi-super-sdm-max.png")

# 421: entrada/vitoria/carga/postura
im, d = fundo()
titulo(d, "MUSHI: ENTRADA · VITÓRIA · CARGA · POSTURA",
       "bla-bla na entrada/vitória · carga sem chama · anel da postura")
pegadas_orbita(d, 150, 452, 270, n=5, fase=0.3)
cena(im, d, 150, "CLIP_MUSHI_ENTRADA_TICK_Q", 40,
     "entrada bla-bla + hm?")
for k in range(6):
    pegada(d, 400 + ((k % 3) - 1) * 62,
           200 + (k * 41) % 190, 1, 20)
cena(im, d, 400, "CLIP_MUSHI_VITORIA_TICK_Q", 10,
     "vitória pegadas caindo")
for k in range(5):
    ang = k * 1.257
    pegada(d, 640 + math.cos(ang) * 62,
           452 - 270 * .55 + math.sin(ang) * 45, 1, 20)
tatame(d, 640, 452, 0.85)
cena(im, d, 640, "CLIP_MUSHI_TREMOR_TICK_Q", 4,
     "carga sem chama")
# anel da postura aceso no contato
d.ellipse([850 - 88, 452 - 270 - 16, 850 + 88, 452 + 16],
          outline=CREME, width=3)
tatame(d, 850, 452, 0.9)
cena(im, d, 850, "CLIP_MUSHI_POSTURA_TICK_Q", 13,
     "Postura de Judô acesa")
im.save(OUT / "421-mushi-entrada-vitoria-carga-postura.png")
print("renders 419-421 ok")
