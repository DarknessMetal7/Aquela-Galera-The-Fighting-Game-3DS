#!/usr/bin/env python3
"""Renders-espelho 0.20.0 (NAO e captura): Batuta no tamanho do
Mushi e menos musculoso (Guigo 2026-12-17). Geometria virtual
960x540 do main.c, sprites/cenario reais do gfx/. Espelha:
escala da ficha Batuta 1.06 (= Mushi, era 1.20) e largura do
sprite x0.88 em spriteT."""
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX, OUT = BASE / "gfx", BASE / "renders"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CHAO = 452
random.seed(20)

def altura(esc):
    return 350.0 * (1.0 + (esc - 1.0) * 0.55)

def colar(tela, nome, cx, alt, virado=1, frac=1.0, larg=1.0, flash=False):
    im = Image.open(GFX / nome).convert("RGBA")
    h = int(alt * frac); w = int(im.width * h / im.height * larg)
    im = im.resize((w, h), Image.LANCZOS)
    if virado < 0:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if flash:
        branco = Image.new("RGBA", im.size, (255, 255, 255, 255))
        branco.putalpha(im.getchannel("A"))
        im = Image.blend(im, branco, 0.45)
    x, y = int(cx - w / 2), int(CHAO - h)
    sil = Image.new("RGBA", im.size, (6, 3, 12, 255))
    sil.putalpha(im.getchannel("A"))
    for dx, dy in ((-3, 0), (3, 0), (0, -3), (0, 3)):
        tela.alpha_composite(sil, (x + dx, y + dy))
    tela.alpha_composite(im, (x, y))
    return x, y, w, h

def palco(cenario="cenario_bar.png"):
    fundo = Image.open(GFX / cenario).convert("RGBA")
    tela = fundo.resize((960, 540), Image.NEAREST)
    veil = Image.new("RGBA", (960, 540), (8, 4, 18, 90))
    tela.alpha_composite(veil)
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([0, CHAO, 960, 540], fill=(16, 9, 28, 238))
    return tela

def sombra(tela, cx, larg=76):
    camada = Image.new("RGBA", tela.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    for i in range(4, -1, -1):
        w = larg * (55 + i * 13) // 100 * 2
        d.ellipse([cx - w // 2, CHAO + 2, cx + w // 2, CHAO + 16 + i * 3],
                  fill=(2, 0, 8, 40 + i * 22))
    tela.alpha_composite(camada)

def hud(tela, esq, dir_, rotulo):
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([0, 0, 960, 70], fill=(3, 2, 12, 190))
    f = ImageFont.truetype(BOLD, 30)
    d.text((40, 16), esq, font=f, fill="white")
    d.text((920, 16), dir_, font=f, fill="white", anchor="ra")
    d.text((480, 505), rotulo, font=ImageFont.truetype(BOLD, 22),
           fill=(200, 180, 240), anchor="ma")
    d.line([0, CHAO, 960, CHAO], fill=(250, 204, 21, 160), width=2)

def elenco():
    tela = palco()
    lut = [("darkness", 1.02, 1.0, "DARKNESS"), ("batuta", 1.06, 0.88, "BATUTA"),
           ("nuscas", 1.0, 1.0, "NUSCAS"), ("piu", 0.88, 1.0, "PIU"),
           ("mushi", 1.06, 1.0, "MUSHI"), ("alex", 1.04, 1.0, "ALEX")]
    d = ImageDraw.Draw(tela, "RGBA")
    for i, (quem, esc, larg, nome) in enumerate(lut):
        cx = 82 + i * 150
        sombra(tela, cx, 62)
        colar(tela, f"{quem}_f30.png", cx, altura(esc), 1, larg=larg)
        d.text((cx, CHAO + 22), nome, font=ImageFont.truetype(BOLD, 19),
               fill="white", anchor="ma")
    hud(tela, "ELENCO", "0.20.0",
        "versao 0.20.0 - Batuta no tamanho do Mushi")
    tela.convert("RGB").save(OUT / "68-elenco-batuta-tamanho-mushi.png")
    print("68-elenco-batuta-tamanho-mushi.png")

def luta():
    # Batuta (f15 soco) x Mushi apanhando (f20), mesma altura 1.06
    tela = palco()
    cx_a, cx_d = 330, 330 + 132
    sombra(tela, cx_a); sombra(tela, cx_d)
    colar(tela, "batuta_f15.png", cx_a, altura(1.06), 1, 0.9183, larg=0.88)
    colar(tela, "mushi_f20.png", cx_d, altura(1.06), -1, 0.9375, flash=True)
    d = ImageDraw.Draw(tela, "RGBA")
    x, y = 452, 188  # punho do Batuta no peito do Mushi
    for i in range(13):
        import math
        ang = random.uniform(-0.95, 0.72); dist = random.uniform(14, 48)
        px = x + math.cos(ang) * dist; py = y + math.sin(ang) * dist
        d.line([px, py, px + 14, py + 5], fill=(250, 204, 21, 230), width=4)
    d.polygon([(x + 33, y), (x + 5, y - 9), (x - 20, y), (x + 5, y + 9)],
              fill=(255, 255, 255, 250))
    hud(tela, "BATUTA", "MUSHI",
        "versao 0.20.0 - Batuta novo tamanho, impacto no contato")
    tela.convert("RGB").save(OUT / "69-luta-batuta-mushi.png")
    print("69-luta-batuta-mushi.png")

if __name__ == "__main__":
    elenco(); luta()
