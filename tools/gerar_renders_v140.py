#!/usr/bin/env python3
"""Renders-espelho 470-472 da 0.140.0 (guardados,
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


# 470 pressao gradual: oponente descendo
im, d = base("0.140.0 CPU le a vida do oponente",
             "oponente 35/25/chip - espelho, nao captura "
             "do 3DS")
for i, (rot, ataca, recua, cor) in enumerate([
        ("oponente 35%: nivel 1", 0.73, 0.11, GREEN),
        ("oponente 25%: super mata", 0.76, 0.08, GOLD),
        ("oponente chip: fechamento", 0.86, 0.08, RED)]):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, cor)
    sprite(im, "alex_f56.png", x + 110, 470, 270)
    sprite(im, "darkness_f60.png", x + 268, 470, 250,
           flip=True)
    barra(d, x + 24, 478, 316, ataca, RED,
          "ataca de perto (dificil)")
    barra(d, x + 24, 548, 316, recua, GREEN,
          "recuo colado (dificil)")
im.save(BASE / "renders/470-cpu-le-vida-oponente.png")

# 471 gasto sem overkill
im, d = base("0.140.0 gasto sem overkill",
             "super chama na faixa que mata, guarda no "
             "chip - espelho")
for i, (rot, antes, depois, cor) in enumerate([
        ("super: 55 -> 60 a 25%", 0.55, 0.60, GOLD),
        ("super chip: 65 -> 51", 0.65, 0.51, RED),
        ("MAX chip: 70 -> 64", 0.70, 0.64, GREEN)]):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, cor)
    sprite(im, "batuta_f60.png", x + 110, 470, 250)
    sprite(im, "nuscas_f60.png", x + 268, 470, 250,
           flip=True)
    barra(d, x + 24, 478, 316, antes, MUT,
          "antes (penhasco do chip)")
    barra(d, x + 24, 548, 316, depois, cor,
          "agora (por nivel)")
im.save(BASE / "renders/471-vida-oponente-sem-overkill.png")

# 472 kit/cancel fecham; SDM pronto respeita
im, d = base("0.140.0 kit e cancel fecham",
             "SDM pronto do oponente respeita - espelho, "
             "nao captura")
for i, (rot, frac, cor) in enumerate([
        ("kit ofensivo: 55 -> 61", 0.61, GREEN),
        ("cancel que pegou: 65 -> 71", 0.71, GOLD),
        ("forte: 35 -> 44 no chip", 0.44, RED)]):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, cor)
    sprite(im, "piu_f00.png", x + 110, 470, 250)
    sprite(im, "mushi_f00.png", x + 268, 470, 250,
           flip=True)
    barra(d, x + 24, 500, 316, frac, cor,
          "chance no chip (dificil)")
im.save(BASE / "renders/472-vida-oponente-kit-cancel.png")
print("renders 470-472 guardados")
