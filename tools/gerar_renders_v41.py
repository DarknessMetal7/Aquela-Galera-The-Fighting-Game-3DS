#!/usr/bin/env python3
"""Renders-espelho 182-184 (0.41.0 EMPURRAO CD, NAO sao
capturas do 3DS): Darkness acerta o CD e o Alex voa longe
derrubado com aviso EMPURRAO!, Batuta tem o CD defendido e
os dois deslizam, CPU Mushi usa o CD no Piu encurralado de
guarda baixa. Sprites/retratos/cenario reais do gfx/,
800x480 como os spoilers 178-180."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CHAO = 420
ESCALA = 1.55
LARANJA = (255, 150, 60, 255)
AZUL = (125, 211, 252, 255)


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


def hud(tela, esq, dir_, energia_esq, energia_dir,
        guarda_esq=82, guarda_dir=82):
    """HUD retrato opcao A espelhado: vida, guarda fina sob a
    vida (laranja se baixa), retrato+nome, energia embaixo."""
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle((28, 18, 348, 38), fill=(46, 204, 113, 255),
                outline=(0, 0, 0, 255), width=3)
    d.rectangle((452, 18, 772, 38), fill=(46, 204, 113, 255),
                outline=(0, 0, 0, 255), width=3)
    for x0, guarda in ((28, guarda_esq), (452, guarda_dir)):
        d.rectangle((x0, 41, x0 + 320, 45), fill=(10, 8, 20, 230))
        cor = (255, 140, 40, 255) if guarda < 30 else AZUL
        larg = round(320 * guarda / 100)
        if x0 == 28:
            d.rectangle((x0, 41, x0 + larg, 45), fill=cor)
        else:
            d.rectangle((x0 + 320 - larg, 41, x0 + 320, 45),
                        fill=cor)
    d.rectangle((362, 10, 438, 58), fill=(10, 10, 18, 255),
                outline=(241, 196, 15, 255), width=3)
    d.text((400, 34), "54", font=fonte(30), fill="white",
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
    for x0, energia in ((28, energia_esq), (512, energia_dir)):
        d.rectangle((x0, 426, x0 + 260, 446),
                    fill=(8, 16, 34, 255),
                    outline=(150, 162, 190, 255), width=2)
        larg = round(252 * energia / 100)
        cor = (255, 196, 48, 255) if energia >= 50 else \
            (56, 189, 248, 255)
        if x0 == 28:
            d.rectangle((x0 + 4, 430, x0 + 4 + larg, 442),
                        fill=cor)
        else:
            d.rectangle((x0 + 256 - larg, 430, x0 + 256, 442),
                        fill=cor)
        d.rectangle((x0 + 4 if x0 == 28 else x0 + 150, 428,
                     x0 + 110 if x0 == 28 else x0 + 256, 444),
                    fill=(3, 2, 12, 190))
        d.text((x0 + 10 if x0 == 28 else x0 + 250, 436),
               f"ENERGIA {energia}", font=fonte(14),
               fill=(255, 230, 160),
               anchor="lm" if x0 == 28 else "rm",
               stroke_width=2, stroke_fill="black")
    return d


def cena(esq, dir_, ee, ed, guarda_esq=82, guarda_dir=82,
         cenario="cenario_bar.png"):
    tela = Image.open(GFX / cenario).convert("RGBA")
    tela = tela.resize((800, 480), Image.LANCZOS)
    ov = Image.new("RGBA", (800, 480), (10, 6, 24, 55))
    tela.alpha_composite(ov)
    hud(tela, esq, dir_, ee, ed, guarda_esq, guarda_dir)
    d = ImageDraw.Draw(tela, "RGBA")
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
    # 182: Darkness acerta o EMPURRAO CD (A+B): Alex voando
    # longe, derrubado, aviso EMPURRAO! (so no acerto)
    tela = cena(("retrato_darkness.png", "DARKNESS", ouro),
                ("retrato_alex.png", "ALEX", vermelho), 38, 44)
    colar(tela, "alex_f20.png", 590, espelhar=True, dy=-78)
    colar(tela, "darkness_f17.png", 300)      # chute do CD
    d = ImageDraw.Draw(tela, "RGBA")
    # impacto no tronco do Alex (longe do rosto, sem respingo)
    d.polygon([(468, 238), (516, 266), (468, 294), (488, 266)],
              fill=(255, 220, 120, 255), outline=(235, 60, 40, 255))
    for x in (520, 548, 576):                 # riscos do voo
        d.line((x, 300, x + 34, 300), fill=(220, 225, 255, 200),
               width=3)
    d.text((400, 128), "EMPURRÃO!", font=fonte(42), fill=LARANJA,
           anchor="mm", stroke_width=3, stroke_fill=(80, 26, 0))
    fechar(tela,
           "ESPELHO 3DS 0.41.0 — Darkness acerta o CD, Alex "
           "voa e cai — não é captura",
           "182-empurrao-cd-darkness-alex.png")
    # 183: Batuta solta o CD, Nuscas defende em pe e desliza
    # pra tras (os dois recuam; sem aviso: so acerto avisa)
    tela = cena(("retrato_batuta.png", "BATUTA", ouro),
                ("retrato_nuscas.png", "NUSCAS", vermelho), 30, 52,
                guarda_dir=64)
    colar(tela, "nuscas_f22.png", 575, espelhar=True)  # defesa
    colar(tela, "batuta_f17.png", 315)                 # chute CD
    d = ImageDraw.Draw(tela, "RGBA")
    d.arc((492, 176, 628, 332), 100, 260, fill=(196, 132, 255),
          width=5)                                     # arco guarda
    for x in (600, 632, 664):                          # poeira deslize
        d.ellipse((x, CHAO - 12, x + 26, CHAO + 2),
                  fill=(198, 178, 150, 150))
    d.text((400, 128), "DEFENDIDO: OS DOIS DESLIZAM",
           font=fonte(27), fill=(196, 132, 255), anchor="mm",
           stroke_width=3, stroke_fill=(30, 10, 60))
    fechar(tela,
           "ESPELHO 3DS 0.41.0 — CD do Batuta defendido, "
           "Nuscas desliza — não é captura",
           "183-empurrao-cd-batuta-nuscas.png")
    # 184: CPU Mushi decide o CD no Piu encurralado no canto
    # e de guarda baixa (barra laranja curta sob a vida)
    tela = cena(("retrato_piu.png", "PIU", ouro),
                ("retrato_mushi.png", "MUSHI", vermelho), 46, 30,
                guarda_esq=22, cenario="cenario_terror.png")
    colar(tela, "piu_f22.png", 150)                    # defesa canto
    colar(tela, "mushi_f17.png", 400, espelhar=True)   # chute CD
    d = ImageDraw.Draw(tela, "RGBA")
    d.arc((112, 176, 248, 332), 280, 80, fill=(196, 132, 255),
          width=5)
    d.text((400, 128), "CPU: EMPURRÃO CD NO CANTO",
           font=fonte(30), fill=LARANJA, anchor="mm",
           stroke_width=3, stroke_fill=(80, 26, 0))
    fechar(tela,
           "ESPELHO 3DS 0.41.0 — CPU Mushi usa o CD no Piu "
           "encurralado — não é captura",
           "184-empurrao-cd-cpu-mushi-piu.png")


if __name__ == "__main__":
    main()
