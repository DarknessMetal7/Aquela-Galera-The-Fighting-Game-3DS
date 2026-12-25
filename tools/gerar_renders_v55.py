#!/usr/bin/env python3
"""Renders-espelho 230-232 (0.55.0 ANIMACAO IV, NAO sao
capturas do 3DS): 230 golpes do Darkness (garra/chute/
especial com f48-f50 na antecipacao e na recuperacao);
231 elenco inteiro f48-f51; 232 pulo quadro a quadro
(subida/apice/descida/pouso com f51). Sprites reais do
gfx/, layout 960x540."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
OUT = BASE / "renders"
src = (BASE / "source/main.c").read_text()
assert '#define VERSAO_JOGO "0.55.0"' in src

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21)
LAV = (216, 180, 254)
BRANCO = (248, 246, 255)
VERDE = (62, 205, 105)


def fonte(tam):
    return ImageFont.truetype(BOLD, tam)


def sprite(nome, frame, altura, espelho=False, alfa=255):
    img = Image.open(GFX / f"{nome}_f{frame:02d}.png").convert("RGBA")
    larg = round(img.width * altura / img.height)
    img = img.resize((max(1, larg), altura), Image.LANCZOS)
    if espelho:
        img = img.transpose(Image.FLIP_LEFT_RIGHT)
    if alfa < 255:
        a = img.getchannel("A").point(lambda v: v * alfa // 255)
        img.putalpha(a)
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


# 230 GOLPES DO DARKNESS com f48-f50 (comecando por ele)
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 14, "ANIMAÇÃO IV · GOLPES QUADRO A QUADRO",
      BRANCO, 34, "ma")
texto(d, 480, 52, "153 → 159 subquadros · startup em 4 tempos · "
      "ativo intocado, hitbox só nele", LAV, 19, "ma")
linhas = [
    ("GARRA do Darkness (só garra, sem soco)",
     [(14, "antecipa"), (48, "f48 NOVO"), (37, "preparo"),
      (15, "ATIVO"), (48, "volta f48"), (46, "assenta")], 48),
    ("CHUTE do Darkness",
     [(16, "antecipa"), (49, "f49 NOVO"), (38, "preparo"),
      (17, "ATIVO"), (49, "volta f49"), (46, "assenta")], 49),
    ("ESPECIAL do Darkness",
     [(18, "antecipa"), (50, "f50 NOVO"), (39, "preparo"),
      (19, "ATIVO"), (50, "volta f50"), (46, "assenta")], 50),
]
for j, (titulo, quadros, novo) in enumerate(linhas):
    y = 84 + j * 138
    caixa(d, 24, y, 912, 128)
    texto(d, 44, y + 8, titulo, OURO, 20)
    for i, (f, rot) in enumerate(quadros):
        cx = 105 + i * 152
        colar(img, sprite("darkness", f, 84), cx, y + 116)
        cor = VERDE if f == novo else (250, 120, 120) \
            if rot == "ATIVO" else LAV
        texto(d, cx, y + 118, rot, cor, 14, "ma")
        if i < 5:
            seta(d, cx + 62, y + 72)
selo(d, "230 · espelho 0.55.0, não é captura")
img.save(OUT / "230-golpes-darkness-f48-f50.png")

# 231 ELENCO INTEIRO f48-f51
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 14, "F48–F51 NO ELENCO INTEIRO", BRANCO, 36, "ma")
texto(d, 480, 52, "Batuta/Mushi firmes 2px · Darkness/Nuscas/Alex "
      "3px · Piu saltitante 4px", LAV, 19, "ma")
for j, (f, titulo) in enumerate([
        (48, "f48 SOCO-MEIO (Darkness: garra carregando)"),
        (49, "f49 CHUTE-MEIO"),
        (50, "f50 ESPECIAL-MEIO"),
        (51, "f51 PULO-MEIO")]):
    y = 84 + j * 108
    caixa(d, 24, y, 912, 100)
    texto(d, 44, y + 6, titulo, OURO, 19)
    for i, nome in enumerate(["darkness", "batuta", "nuscas",
                              "piu", "mushi", "alex"]):
        cx = 105 + i * 152
        colar(img, sprite(nome, f, 68), cx, y + 92)
        texto(d, cx, y + 94, nome.upper(), LAV, 13, "ma")
selo(d, "231 · espelho 0.55.0, não é captura")
img.save(OUT / "231-frames-novos-elenco-golpe-pulo.png")

# 232 PULO QUADRO A QUADRO (Piu saltitante + pouso Batuta)
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 14, "PULO QUADRO A QUADRO", BRANCO, 36, "ma")
texto(d, 480, 52, "subida → ápice → descida → pouso em 4 tempos · "
      "mesmos ticks, mesma hurtbox", LAV, 19, "ma")
caixa(d, 24, 84, 912, 196)
texto(d, 44, 94, "VOO do Piu (f51 novo na subida e na descida)",
      OURO, 21)
voo = [(36, "subida", 250), (51, "f51 NOVO", 218),
       (12, "subida", 196), (11, "ápice", 186),
       (12, "assenta", 196), (13, "descida", 218),
       (51, "f51 volta", 240), (36, "descida forte", 258)]
for i, (f, rot, pes) in enumerate(voo):
    cx = 82 + i * 114
    colar(img, sprite("piu", f, 92), cx, pes)
    texto(d, cx, 262, rot, VERDE if f == 51 else LAV, 13, "ma")
    if i < 7:
        seta(d, cx + 44, 190)
caixa(d, 24, 296, 912, 150)
texto(d, 44, 306, "POUSO em 4 tempos (Batuta pesado segura o impacto)",
      OURO, 21)
for i, (f, rot) in enumerate([(23, "impacto"), (42, "recupera"),
                              (6, "guarda3"), (46, "f46 assenta")]):
    cx = 150 + i * 215
    colar(img, sprite("batuta", f, 100), cx, 428)
    texto(d, cx, 430, rot, VERDE if f == 46 else LAV, 15, "ma")
    if i < 3:
        seta(d, cx + 92, 374)
texto(d, 480, 462, "tronco contra as pernas · rosto rígido, "
      "pernas plantadas · sem morph, sem borrão", VERDE, 19, "ma")
selo(d, "232 · espelho 0.55.0, não é captura")
img.save(OUT / "232-pulo-quadro-a-quadro-f51.png")
print("renders 230-232 ok")
