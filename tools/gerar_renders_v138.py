#!/usr/bin/env python3
"""Renders-espelho 464-466 da 0.138.0 (guardados,
regra 3 imagens/3h, proxima 22:04 de 2026-12-19;
espelho, nao captura do 3DS)."""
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


# 464 cuidado gradual: vida descendo
im, d = base("0.138.0 CPU le a propria vida",
             "vida 35/25/chip - espelho, nao captura "
             "do 3DS")
for i, (rot, ataca, recua, cor) in enumerate([
        ("vida 35%: nivel 1", 0.68, 0.17, GREEN),
        ("vida 25%: SDM a vista", 0.66, 0.20, GOLD),
        ("vida chip: nivel 3", 0.64, 0.23, RED)]):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, cor)
    sprite(im, "nuscas_f60.png", x + 110, 470, 270)
    sprite(im, "darkness_f60.png", x + 268, 470, 250,
           flip=True)
    barra(d, x + 24, 478, 316, ataca, RED,
          "ataca de perto (dificil)")
    barra(d, x + 24, 548, 316, recua, GREEN,
          "recua de perto (dificil)")
im.save(BASE / "renders/464-cpu-le-propria-vida.png")

# 465 gastar antes de cair
im, d = base("0.138.0 gastar antes de cair",
             "MAX e super chamam por nivel - espelho, "
             "nao captura")
for i, (rot, antes, depois, cor) in enumerate([
        ("MAX: 70 -> 79 no chip", 0.70, 0.79, RED),
        ("super: 55 -> 64 no chip", 0.55, 0.64, GOLD),
        ("cancel virada: 65 -> 71", 0.65, 0.71, GREEN)]):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, cor)
    sprite(im, "batuta_f60.png", x + 110, 470, 250)
    sprite(im, "alex_f00.png", x + 268, 470, 250,
           flip=True)
    barra(d, x + 24, 478, 316, antes, MUT,
          "vida cheia (antes)")
    barra(d, x + 24, 548, 316, depois, cor,
          "vida chip (agora)")
im.save(BASE / "renders/465-vida-gastar-antes-cair.png")

# 466 defesa certa + fechamento manda
im, d = base("0.138.0 chip defendido tambem mata",
             "defesa sobe; os dois em chip, ela fecha "
             "- espelho")
for i, (rot, frac, cor) in enumerate([
        ("defesa: +3 por nivel", 0.88, GREEN),
        ("hop/especial: 32 -> 26", 0.26, GOLD),
        ("fechamento manda: ataca 70", 0.70, RED)]):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, cor)
    sprite(im, "piu_f00.png", x + 110, 470, 250)
    sprite(im, "mushi_f00.png", x + 268, 470, 250,
           flip=True)
    barra(d, x + 24, 500, 316, frac, cor,
          "chance (dificil)")
im.save(BASE / "renders/466-vida-defesa-fechamento.png")
print("renders 464-466 guardados")
