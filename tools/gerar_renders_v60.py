#!/usr/bin/env python3
"""Renders-espelho 245-247 (0.60.0 ANIMAÇÃO VIII
ENTRADA DO ROUND + BLOQUEIO/APANHAR AGACHADO, NÃO
são capturas do 3DS): 245 entrada do Darkness em
13 tempos/75 ticks; 246 elenco na pose de entrada
+ bloqueio agachado do Darkness; 247 apanhar
agachado do Darkness e do Alex (recombina f42).
Sprites reais do gfx/, alturas proporcionais ao
desenho do jogo (f23 0,72, f42 0,82, f56 0,83)."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
OUT = BASE / "renders"
src = (BASE / "source/main.c").read_text()
assert '#define VERSAO_JOGO "0.60.0"' in src

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21)
LAV = (216, 180, 254)
BRANCO = (248, 246, 255)
VERDE = (62, 205, 105)
FRAC = {23: 0.72, 42: 0.82, 56: 0.83}


def fonte(tam):
    return ImageFont.truetype(BOLD, tam)


def sprite(nome, frame, altura, espelho=False):
    img = Image.open(GFX / f"{nome}_f{frame:02d}.png") \
        .convert("RGBA")
    altura = round(altura * FRAC.get(frame, 1.0))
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


def linha(img, d, y, titulo, quadros, destaque,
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
              VERDE if f == destaque else LAV, 14, "ma")
        if i < len(quadros) - 1:
            seta(d, cx + passo // 2 - 10, y + 72)


# 245 ENTRADA do Darkness (começando por ele)
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 14, "ANIMAÇÃO VIII · ENTRADA DO ROUND",
      BRANCO, 34, "ma")
texto(d, 480, 52, "187 → 224 subquadros · entrada 13 tempos "
      "nos 75 ticks do ASSALTO/LUTEM", LAV, 19, "ma")
linha(img, d, 84, "ENTRADA do Darkness (ida pra pose)",
      [(6, "guarda3"), (46, "f46"), (9, "passagem"),
       (57, "f57 meio"), (27, "taunt"), (57, "f57"),
       (44, "f44 FUNDO"), (44, "segura")], 44)
linha(img, d, 226, "ENTRADA do Darkness (volta pra guarda)",
      [(27, "taunt"), (57, "f57 meio"), (9, "passagem"),
       (6, "guarda3"), (46, "f46 assenta"), (1, "guarda1"),
       (0, "LUTEM!"), (30, "idle2")], 1)
linha(img, d, 368, "ANTES: só idle respirando no ASSALTO",
      [(0, "idle"), (1, "guarda1"), (30, "idle2"),
       (2, "guarda2"), (31, "idle3"), (46, "f46"),
       (6, "guarda3"), (30, "idle2")], 0)
selo(d, "245 · espelho 0.60.0, não é captura")
img.save(OUT / "245-entrada-round-darkness.png")

# 246 ELENCO na entrada + BLOQUEIO AGACHADO
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 14, "POSE DE ENTRADA DO ELENCO",
      BRANCO, 36, "ma")
texto(d, 480, 52, "cada um segura a sua pose (f44) no ASSALTO "
      "· sem PNG novo, atlas intacto", LAV, 19, "ma")
caixa(d, 24, 84, 912, 118)
texto(d, 44, 90, "FUNDO DA ENTRADA (f44)", OURO, 19)
for i, nome in enumerate(["darkness", "batuta",
                          "nuscas", "piu", "mushi",
                          "alex"]):
    cx = 105 + i * 152
    colar(img, sprite(nome, 44, 76), cx, 188)
    texto(d, cx, 190, nome.upper(), LAV, 13, "ma")
linha(img, d, 212, "BLOQUEIO AGACHADO do Darkness (10 tempos)",
      [(23, "guarda baixa"), (56, "f56"), (42, "f42 fundo"),
       (42, "absorve"), (23, "volta"), (56, "f56"),
       (23, "guarda"), (42, "assenta")], 42)
linha(img, d, 354, "BLOQUEIO AGACHADO do Batuta (10 tempos)",
      [(23, "guarda baixa"), (56, "f56"), (42, "f42 fundo"),
       (42, "absorve"), (23, "volta"), (56, "f56"),
       (23, "guarda"), (42, "assenta")], 42, nome="batuta")
selo(d, "246 · espelho 0.60.0, não é captura")
img.save(OUT / "246-elenco-entrada-bloqueio-agachado.png")

# 247 APANHAR AGACHADO
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 14, "APANHAR AGACHADO",
      BRANCO, 36, "ma")
texto(d, 480, 52, "14 tempos · hurtbox idêntica à em pé no "
      "mesmo hitstun · caixa intacta", LAV, 19, "ma")
linha(img, d, 84, "APANHAR AGACHADO do Darkness (ida)",
      [(23, "contato"), (56, "f56"), (42, "f42"),
       (42, "FUNDO"), (23, "recua"), (56, "f56"),
       (42, "volta"), (23, "assenta")], 42)
linha(img, d, 226, "APANHAR AGACHADO do Alex (recombina f42)",
      [(23, "contato"), (42, "f42"), (42, "f42"),
       (42, "FUNDO"), (23, "recua"), (42, "f42"),
       (42, "volta"), (23, "assenta")], 42, nome="alex")
linha(img, d, 368, "APANHAR AGACHADO do Piu (volta e levanta)",
      [(42, "fundo"), (56, "f56"), (23, "guarda baixa"),
       (56, "f56"), (42, "agachado"), (6, "guarda3"),
       (46, "f46 sobe"), (0, "guarda")], 56, nome="piu")
selo(d, "247 · espelho 0.60.0, não é captura")
img.save(OUT / "247-apanhar-agachado.png")
print("renders 245-247 ok")
