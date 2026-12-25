#!/usr/bin/env python3
"""Renders-espelho 0.84.0 LEVANTAR TICK A TICK (320-322).
Sprites reais de gfx/ nos frames/escalas da tabela
CLIP_LEVANTAR_Q -- NAO e captura do 3DS, guardados
(regra 3 imagens/3h). Recombinacao sobre poses
aprovadas, nao desenho a mao KOF 2002."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
# (frame, escX, escY, dy, rotulo) da tabela nova
LEVANTAR = [(25, 102, 94, 4, "chao"), (25, 102, 95, 4, "apoio"),
            (25, 101, 96, 3, "apoio2"), (26, 100, 96, 3, "empurra"),
            (26, 99, 98, 2, "sobe"), (42, 101, 97, 2, "agachar2"),
            (55, 102, 98, 1, "meio q4"), (55, 101, 99, 0, "meio q5"),
            (9, 101, 98, 1, "passagem"), (30, 100, 99, 0, "idle2"),
            (31, 100, 100, 0, "idle3"), (6, 100, 100, 0, "guarda3"),
            (46, 100, 100, 0, "idle-meio"), (0, 100, 100, 0, "idle")]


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


def sprite(im, lut, frame, cx, chao=452, alt=300,
           escx=100, escy=100, dy=0, sombra=False, alfa=255):
    sp = Image.open(BASE / "gfx" /
                    ("%s_f%02d.png" % (lut, frame))
                    ).convert("RGBA")
    a = int(alt * escy / 100 * sp.height / 208)
    larg = int(sp.width * a / sp.height * escx / 100)
    sp = sp.resize((max(larg, 1), max(a, 1)), Image.NEAREST)
    if sombra:
        sil = Image.new("RGBA", sp.size, (7, 4, 14, 255))
        sil.putalpha(sp.getchannel("A"))
        sp = sil
    if alfa < 255:
        canal = sp.getchannel("A").point(lambda v: v * alfa // 255)
        sp.putalpha(canal)
    im.paste(sp, (cx - larg // 2, chao - a + dy * 2), sp)
    return larg


def sombra_chao(d, cx, chao=452, larg=64):
    d.ellipse([cx - larg, chao - 10, cx + larg, chao + 11],
              fill=(10, 6, 22))


def fileira(im, d, clip, q0, chao, alt):
    for k, (fr, ex, ey, dy, nome) in enumerate(clip):
        cx = 90 + k * 130
        sombra_chao(d, cx, chao, 52)
        sprite(im, "darkness", fr, cx, chao=chao, alt=alt,
               escx=ex, escy=ey, dy=dy)
        d.text((cx, chao + 24), "q%d %s" % (q0 + k, nome),
               font=font(13), fill=(235, 230, 250),
               anchor="mm")


# 320: os 14 tempos em duas fileiras (Darkness)
im, d = fundo()
titulo(d, "LEVANTAR: 14 TEMPOS, 1 POR TICK",
       "do chão à guarda sem pular nenhum degrau")
fileira(im, d, LEVANTAR[:7], 0, 262, 140)
fileira(im, d, LEVANTAR[7:], 7, 472, 140)
im.save(OUT / "320-levantar-14-tempos-darkness.png")

# 321: os degraus que faltavam + fantasma do inbetween
im, d = fundo()
titulo(d, "OS DEGRAUS QUE FALTAVAM",
       "levantar-meio q4 e guarda3 agora aparecem de verdade")
destaques = [LEVANTAR[5], LEVANTAR[6], LEVANTAR[7],
             LEVANTAR[8], LEVANTAR[11]]
topos = [100, 100, 118, 112, 134]
for k, ((fr, ex, ey, dy, nome), topo) in enumerate(
        zip(destaques, topos)):
    cx = 110 + k * 185
    sombra_chao(d, cx, 430, 66)
    if k == 1:  # fantasma baixo do proximo tempo atras
        sprite(im, "darkness", LEVANTAR[7][0], cx + 14,
               chao=430, alt=300, escx=101, escy=99, alfa=70)
    sprite(im, "darkness", fr, cx, chao=430, alt=300,
           escx=ex, escy=ey, dy=dy)
    d.text((cx, 460), nome, font=font(16),
           fill=(235, 230, 250), anchor="mm")
    d.text((cx, 484), "caixa topo %d" % topo,
           font=font(14, False), fill=(190, 180, 215),
           anchor="mm")
d.text((480, 516), "caixa idêntica tick a tick à de antes; "
       "fantasma baixo do tempo seguinte",
       font=font(16, False), fill=(190, 180, 215),
       anchor="mm")
im.save(OUT / "321-levantar-degraus-que-faltavam.png")

# 322: elenco no levantar-meio + Assombrado
im, d = fundo()
titulo(d, "TODO MUNDO LEVANTA",
       "q6 levantar-meio nos 6 — Assombrado pela silhueta")
elenco = ["darkness", "batuta", "nuscas", "piu",
          "mushi", "alex"]
for k, lut in enumerate(elenco):
    cx = 82 + k * 128
    sombra_chao(d, cx, 430, 54)
    sprite(im, lut, 55, cx, chao=430, alt=260, escx=102,
           escy=98, dy=1)
    d.text((cx, 462), lut.capitalize(), font=font(15),
           fill=(235, 230, 250), anchor="mm")
cx = 82 + 6 * 128
sombra_chao(d, cx, 430, 54)
sprite(im, "darkness", 55, cx, chao=430, alt=260,
       escx=102, escy=98, dy=1, sombra=True)
for dx in (6, 18):
    d.ellipse([cx + dx - 3, 300, cx + dx + 3, 306],
              fill=(255, 60, 60))
d.text((cx, 462), "Assombrado", font=font(15),
       fill=(248, 113, 113), anchor="mm")
d.text((480, 508), "PvP e replay sem campo novo; "
       "painel do Treino mostra levantar qX/14",
       font=font(16, False), fill=(190, 180, 215),
       anchor="mm")
im.save(OUT / "322-levantar-elenco-meio.png")
print("renders 320-322 ok")
