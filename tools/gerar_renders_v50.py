#!/usr/bin/env python3
"""Renders-espelho 215-217 (0.50.0 TONTURA dizzy KOF, NAO
sao capturas do 3DS): 215 Alex tonto com 4 estrelas
amarelas + aviso TONTURA! e barrinha amarela cheia no
HUD; 216 limiares do elenco (+ Assombrado/chefao);
217 acordando com mash + tela de baixo. Sprites/cenario
reais do gfx/, layout 960x540."""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
OUT = BASE / "renders"
src = (BASE / "source" / "main.c").read_text()
assert '#define VERSAO_JOGO "0.50.0"' in src
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21)
AMARELO = (255, 220, 80)
LAV = (216, 180, 254)
BRANCO = (248, 246, 255)
FUNDO = (12, 7, 28)


def fonte(tam):
    return ImageFont.truetype(BOLD, tam)


def sprite(nome, frame, altura, espelho=False):
    img = Image.open(GFX / f"{nome}_f{frame:02d}.png").convert("RGBA")
    larg = round(img.width * altura / img.height)
    img = img.resize((larg, altura), Image.LANCZOS)
    if espelho:
        img = img.transpose(Image.FLIP_LEFT_RIGHT)
    return img


def retrato(nome, lado):
    img = Image.open(GFX / f"retrato_{nome}.png").convert("RGBA")
    return img.resize((lado, lado), Image.LANCZOS)


def fundo_usina():
    img = Image.open(GFX / "cenario_bar.png").convert("RGBA")
    return img.resize((960, 540), Image.LANCZOS)


def texto(d, x, y, s, cor=BRANCO, tam=24, ancora="la"):
    d.text((x + 2, y + 2), s, font=fonte(tam), fill=(0, 0, 0),
           anchor=ancora)
    d.text((x, y), s, font=fonte(tam), fill=cor, anchor=ancora)


def estrela(d, cx, cy, r=13):
    d.polygon([(cx, cy - r), (cx + r * 0.72, cy),
               (cx, cy + r), (cx - r * 0.72, cy)],
              fill=AMARELO, outline=(160, 100, 0))


def estrelas(d, cx, cy, n=4, raio=52):
    for i in range(n):
        a = 0.6 + i * (2 * math.pi / n)
        estrela(d, cx + math.cos(a) * raio,
                cy + math.sin(a) * raio * 0.30)


def hud(d, tela, nome1, ret1, vida1, guarda1, tontura1,
        nome2, ret2, vida2, guarda2, tontura2):
    d.rectangle([0, 0, 960, 150], fill=(5, 3, 16, 190))
    for lado, (nome, ret, vida, guarda, tontura) in enumerate((
            (nome1, ret1, vida1, guarda1, tontura1),
            (nome2, ret2, vida2, guarda2, tontura2))):
        x = 28 if lado == 0 else 532
        d.rectangle([x, 16, x + 400, 56], fill=(74, 12, 16),
                    outline=(178, 186, 205), width=3)
        fw = 400 * vida
        fx = x if lado == 0 else x + 400 - fw
        d.rectangle([fx, 16, fx + fw, 56], fill=(62, 205, 105))
        d.rectangle([x, 57, x + 400, 62], fill=(10, 8, 20))
        gw = 400 * guarda
        gx = x if lado == 0 else x + 400 - gw
        d.rectangle([gx, 57, gx + gw, 62], fill=(125, 211, 252))
        rx = 24 if lado == 0 else 856
        d.rectangle([rx - 2, 60, rx + 82, 144],
                    outline=OURO if lado == 0 else (248, 113, 113),
                    width=3)
        tela.alpha_composite(retrato(ret, 80), (rx, 62))
        d = ImageDraw.Draw(tela)
        nx = 110 if lado == 0 else 572
        d.rectangle([nx, 64, nx + 278, 106], fill=(3, 2, 12, 200))
        texto(d, nx + 6 if lado == 0 else nx + 272, 72, nome,
              BRANCO, 27, "la" if lado == 0 else "ra")
        d.rectangle([nx, 108, nx + 278, 113], fill=(10, 8, 20))
        tw = 278 * tontura
        tx = nx if lado == 0 else nx + 278 - tw
        if tw > 1:
            d.rectangle([tx, 108, tx + tw, 113], fill=AMARELO)
    d.rectangle([436, 8, 524, 82], fill=(8, 6, 20),
                outline=OURO, width=3)
    texto(d, 480, 24, "60", BRANCO, 44, "ma")
    return d


def rodape(d, s):
    d.rectangle([0, 502, 960, 540], fill=(5, 3, 16))
    texto(d, 480, 510, s, LAV, 21, "ma")


# 215: Alex tonto (barrinha amarela cheia, 4 estrelas)
tela = fundo_usina()
g = sprite("darkness", 15, 335)
a = sprite("alex", 20, 335, espelho=True)
tela.alpha_composite(g, (150, 165))
tela.alpha_composite(a, (590, 165))
d = ImageDraw.Draw(tela)
d.ellipse([190, 488, 420, 508], fill=(0, 0, 0, 160))
d.ellipse([600, 488, 840, 508], fill=(0, 0, 0, 160))
d = hud(d, tela, "DARKNESS", "darkness", 0.82, 0.9, 0.25,
        "ALEX", "alex", 0.46, 0.7, 1.0)
estrelas(d, 712, 168)
texto(d, 480, 404, "TONTURA!", AMARELO, 64, "ma")
rodape(d, "ESPELHO 3DS 0.50.0 — Alex tonto 132f, barra "
          "amarela cheia — não é captura")
tela.convert("RGB").save(OUT / "215-tontura-alex-darkness.png")

# 216: limiares do elenco
tela = Image.new("RGBA", (960, 540), FUNDO + (255,))
d = ImageDraw.Draw(tela)
texto(d, 480, 18, "TONTURA — limiar de cada lutador",
      BRANCO, 34, "ma")
texto(d, 480, 62, "acerto limpo enche · chute (8) ganha 11 · "
      "+25 a cada tontura no round", LAV, 21, "ma")
elenco = [("DARKNESS", "darkness", 100, 10),
          ("BATUTA", "batuta", 118, 11),
          ("NUSCAS", "nuscas", 100, 10),
          ("PIU", "piu", 85, 8),
          ("MUSHI", "mushi", 105, 10),
          ("ALEX", "alex", 95, 9),
          ("ASSOMBRADO", None, 105, 10),
          ("CHEFÃO", None, 135, 13)]
for i, (nome, ret, limiar, chutes) in enumerate(elenco):
    x = 32 + (i % 4) * 228
    y = 108 + (i // 4) * 188
    d.rectangle([x, y, x + 212, y + 172], fill=(20, 12, 42),
                outline=OURO if limiar < 135 else (235, 60, 60),
                width=3)
    if ret:
        tela.alpha_composite(retrato(ret, 84), (x + 64, y + 10))
        d = ImageDraw.Draw(tela)
    else:  # sombra: silhueta escura + olhos vermelhos
        d.ellipse([x + 76, y + 14, x + 136, y + 74],
                  fill=(5, 2, 10))
        d.ellipse([x + 58, y + 66, x + 154, y + 100],
                  fill=(5, 2, 10))
        d.line([x + 86, y + 44, x + 100, y + 40],
               fill=(255, 70, 70), width=4)
        d.line([x + 112, y + 40, x + 126, y + 44],
               fill=(255, 70, 70), width=4)
    texto(d, x + 106, y + 102, nome, BRANCO, 22, "ma")
    d.rectangle([x + 16, y + 134, x + 196, y + 142],
                fill=(10, 8, 20))
    d.rectangle([x + 16, y + 134,
                 x + 16 + 180 * limiar / 135, y + 142],
                fill=AMARELO)
    texto(d, x + 106, y + 146,
          f"{limiar} · {chutes} chutes", AMARELO, 19, "ma")
rodape(d, "ESPELHO 3DS 0.50.0 — Piu tonta antes, chefão "
          "segura mais — não é captura")
tela.convert("RGB").save(OUT / "216-tontura-limiares-elenco.png")

# 217: mash + tela de baixo
tela = fundo_usina()
g = sprite("darkness", 0, 300)
p = sprite("piu", 21, 300, espelho=True)
tela.alpha_composite(g, (70, 175))
tela.alpha_composite(p, (330, 175))
d = ImageDraw.Draw(tela)
d = hud(d, tela, "DARKNESS", "darkness", 0.9, 1.0, 0.1,
        "PIU", "piu", 0.38, 0.8, 1.0)
estrelas(d, 452, 172)
texto(d, 300, 410, "TONTURA!", AMARELO, 52, "ma")
# tela de baixo (320x240) ampliada no canto direito
bx, by, bw, bh = 600, 168, 336, 252
d.rectangle([bx, by, bx + bw, by + bh], fill=(14, 8, 34),
            outline=OURO, width=3)
tela.alpha_composite(retrato("darkness", 54), (bx + 10, by + 10))
d = ImageDraw.Draw(tela)
texto(d, bx + 74, by + 14, "DARKNESS OF THE MOON", BRANCO, 17)
texto(d, bx + 74, by + 40, "Estilo: garra das trevas", OURO, 16)
linhas = ["A soco  B chute (agachado = baixo)",
          "X  TREVA: garra das trevas",
          "Frente+X x3  Garra (20)",
          "Baixo+Y MAX (50) · A+B CD",
          "Guarda 100/100 · Tontura 10/100"]
for i, linha in enumerate(linhas):
    texto(d, bx + 12, by + 82 + i * 24, linha,
          BRANCO if i < 4 else LAV, 16)
d.rectangle([bx + 8, by + bh - 44, bx + bw - 8, by + bh - 6],
            fill=(60, 42, 0), outline=AMARELO, width=2)
texto(d, bx + bw // 2, by + bh - 42,
      "TONTO! aperte botões/direções", AMARELO, 17, "ma")
texto(d, bx + bw // 2, by + bh - 22,
      "pra acordar mais cedo", AMARELO, 15, "ma")
texto(d, bx + bw // 2, by - 30, "tela de baixo", LAV, 20, "ma")
rodape(d, "ESPELHO 3DS 0.50.0 — mash -4f/aperto, piso 54f "
          "— não é captura")
tela.convert("RGB").save(OUT / "217-tontura-mash-tela-baixo.png")
print("renders 215-217 gerados")
