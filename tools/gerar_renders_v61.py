#!/usr/bin/env python3
"""Renders-espelho 248-250 (0.61.0 ANIMAÇÃO IX
ROLAMENTO + RECUPERAÇÃO AÉREA + ATIVAÇÃO MAX, NÃO
são capturas do 3DS): 248 rolamento do Darkness e
do Piu; 249 cambalhota da recuperação aérea do
Darkness e do Alex; 250 ativação MAX do Darkness
e fundo do elenco. Sprites reais do gfx/."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
OUT = BASE / "renders"
src = (BASE / "source/main.c").read_text()
assert '#define VERSAO_JOGO "0.61.0"' in src

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21)
LAV = (216, 180, 254)
BRANCO = (248, 246, 255)
VERDE = (62, 205, 105)
FRAC = {23: 0.72, 24: 0.62, 25: 0.38, 40: 0.94,
        42: 0.82, 43: 0.62, 51: 0.84, 54: 0.55,
        56: 0.83, 57: 0.98, 58: 1.0, 11: 0.84,
        12: 0.82, 13: 0.81}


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



# 248 ROLAMENTO (clip proprio, 10 tempos/18f)
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 14, "ANIMAÇÃO IX · ROLAMENTO", BRANCO, 36, "ma")
texto(d, 480, 52, "224 → 257 subquadros · 10 tempos nos 18f "
      "· hurtbox idêntica tick a tick",
      LAV, 19, "ma")
linha(img, d, 84, "ROLAMENTO do Darkness (1ª volta)",
      [(25, "chão"), (43, "tuck f43"), (54, "f54 meio"),
       (43, "tuck"), (25, "chão"), (43, "tuck"),
       (25, "chão"), (54, "f54 meio")], 43, altura=112)
linha(img, d, 226, "ROLAMENTO do Darkness (assenta e levanta)",
      [(54, "f54"), (25, "chão"), (25, "assenta"),
       (26, "levantar"), (55, "f55 meio"), (9, "passagem"),
       (30, "idle2"), (1, "guarda")], 25)
linha(img, d, 368, "ROLAMENTO do Piu (mesmos tempos)",
      [(25, "chão"), (43, "tuck f43"), (54, "f54 meio"),
       (43, "tuck"), (25, "chão"), (43, "tuck"),
       (25, "chão"), (54, "f54 meio")], 43, nome="piu",
      altura=112)
selo(d, "248 · espelho 0.61.0, não é captura")
img.save(OUT / "248-rolamento-darkness-piu.png")

# 249 RECUPERACAO AEREA (cambalhota 11 tempos/18 ticks)
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 14, "RECUPERAÇÃO AÉREA", BRANCO, 36, "ma")
texto(d, 480, 52, "cambalhota 11 tempos · invuln de 11f intacto "
      "· sem hitbox, hurtbox do pulo no ar", LAV, 19, "ma")
linha(img, d, 84, "REC. AÉREA do Darkness (recoil e tuck)",
      [(40, "hit3"), (43, "tuck f43"), (54, "f54 meio"),
       (24, "cair"), (36, "pulo2 abre"), (51, "f51 meio"),
       (12, "puloB"), (11, "guarda aérea")], 51,
      altura=100)
linha(img, d, 226, "REC. AÉREA do Darkness (assenta caindo)",
      [(11, "guarda"), (12, "puloB"), (13, "puloC"),
       (51, "f51 meio"), (23, "pouso"), (42, "f42"),
       (6, "guarda3"), (46, "f46")], 51)
linha(img, d, 368, "REC. AÉREA do Alex (mesmos tempos)",
      [(40, "hit3"), (43, "tuck f43"), (54, "f54 meio"),
       (24, "cair"), (36, "pulo2 abre"), (51, "f51 meio"),
       (12, "puloB"), (11, "guarda aérea")], 51, nome="alex",
      altura=100)
selo(d, "249 · espelho 0.61.0, não é captura")
img.save(OUT / "249-recuperacao-aerea.png")

# 250 ATIVACAO MAX (12 tempos/20 ticks, sem travar)
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 14, "ATIVAÇÃO DO MODO MAX", BRANCO, 36, "ma")
texto(d, 480, 52, "12 tempos/20 ticks só livre em pé · golpe, "
      "andar e agachado roubam na hora", LAV, 19, "ma")
linha(img, d, 84, "MAX do Darkness (carga e fundo)",
      [(56, "carga f56"), (42, "f42"), (46, "f46 sobe"),
       (57, "f57 meio"), (27, "taunt"), (44, "f44 FUNDO"),
       (58, "f58 meio"), (57, "f57 volta")], 44)
linha(img, d, 226, "MAX do Darkness (volta pra guarda)",
      [(57, "f57"), (9, "passagem"), (6, "guarda3"),
       (46, "f46 assenta"), (1, "guarda1"), (0, "livre!"),
       (15, "garra já"), (30, "idle2")], 1)
caixa(d, 24, 368, 912, 128)
texto(d, 44, 376, "FUNDO DO MAX (f44) DO ELENCO", OURO, 20)
for i, nome in enumerate(["darkness", "batuta", "nuscas",
                          "piu", "mushi", "alex"]):
    cx = 105 + i * 152
    colar(img, sprite(nome, 44, 76), cx, 478)
    texto(d, cx, 480, nome.upper(), LAV, 13, "ma")
selo(d, "250 · espelho 0.61.0, não é captura")
img.save(OUT / "250-ativacao-max.png")
print("renders 248-250 ok")
