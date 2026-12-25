#!/usr/bin/env python3
"""Renders-espelho 494-496 da 0.151.0 (TRANSICOES
QUADRO A QUADRO): sprites reais novos f159-f168
dos seis + f169-f178 do Sombra nas sequencias de
transicao. Espelho, NAO captura do 3DS.
Guardados sem apresentar (Regra 3 imagens/3h)."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent


def fonte(tam):
    caminho = ("/usr/share/fonts/truetype/dejavu/"
               "DejaVuSans-Bold.ttf")
    if Path(caminho).exists():
        return ImageFont.truetype(caminho, tam)
    return ImageFont.load_default()


def palco(w=1600, h=620):
    img = Image.new("RGBA", (w, h), (16, 8, 30, 255))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / h
        d.line([(0, y), (w, y)],
               fill=(int(16 + 26 * t), int(8 + 8 * t),
                     int(30 + 30 * t), 255))
    chao = h - 90
    d.rectangle([0, chao, w, h], fill=(34, 22, 50, 255))
    d.line([(0, chao), (w, chao)],
           fill=(220, 90, 60, 255), width=3)
    d.ellipse([w - 170, 24, w - 80, 114],
              fill=(226, 214, 240, 255))
    return img, chao


def sprite(img, chao, cx, personagem, slot, altura=300):
    spr = Image.open(BASE / f"gfx/{personagem}_f{slot}.png")
    w = int(spr.width * altura / spr.height)
    spr = spr.resize((w, altura), Image.LANCZOS)
    img.alpha_composite(spr, (int(cx - w / 2),
                              chao - altura))


def titulo(img, texto):
    d = ImageDraw.Draw(img)
    d.text((30, 22), texto, font=fonte(34),
           fill=(255, 238, 238, 255))


# 494: seis nas transicoes novas (agachar/bloquear)
img, chao = palco()
titulo(img, "0.151.0 TRANSIÇÕES NOVAS — AGACHAR/BLOQUEAR")
for i, lut in enumerate(
        ["darkness", "batuta", "nuscas", "piu", "mushi", "alex"]):
    sprite(img, chao, 150 + i * 260, lut,
           160 if i % 2 == 0 else 163)
img.convert("RGB").save(
    BASE / "renders/494-transicoes-seis-agachar-bloquear.png")

# 495: Darkness correr/pular/apanhar/cair/levantar
img, chao = palco()
titulo(img, "DARKNESS — CORRER RETORNO / PULO / APANHAR / CAIR")
for i, slot in enumerate([159, 164, 165, 166, 167, 168]):
    sprite(img, chao, 150 + i * 260, "darkness", slot)
img.convert("RGB").save(
    BASE / "renders/495-transicoes-darkness-corpo.png")

# 496: Sombra transicoes (esquiva/virar/bloquear)
img, chao = palco()
titulo(img, "SOMBRA — TRANSIÇÕES NOVAS F169-F178")
for i, slot in enumerate([169, 171, 173, 175, 177, 178]):
    sprite(img, chao, 150 + i * 260, "sombra", slot)
img.convert("RGB").save(
    BASE / "renders/496-transicoes-sombra.png")
print("renders 494-496 guardados")
