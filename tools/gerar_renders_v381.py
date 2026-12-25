#!/usr/bin/env python3
"""Renders-espelho 176-177 (0.38.1 TRAVESSIA ARCADE, NAO sao
capturas do 3DS): 176 etapa final VS contra o Assombrado
chefao, 177 ending do campeao com pontos e prompt pro
placar. Sprites/cenario/logo reais do gfx/, 800x480."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21, 255)
VERMELHO = (235, 60, 60, 255)


def fonte(tam):
    return ImageFont.truetype(BOLD, tam)


def colar(tela, arquivo, cx, chao, escala, espelhar=False):
    im = Image.open(GFX / arquivo).convert("RGBA")
    if espelhar:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    im = im.resize((round(im.width * escala),
                    round(im.height * escala)), Image.LANCZOS)
    tela.alpha_composite(im, (round(cx - im.width / 2),
                              chao - im.height))
    return im


def sombra(tela, cx, chao, altura):
    """Assombrado: silhueta escura de olhos vermelhos (espelho
    da forma padrao desenhada por codigo no jogo)."""
    d = ImageDraw.Draw(tela, "RGBA")
    larg = altura * 0.42
    ov = Image.new("RGBA", tela.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).ellipse(
        (cx - larg * 0.9, chao - altura * 1.04,
         cx + larg * 0.9, chao), fill=(60, 10, 110, 70))
    tela.alpha_composite(ov)
    d = ImageDraw.Draw(tela, "RGBA")
    d.polygon([(cx - larg / 2, chao), (cx - larg * 0.34,
               chao - altura * 0.72), (cx - larg * 0.20,
               chao - altura), (cx + larg * 0.20,
               chao - altura), (cx + larg * 0.34,
               chao - altura * 0.72), (cx + larg / 2, chao)],
              fill=(6, 2, 12, 255), outline=(96, 32, 150, 255),
              width=3)
    oy = chao - altura * 0.90
    for dx in (-larg * 0.13, larg * 0.13):
        d.ellipse((cx + dx - 13, oy - 6, cx + dx + 13, oy + 6),
                  fill=(255, 70, 70, 90))
        d.ellipse((cx + dx - 6, oy - 3, cx + dx + 6, oy + 3),
                  fill=(255, 70, 70, 255))


def fechar(tela, legenda, nome):
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle((0, 452, 800, 480), fill=(16, 12, 24, 255))
    d.text((400, 466), legenda, font=fonte(15),
           fill=(230, 220, 245), anchor="mm")
    saida = BASE / "renders" / nome
    tela.convert("RGB").save(saida)
    print("render:", saida.name, tela.size)


def main():
    # 176: etapa final 6/6, VS contra o chefao no Terror
    tela = Image.open(GFX / "cenario_terror.png").convert("RGBA")
    tela = tela.resize((800, 480), Image.LANCZOS)
    d = ImageDraw.Draw(tela, "RGBA")
    ov=Image.new("RGBA",(800,480),(10,6,24,70)); tela.alpha_composite(ov); d=ImageDraw.Draw(tela,"RGBA")
    for cx in (215, 585):
        d.ellipse((cx - 95, 404, cx + 95, 422), fill=(0, 0, 0, 150))
    colar(tela, "darkness_f00.png", 215, 414, 1.55)
    sombra(tela, 585, 414, 322)
    d = ImageDraw.Draw(tela, "RGBA")
    d.text((400, 42), "CHEFAO FINAL", font=fonte(40), fill=VERMELHO,
           anchor="mm", stroke_width=3, stroke_fill=(40, 0, 0))
    d.text((400, 76), "ARCADE 1 VS 1 - ETAPA 6/6", font=fonte(20),
           fill=OURO, anchor="mm", stroke_width=2,
           stroke_fill="black")
    d.text((400, 104), "PONTOS 042500", font=fonte(18), fill=OURO,
           anchor="mm", stroke_width=2, stroke_fill="black")
    d.text((400, 238), "VS", font=fonte(84), fill=OURO, anchor="mm",
           stroke_width=4, stroke_fill=(90, 40, 0))
    d.rectangle((55, 416, 375, 448), fill=(5, 3, 16, 220))
    d.rectangle((425, 416, 745, 448), fill=(5, 3, 16, 220))
    d.text((215, 432), "DARKNESS OF THE MOON", font=fonte(19),
           fill="white", anchor="mm")
    d.text((585, 432), "ASSOMBRADO, O CHEFAO", font=fonte(19),
           fill="white", anchor="mm")
    fechar(tela,
           "ESPELHO 3DS 0.38.1 — etapa final contra o Assombrado "
           "— não é captura",
           "176-arcade-etapa-final-assombrado.png")

    # 177: ending do campeao (pose de vitoria, texto, pontos)
    tela = Image.open(GFX / "cenario_bar.png").convert("RGBA")
    tela = tela.resize((800, 480), Image.LANCZOS)
    d = ImageDraw.Draw(tela, "RGBA")
    ov=Image.new("RGBA",(800,480),(10,6,24,80)); tela.alpha_composite(ov); d=ImageDraw.Draw(tela,"RGBA")
    ov=Image.new("RGBA",(800,480),(0,0,0,0)); ImageDraw.Draw(ov).ellipse((230,40,570,380),fill=(249,115,22,36)); tela.alpha_composite(ov); d=ImageDraw.Draw(tela,"RGBA")
    d.ellipse((305, 372, 495, 390), fill=(0, 0, 0, 150))
    colar(tela, "darkness_f28.png", 400, 384, 1.45)
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle((100, 18, 700, 104), fill=(5, 3, 16, 200))
    d.text((400, 48), "FINAL", font=fonte(38), fill=OURO,
           anchor="mm", stroke_width=3, stroke_fill=(90, 40, 0))
    d.text((400, 84), "DARKNESS OF THE MOON", font=fonte(24),
           fill="white", anchor="mm")
    d.text((400, 368), "PONTOS FINAIS: 058750", font=fonte(20),
           fill=OURO, anchor="mm", stroke_width=2,
           stroke_fill="black")
    d.rectangle((70, 388, 730, 452), fill=(5, 3, 16, 225))
    linhas = ("A lua cheia olha o campeao em silencio.",
              "As trevas guardam a Usina do Metal.",
              "Darkness Of The Moon venceu a sombra.")
    for i, linha in enumerate(linhas):
        d.text((400, 402 + i * 20), linha, font=fonte(16),
               fill=(240, 230, 255), anchor="mm")
    fechar(tela,
           "ESPELHO 3DS 0.38.1 — ending do campeão, A ou ~15s "
           "pro placar — não é captura",
           "177-arcade-ending-campeao.png")


if __name__ == "__main__":
    main()
