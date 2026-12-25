#!/usr/bin/env python3
"""Renders-espelho 0.112.0 PIU: SONS/EFEITOS DE
ASSINATURA + CONVIDADO (404-406). Sprites reais
de gfx/ nos frames dos clips tick dele + notas/
anel/guarda/carga/suor por codigo espelhando
desenharNotaPiuM/desenharNotasPiuM/
desenharAnelBeatPiuM do main.c -- NAO e captura
do 3DS, guardados (regra 3 imagens/3h).
Recombinacao sobre poses aprovadas, nao desenho
a mao KOF 2002."""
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
        r"static const ClipQuadro (CLIP_PIU_\w+_Q)\[\d+\]=\{"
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
AZUL = (56, 189, 248)
AMARELO = (250, 204, 21)
LARANJA = (249, 140, 50)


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


def nota(d, cx, cy, virado=1, tam=22, sdm=False):
    cor = LARANJA if sdm else AZUL
    cor2 = (255, 220, 130) if sdm else AMARELO
    d.ellipse([cx - tam * .42, cy - tam * .30,
               cx + tam * .42, cy + tam * .30], fill=cor)
    hx = cx + virado * tam * .40
    d.line([(hx, cy), (hx, cy - tam * 1.15)], fill=cor2,
           width=4)
    d.polygon([(hx, cy - tam * 1.15),
               (cx + virado * tam * .95, cy - tam * .92),
               (hx, cy - tam * .68)], fill=cor2)


def notas_orbita(d, cx, pes, alt, n=8, sdm=False,
                 fase=0.0):
    for k in range(n):
        ciclo = (fase + k / n) % 1.0
        ang = fase * 9 + k * 6.2832 / n
        raio = alt * 0.38
        px = cx + math.cos(ang) * raio
        py = pes - alt * (0.14 + 0.68 * ciclo)
        nota(d, px, py, 1, 20, sdm)


def anel_beat(d, cx, pes, prog=0.6, sdm=False):
    raio = 30 + 150 * prog
    cor = LARANJA if sdm else AZUL
    for k in range(12):
        a1 = k * 6.2832 / 12
        a2 = (k + 1) * 6.2832 / 12
        d.line([(cx + math.cos(a1) * raio,
                 pes + 2 + math.sin(a1) * raio * .13),
                (cx + math.cos(a2) * raio,
                 pes + 2 + math.sin(a2) * raio * .13)],
               fill=cor, width=5)


def cena(im, d, cx, clip, qi, nome, chao=452, alt=270):
    sombra(d, cx, chao, 80)
    fr, ex, ey, dy = tempo(clip, qi)
    sprite(im, "piu", fr, cx, chao=chao, alt=alt,
           escx=ex, escy=ey, dy=dy)
    d.text((cx, chao + 34), nome, font=font(15),
           fill=(235, 230, 250), anchor="mm")


# 404: whiff/impacto/defesa/guarda baixa
im, d = fundo()
titulo(d, "PIU: WHIFF · IMPACTO · DEFESA · GUARDA",
       "sons de beat dele · notas azuis/amarelas · guarda desce na baixa")
# whiff soco
notas_orbita(d, 150, 452, 270, n=4, fase=0.2)
cena(im, d, 150, "CLIP_PIU_SOCO_TICK_Q", 5, "whiff soco no beat")
# impacto
for k in range(6):
    a = k * 1.05
    d.line([(390 + math.cos(a) * 30, 300 + math.sin(a) * 30),
            (390 + math.cos(a) * 62, 300 + math.sin(a) * 62)],
           fill=AZUL, width=5)
cena(im, d, 390, "CLIP_PIU_PANDEIRO_TICK_Q", 6,
     "impacto bumbo+caixa")
# defesa
for k in range(5):
    am = -1.15 + 2.3 * (k + .5) / 5
    nota(d, 640 + math.cos(am) * 92,
         452 - 270 * .52 + math.sin(am) * 85, 1, 20)
cena(im, d, 640, "CLIP_PIU_BLOQUEAR_TICK_Q", 4,
     "defesa guizo aparado")
# guarda baixa
for k in range(5):
    am = -1.15 + 2.3 * (k + .5) / 5
    nota(d, 850 + math.cos(am) * 80,
         452 - 270 * .40 + math.sin(am) * 74, 1, 18)
cena(im, d, 850, "CLIP_PIU_BLOQUEAR_AGACH_TICK_Q", 4,
     "guarda baixa desce", alt=230)
im.save(OUT / "404-sons-piu-whiff-impacto-defesa.png")

# 405: super/SDM/MAX/esquiva
im, d = fundo()
titulo(d, "PIU: BEAT FINAL · SDM · MAX · ESQUIVA",
       "anel do bumbo no beat de 6 ticks · quack no super/SDM · MAX sem quack")
anel_beat(d, 170, 452, 0.65)
notas_orbita(d, 170, 452, 270, n=8, fase=0.35)
cena(im, d, 170, "CLIP_PIU_SUPER_TICK_Q", 30, "BEAT FINAL DA TURMA")
anel_beat(d, 430, 452, 0.8, sdm=True)
notas_orbita(d, 430, 452, 270, n=8, sdm=True, fase=0.6)
cena(im, d, 430, "CLIP_PIU_SUPER_TICK_Q", 42,
     "SDM quack duplo")
notas_orbita(d, 670, 452, 270, n=5, fase=0.15)
cena(im, d, 670, "CLIP_PIU_MAX_TICK_Q", 10, "MAX beat subindo")
notas_orbita(d, 870, 452, 240, n=6, fase=0.5)
cena(im, d, 870, "CLIP_PIU_ESQUIVA_TICK_Q", 13,
     "esquiva com notas", alt=240)
im.save(OUT / "405-sons-piu-super-sdm-max.png")

# 406: entrada/vitoria/carga/suor
im, d = fundo()
titulo(d, "PIU: ENTRADA · VITÓRIA · CARGA · SUOR",
       "quack na entrada/vitória · carga de notas · suor só no ativo")
notas_orbita(d, 150, 452, 270, n=5, fase=0.3)
cena(im, d, 150, "CLIP_PIU_ENTRADA_TICK_Q", 40,
     "entrada + quack")
for k in range(7):
    nota(d, 400 + ((k % 4) - 1.5) * 55,
         190 + (k * 37) % 200, 1, 20)
cena(im, d, 400, "CLIP_PIU_VITORIA_TICK_Q", 10,
     "vitória + quack")
for k in range(5):
    ang = k * 1.257
    nota(d, 640 + math.cos(ang) * 62,
         452 - 270 * .55 + math.sin(ang) * 45, 1, 20)
cena(im, d, 640, "CLIP_PIU_NOTA_TICK_Q", 6,
     "carga de notas (sem chama)")
# suor: ativo com gotas, recuperacao sem
for g in range(3):
    gx, gy = 850 - 70 - g * 14, 452 - 270 * .92 - g * 12
    d.polygon([(gx, gy - 11), (gx - 6, gy + 6),
               (gx + 6, gy + 6)], fill=(125, 211, 252))
cena(im, d, 850, "CLIP_PIU_SOCO_TICK_Q", 4,
     "suor só no ativo")
im.save(OUT / "406-piu-entrada-vitoria-carga-suor.png")
print("renders 404-406 ok")
