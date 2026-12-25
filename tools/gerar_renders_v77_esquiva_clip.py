#!/usr/bin/env python3
"""Renders-espelho 0.77.0 CLIP DA ESQUIVA (299-301).
Le CLIP_ESQUIVA_Q + ESQUIVA_ROT do main.c e desenha os
sprites reais de gfx/ girando em torno do centro, igual
ao desenho novo -- NAO e captura do 3DS, guardados
(regra 3 imagens/3h)."""
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SRC = (BASE / "source/main.c").read_text()

FRAMES = {"FR_IDLE2": 30, "FR_AGACHAR2": 42,
          "FR_CAIR2": 43, "FR_LEVANTAR": 26}
m = re.search(r"CLIP_ESQUIVA_Q\[27\]=\{(.*?)\};", SRC, re.S)
CLIP = []
for q in re.findall(r"CQ\((\w+),1,0,(-?\d+),(\d+),(\d+),0,0,"
                    r"(-?\d+),(-?\d+),(\d+),(\d+),0,0,0,0\)",
                    m.group(1)):
    CLIP.append((q[0], int(q[1]), int(q[2]), int(q[3]),
                 tuple(int(v) for v in q[4:])))
assert len(CLIP) == 27, len(CLIP)
m = re.search(r"ESQUIVA_ROT\[27\]=\{(.*?)\};", SRC, re.S)
ROT = [int(v) for v in re.findall(r"-?\d+", m.group(1))]
assert len(ROT) == 27 and ROT[0] == 0 and ROT[-1] == -360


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


def sprite_girando(im, quem, tick, cx, chao=452, alt=300,
                   direcao=1, alfa=255):
    """Espelho do desenho: frame do tick, escX/escY/dy do
    clip, giro em torno do centro pelo ESQUIVA_ROT
    (PIL gira anti-horario: angulo = direcao*rot, igual
    ao esquivaAnguloRad do citro2d)."""
    nome, dy, escx, escy, _hurt = CLIP[tick]
    sp = Image.open(BASE / "gfx" /
                    ("%s_f%02d.png" % (quem, FRAMES[nome]))
                    ).convert("RGBA")
    h = int(alt * escy / 100)
    w = int(sp.width * alt / sp.height * escx / 100)
    sp = sp.resize((w, h), Image.NEAREST)
    if alfa < 255:
        a = sp.getchannel("A").point(lambda v: v * alfa // 255)
        sp.putalpha(a)
    ang = direcao * ROT[tick]
    if ang % 360:
        sp = sp.rotate(ang, resample=Image.BILINEAR,
                       expand=True)
    bob = -dy * 2.25 * alt / 354
    centro_y = chao - bob - alt / 2
    im.paste(sp, (int(cx - sp.width / 2),
                  int(centro_y - sp.height / 2)), sp)


def sprite_parado(im, nome, cx, chao=452, alt=300,
                  espelho=False):
    sp = Image.open(BASE / "gfx" / nome).convert("RGBA")
    larg = int(sp.width * alt / sp.height)
    sp = sp.resize((larg, alt), Image.NEAREST)
    if espelho:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    im.paste(sp, (cx - larg // 2, chao - alt), sp)


# 299: tira de filme -- 9 tempos dos 27, giro inteiro
im, d = fundo()
titulo(d, "ESQUIVA: 27 TEMPOS",
       "entra de pé · gira a volta inteira · sai pra guarda")
ticks = [0, 3, 6, 9, 13, 17, 20, 23, 26]
for k, t in enumerate(ticks):
    cx = 62 + k * 104
    sprite_girando(im, "darkness", t, cx, chao=400, alt=210)
    cor = (125, 211, 252) if t < 19 else (248, 113, 113)
    d.text((cx, 428), "tick %d" % t, font=font(16),
           fill=cor, anchor="mm")
    d.text((cx, 450), "%d°" % ROT[t], font=font(15, False),
           fill=(216, 180, 254), anchor="mm")
d.rectangle([40, 478, 620, 492], fill=(14, 60, 90))
d.rectangle([620, 478, 920, 492], fill=(90, 24, 24))
d.text((330, 485), "19f invulnerável", font=font(15),
       fill=(186, 230, 253), anchor="mm")
d.text((770, 485), "8f punível", font=font(15),
       fill=(254, 202, 202), anchor="mm")
d.text((480, 518), "hurtbox de cada tick igual à de antes — "
       "só o desenho mudou", font=font(17, False),
       fill=(235, 230, 250), anchor="mm")
im.save(OUT / "299-esquiva-clip-27-tempos.png")

# 300: meio do giro atravessando o Alex (tick 13, -180)
im, d = fundo()
titulo(d, "ESQUIVA!", "atravessa o corpo e o projétil rolando")
sprite_parado(im, "alex_f15.png", 600, alt=310, espelho=True)
sprite_girando(im, "darkness", 14, 452, alt=300, alfa=70)
sprite_girando(im, "darkness", 13, 430, alt=300)
for i in range(6):
    d.ellipse([270 + i * 26, 438 - (i % 2) * 8,
               292 + i * 26, 452 - (i % 2) * 8],
              fill=(150, 130, 170))
d.text((480, 500), "tick 13 de 27: de cabeça pra baixo, "
       "fantasma do próximo tempo atrás",
       font=font(20), fill=(125, 211, 252), anchor="mm")
im.save(OUT / "300-esquiva-giro-atravessa-alex.png")

# 301: saida punivel assentando na guarda + caixa
im, d = fundo()
titulo(d, "SAÍDA PUNÍVEL",
       "os 8f finais se leem no corpo: subindo pra guarda")
for k, t in enumerate([19, 22, 26]):
    cx = 190 + k * 240
    sprite_girando(im, "darkness", t, cx, chao=430, alt=260)
    hurt = CLIP[t][4]
    d.text((cx, 462), "tick %d · %d°" % (t, ROT[t]),
           font=font(17), fill=(248, 113, 113), anchor="mm")
    d.text((cx, 488), "hurtbox topo %d" % hurt[3],
           font=font(16, False), fill=(235, 230, 250),
           anchor="mm")
d.text((480, 520), "caixa alta na saída: apanhar cancela o rolo",
       font=font(17, False), fill=(216, 180, 254),
       anchor="mm")
im.save(OUT / "301-esquiva-saida-guarda-punivel.png")
print("renders 299-301 ok")
