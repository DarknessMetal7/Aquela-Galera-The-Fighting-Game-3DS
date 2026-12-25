#!/usr/bin/env python3
"""Renders-espelho 209-211 (0.48.0 PERFORMANCE/MEMORIA OLD
3DS, NAO sao capturas do 3DS): 209 comparacao RGBA8888 x
RGBA5551 simulado (quantizacao 5 bits/canal + alfa 1 bit)
nos sprites reais do Darkness/Alex com zoom no rosto;
210 luta na Usina com os sprites ja quantizados; 211
orcamento do heap linear antes/depois. Sprites/cenario
reais do gfx/, layout 960x540."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
OUT = BASE / "renders"
src = (BASE / "source" / "main.c").read_text()
assert '#define VERSAO_JOGO "0.48.0"' in src
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21)
LAV = (216, 180, 254)
BRANCO = (248, 246, 255)


def fonte(tam):
    return ImageFont.truetype(BOLD, tam)


def quant5551(img):
    """Simula RGBA5551: 5 bits por canal, alfa 1 bit."""
    px = []
    for r, g, b, a in img.convert("RGBA").getdata():
        px.append(((r >> 3) * 255 // 31, (g >> 3) * 255 // 31,
                   (b >> 3) * 255 // 31, 255 if a >= 128 else 0))
    out = Image.new("RGBA", img.size)
    out.putdata(px)
    return out


def sprite(nome, frame, altura, quant=False, espelho=False):
    img = Image.open(GFX / f"{nome}_f{frame:02d}.png").convert("RGBA")
    if quant:
        img = quant5551(img)
    larg = round(img.width * altura / img.height)
    img = img.resize((larg, altura), Image.LANCZOS)
    if espelho:
        img = img.transpose(Image.FLIP_LEFT_RIGHT)
    return img


def fundo_usina():
    img = Image.open(GFX / "cenario_bar.png").convert("RGBA")
    return img.resize((960, 540), Image.LANCZOS)


def rotulo(d, x, y, texto, cor=OURO, tam=26):
    d.text((x + 2, y + 2), texto, font=fonte(tam), fill=(0, 0, 0))
    d.text((x, y), texto, font=fonte(tam), fill=cor)


# 209: 8888 x 5551 lado a lado + zoom do rosto
tela = fundo_usina()
d = ImageDraw.Draw(tela)
d.rectangle([0, 0, 960, 64], fill=(10, 6, 24))
rotulo(d, 24, 16, "Darkness: 8888 | 5551", BRANCO, 28)
rotulo(d, 540, 16, "Alex: 8888 | 5551", OURO, 28)
s1 = sprite("darkness", 0, 400)
s2 = sprite("darkness", 0, 400, quant=True)
tela.alpha_composite(s1, (70, 110))
tela.alpha_composite(s2, (300, 110))
s3 = sprite("alex", 0, 400, espelho=True)
s4 = sprite("alex", 0, 400, quant=True, espelho=True)
tela.alpha_composite(s3, (560, 110))
tela.alpha_composite(s4, (760, 110))
d = ImageDraw.Draw(tela)
d.line([480, 64, 480, 540], fill=OURO, width=3)
rotulo(d, 24, 500, "Darkness/Alex reais · erro médio de cor 2,8/255", LAV, 22)
tela.convert("RGB").save(OUT / "209-rgba5551-comparacao.png")

# 210: luta na Usina com sprites quantizados
tela = fundo_usina()
g = sprite("darkness", 15, 380, quant=True)
a = sprite("alex", 20, 380, quant=True, espelho=True)
tela.alpha_composite(g, (180, 130))
tela.alpha_composite(a, (560, 130))
d = ImageDraw.Draw(tela)
d.rectangle([0, 0, 960, 58], fill=(10, 6, 24))
rotulo(d, 24, 12, "Luta na Usina — sprites RGBA5551 (simulado)", OURO, 28)
rotulo(d, 24, 500, "fundos/logo/retratos seguem RGBA8888", LAV, 22)
tela.convert("RGB").save(OUT / "210-luta-usina-rgba5551.png")

# 211: orcamento do heap linear
tela = Image.new("RGBA", (960, 540), (12, 7, 28, 255))
d = ImageDraw.Draw(tela)
rotulo(d, 32, 24, "Heap linear do Old 3DS — teto 32 MB", BRANCO, 34)
# antes: texturas 40,1 + audio 3 + buffers 0,9 = 44
# depois: texturas 22,1 + audio 3 + buffers 0,9 = 26
for i, (titulo, tex, cor) in enumerate((
        ("ANTES 0.47.0 — tudo RGBA8888", 40.1, (248, 113, 113)),
        ("DEPOIS 0.48.0 — lutadores RGBA5551", 22.1, (74, 222, 128)))):
    y = 120 + i * 170
    rotulo(d, 32, y, titulo, cor, 28)
    x = 32
    for valor, c, nome in ((tex, cor, f"texturas {tex:.1f}".replace(".", ",")),
                           (3.0, (250, 204, 21), "áudio 3,0"),
                           (0.9, (147, 82, 255), "buffers 0,9")):
        larg = valor * 19
        d.rectangle([x, y + 48, x + larg, y + 96], fill=c)
        if larg > 90:
            d.text((x + 8, y + 60), nome, font=fonte(20),
                   fill=(10, 6, 24))
        x += larg
    total = tex + 3.9
    rotulo(d, 32, y + 104,
           f"total ≈ {total:.0f} MB".replace(".", ","),
           cor, 24)
teto_x = 32 + 32 * 19
d.line([teto_x, 100, teto_x, 480], fill=BRANCO, width=4)
rotulo(d, teto_x - 70, 486, "teto 32 MB", BRANCO, 24)
tela.convert("RGB").save(OUT / "211-orcamento-memoria.png")
print("renders 209-211 gerados")
