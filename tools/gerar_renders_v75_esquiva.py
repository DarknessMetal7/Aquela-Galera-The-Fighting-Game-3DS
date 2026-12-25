#!/usr/bin/env python3
"""Renders-espelho 0.75.0 ESQUIVA ROLANDO (293-295).
Sprites reais de gfx/ (aprovados) + paineis por codigo --
NAO e captura do 3DS, guardados (regra 3 imagens/3h)."""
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


def sprite(im, nome, cx, chao=452, alt=300, espelho=False):
    sp = Image.open(BASE / "gfx" / nome).convert("RGBA")
    larg = int(sp.width * alt / sp.height)
    sp = sp.resize((larg, alt), Image.NEAREST)
    if espelho:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    im.paste(sp, (cx - larg // 2, chao - alt), sp)


def titulo(d, txt, sub):
    d.text((480, 46), txt, font=font(38),
           fill=(248, 246, 255), anchor="mm")
    d.text((480, 88), sub, font=font(19, False),
           fill=(216, 180, 254), anchor="mm")
    d.rectangle([180, 110, 780, 114], fill=(147, 82, 255))


def caixa(d, x, y, w, h, cab, linhas, cor):
    d.rounded_rectangle([x, y, x + w, y + h], 14,
                        fill=(24, 16, 48), outline=cor, width=3)
    d.text((x + w // 2, y + 30), cab, font=font(22),
           fill=cor, anchor="mm")
    for i, ln in enumerate(linhas):
        d.text((x + 22, y + 72 + i * 33), ln,
               font=font(18, False), fill=(235, 230, 250),
               anchor="lm")


# 293: Darkness rolando atravessa o Alex (tuck f54)
im, d = fundo()
titulo(d, "ESQUIVA!", "Especial + Provocação juntos (X+Y) · 27f")
sprite(im, "alex_f15.png", 560, alt=310, espelho=True)
sprite(im, "darkness_f54.png", 450, alt=250)
for i in range(6):
    d.ellipse([300 + i * 26, 438 - (i % 2) * 8,
               322 + i * 26, 452 - (i % 2) * 8],
              fill=(150, 130, 170))
d.text((480, 500), "19f invulnerável: atravessa o corpo e o projétil",
       font=font(22), fill=(125, 211, 252), anchor="mm")
im.save(OUT / "293-esquiva-darkness-atravessa-alex.png")

# 294: frame data + comandos
im, d = fundo()
titulo(d, "ESQUIVA ROLANDO", "frame data igual ao Mobile 0.82.0")
sprite(im, "mushi_f56.png", 150, alt=250)
sprite(im, "mushi_f25.png", 340, chao=452, alt=125)
sprite(im, "mushi_f55.png", 500, alt=270)
sprite(im, "mushi_f01.png", 630, alt=300)
for x, t in [(150, "agacha"), (330, "tuck"), (500, "levanta"),
             (630, "guarda")]:
    d.text((x, 472), t, font=font(17, False),
           fill=(216, 180, 254), anchor="mm")
# barra 19 invuln + 8 punivel
d.rounded_rectangle([140, 496, 620, 524], 6,
                    fill=(30, 90, 130), outline=(125, 211, 252),
                    width=2)
d.rounded_rectangle([620, 496, 820, 524], 6,
                    fill=(130, 50, 40), outline=(255, 150, 90),
                    width=2)
d.text((380, 510), "19f invulnerável", font=font(18),
       fill=(255, 255, 255), anchor="mm")
d.text((720, 510), "8f punível", font=font(18),
       fill=(255, 255, 255), anchor="mm")
caixa(d, 700, 130, 240, 245, "COMANDO", [
    "X+Y juntos", "frente/trás = lado", "neutro = frente",
    "cooldown 21f (0,35s)", "sem custo"], (125, 211, 252))
im.save(OUT / "294-esquiva-frame-data-comandos.png")

# 295: CPU rola + PvP/replay/boneco
im, d = fundo()
titulo(d, "CPU TAMBÉM ROLA", "PvP · replay · boneco compatíveis")
sprite(im, "nuscas_f19.png", 210, alt=300)
d.ellipse([330, 300, 386, 356], fill=(74, 222, 128))
d.ellipse([342, 312, 374, 344], fill=(220, 255, 230))
sprite(im, "piu_f43.png", 520, alt=190, espelho=True)
caixa(d, 620, 150, 320, 250, "SEM QUEBRAR NADA", [
    "PvP v3: bits X/Y já viajavam",
    "snapshot +5 aditivos no fim",
    "replay antigo (202) lê igual",
    "boneco grava/reproduz X+Y",
    "nenhum PNG novo · gfx 384"], (250, 204, 21))
d.text((480, 505), "chance da CPU 10/30/55% (chefão 65%) · decisão a cada 3,5s",
       font=font(20), fill=(216, 180, 254), anchor="mm")
im.save(OUT / "295-esquiva-cpu-pvp-replay-boneco.png")
print("renders 293-295 ok")
