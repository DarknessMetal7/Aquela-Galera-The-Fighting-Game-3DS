#!/usr/bin/env python3
"""Renders-espelho 0.93.0 DARKNESS: TRANSICOES
TICK (347-349). Sprites reais de gfx/ nos
frames/escalas/dy das tabelas novas lidas do
source/main.c -- NAO e captura do 3DS, guardados
(regra 3 imagens/3h). Recombinacao sobre poses
aprovadas, nao desenho a mao nem bracos cruzados
inventados."""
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


VIRAR = ler_clip("CLIP_DARK_VIRAR_TICK_Q", 6)
V_ANDAR = ler_clip("CLIP_DARK_VIRAR_ANDAR_TICK_Q", 6)
V_CORRER = ler_clip("CLIP_DARK_VIRAR_CORRER_TICK_Q", 6)
V_AGACH = ler_clip("CLIP_DARK_VIRAR_AGACH_TICK_Q", 6)
DASH_F = ler_clip("CLIP_DARK_DASH_FRENTE_TICK_Q", 13)
DASH_T = ler_clip("CLIP_DARK_DASH_TRAS_TICK_Q", 12)
SKID = ler_clip("CLIP_DARK_SKID_TICK_Q", 8)
ESQUIVA = ler_clip("CLIP_DARK_ESQUIVA_TICK_Q", 27)
QUEDA = ler_clip("CLIP_DARK_QUEDA_PEND_TICK_Q", 12)
APANH = ler_clip("CLIP_DARK_APANH_AR_TICK_Q", 20)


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
           escx=100, escy=100, dy=0, alfa=255, virar=False,
           giro=0):
    sp = Image.open(BASE / "gfx" /
                    ("%s_f%02d.png" % (lut, frame))
                    ).convert("RGBA")
    if virar:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    a = int(alt * escy / 100 * sp.height / 208)
    larg = int(sp.width * a / sp.height * escx / 100)
    sp = sp.resize((max(larg, 1), max(a, 1)), Image.NEAREST)
    if giro:
        sp = sp.rotate(giro, resample=Image.NEAREST,
                       expand=True)
    if alfa < 255:
        canal = sp.getchannel("A").point(
            lambda v: v * alfa // 255)
        sp.putalpha(canal)
    im.paste(sp, (cx - sp.width // 2,
                  chao - a + dy * 3), sp)


def sombra(d, cx, chao, larg=58):
    d.ellipse([cx - larg, chao - 10, cx + larg, chao + 11],
              fill=(10, 6, 22))


def fileira(im, d, itens, chao, alt=140, passo=152, x0=104):
    # item: (clip, qi, nome[, altura_ar[, giro_graus]])
    for k, item in enumerate(itens):
        clip, qi, nome = item[:3]
        ar = item[3] if len(item) > 3 else 0
        giro = item[4] if len(item) > 4 else 0
        fr, ex, ey, dy = clip[qi]
        cx = x0 + k * passo
        sombra(d, cx, chao)
        sprite(im, "darkness", fr, cx, chao=chao - ar,
               alt=alt, escx=ex, escy=ey, dy=dy, giro=giro)
        d.text((cx, chao + 24), nome, font=font(14),
               fill=(235, 230, 250), anchor="mm")


# 347: virar contextual (em pe/andar/correr/agachado)
im, d = fundo()
titulo(d, "DARKNESS: VIRAR CONTEXTUAL",
       "6 tempos cada · fundo do giro mais estreito, subindo leve")
fileira(im, d, [(VIRAR, 0, "virar q0 passagem"),
                (VIRAR, 2, "q2 fundo escX90"),
                (VIRAR, 5, "q5 assenta"),
                (V_ANDAR, 1, "andar q1 passagem"),
                (V_ANDAR, 2, "q2 fundo"),
                (V_ANDAR, 5, "q5 alto")], 268)
fileira(im, d, [(V_CORRER, 1, "correr q1 passagem"),
                (V_CORRER, 2, "q2 fundo"),
                (V_CORRER, 5, "q5 voo"),
                (V_AGACH, 0, "agachado q0"),
                (V_AGACH, 2, "q2 fundo"),
                (V_AGACH, 5, "q5 assenta")], 478)
im.save(OUT / "347-virar-contextual-darkness-tick.png")

# 348: dash frente/tras + skid
im, d = fundo()
titulo(d, "DARKNESS: DASH E SKID",
       "dash frente 13 · dash trás 12 · skid 8 tempos")
fileira(im, d, [(DASH_F, 0, "dash q0 guarda"),
                (DASH_F, 2, "q2 impulso"),
                (DASH_F, 4, "q4 disparo"),
                (DASH_F, 5, "q5 voo incl17"),
                (DASH_F, 9, "q9 smear"),
                (DASH_F, 12, "q12 saída")], 268, alt=126)
fileira(im, d, [(DASH_T, 1, "trás q1 impulso"),
                (DASH_T, 4, "q4 salto", 26),
                (DASH_T, 6, "q6 topo", 44),
                (DASH_T, 9, "q9 pouso"),
                (SKID, 0, "skid q0 freada"),
                (SKID, 4, "skid q4 assenta")], 478)
im.save(OUT / "348-dash-skid-darkness-tick.png")

# 349: esquiva rolando + queda pendente/apanhar aereo
im, d = fundo()
titulo(d, "DARKNESS: ESQUIVA, QUEDA E APANHAR AÉREO",
       "esquiva 27 · queda pendente 12 · apanhar aéreo 20 tempos")
fileira(im, d, [(ESQUIVA, 0, "esquiva q0"),
                (ESQUIVA, 4, "q4 tuck", 0, -41),
                (ESQUIVA, 9, "q9 girando", 0, -110),
                (ESQUIVA, 13, "q13 fundo", 0, -180),
                (ESQUIVA, 20, "q20 abrindo", 0, -294),
                (ESQUIVA, 26, "q26 guarda")], 268, alt=104)
fileira(im, d, [(QUEDA, 0, "queda q0 sobe", 52),
                (QUEDA, 5, "q5 tombando", 40),
                (QUEDA, 11, "q11 caindo", 16),
                (APANH, 0, "apanhar q0", 44),
                (APANH, 8, "q8 tomba", 36),
                (APANH, 19, "q19 abre", 24)], 492, alt=104)
im.save(OUT / "349-esquiva-queda-apanhar-aereo-darkness-tick.png")
print("renders 347-349 ok")
