#!/usr/bin/env python3
"""Renders-espelho 0.88.0 DARKNESS: GARRAS DAS TREVAS
TICK A TICK (332-334). Sprites reais de gfx/ nos
frames/escalas/dy das tabelas CLIP_GARRA1/2/3_TICK_Q
-- NAO e captura do 3DS, guardados (regra 3
imagens/3h). Recombinacao sobre poses aprovadas,
nao desenho a mao KOF 2002."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
# (frame, escX, escY, dy, rotulo) das tabelas novas
RASGO = [(14, 99, 99, 1, "q0 antecipa"),
         (37, 96, 98, 2, "q4 fundo"),
         (15, 104, 99, 1, "q5 rasgo!"),
         (15, 105, 98, 3, "q8 desce"),
         (48, 101, 100, 1, "q11 volta"),
         (46, 100, 100, 0, "q17 guarda")]
CRUZADO = [(14, 99, 99, 1, "q0 antecipa"),
           (37, 96, 98, 2, "q5 fundo"),
           (15, 104, 100, 0, "q6 cruzado!"),
           (15, 106, 100, -2, "q7 sobe"),
           (48, 101, 100, 1, "q13 volta"),
           (46, 100, 100, 0, "q19 guarda")]
GANCHO = [(14, 99, 99, 1, "q0 antecipa"),
          (37, 96, 97, 3, "q6 agacha"),
          (15, 103, 102, -2, "q7 gancho!"),
          (15, 105, 103, -4, "q9 topo"),
          (48, 101, 100, 0, "q15 volta"),
          (46, 100, 100, 0, "q25 guarda")]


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
    d.text((480, 42), txt, font=font(34),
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
    return larg


def sombra_chao(d, cx, chao=452, larg=64):
    d.ellipse([cx - larg, chao - 10, cx + larg, chao + 11],
              fill=(10, 6, 22))


def trilha_garra(d, cx, cy, etapa, esc=0.62):
    """3 fitas curvas violeta (espelho de desenharGarrasM)."""
    curvas = {1: ((-55, -52), (95, -42), (165, 48)),
              2: ((-60, 62), (100, 52), (160, -72)),
              3: ((30, 82), (138, 2), (98, -128))}
    (x0, y0), (x1, y1), (x2, y2) = curvas[etapa]
    for g in (-1, 0, 1):
        pts = []
        for seg in range(17):
            t = seg / 16
            u = 1 - t
            bx = u * u * x0 + 2 * u * t * x1 + t * t * x2
            by = u * u * y0 + 2 * u * t * y1 + t * t * y2
            pts.append((cx + bx * esc + g * 6,
                        cy + by * esc + g * 17))
        d.line(pts, fill=(18, 6, 38), width=11)
        d.line(pts, fill=(139, 92, 246), width=7)
        d.line(pts, fill=(233, 213, 255), width=3)


def fileira(im, d, clip, chao, alt, passo=152, x0=104):
    for k, (fr, ex, ey, dy, nome) in enumerate(clip):
        cx = x0 + k * passo
        sombra_chao(d, cx, chao, 58)
        sprite(im, "darkness", fr, cx, chao=chao, alt=alt,
               escx=ex, escy=ey, dy=dy)
        d.text((cx, chao + 24), nome, font=font(14),
               fill=(235, 230, 250), anchor="mm")


# 332: rasgo (18 tempos) + cruzado (20 tempos)
im, d = fundo()
titulo(d, "DARKNESS: GARRA 1 RASGO · 2 CRUZADO",
       "tick a tick — rasgo desce, cruzado sobe cruzando")
fileira(im, d, RASGO, 268, 140)
trilha_garra(d, 104 + 2 * 152 + 18, 268 - 92, 1)
fileira(im, d, CRUZADO, 478, 140)
trilha_garra(d, 104 + 3 * 152 + 18, 478 - 92, 2)
im.save(OUT / "332-garra-rasgo-cruzado-darkness.png")

# 333: gancho (26 tempos) destaques + fantasma do proximo
im, d = fundo()
titulo(d, "DARKNESS: GARRA 3 GANCHO LANCADOR",
       "26 tempos — agacha fundo e sobe vertical, sem congelar")
fileira(im, d, GANCHO[:3], 268, 140)
trilha_garra(d, 104 + 2 * 152 + 26, 268 - 78, 3, esc=0.42)
fileira(im, d, GANCHO[3:], 478, 140, x0=180)
# fantasma baixo do tempo seguinte atras do topo q9
sprite(im, "darkness", 48, 180 + 18, chao=478, alt=140,
       escx=104, escy=102, dy=-3, alfa=60)
sprite(im, "darkness", 15, 180, chao=478, alt=140,
       escx=105, escy=103, dy=-4)
d.text((700, 478), "recuperacao 14 ticks\nassentando em degraus",
       font=font(17, False), fill=(216, 180, 254),
       anchor="mm")
im.save(OUT / "333-garra-gancho-darkness.png")

# 334: luta -- Darkness no gancho q9 contra Alex apanhando
im, d = fundo()
titulo(d, "FRENTE+X x3: RASGO > CRUZADO > GANCHO",
       "painel do treino mostra garra3-tick q9/26 · caixa igual")
sombra_chao(d, 330, 452, 110)
sombra_chao(d, 640, 452, 110)
trilha_garra(d, 390, 452 - 210, 3)
sprite(im, "darkness", 15, 330, chao=452, alt=300,
       escx=105, escy=103, dy=-4)
sprite(im, "alex", 20, 640, chao=452, alt=300,
       escx=95, escy=102, dy=3, virar=True)
# HUD simples: retrato + nomes (espelho da Opcao A)
for cx, nome, cor in ((70, "DARKNESS", (170, 90, 255)),
                      (890, "ALEX", (255, 90, 40))):
    d.rectangle([cx - 34, 122, cx + 34, 190],
                fill=(24, 10, 46), outline=cor, width=3)
    d.text((cx, 206), nome, font=font(15),
           fill=(248, 246, 255), anchor="mm")
retrato = Image.open(BASE / "gfx" / "retrato_darkness.png"
                     ).convert("RGBA").resize((64, 64),
                                               Image.NEAREST)
im.paste(retrato, (38, 124), retrato)
retrato_a = Image.open(BASE / "gfx" / "retrato_alex.png"
                       ).convert("RGBA").resize(
                           (64, 64), Image.NEAREST)
im.paste(retrato_a, (858, 124), retrato_a)
d.rectangle([112, 130, 430, 146], fill=(52, 211, 153))
d.rectangle([530, 130, 848, 146], fill=(120, 40, 60))
d.rectangle([530, 130, 700, 146], fill=(52, 211, 153))
d.text((480, 506), "maos sempre em garra · sem bola roxa · "
       "frame data e dano intactos",
       font=font(16, False), fill=(190, 180, 215),
       anchor="mm")
im.save(OUT / "334-garra-gancho-luta-darkness-alex.png")
print("renders 332-334 ok")
