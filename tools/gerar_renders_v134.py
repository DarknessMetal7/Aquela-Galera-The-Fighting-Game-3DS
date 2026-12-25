#!/usr/bin/env python3
"""Renders-espelho 452-454 da 0.134.0 (guardados, regra
3 imagens/3h; espelho, nao captura do 3DS)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
W, H = 1200, 690
BG = (24, 10, 38)
PANEL = (34, 16, 54)
LINE = (139, 92, 246)
TXT = (243, 238, 255)
MUT = (196, 181, 253)
RED = (248, 113, 113)
GREEN = (74, 222, 128)
GOLD = (250, 204, 21)


def fonte(tam, bold=True):
    nome = ("/usr/share/fonts/truetype/dejavu/"
            "DejaVuSans-Bold.ttf" if bold else
            "/usr/share/fonts/truetype/dejavu/"
            "DejaVuSans.ttf")
    try:
        return ImageFont.truetype(nome, tam)
    except OSError:
        return ImageFont.load_default()


def base(titulo, sub):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.text((28, 22), titulo, font=fonte(34), fill=TXT)
    d.text((28, 66), sub, font=fonte(21), fill=MUT)
    return im, d


def painel(d, x, y, w, h, rotulo, cor=LINE):
    d.rectangle([x, y, x + w, y + h], fill=PANEL,
                outline=cor, width=2)
    d.text((x + 14, y + h - 36), rotulo, font=fonte(21),
           fill=TXT)


def sprite(im, nome, cx, base_y, altura=250, flip=False):
    sp = Image.open(BASE / "gfx" / nome).convert("RGBA")
    bbox = sp.getbbox()
    if bbox:
        sp = sp.crop(bbox)
    esc = altura / sp.height
    sp = sp.resize((max(1, int(sp.width * esc)), altura),
                   Image.NEAREST)
    if flip:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    im.paste(sp, (int(cx - sp.width / 2), base_y - altura),
             sp)


def barra(d, x, y, w, frac, cor, rotulo):
    d.rectangle([x, y, x + w, y + 20], outline=MUT, width=1)
    d.rectangle([x + 1, y + 1, x + 1 + (w - 2) * frac,
                 y + 19], fill=cor)
    d.text((x, y + 26), rotulo, font=fonte(19), fill=TXT)



# 452 pressao por nivel: guarda do oponente descendo
im, d = base("0.134.0 CPU le a guarda por nivel",
             "guarda do oponente 100/60/45/31 - "
             "espelho, nao captura do 3DS")
for i, (rot, ataca, recua, cor) in enumerate([
        ("guarda 100: neutro", 0.70, 0.14, GREEN),
        ("guarda 45: nivel 2", 0.74, 0.10, GOLD),
        ("guarda 31: nivel 3", 0.76, 0.08, RED)]):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, cor)
    sprite(im, "darkness_f60.png", x + 110, 470, 270)
    sprite(im, "batuta_f00.png", x + 268, 470, 250,
           flip=True)
    barra(d, x + 24, 478, 316, ataca, RED,
          "ataca de perto (dificil)")
    barra(d, x + 24, 548, 316, recua, GREEN,
          "recua de perto (dificil)")
im.save(BASE / "renders/452-cpu-le-guarda.png")

# 453 cuidado: guarda dela descendo
im, d = base("0.134.0 guarda dela descendo",
             "cuidado gradual: ataca menos, recua e "
             "defende mais - espelho, nao captura")
for i, (rot, antes, depois, cor) in enumerate([
        ("ataca perto: 70 -> 64", 0.70, 0.64, RED),
        ("recua perto: 14 -> 23", 0.14, 0.23, GREEN),
        ("kit defensivo: 55 -> 64", 0.55, 0.64, GOLD)]):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, cor)
    sprite(im, "alex_f00.png", x + 110, 470, 250)
    sprite(im, "mushi_f00.png", x + 268, 470, 250,
           flip=True)
    barra(d, x + 24, 478, 316, antes, MUT,
          "guarda cheia (dificil)")
    barra(d, x + 24, 548, 316, depois, cor,
          "guarda dela em 31 (nivel 3)")
im.save(BASE / "renders/453-guarda-cuidado.png")

# 454 drena x fura: agarrao sem bonus, CD no nivel 2
im, d = base("0.134.0 drena chama, fura nao",
             "super/kit que drenam sobem; agarrao do "
             "Mushi igual - espelho, nao captura")
for i, (rot, frac, cor) in enumerate([
        ("super vs guarda 31: 61", 0.61, RED),
        ("agarrao Mushi: 55 igual", 0.55, GREEN),
        ("CD ja no nivel 2: 71", 0.71, GOLD)]):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, cor)
    sprite(im, "piu_f00.png", x + 110, 470, 250)
    sprite(im, "nuscas_f00.png", x + 268, 470, 250,
           flip=True)
    barra(d, x + 24, 500, 316, frac, cor,
          "chance (dificil)")
im.save(BASE / "renders/454-guarda-drena-fura.png")
print("renders 452-454 guardados")
