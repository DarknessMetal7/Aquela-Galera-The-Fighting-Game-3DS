#!/usr/bin/env python3
"""Renders-espelho 0.82.0 CLIP PROPRIO DO POUSO
(314-316). Sprites reais de gfx/ nos frames/escalas
da tabela CLIP_POUSO_Q (agachar/agachar2/agachar2/
agachar-meio/guarda3/idle-meio/guarda1/idle2) --
NAO e captura do 3DS, guardados (regra 3 imagens/3h).
Recombinacao sobre poses aprovadas, nao desenho a mao
quadro a quadro KOF 2002."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
# (frame, escX, escY, dy, incl) da CLIP_POUSO_Q
POUSO = [(23, 110, 88, 3, 4), (42, 108, 90, 2, 3),
         (42, 106, 92, 2, 3), (56, 104, 94, 2, 3),
         (6, 102, 97, 1, 2), (46, 100, 100, 0, 1),
         (1, 100, 100, -1, 1), (30, 99, 101, -1, 2)]
NOMES = ["impacto", "absorve", "absorve", "agach-meio",
         "guarda3", "idle-meio", "guarda1", "idle2"]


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
           espelho=False, escx=100, escy=100, dy=0,
           sombra=False):
    sp = Image.open(BASE / "gfx" /
                    ("%s_f%02d.png" % (lut, frame))
                    ).convert("RGBA")
    a = int(alt * escy / 100)
    larg = int(sp.width * a / sp.height * escx / 100)
    sp = sp.resize((max(larg, 1), a), Image.NEAREST)
    if espelho:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    if sombra:
        alfa = sp.getchannel("A")
        sil = Image.new("RGBA", sp.size, (7, 4, 14, 255))
        sil.putalpha(alfa)
        sp = sil
    im.paste(sp, (cx - larg // 2, chao - a + dy * 2), sp)
    return larg


def sombra_chao(d, cx, larg=76):
    d.ellipse([cx - larg, 442, cx + larg, 463],
              fill=(10, 6, 22))


# 314: os 8 tempos do pouso (Darkness)
im, d = fundo()
titulo(d, "POUSO: 8 TEMPOS",
       "clip próprio CLIP_POUSO — impacto até a guarda")
for k, (fr, ex, ey, dy, inc) in enumerate(POUSO):
    cx = 80 + k * 114
    sombra_chao(d, cx, 52)
    sprite(im, "darkness", fr, cx, alt=265, escx=ex,
           escy=ey, dy=dy)
    d.text((cx, 478), "q%d %s" % (k, NOMES[k]),
           font=font(14), fill=(235, 230, 250), anchor="mm")
    d.text((cx, 502), "escY %d" % ey,
           font=font(13, False), fill=(190, 180, 215),
           anchor="mm")
    if k < 7:
        d.text((cx + 57, 300), "›", font=font(32),
               fill=(147, 82, 255), anchor="mm")
im.save(OUT / "314-pouso-clip-8-tempos-darkness.png")

# 315: antes/depois no pouso curto de 3f (Darkness)
im, d = fundo()
titulo(d, "POUSO DE 3 FRAMES: ANTES × AGORA",
       "antes o impacto nem aparecia; agora comprime")
# antes: q11/q12/q13 do CLIP_PULAR (42/6/46)
antes = [(42, 106, 92, 2), (6, 102, 97, 1),
         (46, 100, 100, 0)]
agora = [POUSO[0], POUSO[2], POUSO[5]]
for k, (fr, ex, ey, dy) in enumerate(antes):
    cx = 105 + k * 130
    sombra_chao(d, cx, 54)
    sprite(im, "darkness", fr, cx, alt=255, escx=ex,
           escy=ey, dy=dy)
for k, (fr, ex, ey, dy, inc) in enumerate(agora):
    cx = 585 + k * 130
    sombra_chao(d, cx, 54)
    sprite(im, "darkness", fr, cx, alt=255, escx=ex,
           escy=ey, dy=dy)
d.line([(480, 130), (480, 452)], fill=(147, 82, 255),
       width=2)
d.text((235, 140), "ANTES (sem impacto)", font=font(19),
       fill=(248, 113, 113), anchor="mm")
d.text((715, 140), "AGORA q0 › q2 › q5", font=font(19),
       fill=(74, 222, 128), anchor="mm")
d.text((480, 482), "pouso pesado de 12f estica os 8 tempos "
       "sem congelar no impacto",
       font=font(16, False), fill=(190, 180, 215),
       anchor="mm")
d.text((480, 512), "hurtbox do pouso idêntica "
       "(-17..17 / 0..100), sem hitbox",
       font=font(16, False), fill=(190, 180, 215),
       anchor="mm")
im.save(OUT / "315-pouso-3f-antes-depois.png")

# 316: elenco no impacto + Assombrado achata
im, d = fundo()
titulo(d, "TODO MUNDO POUSA NO IMPACTO",
       "q0 nos 6 — Assombrado achata a silhueta")
elenco = ["darkness", "batuta", "nuscas", "piu",
          "mushi", "alex"]
for k, lut in enumerate(elenco):
    cx = 82 + k * 128
    sombra_chao(d, cx, 54)
    sprite(im, lut, 23, cx, alt=235, escx=110, escy=88,
           dy=3)
    d.text((cx, 478), lut.capitalize(), font=font(15),
           fill=(235, 230, 250), anchor="mm")
cx = 82 + 6 * 128
sombra_chao(d, cx, 54)
sprite(im, "darkness", 23, cx, alt=235, escx=110,
       escy=88, dy=3, sombra=True)
for dx in (8, 20):
    d.ellipse([cx + dx - 3, 275, cx + dx + 3, 281],
              fill=(255, 60, 60))
d.text((cx, 478), "Assombrado", font=font(15),
       fill=(248, 113, 113), anchor="mm")
d.text((480, 512), "caixa real no quadro base de sempre; "
       "PvP e replay sem campo novo",
       font=font(16, False), fill=(190, 180, 215),
       anchor="mm")
im.save(OUT / "316-pouso-elenco-impacto.png")
print("renders 314-316 ok")
