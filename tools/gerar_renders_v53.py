#!/usr/bin/env python3
"""Renders-espelho 224-226 (0.53.0 ANIMACAO II/TRANSICOES,
NAO sao capturas do 3DS): 224 virar em 4 frames + pouso
em 3 tempos + levantar ate a guarda; 225 dash tras, skid
e passagem no andar/correr; 226 recuperacao do chute em
4 tempos + smear seguro + hitstop sem fantasma.
Sprites reais do gfx/, layout 960x540."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
OUT = BASE / "renders"
src = (BASE / "source/main.c").read_text()
assert '#define VERSAO_JOGO "0.53.0"' in src

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21)
LAV = (216, 180, 254)
BRANCO = (248, 246, 255)
VERDE = (62, 205, 105)


def fonte(tam):
    return ImageFont.truetype(BOLD, tam)


def sprite(nome, frame, altura, espelho=False, alfa=255,
           esc_x=1.0):
    img = Image.open(GFX / f"{nome}_f{frame:02d}.png").convert("RGBA")
    larg = round(img.width * altura / img.height * esc_x)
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


# 224 VIRAR + POUSO + LEVANTAR
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 18, "ANIMAÇÃO II · TRANSIÇÕES", BRANCO, 36, "ma")
texto(d, 480, 58, "118 → 142 subquadros · mesmos ticks por fase",
      LAV, 20, "ma")
caixa(d, 24, 92, 912, 150)
texto(d, 44, 104, "VIRAR em 4 frames (era espelho seco)",
      OURO, 22)
for i, (f, esp, esc, rot) in enumerate([
        (0, False, 1.0, "guarda"), (9, True, 0.92, "passagem"),
        (6, True, 0.95, "guarda3"), (0, True, 1.0, "virado")]):
    cx = 150 + i * 215
    colar(img, sprite("mushi", f, 104, esp, esc_x=esc), cx, 228)
    texto(d, cx, 230, rot, LAV, 16, "ma")
    if i < 3:
        seta(d, cx + 92, 168)
caixa(d, 24, 258, 440, 150)
texto(d, 44, 270, "POUSO em 3 tempos", OURO, 22)
for i, (f, rot) in enumerate([(23, "impacto"), (42, "recupera"),
                              (6, "guarda3")]):
    cx = 105 + i * 140
    colar(img, sprite("batuta", f, 96), cx, 394)
    texto(d, cx, 396, rot, LAV, 15, "ma")
caixa(d, 488, 258, 448, 150)
texto(d, 508, 270, "LEVANTAR até a guarda", OURO, 22)
for i, (f, rot) in enumerate([(26, "levanta"), (9, "passagem"),
                              (6, "guarda3"), (0, "guarda")]):
    cx = 560 + i * 108
    colar(img, sprite("darkness", f, 96), cx, 394)
    texto(d, cx, 396, rot, LAV, 14, "ma")
texto(d, 480, 428, "f06 guarda3 + f09 passagem: frames do atlas "
      "que nenhum clip usava", VERDE, 20, "ma")
texto(d, 480, 458, "sem asset novo · gfx.zip 304 · desenho novo "
      "quadro a quadro ainda não acabou", LAV, 18, "ma")
selo(d, "224 · espelho 0.53.0, não é captura")
img.save(OUT / "224-animacao-transicoes-virar-pouso.png")

# 225 DASH TRAS + SKID + PASSAGEM
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 18, "DASH TRÁS · SKID · PASSAGEM", BRANCO, 36, "ma")
texto(d, 480, 58, "backdash recuando (não é corrida de costas)",
      LAV, 20, "ma")
caixa(d, 24, 92, 912, 160)
texto(d, 44, 104, "DASH TRÁS em 4 tempos (Alex)", OURO, 22)
for i, f in enumerate([32, 9, 33, 9]):
    cx = 150 + i * 215
    colar(img, sprite("alex", f, 108), cx, 240)
    if i < 3:
        seta(d, cx + 92, 178)
d.polygon([(880, 128), (850, 140), (880, 152)], fill=(248, 113, 113))
texto(d, 838, 122, "recua", (248, 113, 113), 17, "ra")
caixa(d, 24, 268, 440, 150)
texto(d, 44, 280, "SKID freando (Piu)", OURO, 22)
for i, (f, rot) in enumerate([(32, "andar2"), (9, "passagem"),
                              (5, "passo2")]):
    cx = 105 + i * 140
    colar(img, sprite("piu", f, 96), cx, 404)
    texto(d, cx, 406, rot, LAV, 15, "ma")
caixa(d, 488, 268, 448, 150)
texto(d, 508, 280, "ANDAR/CORRER com passagem", OURO, 22)
for i, (f, rot) in enumerate([(3, "andar"), (9, "passagem"),
                              (7, "correr"), (9, "passagem")]):
    cx = 560 + i * 108
    colar(img, sprite("nuscas", f, 96), cx, 404)
    texto(d, cx, 406, rot, LAV, 14, "ma")
texto(d, 480, 438, "skid vai no snapshot PvP (aditivo): o convidado "
      "vê a mesma derrapada", VERDE, 19, "ma")
selo(d, "225 · espelho 0.53.0, não é captura")
img.save(OUT / "225-dash-tras-skid-passagem.png")

# 226 RECUPERACAO 4 TEMPOS + SMEAR SEGURO + HITSTOP
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 18, "RECUPERAÇÃO EM 4 TEMPOS", BRANCO, 36, "ma")
texto(d, 480, 58, "chute/especial: preparo → antecipação → "
      "guarda3 → idle2", LAV, 20, "ma")
caixa(d, 24, 92, 912, 190)
texto(d, 44, 104, "CHUTE do Mushi voltando (hitbox só no ativo)",
      OURO, 22)
for i, (f, rot) in enumerate([(17, "ativo"), (38, "preparo"),
                              (16, "antecip."), (6, "guarda3"),
                              (30, "idle2")]):
    cx = 125 + i * 180
    if i == 0:  # smear seguro atras/baixo, rosto livre
        colar(img, sprite("mushi", f, 118, alfa=70, esc_x=1.14),
              cx - 26, 268)
        colar(img, sprite("mushi", f, 118, alfa=45, esc_x=1.08),
              cx - 44, 272)
    colar(img, sprite("mushi", f, 118), cx, 262)
    texto(d, cx, 264, rot, LAV, 16, "ma")
    if i < 4:
        seta(d, cx + 72, 188)
caixa(d, 24, 298, 440, 140)
texto(d, 44, 310, "SMEAR SEGURO", OURO, 22)
texto(d, 44, 344, "mais atrás e mais baixo,", BRANCO, 19)
texto(d, 44, 372, "menos esticado e mais fraco:", BRANCO, 19)
texto(d, 44, 400, "a cauda do membro lê, o rosto fica livre",
      VERDE, 18)
caixa(d, 488, 298, 448, 140)
texto(d, 508, 310, "HITSTOP LIMPO + SNAP", OURO, 22)
texto(d, 508, 344, "startup→ativo: fantasma zero", BRANCO, 18)
texto(d, 508, 372, "no hitstop o fantasma some e a pose", BRANCO, 18)
texto(d, 508, 400, "segurada lê inteira · alpha máx 72/255",
      VERDE, 18)
texto(d, 480, 458, "easing por momento + hold único por estilo "
      "(Batuta pesado · Piu saltitante)", LAV, 19, "ma")
selo(d, "226 · espelho 0.53.0, não é captura")
img.save(OUT / "226-recuperacao-4-tempos-smear-hitstop.png")
print("renders 224-226 ok")
