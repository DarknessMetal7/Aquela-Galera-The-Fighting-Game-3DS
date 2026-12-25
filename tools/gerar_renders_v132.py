#!/usr/bin/env python3
"""Renders-espelho 446-448 da 0.132.0 (guardados, regra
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


# 446 pressao: neutro / super ou MAX / MAX acabando
im, d = base("0.132.0 CPU le o recurso proprio",
             "pressao 1 super/MAX - 2 MAX acabando - "
             "espelho, nao captura do 3DS")
for i, (rot, ataca, recua, cor) in enumerate([
        ("sem recurso: neutro", 0.70, 0.14, GREEN),
        ("pressao 1: super ou MAX", 0.73, 0.11, GOLD),
        ("pressao 2: MAX acabando", 0.76, 0.08, RED)]):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, cor)
    sprite(im, "darkness_f60.png", x + 110, 470, 270)
    sprite(im, "batuta_f00.png", x + 268, 470, 250,
           flip=True)
    barra(d, x + 24, 478, 316, ataca, RED,
          "ataca de perto (dificil)")
    barra(d, x + 24, 548, 316, recua, GREEN,
          "recua de perto (dificil)")
im.save(BASE / "renders/446-cpu-le-recurso.png")

# 447 economia: forte/MAX/kit nao derrubam o super
im, d = base("0.132.0 economia do super",
             "gasto que derruba/atrasa o super desconta "
             "- espelho, nao captura")
for i, (rot, antes, depois, cor) in enumerate([
        ("forte de 50 (nivel 2)", 0.35, 0.23, RED),
        ("MAX de 50 c/ super pronto", 0.70, 0.58, GOLD),
        ("kit de 20 (nivel 1)", 0.55, 0.52, GREEN)]):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, cor)
    sprite(im, "alex_f00.png", x + 110, 470, 250)
    sprite(im, "mushi_f00.png", x + 268, 470, 250,
           flip=True)
    barra(d, x + 24, 478, 316, antes, MUT,
          "chance antes (dificil)")
    barra(d, x + 24, 548, 316, depois, cor,
          "chance economizando")
im.save(BASE / "renders/447-recurso-economia.png")

# 448 janela do MAX: super sobe, provocacao nunca
im, d = base("0.132.0 janela do MAX ativo",
             "super dentro do MAX sobe; provocacao "
             "nunca - espelho, nao captura")
for i, (rot, frac, cor) in enumerate([
        ("super pronto: 55 -> 58", 0.58, GOLD),
        ("super no MAX: 55 -> 61", 0.61, RED),
        ("provocacao no MAX: nunca", 0.0, GREEN)]):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, cor)
    sprite(im, "darkness_f60.png", x + 182, 470, 280)
    barra(d, x + 24, 500, 316, frac, cor,
          "chance (dificil)")
im.save(BASE / "renders/448-recurso-janela-max.png")
print("renders 446-448 guardados")
