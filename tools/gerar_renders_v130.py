#!/usr/bin/env python3
"""Renders-espelho 440-442 da 0.130.0 (guardados, regra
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


# 440 ameaca 0/1/2/3: neutro dificil antes/depois
im, d = base("0.130.0 CPU le a ameaca",
             "super pronto (70) / MAX ativo / os dois - "
             "espelho, nao captura do 3DS")
for i, (rot, ataca, hop, cor) in enumerate([
        ("ameaca 0: neutro", 0.70, 0.32, GREEN),
        ("ameaca 1: super pronto", 0.67, 0.28, GOLD),
        ("ameaca 3: super + MAX", 0.61, 0.20, RED)]):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, cor)
    sprite(im, "darkness_f60.png", x + 110, 470, 270)
    sprite(im, "batuta_f00.png", x + 268, 470, 250,
           flip=True)
    barra(d, x + 24, 478, 316, ataca, RED,
          "ataca de perto (dificil)")
    barra(d, x + 24, 538, 316, hop, GOLD,
          "hop / especial punivel")
im.save(BASE / "renders/440-cpu-le-ameaca.png")

# 441 castigo/fechamento mandam, defesa mais certa
im, d = base("0.130.0 Ameaca nao salva o vulneravel",
             "castigo/oki e fechamento mandam - espelho, "
             "nao captura do 3DS")
itens = [("tonto / guarda quebrada",
          "cobra igual a antes:\nrespeito zera"),
         ("caido (oki)",
          "planta posicao igual:\nnao ataca o vazio"),
         ("vida de chip",
          "fecha a luta igual:\npressao mantida"),
         ("defesa contra a ameaca",
          "postura 80 -> 88\ndefesa perfeita sobe")]
for i, (rot, txt) in enumerate(itens):
    x = 28 + (i % 2) * 584
    y = 120 + (i // 2) * 268
    painel(d, x, y, 556, 248, rot,
           GREEN if i < 3 else GOLD)
    sprite(im, ["batuta_f00.png", "nuscas_f00.png",
                "piu_f00.png", "darkness_f65.png"][i],
           x + 120, y + 205, 180)
    for j, linha in enumerate(txt.split("\n")):
        d.text((x + 228, y + 62 + j * 34), linha,
               font=fonte(22), fill=TXT)
im.save(BASE / "renders/441-ameaca-castigo-manda.png")

# 442 MAX responde MAX, kits defensivos nao descontam
im, d = base("0.130.0 MAX responde MAX",
             "super pronto sozinho nao chama MAX - "
             "espelho, nao captura do 3DS")
cols = [("MAX ativo do rival", "mushi_f00.png",
         ["MAX proprio 70 -> 78", "dificil, teto 80",
          "super sozinho: nao", "gastar 50 nao protege"]),
        ("kit ofensivo desconta", "alex_f00.png",
         ["kit 55 -> 43", "Piu/Alex metade: 49",
          "especial 32 -> 20", "unico/direcional encolhe"]),
        ("kit defensivo fica", "darkness_f60.png",
         ["passo sombrio igual", "guarda/postura igual",
          "recuo igual", "defesa nao desconta"])]
for i, (rot, spr, linhas) in enumerate(cols):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, GREEN)
    sprite(im, spr, x + 182, 400, 240)
    for j, linha in enumerate(linhas):
        d.text((x + 28, 428 + j * 40), "- " + linha,
               font=fonte(22), fill=TXT)
im.save(BASE / "renders/442-max-responde-max.png")
print("renders 440-442 gerados")
