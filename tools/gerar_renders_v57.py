#!/usr/bin/env python3
"""Renders-espelho 236-238 (0.57.0 ANIMACAO V REACOES,
NAO sao capturas do 3DS): 236 apanhar/bloquear do
Darkness com f52/f53 na ida e na volta pra guarda;
237 elenco inteiro f52-f55; 238 cair/levantar/rolamento
com f54/f55. Sprites reais do gfx/, layout 960x540."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
OUT = BASE / "renders"
src = (BASE / "source/main.c").read_text()
assert '#define VERSAO_JOGO "0.57.0"' in src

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
    d.text((x + 2, y + 2), s, font=fonte(tam), fill=(0, 0, 0),
           anchor=ancora)
    d.text((x, y), s, font=fonte(tam), fill=cor, anchor=ancora)


def caixa(d, x, y, w, h, borda=(139, 92, 246)):
    d.rectangle([x, y, x + w, y + h], fill=(12, 6, 28, 205),
                outline=borda, width=3)


def selo(d, s):
    d.rectangle([14, 506, 14 + 10 * len(s), 534],
                fill=(0, 0, 0, 190), outline=OURO, width=2)
    texto(d, 22, 512, s, OURO, 17)


def colar(img, sp, cx, pes):
    img.alpha_composite(sp, (round(cx - sp.width / 2),
                             pes - sp.height))


def seta(d, x, y, cor=OURO):
    d.polygon([(x, y - 9), (x + 20, y), (x, y + 9)], fill=cor)


def linha(img, d, y, titulo, quadros, novo, nome="darkness",
          altura=84):
    caixa(d, 24, y, 912, 128)
    texto(d, 44, y + 8, titulo, OURO, 20)
    passo = 912 // len(quadros)
    for i, (f, rot) in enumerate(quadros):
        cx = 24 + passo // 2 + i * passo
        sp = sprite(nome, f, altura)
        if sp.width > passo - 24:  # chao largo nao invade
            sp = sp.resize((passo - 24,
                            round(sp.height * (passo - 24)
                                  / sp.width)), Image.LANCZOS)
        colar(img, sp, cx, y + 116)
        texto(d, cx, y + 118, rot,
              VERDE if f == novo else LAV, 14, "ma")
        if i < len(quadros) - 1:
            seta(d, cx + passo // 2 - 10, y + 72)


# 236 APANHAR/BLOQUEAR do Darkness (comecando por ele)
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 14, "ANIMAÇÃO V · REAÇÕES QUADRO A QUADRO",
      BRANCO, 34, "ma")
texto(d, 480, 52, "167 → 174 subquadros · mesmos ticks, "
      "hitstun/blockstun intocados", LAV, 19, "ma")
linha(img, d, 84, "APANHAR do Darkness (9 → 11 subquadros)",
      [(40, "impacto"), (52, "f52 NOVO"), (20, "fundo"),
       (21, "volta"), (52, "f52 volta"), (6, "guarda3"),
       (46, "f46 assenta")], 52)
linha(img, d, 226, "BLOQUEAR do Darkness (8 → 9 subquadros)",
      [(6, "guarda3"), (53, "f53 NOVO"), (41, "absorve"),
       (22, "fundo"), (41, "volta"), (53, "f53 volta"),
       (46, "f46 assenta")], 53)
caixa(d, 24, 368, 912, 110)
texto(d, 44, 378, "TONTO / GUARDA QUEBRADA (clip da 0.56.0)",
      OURO, 20)
for i, (f, rot) in enumerate([(21, "fundo"), (20, "volta"),
                              (31, "balança"), (30, "frente"),
                              (31, "balança"), (20, "recai")]):
    cx = 105 + i * 152
    colar(img, sprite("darkness", f, 68), cx, 466)
    texto(d, cx, 468, rot, LAV, 14, "ma")
    if i < 5:
        seta(d, cx + 62, 424)
selo(d, "236 · espelho 0.57.0, não é captura")
img.save(OUT / "236-reacoes-darkness-f52-f53.png")

# 237 ELENCO INTEIRO f52-f55
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 14, "F52–F55 NO ELENCO INTEIRO", BRANCO, 36, "ma")
texto(d, 480, 52, "Batuta/Mushi firmes 2px · Darkness/Nuscas/"
      "Alex 3px · Piu saltitante 4px", LAV, 19, "ma")
for j, (f, titulo) in enumerate([
        (52, "f52 APANHAR-MEIO"), (53, "f53 BLOQUEAR-MEIO"),
        (54, "f54 CAIR-MEIO"), (55, "f55 LEVANTAR-MEIO")]):
    y = 84 + j * 108
    caixa(d, 24, y, 912, 100)
    texto(d, 44, y + 6, titulo, OURO, 19)
    for i, nome in enumerate(["darkness", "batuta", "nuscas",
                              "piu", "mushi", "alex"]):
        cx = 105 + i * 152
        colar(img, sprite(nome, f, 68), cx, y + 92)
        texto(d, cx, y + 94, nome.upper(), LAV, 13, "ma")
selo(d, "237 · espelho 0.57.0, não é captura")
img.save(OUT / "237-frames-novos-elenco-reacao.png")

# 238 CAIR / LEVANTAR / ROLAMENTO
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 14, "CAIR, LEVANTAR E ROLAR", BRANCO, 36, "ma")
texto(d, 480, 52, "cair 12 → 14 · levantar 11 → 13 · "
      "mesmos ticks e knockdown", LAV, 19, "ma")
linha(img, d, 84, "CAIR do Piu (ar → chão → rebote)",
      [(40, "lançado"), (43, "caindo"), (54, "f54 NOVO"),
       (24, "cair"), (43, "assenta"), (54, "f54 volta"),
       (25, "chão"), (43, "rebote")], 54, nome="piu")
linha(img, d, 226, "LEVANTAR do Batuta (chão → guarda)",
      [(25, "chão"), (26, "levanta"), (42, "agachado"),
       (55, "f55 NOVO"), (55, "f55 sobe"), (9, "passagem"),
       (6, "guarda3"), (46, "f46 assenta")], 55, nome="batuta")
linha(img, d, 368, "ROLAMENTO em 5 tempos (Mushi)",
      [(25, "chão"), (54, "f54 rola"), (43, "de costas"),
       (54, "f54 volta"), (25, "chão"), (55, "levanta"),
       (46, "guarda")], 54, nome="mushi")
selo(d, "238 · espelho 0.57.0, não é captura")
img.save(OUT / "238-cair-levantar-rolamento-f54-f55.png")
print("renders 236-238 ok")
