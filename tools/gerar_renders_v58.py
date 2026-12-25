#!/usr/bin/env python3
"""Renders-espelho 239–241 (0.58.0 ANIMAÇÃO VI
AGACHAR/TAUNT/VITÓRIA, NÃO são capturas do 3DS):
239 agachar/taunt/vitória do Darkness com f56–f58;
240 elenco inteiro f56–f58 (Alex recombina
f42/f44/f45 — atlas sem folga); 241 transições
(subida do agachar, volta do taunt, ciclo da vitória).
Sprites reais do gfx/, layout 960x540."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
OUT = BASE / "renders"
src = (BASE / "source/main.c").read_text()
assert '#define VERSAO_JOGO "0.58.0"' in src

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


# 239 AGACHAR/TAUNT/VITÓRIA do Darkness (começando por ele)
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 14, "ANIMAÇÃO VI · AGACHAR, TAUNT E VITÓRIA",
      BRANCO, 34, "ma")
texto(d, 480, 52, "174 → 183 subquadros · mesmos ticks, "
      "frame data e caixas intactos", LAV, 19, "ma")
linha(img, d, 84, "AGACHAR do Darkness (8 → 11 degraus)",
      [(6, "guarda3"), (46, "f46"), (56, "f56 NOVO"),
       (42, "agacha2"), (23, "fundo"), (42, "assenta"),
       (56, "f56 volta"), (42, "segurado")], 56)
linha(img, d, 226, "TAUNT do Darkness (10 → 13 subquadros)",
      [(44, "provoca2"), (57, "f57 NOVO"), (27, "provoca"),
       (57, "f57 fundo"), (44, "fundo"), (27, "volta"),
       (57, "f57 volta"), (46, "f46 assenta")], 57)
linha(img, d, 368, "VITÓRIA do Darkness (10 → 13, ciclo)",
      [(45, "vitória2"), (58, "f58 NOVO"), (28, "vitória"),
       (58, "f58 fundo"), (45, "fundo"), (28, "volta"),
       (58, "f58 volta"), (46, "f46 assenta")], 58)
selo(d, "239 · espelho 0.58.0, não é captura")
img.save(OUT / "239-agachar-taunt-vitoria-darkness-f56-f58.png")

# 240 ELENCO INTEIRO f56–f58 (Alex recombina)
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 14, "F56–F58 NO ELENCO INTEIRO", BRANCO, 36,
      "ma")
texto(d, 480, 52, "Batuta/Mushi firmes 2px · Darkness/"
      "Nuscas 3px · Piu 4px · Alex recombina (atlas cheio)",
      LAV, 19, "ma")
for j, (f, titulo, eq) in enumerate([
        (56, "f56 AGACHAR-MEIO", 42),
        (57, "f57 TAUNT-MEIO", 44),
        (58, "f58 VITÓRIA-MEIO", 45)]):
    y = 84 + j * 128
    caixa(d, 24, y, 912, 118)
    texto(d, 44, y + 6, titulo, OURO, 19)
    for i, nome in enumerate(["darkness", "batuta",
                              "nuscas", "piu", "mushi",
                              "alex"]):
        cx = 105 + i * 152
        frame = eq if nome == "alex" else f
        colar(img, sprite(nome, frame, 76), cx, y + 104)
        rot = "ALEX (f%d)" % eq if nome == "alex" \
            else nome.upper()
        texto(d, cx, y + 106, rot,
              OURO if nome == "alex" else LAV, 13, "ma")
selo(d, "240 · espelho 0.58.0, não é captura")
img.save(OUT / "240-frames-novos-elenco-agachar-taunt-vitoria.png")

# 241 TRANSIÇÕES: subida, volta do taunt, ciclo da vitória
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 14, "TRANSIÇÕES QUADRO A QUADRO", BRANCO, 36,
      "ma")
texto(d, 480, 52, "meio na ida, no fundo e na volta · "
      "blend e timers intactos (PvP deriva igual)", LAV, 19,
      "ma")
linha(img, d, 84, "AGACHAR do Piu (descida → subida)",
      [(6, "guarda3"), (46, "f46"), (56, "f56 NOVO"),
       (42, "agacha2"), (23, "fundo"), (56, "f56 sobe"),
       (46, "f46"), (6, "guarda3")], 56, nome="piu")
linha(img, d, 226, "TAUNT do Mushi (ida → fundo → volta)",
      [(44, "provoca2"), (57, "f57 NOVO"), (9, "passagem"),
       (27, "provoca"), (44, "fundo"), (57, "f57 volta"),
       (30, "idle2"), (46, "f46")], 57, nome="mushi")
linha(img, d, 368, "VITÓRIA do Batuta (ciclo do campeão)",
      [(45, "vitória2"), (58, "f58 NOVO"), (28, "vitória"),
       (45, "fundo"), (58, "f58 volta"), (31, "idle3"),
       (46, "f46"), (2, "guarda2")], 58, nome="batuta")
selo(d, "241 · espelho 0.58.0, não é captura")
img.save(OUT / "241-transicoes-agachar-taunt-vitoria.png")
print("renders 239-241 ok")
