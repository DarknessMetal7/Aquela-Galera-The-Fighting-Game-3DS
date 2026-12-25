#!/usr/bin/env python3
"""Renders-espelho 458-460 da 0.136.0 (guardados, regra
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


# 458 respeito gradual: energia do oponente subindo
im, d = base("0.136.0 CPU le a energia por nivel",
             "oponente a 60/65/70/SDM - espelho, nao "
             "captura do 3DS")
for i, (rot, ataca, recua, cor) in enumerate([
        ("energia 60: quase-super 1", 0.69, 0.16, GREEN),
        ("energia 70: super pronto", 0.67, 0.19, GOLD),
        ("SDM pronto: respeito maior", 0.66, 0.21, RED)]):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, cor)
    sprite(im, "darkness_f60.png", x + 110, 470, 270)
    sprite(im, "batuta_f60.png", x + 268, 470, 250,
           flip=True)
    barra(d, x + 24, 478, 316, ataca, RED,
          "ataca de perto (dificil)")
    barra(d, x + 24, 548, 316, recua, GREEN,
          "recua de perto (dificil)")
im.save(BASE / "renders/458-cpu-le-energia.png")

# 459 economia nivel 3: gasto que derruba o SDM
im, d = base("0.136.0 nao joga o SDM fora",
             "gasto que derruba o SDM economiza mais - "
             "espelho, nao captura")
for i, (rot, antes, depois, cor) in enumerate([
        ("forte 50: 23 -> 17", 0.23, 0.17, RED),
        ("MAX 50: 58 -> 52", 0.58, 0.52, GOLD),
        ("kit 20: 49 -> 46", 0.49, 0.46, GREEN)]):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, cor)
    sprite(im, "alex_f00.png", x + 110, 470, 250)
    sprite(im, "mushi_f00.png", x + 268, 470, 250,
           flip=True)
    barra(d, x + 24, 478, 316, antes, MUT,
          "derruba o super comum")
    barra(d, x + 24, 548, 316, depois, cor,
          "derruba o SDM (nivel 3)")
im.save(BASE / "renders/459-energia-economia-sdm.png")

# 460 cancelamento pago economiza
im, d = base("0.136.0 cancel pago economiza",
             "emendar por 20/25 segurando o super - "
             "espelho, nao captura")
for i, (rot, frac, cor) in enumerate([
        ("quase-super: 65 -> 61", 0.61, GREEN),
        ("super pronto: 65 -> 57", 0.57, GOLD),
        ("SDM pronto: 65 -> 53", 0.53, RED)]):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, cor)
    sprite(im, "piu_f00.png", x + 110, 470, 250)
    sprite(im, "nuscas_f00.png", x + 268, 470, 250,
           flip=True)
    barra(d, x + 24, 500, 316, frac, cor,
          "chance de emendar (dificil)")
im.save(BASE / "renders/460-energia-cancel.png")
print("renders 458-460 guardados")
