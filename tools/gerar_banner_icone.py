#!/usr/bin/env python3
# Banner 256x128 + icone 48x48 do 3DS (0.12.0) a partir da
# foto do menu opcao 1 aprovada pelo Guigo (titulo Aquela
# Galera, lua roxa, chamas roxo/vermelho). "By
# DarknessMetal7" em UnifrakturCook-Bold, preto com contorno
# roxo, menor que o titulo. banner.wav nao muda (stereo).
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
RAIZ = Path(__file__).resolve().parent.parent
SRC = (RAIZ.parent / "opcoes" / "aquela-galera" /
       "media-generation-op-o-1-tela-t-tulo-menu-jogo-l-0-"
       "73296d01-a238-4dce-ad04-3a6b9420a5cc.webp")
FONTE = Path.home() / "workspace" / "fonts" / "UnifrakturCook-Bold.ttf"
im = Image.open(SRC).convert("RGB")

# banner: recorte 2:1 do titulo+lua+chamas; faixa roxa embaixo
# (cobre o menu da foto) com o autor em gotica
b = im.crop((100, 0, 1500, 700)).resize((256, 128), Image.LANCZOS)
b = ImageEnhance.Contrast(ImageEnhance.Color(b).enhance(1.08)).enhance(1.05)
d = ImageDraw.Draw(b, "RGBA")
for y in range(98, 128):
    t = (y - 98) / 30
    d.line([(0, y), (256, y)],
           fill=(int(52 - 30 * t), int(20 - 12 * t), int(88 - 44 * t), 255))
d.line([(0, 98), (256, 98)], fill=(220, 38, 38, 255), width=1)
f = ImageFont.truetype(str(FONTE), 18)
txt = "By DarknessMetal7"
bb = d.textbbox((0, 0), txt, font=f)
x = (256 - (bb[2] - bb[0])) / 2 - bb[0]
y = 102 - bb[1]
for dx in (-1, 0, 1):
    for dy in (-1, 0, 1):
        if dx or dy:
            d.text((x + dx, y + dy), txt, font=f, fill=(205, 140, 255))
d.text((x, y), txt, font=f, fill=(0, 0, 0))
b.save(RAIZ / "banner.png")

# icone: titulo inteiro da foto sobre fundo de chamas escurecido
bg = im.crop((850, 250, 1450, 850)).resize((48, 48), Image.LANCZOS)
bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(1.0))).enhance(0.5)
t = im.crop((170, 35, 1340, 565)).resize((48, 22), Image.LANCZOS)
bg.paste(ImageEnhance.Contrast(t).enhance(1.1), (0, 13))
d = ImageDraw.Draw(bg)
d.line([(0, 47), (48, 47)], fill=(220, 38, 38))
d.line([(0, 0), (48, 0)], fill=(139, 92, 246))
bg.save(RAIZ / "icon.png")
print("banner.png 256x128 + icon.png 48x48 gerados da opcao 1")
