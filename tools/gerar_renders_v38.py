#!/usr/bin/env python3
"""Renders-espelho 173-175 (0.38.0 QUEBRA DE GUARDA, NAO sao
capturas do 3DS): barra fina de guarda sob a vida (azul
normal, laranja baixa, vermelha tonto), aviso GUARDA
QUEBRADA! e CPU de guarda baixa escapando. Sprites/retratos/
cenario reais do gfx/, 800x480 como os spoilers 170-172."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CHAO = 438
ESCALA = 1.55
AZUL = (125, 211, 252, 255)
LARANJA = (255, 140, 40, 255)
VERMELHO = (255, 60, 60, 255)


def fonte(tam):
    return ImageFont.truetype(BOLD, tam)


def colar(tela, arquivo, cx, espelhar=False, dy=0):
    im = Image.open(GFX / arquivo).convert("RGBA")
    if espelhar:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    im = im.resize((round(im.width * ESCALA),
                    round(im.height * ESCALA)), Image.LANCZOS)
    tela.alpha_composite(im, (round(cx - im.width / 2),
                              CHAO - im.height + dy))
    return im


def hud(tela, esq, dir_, guarda_esq, guarda_dir):
    """esq/dir_ = (retrato, nome, cor_moldura); guarda 0..100
    com a cor do jogo (azul, laranja <30, vermelha tonto se
    negativa: -55 = tonto com medidor de volta a 55)."""
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle((28, 18, 348, 38), fill=(46, 204, 113, 255),
                outline=(0, 0, 0, 255), width=3)
    d.rectangle((452, 18, 772, 38), fill=(46, 204, 113, 255),
                outline=(0, 0, 0, 255), width=3)
    # barra fina de guarda colada embaixo da vida (y41..45,
    # acima do retrato em 48: nao cobre retrato nem nome)
    for x0, guarda in ((28, guarda_esq), (452, guarda_dir)):
        d.rectangle((x0, 41, x0 + 320, 45), fill=(10, 8, 20, 230))
        cor = VERMELHO if guarda < 0 else \
            LARANJA if guarda < 30 else AZUL
        larg = round(320 * abs(guarda) / 100)
        if x0 == 28:
            d.rectangle((x0, 41, x0 + larg, 45), fill=cor)
        else:
            d.rectangle((x0 + 320 - larg, 41, x0 + 320, 45),
                        fill=cor)
    d.rectangle((362, 10, 438, 58), fill=(10, 10, 18, 255),
                outline=(241, 196, 15, 255), width=3)
    d.text((400, 34), "60", font=fonte(30), fill="white",
           anchor="mm")
    for x, (retrato, nome, moldura), ancora in (
            (28, esq, "lm"), (772, dir_, "rm")):
        r = Image.open(GFX / retrato).convert("RGBA")
        r = r.resize((52, 52), Image.LANCZOS)
        rx = x if ancora == "lm" else x - 52
        tela.alpha_composite(r, (rx, 48))
        d = ImageDraw.Draw(tela, "RGBA")
        d.rectangle((rx, 48, rx + 52, 100), outline=moldura,
                    width=3)
        d.text((x + 62 if ancora == "lm" else x - 62, 74), nome,
               font=fonte(24), fill="white", anchor=ancora,
               stroke_width=2, stroke_fill="black")
    return d


def cena(esq, dir_, guarda_esq, guarda_dir, legenda):
    tela = Image.open(GFX / "cenario_bar.png").convert("RGBA")
    tela = tela.resize((800, 480), Image.LANCZOS)
    d = hud(tela, esq, dir_, guarda_esq, guarda_dir)
    for cx in (260, 540):
        d.ellipse((cx - 95, CHAO - 8, cx + 95, CHAO + 10),
                  fill=(0, 0, 0, 140))
    return tela


def fechar(tela, legenda, nome):
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle((0, 452, 800, 480), fill=(16, 12, 24, 255))
    d.text((400, 466), legenda, font=fonte(15),
           fill=(230, 220, 245), anchor="mm")
    saida = BASE / "renders" / nome
    tela.convert("RGB").save(saida)
    print("render:", saida.name, tela.size)


def main():
    ouro = (241, 196, 15, 255)
    vermelho = (248, 113, 113, 255)
    # 173: Alex pressiona, Batuta defendendo com a guarda
    # baixa (barra fina laranja curta sob a vida dele)
    tela = cena(("retrato_alex.png", "ALEX", ouro),
                ("retrato_batuta.png", "BATUTA", vermelho),
                82, 24, "")
    colar(tela, "batuta_f22.png", 540, espelhar=True)   # defesa
    colar(tela, "alex_f15.png", 340)                    # soco ativo
    d = ImageDraw.Draw(tela, "RGBA")
    d.arc((455, 180, 585, 330), 100, 260, fill=(196, 132, 255),
          width=5)  # arco de guarda
    fechar(tela,
           "ESPELHO 3DS 0.38.0 — guarda do Batuta baixa "
           "(barra laranja) — não é captura",
           "173-guarda-baixa-alex-batuta.png")
    # 174: Mushi quebra a guarda do Alex: aviso, Alex tonto
    # com estrelinhas e barra vermelha (medidor de volta a 55)
    tela = cena(("retrato_mushi.png", "MUSHI", ouro),
                ("retrato_alex.png", "ALEX", vermelho),
                74, -55, "")
    colar(tela, "alex_f20.png", 540, espelhar=True)     # atingido/tonto
    colar(tela, "mushi_f15.png", 340)                   # soco ativo
    d = ImageDraw.Draw(tela, "RGBA")
    for ex, ey in ((495, 150), (540, 132), (585, 150)):
        d.polygon([(ex, ey - 13), (ex + 9, ey), (ex, ey + 13),
                   (ex - 9, ey)], fill=(255, 210, 60, 255),
                  outline=(255, 140, 40, 255))
    d.text((400, 392), "GUARDA QUEBRADA!", font=fonte(44),
           fill=LARANJA, anchor="mm", stroke_width=3,
           stroke_fill=(80, 26, 0))
    fechar(tela,
           "ESPELHO 3DS 0.38.0 — Alex tonto e vulnerável "
           "— não é captura",
           "174-guarda-quebrada-mushi-alex.png")
    # 175: CPU Nuscas de guarda baixa escapa de dash pra tras
    # da pressao da garra do Darkness
    tela = cena(("retrato_darkness.png", "DARKNESS", ouro),
                ("retrato_nuscas.png", "NUSCAS", vermelho),
                90, 24, "")
    colar(tela, "nuscas_f03.png", 600, espelhar=True)   # recuando
    colar(tela, "darkness_f15.png", 330)                # garra ativa
    d = ImageDraw.Draw(tela, "RGBA")
    for i, y in enumerate((215, 255, 295)):  # speedlines do dash
        d.line((505 - i * 18, y, 565 - i * 18, y),
               fill=(125, 211, 252, 255), width=4)
    fechar(tela,
           "ESPELHO 3DS 0.38.0 — CPU de guarda baixa escapa "
           "de dash — não é captura",
           "175-cpu-guarda-baixa-nuscas-darkness.png")


if __name__ == "__main__":
    main()
