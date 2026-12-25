#!/usr/bin/env python3
"""Renders-espelho 242–244 (0.59.0 ANIMAÇÃO VII
TONTO + TRANSIÇÕES + GOLPE RÁPIDO, NÃO são capturas
do 3DS): 242 balanço do tonto do Darkness com f59
(12 tempos); 243 elenco inteiro f59 (Alex recombina
f40 — atlas sem folga) + dash trás/virar; 244 golpe
rápido startup 3 + rolamento em 7 tempos. Sprites
reais do gfx/, layout 960x540."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
OUT = BASE / "renders"
src = (BASE / "source/main.c").read_text()
assert '#define VERSAO_JOGO "0.59.0"' in src

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21)
LAV = (216, 180, 254)
BRANCO = (248, 246, 255)
VERDE = (62, 205, 105)


def fonte(tam):
    return ImageFont.truetype(BOLD, tam)


def sprite(nome, frame, altura, espelho=False):
    img = Image.open(GFX / f"{nome}_f{frame:02d}.png") \
        .convert("RGBA")
    larg = round(img.width * altura / img.height)
    img = img.resize((max(1, larg), altura), Image.LANCZOS)
    if espelho:
        img = img.transpose(Image.FLIP_LEFT_RIGHT)
    return img


def tela_base():
    img = Image.open(GFX / "cenario_bar.png").convert("RGBA")
    img = img.resize((960, 540), Image.LANCZOS)
    img.alpha_composite(Image.new("RGBA", (960, 540),
                                  (8, 4, 22, 168)))
    return img


def texto(d, x, y, s, cor=BRANCO, tam=24, ancora="la"):
    d.text((x + 2, y + 2), s, font=fonte(tam),
           fill=(0, 0, 0), anchor=ancora)
    d.text((x, y), s, font=fonte(tam), fill=cor,
           anchor=ancora)


def caixa(d, x, y, w, h, borda=(139, 92, 246)):
    d.rectangle([x, y, x + w, y + h],
                fill=(12, 6, 28, 205), outline=borda, width=3)


def selo(d, s):
    d.rectangle([14, 506, 14 + 10 * len(s), 534],
                fill=(0, 0, 0, 190), outline=OURO, width=2)
    texto(d, 22, 512, s, OURO, 17)


def colar(img, sp, cx, pes):
    img.alpha_composite(sp, (round(cx - sp.width / 2),
                             pes - sp.height))


def seta(d, x, y, cor=OURO):
    d.polygon([(x, y - 9), (x + 20, y), (x, y + 9)],
              fill=cor)


def linha(img, d, y, titulo, quadros, novo,
          nome="darkness", altura=84):
    caixa(d, 24, y, 912, 128)
    texto(d, 44, y + 8, titulo, OURO, 20)
    passo = 912 // len(quadros)
    for i, (f, rot) in enumerate(quadros):
        cx = 24 + passo // 2 + i * passo
        sp = sprite(nome, f, altura)
        if sp.width > passo - 24:
            sp = sp.resize((passo - 24,
                            round(sp.height * (passo - 24)
                                  / sp.width)),
                           Image.LANCZOS)
        colar(img, sp, cx, y + 116)
        texto(d, cx, y + 118, rot,
              VERDE if f == novo else LAV, 14, "ma")
        if i < len(quadros) - 1:
            seta(d, cx + passo // 2 - 10, y + 72)


# 242 TONTO do Darkness (começando por ele)
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 14, "ANIMAÇÃO VII · O TONTO BALANÇA",
      BRANCO, 34, "ma")
texto(d, 480, 52, "183 → 187 subquadros · tonto 8 → 12 "
      "tempos nos mesmos 36 ticks", LAV, 19, "ma")
linha(img, d, 84, "TONTO do Darkness (ida: fundo atrás)",
      [(21, "hit2"), (59, "f59 NOVO"), (20, "hit"),
       (52, "f52 meio"), (31, "idle3"), (46, "f46"),
       (30, "idle2 frente"), (46, "f46 volta")], 59)
linha(img, d, 226, "TONTO do Darkness (volta e recaída)",
      [(31, "idle3"), (52, "f52 meio"), (20, "hit"),
       (59, "f59 recai"), (21, "hit2"), (59, "f59 fundo"),
       (20, "hit"), (46, "f46 assenta")], 59)
linha(img, d, 368, "GUARDA QUEBRADA usa o mesmo balanço",
      [(41, "block2"), (53, "f53 meio"), (22, "block"),
       (21, "hit2"), (59, "f59 NOVO"), (52, "f52"),
       (46, "f46"), (0, "guarda")], 59)
selo(d, "242 · espelho 0.59.0, não é captura")
img.save(OUT / "242-tonto-darkness-f59.png")

# 243 ELENCO f59 + DASH TRÁS/VIRAR
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 14, "F59 NO ELENCO + TRANSIÇÕES",
      BRANCO, 36, "ma")
texto(d, 480, 52, "Batuta/Mushi firmes 2px · Darkness/"
      "Nuscas 3px · Piu 4px · Alex recombina (atlas cheio)",
      LAV, 19, "ma")
caixa(d, 24, 84, 912, 118)
texto(d, 44, 90, "f59 TONTO-MEIO", OURO, 19)
for i, nome in enumerate(["darkness", "batuta",
                          "nuscas", "piu", "mushi",
                          "alex"]):
    cx = 105 + i * 152
    frame = 40 if nome == "alex" else 59
    colar(img, sprite(nome, frame, 76), cx, 188)
    rot = "ALEX (f40)" if nome == "alex" \
        else nome.upper()
    texto(d, cx, 190, rot,
          OURO if nome == "alex" else LAV, 13, "ma")
linha(img, d, 212, "DASH TRÁS do Alex (3º tempo vira f47)",
      [(32, "andar2"), (9, "passagem"), (47, "f47 NOVO"),
       (5, "passo2"), (6, "guarda3"), (30, "idle2"),
       (1, "guarda1"), (0, "guarda")], 47, nome="alex")
linha(img, d, 354, "VIRAR do Piu (4 tempos, 4 poses)",
      [(9, "passagem"), (47, "f47 meio"), (2, "guarda2"),
       (6, "guarda3"), (30, "idle2"), (1, "guarda1"),
       (0, "guarda"), (46, "f46")], 2, nome="piu")
selo(d, "243 · espelho 0.59.0, não é captura")
img.save(OUT / "243-elenco-f59-dash-virar.png")

# 244 GOLPE RÁPIDO + ROLAMENTO
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 14, "GOLPE RÁPIDO E ROLAMENTO",
      BRANCO, 36, "ma")
texto(d, 480, 52, "startup 3 mostra meio e preparo · "
      "SNAP no ativo · rolamento 5 → 7 tempos",
      LAV, 19, "ma")
linha(img, d, 84, "SOCO RÁPIDO do Piu (startup 3f)",
      [(14, "antecipa"), (48, "f48 meio"), (37, "preparo"),
       (15, "ATIVO"), (15, "ativo"), (48, "f48 volta"),
       (14, "volta"), (46, "f46")], 48, nome="piu")
linha(img, d, 226, "SOCO RÁPIDO do Alex (startup 3f)",
      [(14, "antecipa"), (48, "f48 meio"), (37, "preparo"),
       (15, "ATIVO"), (15, "ativo"), (48, "f48 volta"),
       (14, "volta"), (46, "f46")], 48, nome="alex")
linha(img, d, 368, "ROLAMENTO do Mushi (7 tempos, 18f)",
      [(25, "chão"), (54, "f54"), (43, "rebote"),
       (25, "assenta"), (54, "f54"), (25, "chão"),
       (25, "assenta"), (26, "levanta")], 54, nome="mushi")
selo(d, "244 · espelho 0.59.0, não é captura")
img.save(OUT / "244-golpe-rapido-rolamento.png")
print("renders 242-244 ok")
