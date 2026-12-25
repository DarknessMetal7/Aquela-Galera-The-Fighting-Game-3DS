#!/usr/bin/env python3
"""Renders-espelho 0.81.0 CLIP PROPRIO DO VIRAR
(311-313). Sprites reais de gfx/ nos frames/escX da
tabela CLIP_VIRAR_Q (passagem/andar-meio/guarda2/
guarda3/idle-meio/idle2, escX 96/93/91/94/97/99) --
NAO e captura do 3DS, guardados (regra 3 imagens/3h).
Recombinacao sobre poses aprovadas, nao desenho a mao
quadro a quadro KOF 2002."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
# (frame, escX, escY, dy, incl) da CLIP_VIRAR_Q
VIRAR = [(9, 96, 100, -1, 5), (47, 93, 101, -2, 3),
         (2, 91, 101, -2, 1), (6, 94, 101, -2, 2),
         (46, 97, 100, -1, 2), (30, 99, 101, -1, 2)]
NOMES = ["passagem", "andar-meio", "guarda2",
         "guarda3", "idle-meio", "idle2"]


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


# 311: os 6 tempos do giro (Darkness cruzando pra direita)
im, d = fundo()
titulo(d, "VIRAR DE LADO: 6 TEMPOS",
       "clip próprio CLIP_VIRAR — era remendo de 4 frames")
for k, (fr, ex, ey, dy, inc) in enumerate(VIRAR):
    cx = 95 + k * 154
    sombra_chao(d, cx, 62)
    sprite(im, "darkness", fr, cx, alt=270, escx=ex,
           escy=ey, dy=dy)
    d.text((cx, 478), "q%d %s" % (k, NOMES[k]),
           font=font(16), fill=(235, 230, 250), anchor="mm")
    d.text((cx, 502), "escX %d · incl %d" % (ex, inc),
           font=font(14, False), fill=(190, 180, 215),
           anchor="mm")
    if k < 5:
        d.text((cx + 77, 300), "›", font=font(40),
               fill=(147, 82, 255), anchor="mm")
im.save(OUT / "311-virar-clip-6-tempos-darkness.png")

# 312: meio do giro na luta + caixa base identica
im, d = fundo()
titulo(d, "CRUZOU: GIRA EM 6 FRAMES",
       "livre no chão gira; a caixa real não muda")
sombra_chao(d, 340)
sombra_chao(d, 640)
# Darkness no fundo do giro (q2 guarda2, escX 91),
# ja virado pro Alex (sprite base olha pra direita)
sprite(im, "darkness", 2, 340, alt=300,
       escx=91, escy=101, dy=-2)
sprite(im, "alex", 30, 640, alt=300, espelho=True)
# hurtbox BASE (idle -14..14 x 2..138, +3/lado, escala
# 2.4/2.25 do jogo) -- igual a de antes do clip
for cx in (340, 640):
    d.rectangle([cx - 41, 452 - 311, cx + 41, 452 - 5],
                outline=(74, 222, 128), width=3)
d.text((340, 478), "Darkness q2 · escX 91", font=font(17),
       fill=(235, 230, 250), anchor="mm")
d.text((640, 478), "Alex na guarda", font=font(17),
       fill=(235, 230, 250), anchor="mm")
d.text((480, 512), "verde = hurtbox do quadro base "
       "(idle/andar/agachar): idêntica, sem hitbox",
       font=font(16, False), fill=(190, 180, 215),
       anchor="mm")
im.save(OUT / "312-virar-cruzado-caixa-base.png")

# 313: elenco no fundo do giro + Assombrado nao troca
im, d = fundo()
titulo(d, "TODO MUNDO GIRA IGUAL",
       "fundo do giro (q2) nos 6 — Assombrado fica sombra")
elenco = ["darkness", "batuta", "nuscas", "piu",
          "mushi", "alex"]
for k, lut in enumerate(elenco):
    cx = 85 + k * 132
    sombra_chao(d, cx, 54)
    sprite(im, lut, 2, cx, alt=250, escx=91, escy=101,
           dy=-2)
    d.text((cx, 478), lut.capitalize(), font=font(15),
           fill=(235, 230, 250), anchor="mm")
cx = 85 + 6 * 132
sombra_chao(d, cx, 54)
sprite(im, "darkness", 30, cx, alt=250, sombra=True)
for dx in (8, 20):
    d.ellipse([cx + dx - 3, 238, cx + dx + 3, 244],
              fill=(255, 60, 60))
d.text((cx, 478), "Assombrado", font=font(15),
       fill=(248, 113, 113), anchor="mm")
d.text((480, 512), "golpe, apanhar, defesa, queda, "
       "taunt, pouso, dash e skid roubam o giro na hora",
       font=font(16, False), fill=(190, 180, 215),
       anchor="mm")
im.save(OUT / "313-virar-elenco-fundo-giro.png")
print("renders 311-313 ok")
