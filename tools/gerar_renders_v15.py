#!/usr/bin/env python3
"""Renders-espelho 0.15.0 (legibilidade): replicam a geometria
do main.c (virtual 960x540 -> tela de cima 400x240; tela de
baixo 320x240) com os sprites/cenario reais do gfx/.
Nao e captura do 3DS: e conferencia visual antes do teste
no aparelho (video so depois de conferir jogando)."""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX, OUT = BASE / "gfx", BASE / "renders"
OUT.mkdir(exist_ok=True)
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def fonte(tam, bold=True):
    return ImageFont.truetype(BOLD if bold else SANS, tam)


def X(v): return v * 400 / 960
def Y(v): return v * 240 / 540


def sprite(nome, altura_virtual, frac=1.0, virado=1):
    im = Image.open(GFX / nome).convert("RGBA")
    h = int(altura_virtual * frac * 240 / 540)
    w = int(im.width * h / im.height)
    im = im.resize((w, h), Image.NEAREST)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if virado < 0 else im


def contorno(im):
    """Silhueta escura deslocada, como o contorno do spriteT."""
    sil = Image.new("RGBA", im.size, (6, 3, 12, 255))
    sil.putalpha(im.getchannel("A"))
    return sil


def colar_lutador(tela, nome, cx_virtual, altura, frac, virado):
    sp = sprite(nome, altura, frac, virado)
    x, y = int(X(cx_virtual) - sp.width / 2), int(Y(452) - sp.height)
    sil = contorno(sp)
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        tela.alpha_composite(sil, (x + dx, y + dy))
    tela.alpha_composite(sp, (x, y))
    return x, y, sp.width, sp.height


def sombra(tela, cx_virtual, larg_virtual=76):
    d = ImageDraw.Draw(tela, "RGBA")
    cx, larg = X(cx_virtual), X(larg_virtual)
    for f, a in ((1.0, 37), (0.66, 75), (0.40, 150)):
        d.ellipse([cx - larg * f, Y(442) + (1 - f) * 3,
                   cx + larg * f, Y(463)], fill=(0, 0, 0, a))


def palco():
    fundo = Image.open(GFX / "cenario_bar.png").convert("RGBA")
    tela = fundo.resize((464, 261), Image.LANCZOS).crop((32, 14, 432, 254))
    # veu escuro 0.15.0 (alpha 92) + chao mais fundo (36)
    tela.alpha_composite(Image.new("RGBA", (400, 240), (4, 2, 12, 92)))
    chao = Image.new("RGBA", (400, 240), (0, 0, 0, 0))
    ImageDraw.Draw(chao).rectangle([0, Y(330), 400, 240], fill=(2, 1, 8, 36))
    tela.alpha_composite(chao)
    return tela


def hud(tela, vida0=0.82, vida1=0.64, energia0=0.45, energia1=0.7,
        nomes=("ALEX", "MUSHI")):
    d = ImageDraw.Draw(tela, "RGBA")
    for i in range(7):  # faixa HUD forte
        d.rectangle([0, Y(i * 10), 400, Y(i * 10 + 10)],
                    fill=(3, 2, 12, 192 - i * 22))
    for idx, (frac, en) in enumerate(((vida0, energia0), (vida1, energia1))):
        x = 28 if idx == 0 else 532
        d.polygon([(X(x - 4), Y(60)), (X(x + 20), Y(12)),
                   (X(x + 404), Y(12)), (X(x + 380), Y(60))],
                  fill=(178, 186, 205, 255))
        d.rectangle([X(x), Y(16), X(x + 400), Y(56)], fill=(74, 12, 16, 255))
        fw = 400 * frac
        fx = x if idx == 0 else x + 400 - fw
        d.rectangle([X(fx), Y(16), X(fx + fw), Y(56)],
                    fill=(245, 190, 32, 255))
        d.rectangle([X(fx), Y(16), X(fx + fw), Y(31)],
                    fill=(255, 225, 110, 255))
        ex = 24 if idx == 0 else 624
        d.rectangle([X(ex - 4), Y(494), X(ex + 316), Y(530)],
                    fill=(150, 162, 190, 255))
        d.rectangle([X(ex), Y(498), X(ex + 312), Y(526)],
                    fill=(8, 16, 34, 255))
        ew = 312 * en
        efx = ex if idx == 0 else ex + 312 - ew
        d.rectangle([X(efx), Y(502), X(efx + ew), Y(522)],
                    fill=(56, 189, 248, 255))
    # timer
    d.rectangle([X(436), Y(8), X(524), Y(82)], fill=(8, 6, 20, 235),
                outline=(250, 204, 21, 255), width=2)
    d.text((200, Y(20)), "87", font=fonte(22), fill="white", anchor="ma",
           stroke_width=1, stroke_fill=(60, 40, 0))
    # placas dos nomes + nomes curtos (como no codigo)
    for idx, nome in enumerate(nomes):
        px = 92 if idx == 0 else 566
        d.rectangle([X(px), Y(64), X(px + 302), Y(106)],
                    fill=(3, 2, 12, 178))
        d.rectangle([X(px), Y(64), X(px + 302), Y(67)],
                    fill=(250, 204, 21, 120) if idx == 0 else (235, 60, 60, 120))
        if idx == 0:
            d.text((X(96), Y(70)), nome, font=fonte(13), fill="white")
        else:
            d.text((X(864), Y(70)), nome, font=fonte(13), fill="white",
                   anchor="ra")
    d.text((200, Y(514)), "USINA DO METAL", font=fonte(7),
           fill=(255, 255, 255, 170), anchor="ma")


def estrela(tela, cx, cy, raio=15):
    d = ImageDraw.Draw(tela, "RGBA")
    for k in range(8):
        a = k * math.pi / 4 + 0.39
        r = raio * (0.55 if k % 2 else 1.0)
        d.line([cx, cy, cx + math.cos(a) * r, cy + math.sin(a) * r * 0.82],
               fill=(255, 150, 60, 255), width=2 if k % 2 else 3)
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill="white")


def luta_perto():
    tela = palco()
    sombra(tela, 340); sombra(tela, 620)
    colar_lutador(tela, "alex_f15.png", 340, 357.7, 0.9183, 1)
    colar_lutador(tela, "mushi_f40.png", 620, 361.6, 0.95, -1)
    estrela(tela, X(505), Y(250))  # ponto de contato do soco
    hud(tela)
    tela.convert("RGB").save(OUT / "60-luta-legivel-impacto.png")


def luta_longe():
    """Camera afastada (zoom 0.90): os dois cabem sem cortar."""
    tela = palco()
    sombra(tela, 120, 68); sombra(tela, 840, 68)
    colar_lutador(tela, "darkness_f30.png", 120, 353.9 * 0.9, 1.0, 1)
    colar_lutador(tela, "batuta_f30.png", 840, 373.1 * 0.9, 1.0, -1)
    hud(tela, 1.0, 1.0, 0.1, 0.1, ("DARKNESS", "BATUTA"))
    tela.convert("RGB").save(OUT / "62-luta-longe-camera.png")


def tela_baixo():
    tela = Image.new("RGBA", (320, 240), (10, 6, 34, 255))
    d = ImageDraw.Draw(tela, "RGBA")
    for yy in range(0, 240, 12):
        t = yy / 240
        d.rectangle([0, yy, 320, yy + 13],
                    fill=(10 + int(26 * t * t), 6, 34 - int(12 * t), 255))
    d.ellipse([301 - 25, 0, 301 + 25, 50], fill=(139, 92, 246, 34))
    d.ellipse([301 - 14, 11, 301 + 14, 39], fill=(196, 164, 250, 105))
    d.line([0, 64, 320, 64], fill=(220, 38, 38), width=2)
    d.line([0, 220, 320, 220], fill=(220, 38, 38), width=1)
    faixas = Image.new("RGBA", (320, 240), (0, 0, 0, 0))
    df = ImageDraw.Draw(faixas)
    for i in range(0, 8, 2):
        df.rectangle([6, 79 + i * 14, 314, 92 + i * 14],
                     fill=(255, 255, 255, 10))
    tela.alpha_composite(faixas)
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([6, 6, 64, 64], fill=(250, 204, 21, 255))
    d.rectangle([8, 8, 62, 62], fill=(24, 10, 46, 255))
    retrato = Image.open(GFX / "darkness_f29.png").convert("RGBA")
    retrato = retrato.crop((int(retrato.width * .12), 0,
                            int(retrato.width * .88),
                            int(retrato.height * .36)))
    tela.alpha_composite(retrato.resize((50, 50), Image.NEAREST), (10, 10))
    d = ImageDraw.Draw(tela, "RGBA")
    d.text((70, 10), "DARKNESS OF THE MOON", font=fonte(15), fill="white")
    d.text((70, 30), "Of The Moon - Magia das Trevas", font=fonte(11, False),
           fill=(216, 180, 254))
    d.text((70, 46), "Skin: Trevas Profundas", font=fonte(11, False),
           fill=(250, 204, 21))
    linhas = ["A  Soco      B  Chute", "X  TREVA: orbe das trevas (30)",
              "Cima+X  Teleporte das Trevas (20)",
              "Frente+X  Garra das Trevas (20)",
              "Tras+X  Passo Sombrio invuln. (20)",
              "Baixo+X  Golpe forte (50)",
              "Y  Taunt sombrio (+energia, provoca)",
              "Aura roxa com 50+ de energia"]
    d.text((10, 66), "MOVIMENTOS DELE:", font=fonte(12), fill=(250, 204, 21))
    for i, linha in enumerate(linhas):
        cor = (216, 180, 254) if 2 <= i <= 4 else \
            (200, 180, 230) if i == 7 else (255, 255, 255)
        d.text((10, 80 + i * 14), linha, font=fonte(12, False), fill=cor)
    d.text((10, 192), "Tempos: soco 3/3/3 chute 5/4/5 esp 7/1/9",
           font=fonte(11, False), fill=(74, 222, 128))
    d.text((10, 206), "Frente frente corre, tras tras dash",
           font=fonte(11, False), fill=(200, 180, 230))
    d.text((160, 224), "By DarknessMetal7", font=fonte(11, False),
           fill=(150, 130, 185), anchor="ma")
    tela.convert("RGB").save(OUT / "61-tela-baixo-comandos.png")


if __name__ == "__main__":
    luta_perto(); luta_longe(); tela_baixo()
    print("renders 60-62 gerados em", OUT)
