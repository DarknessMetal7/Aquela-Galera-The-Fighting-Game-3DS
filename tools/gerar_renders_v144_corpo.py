#!/usr/bin/env python3
"""Renders-espelho 482-484 da 0.144.0 (desenho novo
de andar/pular/apanhar/cair dos seis): frames reais
dos slots trocados, sobre fundo de palco desenhado.
Espelho, NAO captura do 3DS. Guardados sem
apresentar (Regra 3 imagens/3h e sono do Guigo)."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
SEIS = ["darkness", "batuta", "nuscas",
        "alex", "piu", "mushi"]
NOMES = {"darkness": "Darkness", "batuta": "Batuta",
         "nuscas": "Nuscas", "alex": "Alex",
         "piu": "Piu", "mushi": "Mushi"}


def fonte(tam):
    caminho = ("/usr/share/fonts/truetype/dejavu/"
               "DejaVuSans-Bold.ttf")
    if Path(caminho).exists():
        return ImageFont.truetype(caminho, tam)
    return ImageFont.load_default()


def palco(w, h):
    img = Image.new("RGBA", (w, h), (24, 16, 38, 255))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / h
        d.line([(0, y), (w, y)],
               fill=(int(24 + 30 * t), int(16 + 10 * t),
                     int(38 + 26 * t), 255))
    chao = h - 70
    d.rectangle([0, chao, w, h], fill=(38, 26, 52, 255))
    d.line([(0, chao), (w, chao)],
           fill=(220, 90, 60, 255), width=3)
    d.ellipse([w - 170, 22, w - 70, 122],
              fill=(226, 214, 240, 255))  # lua
    return img, chao


def desenhar(img, chao, cx, personagem, slot,
             altura=300, virado=False):
    spr = Image.open(
        BASE / f"gfx/{personagem}_f{slot:02d}.png")
    if virado:
        spr = spr.transpose(Image.FLIP_LEFT_RIGHT)
    h = altura
    w = int(spr.width * h / spr.height)
    spr = spr.resize((w, h), Image.LANCZOS)
    img.alpha_composite(spr, (int(cx - w / 2), chao - h))


def faixa(titulo, itens, arquivo):
    img, chao = palco(1440, 540)
    d = ImageDraw.Draw(img)
    d.text((24, 18), titulo, font=fonte(30),
           fill=(240, 230, 255, 255))
    n = len(itens)
    for k, (personagem, slot, rotulo) in enumerate(itens):
        cx = 1440 * (k + 0.5) / n
        desenhar(img, chao, cx, personagem, slot)
        d.text((cx - 62, chao + 16), rotulo,
               font=fonte(19), fill=(254, 200, 160, 255))
    img.convert("RGB").save(BASE / "renders" / arquivo)
    print(arquivo)


if __name__ == "__main__":
    # 482: os seis andando (passada q1) + altura igual
    faixa("0.144.0 andar novo - os seis",
          [(c, 3, NOMES[c]) for c in SEIS],
          "482-corpo-andar-seis.png")
    # 483: Darkness pular/apanhar na sequencia
    faixa("0.144.0 Darkness - pular e apanhar",
          [("darkness", 36, "subindo"),
           ("darkness", 12, "apice"),
           ("darkness", 11, "descendo"),
           ("darkness", 40, "impacto"),
           ("darkness", 20, "fundo"),
           ("darkness", 21, "recuperando")],
          "483-corpo-darkness-pular-apanhar.png")
    # 484: cair no chao e levantar (espelhados ok)
    faixa("0.144.0 cair e levantar - Batuta, Alex, Piu",
          [("batuta", 24, "Batuta caindo"),
           ("batuta", 25, "Batuta no chao"),
           ("batuta", 26, "Batuta levantando"),
           ("alex", 43, "Alex impacto"),
           ("alex", 25, "Alex no chao"),
           ("piu", 26, "Piu levantando")],
          "484-corpo-cair-levantar.png")
