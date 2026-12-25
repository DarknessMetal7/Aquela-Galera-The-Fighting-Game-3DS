#!/usr/bin/env python3
"""Render-espelho 145 (0.28.1, NAO e captura do 3DS): garra
do Darkness (f15 limpo, sem respingo roxo destacado) acertando
o Alex (f20) com o rosto limpo -- prova visual da correcao do
bug reportado pelo Guigo no painel ATIVO. Sprites/retratos/
cenario reais do gfx/, 800x480 como os spoilers 142-144."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CHAO = 438
ESCALA = 1.55


def fonte(tam):
    return ImageFont.truetype(BOLD, tam)


def colar(tela, arquivo, cx, espelhar=False):
    im = Image.open(GFX / arquivo).convert("RGBA")
    if espelhar:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    im = im.resize((round(im.width * ESCALA),
                    round(im.height * ESCALA)), Image.LANCZOS)
    tela.alpha_composite(im, (round(cx - im.width / 2),
                              CHAO - im.height))
    return im


def main():
    tela = Image.open(GFX / "cenario_bar.png").convert("RGBA")
    tela = tela.resize((800, 480), Image.LANCZOS)
    d = ImageDraw.Draw(tela, "RGBA")
    # HUD: barras, timer, retratos e nomes (estilo 142-144)
    d.rectangle((28, 18, 348, 38), fill=(46, 204, 113, 255),
                outline=(0, 0, 0, 255), width=3)
    d.rectangle((452, 18, 772, 38), fill=(46, 204, 113, 255),
                outline=(0, 0, 0, 255), width=3)
    d.rectangle((362, 10, 438, 58), fill=(10, 10, 18, 255),
                outline=(241, 196, 15, 255), width=3)
    d.text((400, 34), "60", font=fonte(30), fill="white",
           anchor="mm")
    for x, retrato, nome, ancora in (
            (28, "retrato_darkness.png", "DARKNESS", "lm"),
            (772, "retrato_alex.png", "ALEX", "rm")):
        r = Image.open(GFX / retrato).convert("RGBA")
        r = r.resize((52, 52), Image.LANCZOS)
        rx = x if ancora == "lm" else x - 52
        tela.alpha_composite(r, (rx, 48))
        d = ImageDraw.Draw(tela, "RGBA")
        d.rectangle((rx, 48, rx + 52, 100),
                    outline=(241, 196, 15, 255), width=3)
        d.text((x + 62 if ancora == "lm" else x - 62, 74), nome,
               font=fonte(24), fill="white", anchor=ancora,
               stroke_width=2, stroke_fill="black")
    # sombras no chao
    for cx in (260, 475):
        d.ellipse((cx - 95, CHAO - 8, cx + 95, CHAO + 10),
                  fill=(0, 0, 0, 140))
    # Darkness garra ativa (f15 limpo) x Alex atingido (f20),
    # garra perto do rosto e nenhum respingo roxo sobre ele
    colar(tela, "alex_f20.png", 475, espelhar=True)
    colar(tela, "darkness_f15.png", 260)
    d = ImageDraw.Draw(tela, "RGBA")
    d.rounded_rectangle((330, 108, 470, 140), 8,
                        fill=(10, 10, 18, 230),
                        outline=(241, 196, 15, 255), width=2)
    d.text((400, 124), "ATIVO", font=fonte(20), fill="white",
           anchor="mm")
    # legenda
    d.rectangle((0, 452, 800, 480), fill=(16, 12, 24, 255))
    d.text((400, 466),
           "ESPELHO 3DS 0.28.1 — garra do Darkness no Alex, "
           "rosto limpo sem respingo — não é captura",
           font=fonte(15), fill=(230, 220, 245), anchor="mm")
    saida = BASE / "renders" / "145-garra-darkness-alex-rosto-limpo.png"
    tela.convert("RGB").save(saida)
    print("render:", saida.name, tela.size)


if __name__ == "__main__":
    main()
