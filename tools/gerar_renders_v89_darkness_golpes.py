#!/usr/bin/env python3
"""Renders-espelho 0.89.0 DARKNESS: TODOS OS
GOLPES TICK A TICK (335-337). Sprites reais de
gfx/ nos frames/escalas/dy das tabelas novas
CLIP_DARK_SOCO/CHUTE, TREVA/TELEPORTE/PASSO,
SUPER/SUPER_SEQ_TICK_Q -- NAO e captura do 3DS,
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
        sprite(im, "darkness", fr, cx, chao=chao, alt=alt,
               escx=ex, escy=ey, dy=dy)
        d.text((cx, chao + 24), nome, font=font(14),
               fill=(235, 230, 250), anchor="mm")


# 335: soco/chute + Treva/teleporte/Passo Sombrio
im, d = fundo()
titulo(d, "DARKNESS: SOCO · CHUTE · TREVA",
       "tick a tick — soco desce, chute sobe, Treva junta e solta")
fileira(im, d, [(14, 99, 99, 1, "soco q0"),
                (37, 96, 98, 2, "q3 fundo"),
                (15, 106, 98, 2, "q5 rasgo!"),
                (16, 99, 99, 1, "chute q0"),
                (38, 95, 97, 3, "q6 fundo"),
                (17, 105, 104, -4, "q9 sobe!")], 268)
fileira(im, d, [(18, 99, 99, 1, "treva q0"),
                (39, 94, 97, 3, "q9 junta"),
                (19, 108, 99, -1, "q11 solta!"),
                (39, 93, 98, 2, "tele q5 dissolve"),
                (19, 105, 101, -1, "q6 reaparece"),
                (19, 102, 99, 1, "passo q3 recua")], 478)
im.save(OUT / "335-golpes-darkness-soco-chute-treva.png")

# 336: super carga/impacto/recuperacao + sequencia
im, d = fundo()
titulo(d, "DARKNESS: SUPER GARRAS DO ECLIPSE",
       "48 tempos · sequencia 84 com 5 impactos na grade")
fileira(im, d, [(18, 99, 99, 1, "q0 carga"),
                (39, 92, 96, 4, "q11 fundo"),
                (19, 110, 102, -3, "q12 impacto!"),
                (39, 103, 99, 2, "q18 volta"),
                (18, 100, 100, 1, "q30 exausto"),
                (46, 100, 100, 0, "q47 guarda")], 268)
fileira(im, d, [(19, 107, 100, -1, "seq q12"),
                (19, 108, 100, 1, "q21"),
                (19, 107, 100, -2, "q30"),
                (19, 108, 100, 0, "q39"),
                (19, 110, 100, -3, "q48 final!"),
                (46, 100, 100, 0, "q83 guarda")], 478)
im.save(OUT / "336-super-darkness-sequencia.png")

# 337: luta — Darkness no impacto do super vs Alex
im, d = fundo()
titulo(d, "SUPER: IMPACTO FINAL CONTRA O ALEX",
       "painel do treino mostra super-seq-tick q48/84 · caixa igual")
sombra(d, 330, 452, 110)
sombra(d, 640, 452, 110)
sprite(im, "darkness", 48, 330 + 16, chao=452, alt=300,
       escx=104, escy=100, dy=-1, alfa=32)
sprite(im, "darkness", 19, 330, chao=452, alt=300,
       escx=110, escy=102, dy=-3)
for g in (-1, 0, 1):
    pts = []
    for seg in range(17):
        t = seg / 16
        u = 1 - t
        bx = u * u * -30 + 2 * u * t * 90 + t * t * 165
        by = u * u * -40 + 2 * u * t * -18 + t * t * 34
        pts.append((390 + bx + g * 5, 452 - 205 + by + g * 24))
    d.line(pts, fill=(18, 6, 38), width=11)
    d.line(pts, fill=(139, 92, 246), width=7)
    d.line(pts, fill=(233, 213, 255), width=3)
sprite(im, "alex", 20, 640, chao=452, alt=300,
       escx=95, escy=102, dy=3, virar=True)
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
d.rectangle([530, 130, 848, 146], fill=(120, 40, 60))
d.rectangle([530, 130, 640, 146], fill=(52, 211, 153))
d.text((480, 506), "maos sempre em garra · sem bola roxa · "
       "frame data e dano intactos",
       font=font(16, False), fill=(190, 180, 215),
       anchor="mm")
im.save(OUT / "337-super-darkness-luta-alex.png")
print("renders 335-337 ok")
