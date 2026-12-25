#!/usr/bin/env python3
# Renders 0.13.0 (3DS): fonte/cores do nome unificadas com a
# logo Opcao 1 aprovada. Titulo/menu/intro ao luar espelham as
# mesmas coordenadas 960x540 do Mobile (menu igual ao celular,
# so o controle muda), reduzidos pra tela de cima 400x240.
# Banner/icone aprovados separados, sem alteracao.
# Espelho do motor com logo/sprites reais, nao captura.
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
REN = RAIZ / "renders"
MOB = RAIZ.parent / "mobile" / "renders"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

for origem, destino in [
        ("58-titulo-logo-opcao1.png", "53-titulo-logo-opcao1.png"),
        ("59-menu-logo-opcao1.png", "54-menu-logo-opcao1.png"),
        ("60-intro-luar-logo-opcao1.png", "55-intro-luar-logo-opcao1.png")]:
    im = Image.open(MOB / origem).convert("RGB")
    # textos do 3DS (controle diferente): APERTE START/versao
    d = ImageDraw.Draw(im)
    if "titulo" in destino:
        d.rectangle([300, 392, 660, 444], fill=(109, 40, 217))
        d.rectangle([330, 392, 630, 398], fill=(250, 204, 21))
        d.text((480, 404), "APERTE START", anchor="ma",
               font=ImageFont.truetype(FB, 34), fill=(255, 255, 255))
        d.rectangle([28, 12, 150, 42], fill=(10, 6, 26))
        d.text((36, 16), "versao 0.13.0", font=ImageFont.truetype(FR, 15),
               fill=(200, 180, 230))
    if "menu" in destino:
        d.rectangle([40, 514, 340, 540], fill=(10, 6, 26))
        d.text((52, 518), "versao 0.13.0 - D-pad escolhe, A confirma",
               font=ImageFont.truetype(FR, 14), fill=(200, 180, 230))
    if "intro" in destino:
        d.rectangle([230, 462, 730, 514], fill=(109, 40, 217))
        d.rectangle([280, 462, 680, 468], fill=(250, 204, 21))
        d.text((480, 474), "APERTE START", anchor="ma",
               font=ImageFont.truetype(FB, 33), fill=(255, 255, 255))
        d.rectangle([360, 8, 600, 36], fill=(10, 6, 26))
        d.text((480, 12), "botao pula a abertura", anchor="ma",
               font=ImageFont.truetype(FR, 14), fill=(200, 180, 230))
    im.resize((400, 240), Image.LANCZOS).save(REN / destino)
    print(destino)

# Banner 256x128 + icone 48x48 separados (aprovados, inalterados)
folha = Image.new("RGB", (800, 720), (14, 8, 28))
d = ImageDraw.Draw(folha)
d.text((24, 24), "BANNER 256x128 + ICONE 48x48 — OPCAO 1",
       font=ImageFont.truetype(FB, 22), fill=(255, 255, 255))
banner = Image.open(RAIZ / "banner.png").convert("RGB")
folha.paste(banner.resize((512, 256), Image.NEAREST), (24, 70))
d.text((24, 336), "banner.png (HOME) — By DarknessMetal7 gotica preto/roxo",
       font=ImageFont.truetype(FR, 18), fill=(216, 180, 254))
icone = Image.open(RAIZ / "icon.png").convert("RGB")
folha.paste(icone.resize((192, 192), Image.NEAREST), (584, 70))
folha.paste(icone, (584, 282))
d.text((584, 336), "icon.png 48x48", font=ImageFont.truetype(FR, 18),
       fill=(216, 180, 254))
logo = Image.open(RAIZ / "gfx/logo.png").convert("RGBA")
lg = logo.resize((512, int(512 * logo.height / logo.width)), Image.LANCZOS)
folha.paste(lg, (24, 380), lg)
d.text((24, 380 + lg.height + 8), "gfx/logo.png 512x225 (titulo/intro/menu)",
       font=ImageFont.truetype(FR, 18), fill=(216, 180, 254))
folha.save(REN / "56-banner-icone-logo-opcao1.png")
print("56-banner-icone-logo-opcao1.png")
