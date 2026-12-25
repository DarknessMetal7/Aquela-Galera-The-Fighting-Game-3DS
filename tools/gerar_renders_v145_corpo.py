#!/usr/bin/env python3
"""Renders-espelho 485-487 da 0.145.0 (desenho novo
do restante do corpo: correr/agachar/bloquear/
guarda-virar dos seis): frames reais dos slots
trocados, sobre fundo de palco desenhado.
Espelho, NAO captura do 3DS. Guardados sem
apresentar (Regra 3 imagens/3h)."""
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
             altura=265, virado=False):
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
    # 485: os seis correndo (passada estendida q3)
    faixa("0.145.0 correr novo - os seis",
          [(c, 35, NOMES[c]) for c in SEIS],
          "485-corpo-correr-seis.png")
    # 486: Darkness agachar/bloquear/guarda-virar
    faixa("0.145.0 Darkness - agachar, bloquear, virar",
          [("darkness", 56, "descendo"),
           ("darkness", 23, "agachado"),
           ("darkness", 53, "levantando guarda"),
           ("darkness", 22, "bloqueando"),
           ("darkness", 0, "guarda"),
           ("darkness", 2, "virando")],
          "486-corpo-darkness-agachar-bloquear.png")
    # 487: tonto/guarda dos outros + esquiva (f42)
    faixa("0.145.0 tonto e guarda - Batuta, Nuscas, Alex, Piu, Mushi",
          [("batuta", 59, "Batuta tonto"),
           ("nuscas", 59, "Nuscas tonto"),
           ("alex", 42, "Alex esquiva"),
           ("piu", 59, "Piu tonto"),
           ("mushi", 59, "Mushi tonto"),
           ("mushi", 0, "Mushi guarda")],
          "487-corpo-tonto-guarda.png")
