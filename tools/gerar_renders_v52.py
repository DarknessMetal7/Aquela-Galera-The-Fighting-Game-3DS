#!/usr/bin/env python3
"""Renders-espelho 221-223 (0.52.0 CONTROLES, NAO sao
capturas do 3DS): 221 OPCOES pagina 2 CONTROLES;
222 luta com L=EMPURRAO/R=MAX + tela de baixo dinamica;
223 troca de botoes (permutacao) + save RFPT3.
Sprites reais do gfx/, layout 960x540."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
OUT = BASE / "renders"
src = (BASE / "source/main.c").read_text()
assert '#define VERSAO_JOGO "0.52.0"' in src

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21)
LAV = (216, 180, 254)
BRANCO = (248, 246, 255)
VERDE = (62, 205, 105)
VERM = (248, 113, 113)
LARANJA = (255, 150, 60)


def fonte(tam):
    return ImageFont.truetype(BOLD, tam)


def sprite(nome, frame, altura, espelho=False):
    img = Image.open(GFX / f"{nome}_f{frame:02d}.png").convert("RGBA")
    larg = round(img.width * altura / img.height)
    img = img.resize((larg, altura), Image.LANCZOS)
    if espelho:
        img = img.transpose(Image.FLIP_LEFT_RIGHT)
    return img


def tela_base():
    img = Image.open(GFX / "cenario_bar.png").convert("RGBA")
    img = img.resize((960, 540), Image.LANCZOS)
    img.alpha_composite(Image.new("RGBA", (960, 540),
                                  (8, 4, 22, 150)))
    return img


def texto(d, x, y, s, cor=BRANCO, tam=24, ancora="la"):
    d.text((x + 2, y + 2), s, font=fonte(tam), fill=(0, 0, 0),
           anchor=ancora)
    d.text((x, y), s, font=fonte(tam), fill=cor, anchor=ancora)


def caixa(d, x, y, w, h, borda=(139, 92, 246)):
    d.rectangle([x, y, x + w, y + h], fill=(12, 6, 28, 228),
                outline=borda, width=3)


def selo(d, s):
    d.rectangle([14, 506, 14 + 8 * len(s), 534],
                fill=(0, 0, 0, 190), outline=OURO, width=2)
    texto(d, 22, 512, s, OURO, 17)


# 221 OPCOES pagina 2
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
caixa(d, 150, 24, 660, 492)
texto(d, 480, 46, "OPÇÕES", BRANCO, 44, "ma")
texto(d, 480, 96, "CONTROLES · 2/2", LAV, 20, "ma")
linhas = [("Soco / garra", "A"), ("Chute", "B"),
          ("Especial", "X"), ("Provocação", "Y"),
          ("Empurrão CD", "L"), ("Modo MAX", "R"),
          ("Circle Pad", "Normal"),
          ("Restaurar padrão", "Aperte A")]
for i, (rot, val) in enumerate(linhas):
    y = 132 + i * 40
    if i == 4:
        d.rectangle([182, y - 22, 592, y + 18],
                    fill=(88, 36, 150, 200), outline=OURO, width=2)
    texto(d, 250, y - 13, rot, BRANCO if i == 4 else (226, 216, 248),
          25)
    caixa(d, 600, y - 20, 200, 40, OURO if i == 4 else (139, 92, 246))
    if i == 4:
        texto(d, 618, y - 13, "<", OURO, 25, "ma")
        texto(d, 782, y - 13, ">", OURO, 25, "ma")
    texto(d, 700, y - 13, val, OURO, 25, "ma")
texto(d, 480, 438,
      "atalho do A+B: derruba e joga longe · salvo no SD",
      (255, 238, 238), 17, "ma")
caixa(d, 380, 456, 200, 48)
texto(d, 480, 466, "VOLTAR (B)", BRANCO, 26, "ma")
selo(d, "ESPELHO 221 · OPÇÕES CONTROLES (L/R troca página)")
img.convert("RGB").save(OUT / "221-opcoes-controles.png")

# 222 luta: L empurrao, R max, baixo dinamico
img = Image.open(GFX / "cenario_bar.png").convert("RGBA")
img = img.resize((960, 540), Image.LANCZOS)
d = ImageDraw.Draw(img, "RGBA")
# HUD simples
d.rectangle([24, 18, 420, 34], fill=(20, 10, 38), outline=OURO,
            width=2)
d.rectangle([26, 20, 380, 32], fill=VERDE)
d.rectangle([540, 18, 936, 34], fill=(20, 10, 38), outline=VERM,
            width=2)
d.rectangle([640, 20, 934, 32], fill=VERDE)
texto(d, 24, 40, "DARKNESS", BRANCO, 20)
texto(d, 936, 40, "ALEX", BRANCO, 20, "ra")
dark = sprite("darkness", 17, 330)
img.alpha_composite(dark, (300 - dark.width // 2, 452 - 330))
alex = sprite("alex", 20, 330, espelho=True)
img.alpha_composite(alex, (660 - alex.width // 2, 452 - 330))
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 84, "EMPURRÃO!", LARANJA, 40, "ma")
# chips L/R
for x, s, cor in [(150, "L = EMPURRÃO CD", LARANJA),
                  (810, "R = MODO MAX", OURO)]:
    d.rectangle([x - 130, 452, x + 130, 492],
                fill=(12, 6, 28, 220), outline=cor, width=3)
    texto(d, x, 462, s, cor, 24, "ma")
selo(d, "ESPELHO 222 · L/R NA LUTA (baixo mostra botão atual)")
img.convert("RGB").save(OUT / "222-luta-lr-empurrao-max.png")

# 223 troca/permutacao + RFPT3
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
caixa(d, 70, 36, 820, 468)
texto(d, 480, 58, "GIRAR TROCA COM O DONO", OURO, 36, "ma")
texto(d, 480, 106, "nunca duplica · nunca fica sem ação",
      LAV, 22, "ma")
acoes = ["SOCO", "CHUTE", "ESPECIAL", "PROVOC.", "CD", "MAX"]
antes = ["A", "B", "X", "Y", "L", "R"]
depois = ["L", "B", "X", "Y", "A", "R"]  # soco girou ate o L
for i, acao in enumerate(acoes):
    x = 120 + i * 128
    caixa(d, x, 160, 112, 64, OURO if i in (0, 4) else (139, 92, 246))
    texto(d, x + 56, 170, acao, LAV, 17, "ma")
    texto(d, x + 56, 192, antes[i], BRANCO, 30, "ma")
    texto(d, x + 56, 238, "↓", OURO, 30, "ma")
    caixa(d, x, 282, 112, 64, OURO if i in (0, 4) else (139, 92, 246))
    texto(d, x + 56, 292, acao, LAV, 17, "ma")
    texto(d, x + 56, 314, depois[i],
          OURO if i in (0, 4) else BRANCO, 30, "ma")
texto(d, 480, 372, "menus/pausa: A confirma · B volta (fixos)",
      BRANCO, 24, "ma")
d.rectangle([180, 412, 780, 478], fill=(6, 3, 16, 235),
            outline=VERDE, width=2)
texto(d, 480, 422, "RFPT3 · OPT … · CTL 4 1 2 3 0 5 1 · CHK …",
      VERDE, 22, "ma")
texto(d, 480, 450, "lê RFPT1/RFPT2 e migra · duplicado = .bak",
      LAV, 19, "ma")
selo(d, "ESPELHO 223 · TROCA DE BOTÕES + SAVE RFPT3")
img.convert("RGB").save(OUT / "223-troca-botoes-rfpt3.png")
print("renders 221-223 ok")
