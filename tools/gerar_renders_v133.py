#!/usr/bin/env python3
"""Renders-espelho 449-451 da 0.133.0 (guardados, regra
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


# 449 neutro por placar: 0-0 / match point dela / contra
im, d = base("0.133.0 CPU le o placar",
             "0-0 neutro - 1-0 fecha - 0-1 solido - "
             "espelho, nao captura do 3DS")
for i, (rot, ataca, recua, cor) in enumerate([
        ("0-0: neutro", 0.70, 0.14, GREEN),
        ("1-0: match point dela", 0.73, 0.11, GOLD),
        ("0-1: match point contra", 0.68, 0.17, RED)]):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, cor)
    sprite(im, "darkness_f60.png", x + 110, 470, 270)
    sprite(im, "batuta_f00.png", x + 268, 470, 250,
           flip=True)
    barra(d, x + 24, 478, 316, ataca, RED,
          "ataca de perto (dificil)")
    barra(d, x + 24, 548, 316, recua, GREEN,
          "recua de perto (dificil)")
im.save(BASE / "renders/449-cpu-le-placar.png")

# 450 decisivo: gasta super/MAX/forte, sem firula
im, d = base("0.133.0 round decisivo 1-1",
             "pressao + cuidado: gasta, defende, sem "
             "provocacao - espelho, nao captura")
for i, (rot, antes, depois, cor) in enumerate([
        ("super no decisivo", 0.55, 0.63, RED),
        ("MAX no decisivo", 0.70, 0.76, GOLD),
        ("forte no decisivo", 0.35, 0.40, GREEN)]):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, cor)
    sprite(im, "alex_f00.png", x + 110, 470, 250)
    sprite(im, "mushi_f00.png", x + 268, 470, 250,
           flip=True)
    barra(d, x + 24, 478, 316, antes, MUT,
          "chance no 0-0 (dificil)")
    barra(d, x + 24, 548, 316, depois, cor,
          "chance no decisivo")
im.save(BASE / "renders/450-placar-decisivo.png")

# 451 economia relaxa + provocacao nunca + espera curta
im, d = base("0.133.0 match point sem firula",
             "economia relaxa 1 nivel; provocacao nunca; "
             "espera curta - espelho, nao captura")
for i, (rot, frac, cor) in enumerate([
        ("MAX c/ super 1-0: 58 -> 68", 0.68, GOLD),
        ("provocacao: nunca", 0.0, GREEN),
        ("espera do super: 181f", 0.30, RED)]):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, cor)
    sprite(im, "piu_f00.png", x + 110, 470, 250)
    sprite(im, "nuscas_f00.png", x + 268, 470, 250,
           flip=True)
    barra(d, x + 24, 500, 316, frac, cor,
          "chance/teto (dificil)")
im.save(BASE / "renders/451-placar-sem-firula.png")
print("renders 449-451 guardados")
