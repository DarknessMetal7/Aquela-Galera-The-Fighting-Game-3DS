#!/usr/bin/env python3
"""Renders-espelho 269-271 (0.67.0 SUPER MULTI-HIT, NAO
sao capturas do 3DS): 269 Darkness GARRAS DO ECLIPSE
golpe 3/5 da sequencia (contador de acertos, faixa do
super); 270 super DEFENDIDO segue golpe unico (chip +
blockstun, sem sequencia); 271 golpe final do SDM do
Batuta lancando o Mushi. Sprites reais de gfx/, HUD
retrato simplificado no espelho."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"; OUT = BASE / "renders"
src = (BASE / "source/main.c").read_text()
assert '#define VERSAO_JOGO "0.67.0"' in src
assert "#define SUPER_HITS 5" in src
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21); BRANCO = (248, 246, 255)
VERMELHO = (235, 60, 60); ROXO = (139, 92, 246)
def fonte(t):
    return ImageFont.truetype(BOLD, t)
def sprite(nome, frame, altura, espelho=False):
    img = Image.open(GFX / f"{nome}_f{frame:02d}.png").convert("RGBA")
    img = img.resize((max(1, round(img.width * altura / img.height)),
                      altura), Image.LANCZOS)
    return img.transpose(Image.FLIP_LEFT_RIGHT) if espelho else img
def texto(d, x, y, s, cor=BRANCO, tam=24, ancora="la"):
    d.text((x + 2, y + 2), s, font=fonte(tam), fill=(0, 0, 0),
           anchor=ancora)
    d.text((x, y), s, font=fonte(tam), fill=cor, anchor=ancora)
def caixa(d, x, y, w, h, borda=ROXO, fundo=(12, 6, 28, 225)):
    d.rectangle([x, y, x + w, y + h], fill=fundo, outline=borda,
                width=3)
def selo(d, s):
    d.rectangle([14, 500, 14 + 11 * len(s), 530],
                fill=(0, 0, 0, 200), outline=OURO, width=2)
    texto(d, 22, 505, s, OURO, 17)
def colar(img, sp, cx, pes):
    img.alpha_composite(sp, (round(cx - sp.width / 2), pes - sp.height))
def cenario():
    base = Image.new("RGBA", (960, 540), (16, 8, 34, 255))
    d = ImageDraw.Draw(base, "RGBA")
    d.rectangle([0, 452, 960, 540], fill=(30, 16, 58, 255))
    d.line([0, 452, 960, 452], fill=ROXO, width=3)
    img = Image.open(GFX / "cenario_bar.png").convert("RGBA")
    base.alpha_composite(img.resize((960, 540), Image.LANCZOS))
    return base
def hud(d, nome_e, vida_e, nome_d, vida_d):
    # espelho simplificado do HUD (retrato Opcao A no jogo)
    for x, nome, vida, lado in ((24, nome_e, vida_e, 0),
                                (936, nome_d, vida_d, 1)):
        w = 360
        x0 = x if lado == 0 else x - w
        caixa(d, x0, 18, w, 44)
        d.rectangle([x0 + 8, 44, x0 + 8 + (w - 16) * vida, 54],
                    fill=(82, 230, 142))
        texto(d, x0 + 10 if lado == 0 else x0 + w - 10, 22, nome,
              BRANCO, 20, "la" if lado == 0 else "ra")
    texto(d, 480, 20, "60", OURO, 30, "ma")
def faixa_super(d, nome, sdm=False):
    caixa(d, 180, 392, 600, 56, VERMELHO if sdm else OURO)
    texto(d, 480, 396, "SDM · GOLPE DE DESESPERO!" if sdm else "SUPER!",
          VERMELHO if sdm else OURO, 20, "ma")
    texto(d, 480, 418, nome, BRANCO, 24, "ma")

# 269 sequencia: Darkness golpe 3/5 no Alex (Usina)
img = cenario(); d = ImageDraw.Draw(img, "RGBA")
hud(d, "DARKNESS", 0.82, "ALEX", 0.55)
colar(img, sprite("darkness", 19, 330), 380, 470)   # especial/garra
colar(img, sprite("alex", 20, 300, True), 585, 470)  # apanhando
for i in range(5):  # marcas dos golpes da sequencia
    cor = OURO if i < 3 else (90, 80, 120)
    d.ellipse([420 + i * 34, 150, 444 + i * 34, 174], fill=cor,
              outline=(0, 0, 0), width=2)
texto(d, 480, 108, "3 ACERTOS!", OURO, 34, "ma")
faixa_super(d, "GARRAS DO ECLIPSE")
selo(d, "269 espelho: super 3/5, dano total igual")
img.save(OUT / "269-super-multihit-darkness-3de5.png")

# 270 defendido: golpe unico, sem sequencia
img = cenario(); d = ImageDraw.Draw(img, "RGBA")
hud(d, "MUSHI", 0.90, "NUSCAS", 0.97)
colar(img, sprite("mushi", 19, 330), 370, 470)
colar(img, sprite("nuscas", 22, 300, True), 580, 470)  # defendendo
texto(d, 480, 108, "DEFENDIDO: golpe único", BRANCO, 30, "ma")
texto(d, 480, 148, "chip + blockstun · sem sequência",
      (216, 180, 254), 22, "ma")
faixa_super(d, "JUDÔ QUE JOGA LONGE")
selo(d, "270 espelho: super defendido não vira sequência")
img.save(OUT / "270-super-defendido-golpe-unico.png")

# 271 final SDM: Batuta lanca o Piu no golpe 5/5
img = cenario(); d = ImageDraw.Draw(img, "RGBA")
hud(d, "BATUTA", 0.22, "PIU", 0.38)
colar(img, sprite("batuta", 19, 340), 360, 470)
colar(img, sprite("piu", 24, 290, True), 640, 330)  # lancado
for i in range(5):
    d.ellipse([420 + i * 34, 150, 444 + i * 34, 174], fill=VERMELHO,
              outline=(0, 0, 0), width=2)
texto(d, 480, 108, "5 ACERTOS!", VERMELHO, 34, "ma")
faixa_super(d, "ONDA SÍSMICA GIGANTE", sdm=True)
selo(d, "271 espelho: golpe final SDM lança e derruba")
img.save(OUT / "271-super-final-sdm-batuta.png")
print("renders 269-271 gerados (espelho, nao captura)")
