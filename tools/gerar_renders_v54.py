#!/usr/bin/env python3
"""Renders-espelho 227-229 (0.54.0 ANIMACAO III, NAO sao
capturas do 3DS): 227 frames novos f46/f47 do Darkness
(idle/andar) com a tecnica; 228 elenco inteiro f46/f47;
229 onde os frames novos entram (pouso 4 tempos,
recuperacao do chute ate o f46, skid com f47).
Sprites reais do gfx/, layout 960x540."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
OUT = BASE / "renders"
src = (BASE / "source/main.c").read_text()
assert '#define VERSAO_JOGO "0.54.0"' in src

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


# 227 DARKNESS f46/f47 (idle/andar, comecando por ele)
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 18, "ANIMAÇÃO III · FRAMES NOVOS", BRANCO, 36, "ma")
texto(d, 480, 58, "142 → 153 subquadros · mesmos ticks por fase",
      LAV, 20, "ma")
caixa(d, 24, 92, 912, 168)
texto(d, 44, 104, "IDLE do Darkness: respiração com o f46 novo",
      OURO, 22)
for i, (f, rot) in enumerate([(0, "idle"), (30, "idle2"),
                              (31, "pico"), (46, "f46 NOVO"),
                              (6, "guarda3")]):
    cx = 130 + i * 178
    colar(img, sprite("darkness", f, 112), cx, 238)
    texto(d, cx, 240, rot, VERDE if f == 46 else LAV, 16, "ma")
    if i < 4:
        seta(d, cx + 74, 182)
caixa(d, 24, 276, 912, 168)
texto(d, 44, 288, "ANDAR do Darkness: tronco atrasa no f47 novo",
      OURO, 22)
for i, (f, rot) in enumerate([(3, "andar"), (33, "andar3"),
                              (9, "passagem"), (47, "f47 NOVO"),
                              (5, "passo2")]):
    cx = 130 + i * 178
    colar(img, sprite("darkness", f, 112), cx, 422)
    texto(d, cx, 424, rot, VERDE if f == 47 else LAV, 16, "ma")
    if i < 4:
        seta(d, cx + 74, 366)
texto(d, 480, 458, "tronco contra as pernas · rosto rígido, "
      "pernas plantadas · sem morph, sem borrão", VERDE, 19, "ma")
selo(d, "227 · espelho 0.54.0, não é captura")
img.save(OUT / "227-frames-novos-darkness-idle-andar.png")

# 228 ELENCO INTEIRO f46/f47
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 18, "F46/F47 NO ELENCO INTEIRO", BRANCO, 36, "ma")
texto(d, 480, 58, "Batuta/Mushi firmes 2px · Darkness/Nuscas/Alex "
      "3px · Piu saltitante 4px", LAV, 19, "ma")
caixa(d, 24, 92, 912, 190)
texto(d, 44, 104, "f46 IDLE-MEIO (tronco pra frente e sobe)",
      OURO, 22)
for i, nome in enumerate(["darkness", "batuta", "nuscas",
                          "piu", "mushi", "alex"]):
    cx = 105 + i * 152
    colar(img, sprite(nome, 46, 128), cx, 260)
    texto(d, cx, 262, nome.upper(), LAV, 15, "ma")
caixa(d, 24, 298, 912, 190)
texto(d, 44, 310, "f47 ANDAR-MEIO (tronco atrasa, peso do passo)",
      OURO, 22)
for i, nome in enumerate(["darkness", "batuta", "nuscas",
                          "piu", "mushi", "alex"]):
    cx = 105 + i * 152
    colar(img, sprite(nome, 47, 128), cx, 466)
    texto(d, cx, 468, nome.upper(), LAV, 15, "ma")
selo(d, "228 · espelho 0.54.0, não é captura")
img.save(OUT / "228-frames-novos-elenco.png")

# 229 ONDE ENTRAM: POUSO 4 / RECUPERACAO / SKID
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 18, "ONDE OS FRAMES NOVOS ENTRAM", BRANCO, 34, "ma")
texto(d, 480, 58, "assentamento em tudo · hitbox só no ativo",
      LAV, 20, "ma")
caixa(d, 24, 92, 912, 150)
texto(d, 44, 104, "POUSO em 4 tempos (Batuta)", OURO, 22)
for i, (f, rot) in enumerate([(23, "impacto"), (42, "recupera"),
                              (6, "guarda3"), (46, "f46 assenta")]):
    cx = 150 + i * 215
    colar(img, sprite("batuta", f, 100), cx, 222)
    texto(d, cx, 224, rot, VERDE if f == 46 else LAV, 16, "ma")
    if i < 3:
        seta(d, cx + 92, 168)
caixa(d, 24, 258, 540, 150)
texto(d, 44, 270, "RECUPERAÇÃO do chute (Mushi)", OURO, 21)
for i, (f, rot) in enumerate([(17, "ativo"), (38, "preparo"),
                              (6, "guarda3"), (46, "f46")]):
    cx = 95 + i * 132
    colar(img, sprite("mushi", f, 96), cx, 388)
    texto(d, cx, 390, rot, VERDE if f == 46 else LAV, 15, "ma")
caixa(d, 580, 258, 356, 150)
texto(d, 600, 270, "SKID freando (Piu)", OURO, 21)
for i, (f, rot) in enumerate([(32, "andar2"), (47, "f47"),
                              (5, "passo2")]):
    cx = 645 + i * 112
    colar(img, sprite("piu", f, 96), cx, 388)
    texto(d, cx, 390, rot, VERDE if f == 47 else LAV, 15, "ma")
texto(d, 480, 428, "apanhar/levantar/taunt/vitória assentam no f46 · "
      "virar passa pelo f47", VERDE, 19, "ma")
texto(d, 480, 458, "atlas não dobra · memória igual · gfx.zip 316",
      LAV, 18, "ma")
selo(d, "229 · espelho 0.54.0, não é captura")
img.save(OUT / "229-frames-novos-pouso-recuperacao-skid.png")
print("renders 227-229 ok")
