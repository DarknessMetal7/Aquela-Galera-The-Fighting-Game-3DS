#!/usr/bin/env python3
"""Renders-espelho 443-445 da 0.131.0 (guardados, regra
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


# 443 nivel 0/1/2: pressao no neutro dificil
im, d = base("0.131.0 CPU le a tontura",
             "nivel 1 >=65% / nivel 2 >=85% do limiar - "
             "espelho, nao captura do 3DS")
for i, (rot, ataca, recua, cor) in enumerate([
        ("medidor baixo: neutro", 0.70, 0.14, GREEN),
        ("nivel 1: 65% do limiar", 0.74, 0.10, GOLD),
        ("nivel 2: 85% - pressao", 0.78, 0.06, RED)]):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, cor)
    sprite(im, "darkness_f60.png", x + 110, 470, 270)
    sprite(im, "batuta_f00.png", x + 268, 470, 250,
           flip=True)
    barra(d, x + 24, 478, 316, ataca, RED,
          "ataca de perto (dificil)")
    barra(d, x + 24, 538, 316, recua, GOLD,
          "recua de perto")
im.save(BASE / "renders/443-cpu-le-tontura.png")

# 444 ela quase tonta se cuida
im, d = base("0.131.0 Quase tonta ela se cuida",
             "um acerto limpo = 132f vulneravel - "
             "espelho, nao captura do 3DS")
itens = [("neutro dela",
          "ataca 70 -> 62\nrecua 14 -> 24"),
         ("risco desconta",
          "hop/especial 32 -> 24\nkit ofensivo 55 -> 47"),
         ("defesa sobe",
          "postura 80 -> 86\nkit defensivo 55 -> 61"),
         ("castigo/chip mandam",
          "tonto/caido/chip:\npressao e cuidado zeram")]
for i, (rot, txt) in enumerate(itens):
    x = 28 + (i % 2) * 584
    y = 120 + (i // 2) * 268
    painel(d, x, y, 556, 248, rot,
           GOLD if i < 3 else GREEN)
    sprite(im, ["piu_f00.png", "alex_f00.png",
                "mushi_f00.png", "nuscas_f00.png"][i],
           x + 120, y + 205, 180)
    for j, linha in enumerate(txt.split("\n")):
        d.text((x + 228, y + 62 + j * 34), linha,
               font=fonte(22), fill=TXT)
im.save(BASE / "renders/444-tontura-cuidado.png")

# 445 o que enche sobe, agarrao/teleporte nao
im, d = base("0.131.0 Pressao so no que enche",
             "agarrao e teleporte nao enchem o medidor - "
             "espelho, nao captura do 3DS")
cols = [("enche: sobe", "darkness_f65.png",
         ["especial 32 -> 38", "kit que enche 55 -> 63",
          "super 55 -> 63", "MAX 70 -> 76, CD 65 -> 71"]),
        ("nao enche: fica", "batuta_f00.png",
         ["agarrao nao sobe", "arremesso nao sobe",
          "teleporte nao sobe", "so o cuidado fecha"]),
        ("janela nao espera", "mushi_f00.png",
         ["sem provocacao", "corre pra fechar",
          "cruzado abre um fio", "decai apos 150f"])]
for i, (rot, spr, linhas) in enumerate(cols):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, GREEN)
    sprite(im, spr, x + 182, 400, 240)
    for j, linha in enumerate(linhas):
        d.text((x + 28, 428 + j * 40), "- " + linha,
               font=fonte(22), fill=TXT)
im.save(BASE / "renders/445-tontura-pressao.png")
print("renders 443-445 gerados")
