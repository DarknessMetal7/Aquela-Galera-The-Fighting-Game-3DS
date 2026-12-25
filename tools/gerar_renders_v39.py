#!/usr/bin/env python3
"""Renders-espelho 178-180 (0.39.0 MODO MAX, NAO sao capturas
do 3DS): ativacao baixo+Y com aura dourada/vermelha atras do
sprite e aviso MODO MAX!, golpe com +15% e pill MAX+tempo
sobre a energia (sem cobrir retrato/nome), CPU ativando de
longe. Sprites/retratos/cenario reais do gfx/, 800x480."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CHAO = 420
ESCALA = 1.55
OURO = (255, 210, 60, 255)
VERMELHO = (235, 60, 40, 255)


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


def aura(tela, cx):
    """Espelho da aura do jogo: halo vermelho+dourado ATRAS
    do sprite, linguas laterais abaixo da cabeca, brasas."""
    ov = Image.new("RGBA", tela.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, "RGBA")
    d.ellipse((cx - 92, CHAO - 345, cx + 92, CHAO + 6),
              fill=(235, 60, 40, 34))
    d.ellipse((cx - 74, CHAO - 330, cx + 74, CHAO + 4),
              fill=(255, 196, 48, 48))
    for k in (-1, 1):
        lx = cx + k * 84
        d.polygon([(lx - 15, CHAO), (lx, CHAO - 182),
                   (lx + 15, CHAO)], fill=(255, 150, 40, 95))
        d.polygon([(lx - 8, CHAO), (lx, CHAO - 132),
                   (lx + 8, CHAO)], fill=(255, 220, 120, 120))
    for i, (dx, dy) in enumerate(((-70, 60), (72, 110),
                                  (-78, 170), (66, 210),
                                  (-60, 250))):
        d.ellipse((cx + dx - 4, CHAO - dy - 4, cx + dx + 4,
                   CHAO - dy + 4), fill=(255, 190, 70, 190))
    tela.alpha_composite(ov)


def hud(tela, esq, dir_, energia_esq, energia_dir, max_lado,
        max_texto):
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle((28, 18, 348, 38), fill=(46, 204, 113, 255),
                outline=(0, 0, 0, 255), width=3)
    d.rectangle((452, 18, 772, 38), fill=(46, 204, 113, 255),
                outline=(0, 0, 0, 255), width=3)
    for x0 in (28, 452):  # guarda fina sob a vida
        d.rectangle((x0, 41, x0 + 320, 45), fill=(10, 8, 20, 230))
        d.rectangle((x0, 41, x0 + 250, 45),
                    fill=(125, 211, 252, 255))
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
    # energia embaixo + pill MAX sobre ela (nao cobre
    # retrato/nome, igual ao jogo y456..480 virtual)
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
    px = 28 if max_lado == 0 else 632
    d.rectangle((px, 398, px + 140, 420), fill=(60, 8, 8, 235),
                outline=(255, 196, 48, 255), width=2)
    d.text((px + 70, 407), max_texto, font=fonte(15),
           fill=(255, 230, 160), anchor="mm")
    d.rectangle((px + 4, 415, px + 104, 418), fill=OURO)
    return d


def cena(esq, dir_, ee, ed, max_lado, max_texto,
         cenario="cenario_bar.png"):
    tela = Image.open(GFX / cenario).convert("RGBA")
    tela = tela.resize((800, 480), Image.LANCZOS)
    ov = Image.new("RGBA", (800, 480), (10, 6, 24, 55))
    tela.alpha_composite(ov)
    d = hud(tela, esq, dir_, ee, ed, max_lado, max_texto)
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
    # 178: Darkness ativa o MAX (baixo+Y, 50 de energia):
    # INSTANTANEO, pose livre (idle, sem provocacao/trava),
    # aura atras, aviso e pill 7,9s
    tela = cena(("retrato_darkness.png", "DARKNESS", ouro),
                ("retrato_alex.png", "ALEX", vermelho),
                30, 62, 0, "MAX 7,9s +15%")
    aura(tela, 225)
    colar(tela, "alex_f00.png", 575, espelhar=True)
    colar(tela, "darkness_f00.png", 225)  # idle livre
    d = ImageDraw.Draw(tela, "RGBA")
    d.text((400, 128), "MODO MAX!", font=fonte(42), fill=OURO,
           anchor="mm", stroke_width=3, stroke_fill=(120, 20, 0))
    fechar(tela,
           "ESPELHO 3DS 0.39.0 — Darkness ativa o MAX "
           "instantâneo, livre — não é captura",
           "178-modo-max-darkness-alex.png")
    # 179: Mushi no MAX acerta o Piu: +15% de dano, pill
    # contando 5,4s sobre a energia
    tela = cena(("retrato_mushi.png", "MUSHI", ouro),
                ("retrato_piu.png", "PIU", vermelho),
                44, 38, 0, "MAX 5,4s +15%")
    aura(tela, 320)
    colar(tela, "piu_f20.png", 495, espelhar=True)   # atingido
    colar(tela, "mushi_f15.png", 320)                # soco ativo
    d = ImageDraw.Draw(tela, "RGBA")
    d.polygon([(432, 232), (472, 258), (432, 284),
               (450, 258)], fill=(255, 220, 120, 255),
              outline=VERMELHO)
    d.text((455, 205), "+15%", font=fonte(30), fill=OURO,
           anchor="mm", stroke_width=3, stroke_fill=(120, 20, 0))
    fechar(tela,
           "ESPELHO 3DS 0.39.0 — Mushi no MAX bate +15% "
           "— não é captura",
           "179-modo-max-mushi-piu.png")
    # 180: CPU Batuta ativa o MAX de longe (decisao espacada,
    # chance por dificuldade) e segue livre (idle, sem trava);
    # Nuscas observa em guarda
    tela = cena(("retrato_nuscas.png", "NUSCAS", ouro),
                ("retrato_batuta.png", "BATUTA", vermelho),
                71, 25, 1, "MAX 6,2s +15%",
                cenario="cenario_terror.png")
    aura(tela, 580)
    colar(tela, "nuscas_f22.png", 215)               # guarda
    colar(tela, "batuta_f00.png", 580, espelhar=True)  # idle livre
    d = ImageDraw.Draw(tela, "RGBA")
    d.text((400, 128), "MODO MAX!", font=fonte(42), fill=OURO,
           anchor="mm", stroke_width=3, stroke_fill=(120, 20, 0))
    fechar(tela,
           "ESPELHO 3DS 0.39.0 — CPU Batuta ativa o MAX "
           "longe, livre — não é captura",
           "180-modo-max-cpu-batuta-nuscas.png")


if __name__ == "__main__":
    main()
