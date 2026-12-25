#!/usr/bin/env python3
"""Renders-espelho 437-439 da 0.129.0 (guardados, regra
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
    for nome in ("/usr/share/fonts/truetype/dejavu/"
                 "DejaVuSans-Bold.ttf" if bold else
                 "/usr/share/fonts/truetype/dejavu/"
                 "DejaVuSans.ttf",):
        try:
            return ImageFont.truetype(nome, tam)
        except OSError:
            pass
    return ImageFont.load_default()


def base(titulo, sub):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.text((28, 22), titulo, font=fonte(34), fill=TXT)
    d.text((28, 66), sub, font=fonte(21), fill=MUT)
    return im, d


def painel(d, x, y, w, h, rotulo, cor=LINE):
    d.rectangle([x, y, x + w, y + h], fill=PANEL, outline=cor,
                width=2)
    d.text((x + 14, y + h - 36), rotulo, font=fonte(21),
           fill=TXT)


def sprite(im, nome, cx, base_y, altura=250, flip=False,
           alfa=255):
    sp = Image.open(BASE / "gfx" / nome).convert("RGBA")
    bbox = sp.getbbox()
    if bbox:
        sp = sp.crop(bbox)
    esc = altura / sp.height
    sp = sp.resize((max(1, int(sp.width * esc)), altura),
                   Image.NEAREST)
    if flip:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    if alfa < 255:
        a = sp.getchannel("A").point(lambda v: v * alfa // 255)
        sp.putalpha(a)
    im.paste(sp, (int(cx - sp.width / 2), base_y - altura), sp)


def barra(d, x, y, w, frac, cor, rotulo):
    d.rectangle([x, y, x + w, y + 20], outline=MUT, width=1)
    d.rectangle([x + 1, y + 1, x + 1 + (w - 2) * frac, y + 19],
                fill=cor)
    d.text((x, y + 26), rotulo, font=fonte(19), fill=TXT)


# 437 K.O.: flash/shake congelados x decaindo
im, d = base("0.129.0 K.O. sem flash congelado",
             "antes: flash 90 + tremor cheio por 175f  /  "
             "depois: decai no anuncio - espelho, nao "
             "captura do 3DS")
for i, (rot, flash, shake, cor) in enumerate([
        ("antes FIM_ROUND+INTRO", 1.0, 1.0, RED),
        ("depois 5f do K.O.", 0.5, 0.65, GOLD),
        ("depois 15f do K.O.", 0.0, 0.0, GREEN)]):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, cor)
    sprite(im, "darkness_f60.png", x + 110, 470, 270)
    sprite(im, "batuta_f24.png", x + 268, 470, 250, flip=True)
    if flash > 0:  # veu do flash de impacto
        veu = Image.new("RGBA", (364, 520),
                        (255, 240, 220, int(90 * flash)))
        im.paste(veu, (x, 120), veu)
    barra(d, x + 24, 478, 316, flash, GOLD, "flash de impacto")
    barra(d, x + 24, 538, 316, shake, RED, "tremor da cena")
im.save(BASE / "renders/437-ko-flash-decaindo.png")

# 438 pausa limpa entrada
im, d = base("0.129.0 Pausa limpa a entrada pendente",
             "buffer 8f + leitor do super + toque do dash "
             "nao atravessam a pausa - espelho, nao captura")
itens = [("buffer de botao 8f", "apertou, pausou, voltou:\n"
          "o golpe velho nao sai"),
         ("leitor do super", "comando pela metade\n"
          "nao completa sozinho"),
         ("toque duplo do dash", "direcao de antes da\n"
          "pausa nao vira corrida"),
         ("reversal/escape/CPU", "congelam como sempre:\n"
          "a luta volta igual")]
for i, (rot, txt) in enumerate(itens):
    x = 28 + (i % 2) * 584
    y = 120 + (i // 2) * 268
    painel(d, x, y, 556, 248, rot,
           GREEN if i < 3 else GOLD)
    sprite(im, ["darkness_f60.png", "darkness_f65.png",
                "darkness_f08.png", "darkness_f02.png"][i],
           x + 120, y + 205, 180)
    for j, linha in enumerate(txt.split("\n")):
        d.text((x + 228, y + 62 + j * 34), linha,
               font=fonte(22), fill=TXT)
im.save(BASE / "renders/438-pausa-limpa-entrada.png")

# 439 round novo limpo / attract / treino
im, d = base("0.129.0 Round novo nasce limpo",
             "sem residuo da luta anterior - espelho, nao "
             "captura do 3DS")
cols = [("prepararRound", "darkness_f60.png",
         ["shake/flash zerados", "faiscas apagadas",
          "camera no centro", "buffer/dash limpos"]),
        ("attract devolve tudo", "nuscas_f00.png",
         ["desafios guardados", "sobrevivencia idem",
          "demo sem residuo", "aviso da demo fora"]),
        ("treino sessao nova", "piu_f00.png",
         ["recorde zerado", "ultimo combo fora",
          "historico limpo", "pausa mantem recorde"])]
for i, (rot, spr, linhas) in enumerate(cols):
    x = 28 + i * 392
    painel(d, x, 120, 364, 520, rot, GREEN)
    sprite(im, spr, x + 182, 400, 240)
    for j, linha in enumerate(linhas):
        d.text((x + 28, 428 + j * 40), "- " + linha,
               font=fonte(22), fill=TXT)
im.save(BASE / "renders/439-round-novo-limpo.png")
print("renders 437-439 gerados")
