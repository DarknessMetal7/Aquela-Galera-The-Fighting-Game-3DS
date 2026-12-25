#!/usr/bin/env python3
"""Renders-espelho 0.18.0: arte fiel grande de volta (208px),
garra das trevas do Darkness (nao bola roxa) e Batuta escala
1.20 com pes no chao. Geometria virtual 960x540 do main.c,
sprites/cenario reais do gfx/ (cenario pixel mantido).
Nao e captura do 3DS."""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX, OUT = BASE / "gfx", BASE / "renders"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CHAO = 452

def altura(esc):  # alturaLutador() do main.c
    return 350.0 * (1.0 + (esc - 1.0) * 0.55)

def colar(tela, nome, cx, alt, virado=1, frac=1.0):
    im = Image.open(GFX / nome).convert("RGBA")
    h = int(alt * frac); w = int(im.width * h / im.height)
    im = im.resize((w, h), Image.LANCZOS)
    if virado < 0:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    x, y = int(cx - w / 2), int(CHAO - h)
    sil = Image.new("RGBA", im.size, (6, 3, 12, 255))
    sil.putalpha(im.getchannel("A"))
    for dx, dy in ((-3, 0), (3, 0), (0, -3), (0, 3)):
        tela.alpha_composite(sil, (x + dx, y + dy))
    tela.alpha_composite(im, (x, y))
    return x, y, w, h

def palco():
    fundo = Image.open(GFX / "cenario_bar.png").convert("RGBA")
    tela = fundo.resize((960, 540), Image.NEAREST)  # pixel mantido
    tela.alpha_composite(Image.new("RGBA", (960, 540), (4, 2, 12, 92)))
    return tela

def garra(tela, px, py, dirp=1, frame=10):
    """Replica o desenho quem==0 do main.c (0.18.0)."""
    d = ImageDraw.Draw(tela, "RGBA")
    trem = math.sin(frame * 0.9) * 5; trem2 = math.sin(frame * 1.3 + 1.7) * 7
    d.polygon([(px-dirp*18, py-20), (px-dirp*96, py-34+trem),
               (px-dirp*30, py-2)], fill=(88, 28, 135, 150))
    d.polygon([(px-dirp*22, py+2), (px-dirp*112, py+6+trem2),
               (px-dirp*28, py+18)], fill=(58, 16, 96, 170))
    d.polygon([(px-dirp*16, py+16), (px-dirp*88, py+38-trem),
               (px-dirp*26, py+4)], fill=(88, 28, 135, 130))
    corpo = [(-72,0),(-32,-23),(34,-18),(58,0),(34,18),(-32,23)]
    d.polygon([(px+dirp*x, py+y) for x, y in corpo],
              fill=(24, 8, 44, 240))
    chama = [(-48,0),(-16,-13),(30,-10),(46,0),(30,10),(-16,13)]
    d.polygon([(px+dirp*x, py+y) for x, y in chama],
              fill=(88, 28, 165, 255))
    d.polygon([(px-dirp*28, py), (px+dirp*2, py-6),
               (px+dirp*30, py), (px+dirp*2, py+6)],
              fill=(216, 180, 254, 255))
    for g in (-1, 0, 1):
        gy = py + g * 22; alc = 78 - (18 if g else 0)
        d.polygon([(px+dirp*36, gy-11),
                   (px+dirp*(36+alc), gy-g*14+trem*0.4),
                   (px+dirp*42, gy+9)], fill=(18, 6, 34, 255))
        d.polygon([(px+dirp*42, gy-5),
                   (px+dirp*(32+alc), gy-g*14+trem*0.4),
                   (px+dirp*46, gy+4)], fill=(139, 92, 246, 255))
    for e in range(5):
        ex = px - dirp * (52 + e * 16)
        ey = py + math.sin(frame * 0.7 + e * 2.1) * 16
        r = 3.5 - e * 0.4
        d.ellipse([ex-r, ey-r, ex+r, ey+r],
                  fill=(168, 85, 247, 150 - e * 24))

def luta():
    tela = palco(); d = ImageDraw.Draw(tela, "RGBA")
    for cx in (250, 730):  # sombra de contato
        d.ellipse([cx-95, CHAO-10, cx+95, CHAO+16], fill=(0, 0, 0, 130))
    colar(tela, "darkness_f19.png", 250, altura(1.02), 1, 0.9712)
    colar(tela, "batuta_f30.png", 730, altura(1.20), -1)
    garra(tela, 470, 452 - 52 * 2.25)  # py do projetil (y=52)
    d.line([0, CHAO, 960, CHAO], fill=(250, 204, 21, 160), width=2)
    d.rectangle([0, 0, 960, 70], fill=(3, 2, 12, 190))
    f = ImageFont.truetype(BOLD, 30)
    d.text((40, 16), "DARKNESS", font=f, fill="white")
    d.text((920, 16), "BATUTA", font=f, fill="white", anchor="ra")
    d.text((480, 505), "versao 0.18.0 - arte fiel + garra das trevas",
           font=ImageFont.truetype(BOLD, 22), fill=(200, 180, 240),
           anchor="ma")
    tela.convert("RGB").save(OUT / "63-luta-arte-fiel-garra.png")
    print("63-luta-arte-fiel-garra.png batuta alt", altura(1.20))

def elenco():
    tela = palco(); d = ImageDraw.Draw(tela, "RGBA")
    lut = [("darkness", 1.02, "DARKNESS"), ("batuta", 1.20, "BATUTA 1.20"),
           ("nuscas", 1.0, "NUSCAS"), ("piu", 0.88, "PIU"),
           ("mushi", 1.06, "MUSHI"), ("alex", 1.04, "ALEX")]
    for i, (quem, esc, nome) in enumerate(lut):
        cx = 95 + i * 155
        d.ellipse([cx-70, CHAO-8, cx+70, CHAO+14], fill=(0, 0, 0, 130))
        colar(tela, f"{quem}_f30.png", cx, altura(esc), 1)
        d.text((cx, CHAO + 22), nome,
               font=ImageFont.truetype(BOLD, 19), fill="white",
               anchor="ma")
    # referencia: topo do Batuta na escala antiga 1.12
    y_antigo = CHAO - altura(1.12)
    d.line([170, y_antigo, 330, y_antigo], fill=(248, 113, 113), width=3)
    d.text((250, y_antigo - 30), "topo antigo 1.12",
           font=ImageFont.truetype(BOLD, 18), fill=(248, 113, 113),
           anchor="ma")
    d.line([0, CHAO, 960, CHAO], fill=(250, 204, 21, 160), width=2)
    tela.convert("RGB").save(OUT / "64-elenco-fiel-batuta-maior.png")
    print("64-elenco-fiel-batuta-maior.png")

if __name__ == "__main__":
    luta(); elenco()
