#!/usr/bin/env python3
"""Renders-espelho 434-436 da 0.128.0 (corpo do
Darkness na direcao D): poses reais f00-f59 antes
(backup) e depois da harmonizacao de paleta, com
o quadro D f60 de referencia. Espelho, NAO
captura do 3DS. Guardados sem apresentar (regra
3 imagens/3h)."""
import io
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
BACKUP = zipfile.ZipFile(
    BASE / "tools/sprites-darkness-antes-v128-corpo-d.zip")


def fonte(tam):
    caminho = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    if Path(caminho).exists():
        return ImageFont.truetype(caminho, tam)
    return ImageFont.load_default()


def sprite_antes(f):
    return Image.open(io.BytesIO(
        BACKUP.read(f"gfx/darkness_f{f:02d}.png"))).convert("RGBA")


def sprite_depois(f):
    return Image.open(
        BASE / f"gfx/darkness_f{f:02d}.png").convert("RGBA")


def folha(nome, titulo, frames):
    cel_w, cel_h = 300, 300
    img = Image.new("RGBA",
                    (cel_w * len(frames), cel_h * 2 + 90),
                    (24, 16, 38, 255))
    d = ImageDraw.Draw(img)
    d.text((16, 12), titulo, font=fonte(26),
           fill=(240, 230, 255, 255))
    d.text((16, 48), "antes (neon) em cima / depois (paleta D) "
           "embaixo - espelho, nao captura do 3DS",
           font=fonte(17), fill=(190, 170, 220, 255))
    for linha, pegar in enumerate((sprite_antes, sprite_depois)):
        for col, (f, rotulo) in enumerate(frames):
            sp = pegar(f)
            escala = min((cel_w - 30) / sp.width,
                         (cel_h - 50) / sp.height)
            novo = sp.resize(
                (max(1, int(sp.width * escala)),
                 max(1, int(sp.height * escala))),
                Image.NEAREST)
            x = col * cel_w + (cel_w - novo.width) // 2
            y = 90 + linha * cel_h + (cel_h - 40 - novo.height)
            d.rectangle([col * cel_w + 6, 90 + linha * cel_h + 6,
                         (col + 1) * cel_w - 6,
                         90 + (linha + 1) * cel_h - 6],
                        outline=(110, 70, 160, 255), width=2)
            img.alpha_composite(novo, (x, y))
            d.text((col * cel_w + 14,
                    90 + (linha + 1) * cel_h - 34),
                   rotulo, font=fonte(17),
                   fill=(240, 230, 255, 255))
    destino = BASE / "renders" / nome
    img.convert("RGB").save(destino)
    print(destino.name, img.size)


folha("434-darkness-corpo-d-movimento.png",
      "0.128.0 Darkness corpo na direcao D - movimento",
      [(4, "f04 passo"), (8, "f08 corrida"),
       (12, "f12 pulo"), (60, "f60 D referencia")])
folha("435-darkness-corpo-d-reacao.png",
      "0.128.0 Darkness corpo na direcao D - reacao",
      [(21, "f21 apanhar"), (24, "f24 cair"),
       (14, "f14 guarda"), (60, "f60 D referencia")])
folha("436-darkness-corpo-d-garra-super.png",
      "0.128.0 Darkness corpo na direcao D - garra e super",
      [(15, "f15 garra"), (37, "f37 super"),
       (39, "f39 super"), (64, "f64 D garra")])
