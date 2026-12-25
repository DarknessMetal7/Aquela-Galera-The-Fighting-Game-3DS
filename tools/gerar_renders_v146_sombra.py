#!/usr/bin/env python3
"""Renders-espelho 488-490 da 0.146.0 (SOMBRA
bloqueado ate zerar / liberada / chefao final):
sprites reais dos seis + silhueta procedural do
Sombra desenhada como no codigo (olhos vermelhos,
aura roxa), textos pt-BR das telas novas.
Espelho, NAO captura do 3DS. Guardados sem
apresentar (Regra 3 imagens/3h)."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
SEIS = ["darkness", "batuta", "nuscas",
        "piu", "mushi", "alex"]
NOMES = ["DARKNESS", "BATUTA", "NUSCAS",
         "PIU", "MUSHI", "ALEX"]


def fonte(tam):
    caminho = ("/usr/share/fonts/truetype/dejavu/"
               "DejaVuSans-Bold.ttf")
    if Path(caminho).exists():
        return ImageFont.truetype(caminho, tam)
    return ImageFont.load_default()


def palco(w=1440, h=540):
    img = Image.new("RGBA", (w, h), (16, 8, 30, 255))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / h
        d.line([(0, y), (w, y)],
               fill=(int(16 + 26 * t), int(8 + 8 * t),
                     int(30 + 30 * t), 255))
    chao = h - 80
    d.rectangle([0, chao, w, h], fill=(34, 22, 50, 255))
    d.line([(0, chao), (w, chao)],
           fill=(220, 90, 60, 255), width=3)
    d.ellipse([w - 180, 24, w - 80, 124],
              fill=(226, 214, 240, 255))  # lua
    return img, chao


def sprite(img, chao, cx, personagem, altura=280,
           virado=False, slot=0):
    spr = Image.open(
        BASE / f"gfx/{personagem}_f{slot:02d}.png")
    if virado:
        spr = spr.transpose(Image.FLIP_LEFT_RIGHT)
    w = int(spr.width * altura / spr.height)
    spr = spr.resize((w, altura), Image.LANCZOS)
    img.alpha_composite(spr, (int(cx - w / 2),
                              chao - altura))


def sombra(d, cx, chao, altura=300, alfa=255):
    """forma padrao procedural, como sombraChefaoM"""
    larg = altura * 0.42
    d.ellipse([cx - larg * 0.72, chao - altura * 1.04,
               cx + larg * 0.72, chao + 6],
              fill=(96, 32, 150, 70))  # aura roxa
    d.ellipse([cx - larg / 2, chao - altura * 0.82,
               cx + larg / 2, chao],
              fill=(6, 2, 12, alfa))  # corpo
    d.ellipse([cx - larg * 0.30, chao - altura,
               cx + larg * 0.30, chao - altura * 0.68],
              fill=(6, 2, 12, alfa))  # cabeca
    ey = chao - altura * 0.86
    for sgn in (-1, 1):  # olhos vermelhos
        ex = cx + sgn * larg * 0.14
        d.ellipse([ex - 9, ey - 5, ex + 9, ey + 5],
                  fill=(235, 60, 60, alfa))
        d.line([(ex - sgn * 14, ey - 9),
                (ex + sgn * 12, ey + 3)],
               fill=(255, 70, 70, alfa), width=4)


def cadeado(d, cx, cy, esc=2.2):
    ouro = (250, 204, 21, 255)
    d.line([(cx - 9 * esc, cy - 2 * esc),
            (cx - 9 * esc, cy - 13 * esc)], fill=ouro,
           width=int(3 * esc))
    d.line([(cx - 9 * esc, cy - 13 * esc),
            (cx + 9 * esc, cy - 13 * esc)], fill=ouro,
           width=int(3 * esc))
    d.line([(cx + 9 * esc, cy - 13 * esc),
            (cx + 9 * esc, cy - 2 * esc)], fill=ouro,
           width=int(3 * esc))
    d.rectangle([cx - 13 * esc, cy - 3 * esc,
                 cx + 13 * esc, cy + 17 * esc], fill=ouro)
    d.ellipse([cx - 4 * esc, cy + 2 * esc,
               cx + 4 * esc, cy + 10 * esc],
              fill=(30, 16, 8, 255))


def centro(d, texto, cx, y, tam, cor):
    f = fonte(tam)
    w = d.textlength(texto, font=f)
    d.text((cx - w / 2, y), texto, font=f, fill=cor)


def salvar(img, arquivo):
    img.convert("RGB").save(BASE / "renders" / arquivo)
    print(arquivo)


if __name__ == "__main__":
    # 488: selecao com Sombra bloqueado (cadeado)
    img, chao = palco()
    d = ImageDraw.Draw(img, "RGBA")
    centro(d, "0.146.0 SELEÇÃO — SOMBRA BLOQUEADO",
           720, 26, 34, (240, 230, 255, 255))
    for k, c in enumerate(SEIS):
        cx = 130 + k * 165
        sprite(img, chao, cx, c, altura=250)
        centro(d, NOMES[k], cx, chao + 14, 20,
               (254, 200, 160, 255))
    cx = 130 + 6 * 165
    sombra(d, cx, chao, altura=270)
    cadeado(d, cx, chao - 150)
    centro(d, "SOMBRA", cx, chao + 14, 20,
           (255, 170, 170, 255))
    centro(d, "BLOQUEADO · zere o Arcade pra liberar",
           720, chao + 44, 24, (255, 170, 170, 255))
    salvar(img, "488-sombra-bloqueado-selecao.png")

    # 489: primeira zerada libera
    img, chao = palco()
    d = ImageDraw.Draw(img, "RGBA")
    centro(d, "VOCÊ VENCEU!", 720, 30, 46,
           (250, 204, 21, 255))
    for k, c in enumerate(SEIS):
        cx = 150 + k * 140 if k < 3 else 870 + (k - 3) * 140
        sprite(img, chao, cx, c, altura=240,
               virado=cx > 720)
    sombra(d, 720, chao, altura=330)
    centro(d, "SOMBRA LIBERADA!", 720, 96, 40,
           (250, 204, 21, 255))
    centro(d, "Agora ele é jogável em todos os modos.",
           720, chao + 18, 26, (255, 255, 255, 255))
    centro(d, "Zeradas do Arcade: 1", 720, chao + 50, 22,
           (216, 180, 254, 255))
    salvar(img, "489-sombra-liberada-zerou.png")

    # 490: Darkness penultimo -> Sombra chefao final
    img, chao = palco()
    d = ImageDraw.Draw(img, "RGBA")
    centro(d, "CHEFÃO FINAL", 720, 30, 42,
           (235, 60, 60, 255))
    sprite(img, chao, 380, "darkness", altura=320)
    sombra(d, 1040, chao, altura=340)
    centro(d, "DARKNESS (penúltimo)", 380, chao + 16, 24,
           (250, 204, 21, 255))
    centro(d, "SOMBRA", 1040, chao + 16, 30,
           (255, 255, 255, 255))
    centro(d, "SOMBRA COPIA: DARKNESS!", 720, 110, 28,
           (216, 180, 254, 255))
    salvar(img, "490-sombra-chefao-final.png")
