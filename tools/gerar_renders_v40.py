#!/usr/bin/env python3
"""Render-espelho 181 (0.40.0 DARKNESS PENULTIMO DO
ARCADE, NAO e captura do 3DS): reta final do Arcade --
amigos embaralhados, depois o Darkness na penultima luta
e so depois o Assombrado chefao. Sprite/cenario reais do
gfx/, sombra do Assombrado espelhada da forma padrao do
jogo, 800x480."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21, 255)
VERMELHO = (235, 60, 60, 255)
CHAO = 392


def fonte(tam):
    return ImageFont.truetype(BOLD, tam)


def colar(tela, arquivo, cx, escala):
    im = Image.open(GFX / arquivo).convert("RGBA")
    im = im.resize((round(im.width * escala),
                    round(im.height * escala)), Image.LANCZOS)
    tela.alpha_composite(im, (round(cx - im.width / 2),
                              CHAO - im.height))
    return im


def sombra(tela, cx, altura):
    """Assombrado: silhueta escura de olhos vermelhos
    (espelho da forma padrao desenhada por codigo)."""
    larg = altura * 0.42
    ov = Image.new("RGBA", tela.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).ellipse(
        (cx - larg * 0.9, CHAO - altura * 1.04,
         cx + larg * 0.9, CHAO), fill=(60, 10, 110, 70))
    tela.alpha_composite(ov)
    d = ImageDraw.Draw(tela, "RGBA")
    d.polygon([(cx - larg / 2, CHAO), (cx - larg * 0.34,
               CHAO - altura * 0.72), (cx - larg * 0.20,
               CHAO - altura), (cx + larg * 0.20,
               CHAO - altura), (cx + larg * 0.34,
               CHAO - altura * 0.72), (cx + larg / 2, CHAO)],
              fill=(6, 2, 12, 255), outline=(96, 32, 150, 255),
              width=3)
    oy = CHAO - altura * 0.90
    for dx in (-larg * 0.13, larg * 0.13):
        d.ellipse((cx + dx - 13, oy - 6, cx + dx + 13, oy + 6),
                  fill=(255, 70, 70, 90))
        d.ellipse((cx + dx - 6, oy - 3, cx + dx + 6, oy + 3),
                  fill=(255, 70, 70, 255))


def placa(tela, cx, rotulo, cor_rotulo, nome):
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle((cx - 160, 400, cx + 160, 448),
                fill=(5, 3, 16, 225), outline=cor_rotulo, width=2)
    d.text((cx, 413), rotulo, font=fonte(16), fill=cor_rotulo,
           anchor="mm")
    d.text((cx, 435), nome, font=fonte(24), fill="white",
           anchor="mm")


def main():
    tela = Image.open(GFX / "cenario_terror.png").convert("RGBA")
    tela = tela.resize((800, 480), Image.LANCZOS)
    ov = Image.new("RGBA", (800, 480), (10, 6, 24, 80))
    tela.alpha_composite(ov)
    d = ImageDraw.Draw(tela, "RGBA")
    for cx in (215, 585):
        d.ellipse((cx - 95, CHAO - 8, cx + 95, CHAO + 10),
                  fill=(0, 0, 0, 150))
    colar(tela, "darkness_f00.png", 215, 1.45)  # idle aprovado
    sombra(tela, 585, 302)
    d = ImageDraw.Draw(tela, "RGBA")
    d.text((400, 34), "ARCADE - RETA FINAL", font=fonte(36),
           fill=OURO, anchor="mm", stroke_width=3,
           stroke_fill=(60, 30, 0))
    d.text((400, 68), "AMIGOS -> DARKNESS -> ASSOMBRADO",
           font=fonte(20), fill=(230, 220, 245), anchor="mm",
           stroke_width=2, stroke_fill="black")
    # seta da ordem: penultimo primeiro, chefao depois
    d.text((400, 208), "DEPOIS", font=fonte(17),
           fill=(230, 220, 245), anchor="mm", stroke_width=2,
           stroke_fill="black")
    d.polygon([(348, 228), (420, 228), (420, 212), (458, 242),
               (420, 272), (420, 256), (348, 256)],
              fill=OURO, outline=(90, 40, 0), width=3)
    placa(tela, 215, "PENULTIMA LUTA", OURO, "DARKNESS")
    placa(tela, 585, "CHEFAO FINAL", VERMELHO, "ASSOMBRADO")
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle((0, 452, 800, 480), fill=(16, 12, 24, 255))
    d.text((400, 466),
           "ESPELHO 3DS 0.40.0 — Darkness penúltimo, "
           "Assombrado chefão depois — não é captura",
           font=fonte(15), fill=(230, 220, 245), anchor="mm")
    saida = BASE / "renders" / "181-darkness-penultimo-arcade.png"
    tela.convert("RGB").save(saida)
    print("render:", saida.name, tela.size)


if __name__ == "__main__":
    main()
