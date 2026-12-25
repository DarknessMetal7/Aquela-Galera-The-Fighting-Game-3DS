#!/usr/bin/env python3
"""Renders-espelho 199-201 (0.46.0 PVP ROBUSTO, NAO sao
capturas do 3DS): 199 luta PvP na Usina com aviso CONEXAO
FRACA (input/snapshot atrasado); 200 tela VS no convidado
(antes o snapshot pulava o VS; A do convidado pula igual
ao host); 201 fim de luta aguardando revanche do amigo
(reenvio ate comecar). Sprites/retratos reais do gfx/."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
OUT = BASE / "renders"
src = (BASE / "source" / "main.c").read_text()
assert '#define VERSAO_JOGO "0.46.0"' in src
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21)
VERM = (248, 113, 113)
LAV = (216, 180, 254)


def fonte(tam):
    return ImageFont.truetype(BOLD, tam)


def fundo(tela):
    d = ImageDraw.Draw(tela, "RGBA")
    for y in range(540):
        t = y / 540
        d.line([(0, y), (960, y)],
               fill=(int(16 + 30 * t), int(6 + 8 * t),
                     int(40 - 14 * t), 255))
    d.polygon([(0, 452), (960, 388), (960, 412), (0, 476)],
              fill=(109, 40, 217, 60))
    d.polygon([(0, 476), (960, 412), (960, 436), (0, 500)],
              fill=(185, 28, 28, 55))
    d.line([(0, 452), (960, 388)], fill=OURO + (140,), width=2)
    return d


def sprite(nome, fnum, altura, virado=1):
    im = Image.open(GFX / f"{nome}_f{fnum:02d}.png").convert("RGBA")
    esc = altura / im.height
    im = im.resize((max(1, round(im.width * esc)), altura),
                   Image.LANCZOS)
    if virado < 0:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return im


def colar(tela, im, cx, pes):
    tela.alpha_composite(im, (round(cx - im.width / 2),
                              round(pes - im.height)))


def retrato(tela, nome, x, y, lado, cor):
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([x - 3, y - 3, x + lado + 3, y + lado + 3],
                fill=cor + (255,))
    d.rectangle([x, y, x + lado, y + lado], fill=(26, 12, 48, 255))
    im = Image.open(GFX / f"retrato_{nome}.png").convert("RGBA")
    im = im.resize((lado - 4, lado - 4), Image.NEAREST)
    tela.alpha_composite(im, (round(x) + 2, round(y) + 2))


def texto(d, s, x, y, tam, cor, ancora="mm"):
    d.text((x, y), s, font=fonte(tam), fill=cor, anchor=ancora,
           stroke_width=2 if tam >= 26 else 0,
           stroke_fill=(20, 8, 40, 255))


def hud(tela, hp1, hp2, tempo):
    retrato(tela, "darkness", 24, 24, 64, OURO)
    retrato(tela, "alex", 872, 24, 64, VERM)
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([96, 30, 430, 48], fill=(40, 20, 60, 255),
                outline=(255, 255, 255, 255))
    d.rectangle([96, 30, 96 + 334 * hp1, 48],
                fill=(74, 222, 128, 255))
    d.rectangle([530, 30, 864, 48], fill=(40, 20, 60, 255),
                outline=(255, 255, 255, 255))
    d.rectangle([864 - 334 * hp2, 30, 864, 48],
                fill=(74, 222, 128, 255))
    texto(d, "DARKNESS", 96, 68, 17, (255, 255, 255), "la")
    texto(d, "ALEX", 864, 68, 17, (255, 255, 255), "ra")
    texto(d, tempo, 480, 52, 40, (255, 255, 255))
    return d


def usina(tela, letreiro=True):
    d = fundo(tela)
    if letreiro:
        texto(d, "USINA DO METAL", 480, 118, 44, (255, 90, 180))
    d.rectangle([0, 452, 960, 540], fill=(8, 4, 20, 255))
    d.line([(0, 452), (960, 452)], fill=(255, 220, 150, 160),
           width=3)
    for i in range(-6, 7):
        d.line([(480 + i * 70, 452), (480 + i * 165, 540)],
               fill=(255, 255, 255, 26))
    return d


# ---------- 199 PvP: conexao fraca ----------
tela = Image.new("RGBA", (960, 540), (12, 6, 28, 255))
usina(tela)
colar(tela, sprite("darkness", 15, 330), 360, 452)  # garra
colar(tela, sprite("alex", 20, 330, -1), 620, 452)  # apanhando
d = hud(tela, 0.82, 0.57, "47")
texto(d, "VS JOGADOR · LOCAL", 480, 92, 16, OURO)
# pill igual ao codigo: caixa 322,436,316x36 + texto y461
d.rectangle([322, 436, 638, 472], fill=(8, 2, 20, 225),
            outline=VERM + (255,), width=2)
texto(d, "CONEXÃO FRACA...", 480, 455, 20, (255, 210, 60))
texto(d, "input/snapshot atrasado: o jogo segura o estado "
         "e volta sozinho", 480, 500, 15, LAV)
texto(d, "versão 0.46.0", 480, 528, 12, (150, 130, 185))
tela.convert("RGB").save(OUT / "199-pvp-conexao-fraca.png")

# ---------- 200 tela VS no convidado ----------
tela = Image.new("RGBA", (960, 540), (10, 5, 26, 255))
d = fundo(tela)
d.rectangle([240, 0, 720, 452], fill=(6, 3, 16, 96))
retrato(tela, "darkness", 16, 12, 112, OURO)
retrato(tela, "alex", 832, 12, 112, VERM)
colar(tela, sprite("darkness", 0, 392), 180, 492)
colar(tela, sprite("alex", 0, 392, -1), 780, 492)
d = ImageDraw.Draw(tela, "RGBA")
texto(d, "VS JOGADOR 1 VS 1 · LOCAL", 480, 92, 20, OURO)
texto(d, "VS", 480, 272, 110, OURO)
for cx, nome, sub, cor in (
        (180, "DARKNESS", "JOGADOR 1 · criou a sala", OURO),
        (780, "ALEX", "JOGADOR 2 · você (convidado)", VERM)):
    d.rectangle([cx - 150, 428, cx + 150, 472],
                fill=(8, 4, 24, 205))
    d.rectangle([cx - 150, 428, cx + 150, 431], fill=cor + (255,))
    texto(d, nome, cx, 450, 36, (255, 255, 255))
    texto(d, sub, cx, 488, 14, LAV)
texto(d, "A pula a tela VS dos dois lados", 480, 522, 15, LAV)
tela.convert("RGB").save(OUT / "200-pvp-vs-convidado.png")

# ---------- 201 revanche aguardando o amigo ----------
tela = Image.new("RGBA", (960, 540), (12, 6, 28, 255))
usina(tela, letreiro=False)
colar(tela, sprite("darkness", 28, 330), 330, 452)  # vitoria
# caido escala pela largura do corpo, nao pela altura
colar(tela, sprite("alex", 25, 165, -1), 660, 452)
d = hud(tela, 0.64, 0.0, "23")
texto(d, "DARKNESS VENCEU!", 480, 150, 44, OURO)
d.rectangle([230, 448, 730, 508], fill=(10, 5, 26, 235),
            outline=OURO + (255,), width=2)
texto(d, "REVANCHE? A confirma · B sai", 480, 470, 24,
      (255, 255, 255))
texto(d, "você confirmou — aguardando o amigo...", 480, 494,
      16, LAV)
texto(d, "versão 0.46.0", 480, 528, 12, (150, 130, 185))
tela.convert("RGB").save(OUT / "201-pvp-revanche-aguardando.png")
print("renders 199-201 gerados (espelho, nao captura)")
