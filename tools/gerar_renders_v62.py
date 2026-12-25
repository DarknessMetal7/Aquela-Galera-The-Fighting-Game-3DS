#!/usr/bin/env python3
"""Renders-espelho 251-253 (0.62.0 SUPER / GOLPE DE
DESESPERO, NAO sao capturas do 3DS): 251 congelada do
Darkness (Garras do Eclipse) com faixa, marca dos 70 e
pill SUPER PRONTO; 252 SDM do Batuta com vida baixa
(Terremoto Death Metal, faixa vermelha); 253 COMANDOS/
tela de baixo ensinando + nome do super do elenco.
Sprites reais do gfx/."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
OUT = BASE / "renders"
src = (BASE / "source/main.c").read_text()
assert '#define VERSAO_JOGO "0.62.0"' in src

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21)
LAV = (216, 180, 254)
BRANCO = (248, 246, 255)
VERMELHO = (255, 90, 70)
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
                                  (8, 4, 22, 120)))
    return img


def texto(d, x, y, s, cor=BRANCO, tam=24, ancora="la"):
    d.text((x + 2, y + 2), s, font=fonte(tam),
           fill=(0, 0, 0), anchor=ancora)
    d.text((x, y), s, font=fonte(tam), fill=cor,
           anchor=ancora)


def caixa(d, x, y, w, h, borda=(139, 92, 246),
          fundo=(12, 6, 28, 215)):
    d.rectangle([x, y, x + w, y + h], fill=fundo,
                outline=borda, width=3)


def selo(d, s, y=506):
    d.rectangle([14, y, 14 + 10 * len(s), y + 28],
                fill=(0, 0, 0, 190), outline=OURO, width=2)
    texto(d, 22, y + 6, s, OURO, 17)


def colar(img, sp, cx, pes):
    img.alpha_composite(sp, (round(cx - sp.width / 2),
                             pes - sp.height))


def hud(d, nome_esq, nome_dir, vida_esq, vida_dir,
        energia_esq, energia_dir, pill_esq=None,
        pill_dir=None):
    """barras de vida/energia + marca 70 + pill (espelho)"""
    for lado, nome, vida, energia, pill in (
            (0, nome_esq, vida_esq, energia_esq, pill_esq),
            (1, nome_dir, vida_dir, energia_dir, pill_dir)):
        x = 28 if lado == 0 else 532
        d.rectangle([x, 16, x + 400, 56],
                    fill=(74, 12, 16), outline=(178, 186, 205),
                    width=3)
        fw = 400 * vida
        fx = x if lado == 0 else x + 400 - fw
        cor = VERDE if vida > 0.5 else (245, 190, 32) \
            if vida > 0.25 else (232, 52, 52)
        d.rectangle([fx, 16, fx + fw, 56], fill=cor)
        texto(d, x + 4 if lado == 0 else x + 396, 62, nome,
              BRANCO, 24, "la" if lado == 0 else "ra")
        ex = 24 if lado == 0 else 624
        d.rectangle([ex, 498, ex + 312, 526],
                    fill=(8, 16, 34), outline=(150, 162, 190),
                    width=3)
        ew = 312 * energia / 100
        fx = ex if lado == 0 else ex + 312 - ew
        d.rectangle([fx, 502, fx + ew, 522],
                    fill=(255, 196, 48) if energia >= 50
                    else (56, 189, 248))
        mx70 = ex + 312 * 0.70 if lado == 0 else ex + 312 * 0.30
        d.rectangle([mx70 - 1, 496, mx70 + 2, 528],
                    fill=(255, 220, 80) if energia >= 70
                    else (255, 255, 255))
        texto(d, mx70 + 6 if lado == 0 else mx70 - 6, 504,
              "70", (255, 230, 160), 15,
              "la" if lado == 0 else "ra")
        texto(d, ex + 8 if lado == 0 else ex + 304, 504,
              f"ENERGIA {energia}", (255, 230, 160), 15,
              "la" if lado == 0 else "ra")
        if pill:
            sx = 196 if lado == 0 else 624
            sdm = pill.startswith("SDM")
            caixa(d, sx, 456, 140, 24,
                  VERMELHO if sdm else (255, 220, 80),
                  (80, 6, 6, 232) if sdm else (52, 34, 4, 232))
            texto(d, sx + 70, 459, pill,
                  (255, 170, 140) if sdm else (255, 230, 160),
                  13, "ma")
    caixa(d, 436, 8, 88, 74, OURO, (8, 6, 20, 235))
    texto(d, 480, 24, "47", BRANCO, 40, "ma")


def faixa(img, nome, sub, sdm=False):
    # escurece por composicao (no jogo rectM mistura alfa)
    img.alpha_composite(Image.new("RGBA", (960, 540),
                                  (2, 0, 10, 96)))
    d = ImageDraw.Draw(img, "RGBA")
    caixa(d, 180, 392, 600, 56,
          VERMELHO if sdm else (255, 220, 80), (10, 4, 24, 232))
    texto(d, 480, 402, nome,
          (255, 170, 140) if sdm else (255, 230, 160), 34, "ma")
    texto(d, 480, 364, sub,
          (255, 120, 100) if sdm else (255, 220, 80), 20, "ma")


def aura(img, cx, pes, cor):
    """halo largo atras do sprite (sem bola, rosto limpo);
    camada composta pra alfa misturar igual ao jogo"""
    camada = Image.new("RGBA", (960, 540), (0, 0, 0, 0))
    d = ImageDraw.Draw(camada, "RGBA")
    d.ellipse([cx - 105, pes - 380, cx + 105, pes],
              fill=cor + (42,))
    d.ellipse([cx - 82, pes - 360, cx + 82, pes],
              fill=cor + (30,))
    for k in (-1, 1):
        lx = cx + k * 104
        d.polygon([(lx - 18, pes), (lx, pes - 220),
                   (lx + 18, pes)], fill=cor + (110,))
    img.alpha_composite(camada)


# 251 CONGELADA DO DARKNESS (Garras do Eclipse)
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
aura(img, 330, 452, (170, 90, 255))
colar(img, sprite("darkness", 19, 340), 330, 452)
colar(img, sprite("alex", 22, 340, espelho=True), 640, 452)
faixa(img, "Garras do Eclipse", "SUPER!")
d = ImageDraw.Draw(img, "RGBA")
hud(d, "DARKNESS", "ALEX", 0.78, 0.62, 30, 85,
    pill_dir="SUPER PRONTO!")
texto(d, 480, 100, "baixo, baixo-frente, frente ×2 + ESPECIAL (70)",
      LAV, 19, "ma")
selo(d, "251 · espelho 0.62.0, não é captura", y=132)
img.save(OUT / "251-super-darkness-congelada.png")

# 252 SDM DO BATUTA (vida <= 25%, +35% de dano)
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
aura(img, 330, 452, (235, 60, 40))
colar(img, sprite("batuta", 19, 340), 330, 452)
colar(img, sprite("mushi", 22, 340, espelho=True), 640, 452)
faixa(img, "Terremoto Death Metal", "SDM · GOLPE DE DESESPERO!",
      sdm=True)
d = ImageDraw.Draw(img, "RGBA")
hud(d, "BATUTA", "MUSHI", 0.20, 0.55, 30, 75,
    pill_dir="SUPER PRONTO!")
texto(d, 480, 100, "vida até 25%: SDM +35% de dano (28 → 38)",
      (255, 170, 140), 19, "ma")
selo(d, "252 · espelho 0.62.0, não é captura", y=132)
img.save(OUT / "252-sdm-batuta.png")

# 253 COMANDOS/TELA DE BAIXO + NOME DO ELENCO
img = tela_base()
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 14, "SUPER DO ELENCO · COMANDOS", BRANCO, 34, "ma")
caixa(d, 40, 64, 560, 150, OURO)
texto(d, 60, 78, "COMANDOS (página 1)", OURO, 20)
for i, linha in enumerate((
        "SUPER: baixo,baixo-frente,frente x2 + X (70)",
        "Vida até 25%: SDM +35% · cancela soco/chute",
        "que acertou · marca 70 e SUPER PRONTO no HUD")):
    texto(d, 60, 112 + i * 32, linha,
          (255, 220, 80) if i < 2 else BRANCO, 19)
caixa(d, 620, 64, 300, 150, (139, 92, 246))
texto(d, 640, 78, "TELA DE BAIXO", OURO, 20)
texto(d, 640, 112, "SUPER 70 Garras do", (255, 220, 80), 18)
texto(d, 640, 140, "Eclipse: baixo,frente", (255, 220, 80), 18)
texto(d, 640, 168, "x2+X · SUPER PRONTO!", (255, 220, 80), 18)
elenco = [("darkness", "Garras do Eclipse", 24),
          ("batuta", "Terremoto Death Metal", 28),
          ("nuscas", "Redemoinho Samambaia", 23),
          ("piu", "Beat do Pato Supremo", 22),
          ("mushi", "Técnica Suprema do Judô", 27),
          ("alex", "Sumiço Dramático Final", 23)]
caixa(d, 24, 232, 912, 252)
for i, (nome, golpe, dano) in enumerate(elenco):
    cx = 105 + i * 152
    colar(img, sprite(nome, 19, 150), cx, 420)
    texto(d, cx, 428, nome.upper(), BRANCO, 16, "ma")
    # nome do golpe em duas linhas curtas
    palavras = golpe.split()
    meio = (len(palavras) + 1) // 2
    texto(d, cx, 450, " ".join(palavras[:meio]), OURO, 13, "ma")
    texto(d, cx, 466, " ".join(palavras[meio:]), OURO, 13, "ma")
selo(d, "253 · espelho 0.62.0, não é captura")
img.save(OUT / "253-super-comandos-elenco.png")
print("renders 251-253 ok")
