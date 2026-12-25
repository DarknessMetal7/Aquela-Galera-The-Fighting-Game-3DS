#!/usr/bin/env python3
"""Renders-espelho 196-198 (0.45.0 SONS + ATTRACT + SELECAO,
NAO sao capturas do 3DS): 196 selecao com retrato grande
nos cantos de cima, sprites frente a frente, grade e SEM
nome de roupa; 197 tela de baixo com COMANDOS DELE do
Darkness (barrinhas coloridas, sem roupa, estilo no lugar);
198 attract em rotacao (Darkness x Alex na Usina) com a
faixa de demonstracao. Sprites/retratos reais do gfx/."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
OUT = BASE / "renders"
src = (BASE / "source" / "main.c").read_text()
assert '#define VERSAO_JOGO "0.45.0"' in src
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21)
VERM = (248, 113, 113)
LAV = (216, 180, 254)
NOMES = ["darkness", "batuta", "nuscas", "piu", "mushi", "alex"]


def fonte(tam):
    return ImageFont.truetype(BOLD, tam)


def fundo(tela):
    d = ImageDraw.Draw(tela, "RGBA")
    for y in range(540):
        t = y / 540
        d.line([(0, y), (960, y)],
               fill=(int(16 + 30 * t), int(6 + 8 * t),
                     int(40 - 14 * t), 255))
    d.polygon([(0, 452), (960, 388), (960, 412), (0, 476)],
              fill=(109, 40, 217, 60))
    d.polygon([(0, 476), (960, 412), (960, 436), (0, 500)],
              fill=(185, 28, 28, 55))
    d.line([(0, 452), (960, 388)], fill=OURO + (140,), width=2)
    return d


def sprite(nome, fnum, altura, virado=1):
    im = Image.open(GFX / f"{nome}_f{fnum:02d}.png").convert("RGBA")
    esc = altura / im.height
    im = im.resize((max(1, round(im.width * esc)), altura),
                   Image.LANCZOS)
    if virado < 0:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return im


def colar(tela, im, cx, pes):
    tela.alpha_composite(im, (round(cx - im.width / 2),
                              round(pes - im.height)))


def retrato(tela, nome, x, y, lado, cor):
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([x - 3, y - 3, x + lado + 3, y + lado + 3],
                fill=cor + (255,))
    d.rectangle([x, y, x + lado, y + lado], fill=(26, 12, 48, 255))
    im = Image.open(GFX / f"retrato_{nome}.png").convert("RGBA")
    im = im.resize((lado - 4, lado - 4), Image.NEAREST)
    tela.alpha_composite(im, (round(x) + 2, round(y) + 2))


def texto(d, s, x, y, tam, cor, ancora="mm"):
    d.text((x, y), s, font=fonte(tam), fill=cor, anchor=ancora,
           stroke_width=2 if tam >= 26 else 0,
           stroke_fill=(20, 8, 40, 255))


# ---------- 196 selecao: retrato grande, sem roupa ----------
tela = Image.new("RGBA", (960, 540), (10, 5, 26, 255))
d = fundo(tela)
d.rectangle([240, 0, 720, 452], fill=(6, 3, 16, 96))
# retratos grandes nos cantos (antes do sprite, rosto livre)
d.rectangle([12, 8, 132, 128], outline=OURO + (180,), width=2)
retrato(tela, "darkness", 16, 12, 112, OURO)
d.rectangle([828, 8, 948, 128], outline=VERM + (140,), width=2)
im = Image.open(GFX / "retrato_alex.png").convert("RGBA")
im = im.transpose(Image.FLIP_LEFT_RIGHT).resize((108, 108),
                                                Image.NEAREST)
d.rectangle([829, 9, 947, 127], fill=VERM + (255,))
d.rectangle([832, 12, 944, 124], fill=(26, 12, 48, 255))
tela.alpha_composite(im, (834, 14))
d = ImageDraw.Draw(tela, "RGBA")
colar(tela, sprite("darkness", 0, 392), 138, 492)
colar(tela, sprite("alex", 0, 392, -1), 822, 492)
d = ImageDraw.Draw(tela, "RGBA")
texto(d, "ARCADE 1 VS 1", 480, 96, 15, LAV)
# grade 6+10+10+6 simplificada fiel (7 lutadores + ?)
linhas = [6, 10, 10, 6]
idx = 0
for r, n in enumerate(linhas):
    larg = n * 38 + (n - 1) * 2
    x0, y0 = 480 - larg / 2, 150 + r * 66
    for c in range(n):
        x = x0 + c * 40
        if idx < 7:
            d.rectangle([x, y0, x + 38, y0 + 64],
                        fill=(24, 10, 46, 255),
                        outline=(190, 198, 220, 200))
            if idx < 6:
                # recorte rosto/ombros alto, igual a celula
                im = sprite(NOMES[idx], 0, 62)
                cx = im.width // 2
                im = im.crop((max(0, cx - 17), 0,
                              min(im.width, cx + 17), 62))
                tela.alpha_composite(im, (round(x) + 2,
                                          round(y0) + 1))
            else:  # Assombrado: sombra de olhos vermelhos
                d.rectangle([x + 2, y0 + 2, x + 36, y0 + 62],
                            fill=(8, 2, 18, 255))
                d.ellipse([x + 11, y0 + 10, x + 27, y0 + 34],
                          fill=(16, 7, 34, 255))
                d.line([(x + 14, y0 + 24), (x + 20, y0 + 21)],
                       fill=(255, 70, 70, 255), width=2)
                d.line([(x + 21, y0 + 21), (x + 27, y0 + 24)],
                       fill=(255, 70, 70, 255), width=2)
            if idx == 0:
                d.rectangle([x - 4, y0 - 4, x + 42, y0 + 68],
                            outline=OURO + (170,), width=2)
                d.rectangle([x - 2, y0 - 2, x + 40, y0 + 66],
                            outline=OURO + (255,), width=2)
                d.rectangle([x, y0, x + 20, y0 + 16],
                            fill=OURO + (255,))
                texto(d, "1P", x + 10, y0 + 13, 11, (30, 16, 8))
            if idx == 5:
                d.rectangle([x - 2, y0 - 2, x + 40, y0 + 66],
                            outline=VERM + (255,), width=2)
                d.rectangle([x + 18, y0, x + 38, y0 + 16],
                            fill=(220, 38, 38, 255))
                texto(d, "2P", x + 28, y0 + 13, 11, (255, 255, 255))
        else:
            d.rectangle([x, y0, x + 38, y0 + 64],
                        fill=(10, 8, 30, 220),
                        outline=(180, 190, 255, 140))
            texto(d, "?", x + 19, y0 + 43, 30, (167, 139, 250))
        idx += 1
# ? aleatorio central
d.rectangle([441, 216, 519, 346], fill=(14, 7, 30, 246),
            outline=(220, 38, 38, 255), width=2)
texto(d, "?", 480, 272, 72, (255, 255, 255))
texto(d, "ALEATÓRIO", 480, 330, 12, (255, 255, 255))
# nomes + apelidos com fundo legivel (sem roupa)
for cx, nome, sub, cor in (
        (138, "DARKNESS", "Of The Moon - Magia das Trevas", OURO),
        (822, "ALEX", "Freire - Sumiço Dramático", VERM)):
    d.rectangle([cx - 132, 428, cx + 132, 472],
                fill=(8, 4, 24, 205))
    d.rectangle([cx - 132, 428, cx + 132, 431], fill=cor + (255,))
    d.rectangle([cx - 132, 469, cx + 132, 472], fill=cor + (255,))
    texto(d, nome, cx, 450, 38, (255, 255, 255))
    d.rectangle([cx - 132, 474, cx + 132, 494],
                fill=(8, 4, 24, 175))
    texto(d, sub, cx, 484, 13, LAV)
texto(d, "VS", 480, 440, 36, OURO)
d.rectangle([350, 468, 610, 520], fill=(109, 40, 217, 244),
            outline=OURO + (255,), width=2)
texto(d, "LUTAR! >", 480, 494, 26, (255, 255, 255))
texto(d, "versão 0.45.0", 480, 530, 12, (150, 130, 185))
tela.convert("RGB").save(OUT / "196-selecao-retrato-grande.png")

# ---------- 197 tela de baixo: comandos dele ----------
tela = Image.new("RGBA", (960, 540), (6, 3, 16, 255))
d = fundo(tela)
# tela de baixo 320x240 em escala 2, centrada
bx, by, esc = 160, 30, 2
d.rectangle([bx - 4, by - 4, bx + 644, by + 484],
            outline=(139, 92, 246, 255), width=3)
for yy in range(240):
    t = yy / 240
    d.line([(bx, by + yy * esc), (bx + 640, by + yy * esc)],
           fill=(int(10 + 26 * t * t), int(6 + 4 * t),
                 int(34 - 12 * t), 255), width=esc)
for i in range(8):
    if i % 2 == 0:
        d.rectangle([bx + 12, by + (79 + i * 14) * esc,
                     bx + 628, by + (92 + i * 14) * esc],
                    fill=(34, 24, 58, 255))
    d.rectangle([bx + 12, by + (79 + i * 14) * esc, bx + 18,
                 by + (92 + i * 14) * esc],
                fill=(OURO if i % 2 == 0 else (168, 85, 247))
                + (220,))
retrato(tela, "darkness", bx + 16, by + 16, 100, OURO)
d = ImageDraw.Draw(tela, "RGBA")
texto(d, "DARKNESS OF THE MOON", bx + 140, by + 36, 24,
      (255, 255, 255), "la")
texto(d, "Of The Moon · Magia das Trevas", bx + 140, by + 66,
      17, LAV, "la")
texto(d, "Estilo: garra das trevas, teleporte", bx + 140,
      by + 96, 17, OURO, "la")
linhas_cmd = [
    ("COMANDOS DELE:", OURO),
    ("A soco  B chute (agachado = baixo)", (255, 255, 255)),
    ("X  TREVA: garra das trevas", (255, 255, 255)),
    ("Cima+X  Teleporte das Trevas (20)", LAV),
    ("Frente+X x3  Garra: rasgo>cruzado>gancho (20)", LAV),
    ("Trás+X  Passo Sombrio invuln. (20)", LAV),
    ("Baixo+X forte (50) · Baixo+Y MAX (50) · A+B CD",
     (255, 210, 60)),
    ("Y  Provocação sombria (+energia, provoca)",
     (255, 255, 255)),
    ("Tocou? repete Frente+X p/ emendar a garra",
     (200, 180, 230)),
    ("Garra tempos: rasgo 5/4/9 cruzado 6/4/10 gancho 7/5/14",
     (74, 222, 128)),
]
for i, (s, cor) in enumerate(linhas_cmd):
    texto(d, s, bx + 24, by + (72 + i * 14) * esc - 6, 17, cor,
          "la")
texto(d, "Guarda drena defendendo; zerou, tonto ~1s",
      bx + 24, by + 212 * esc - 6, 17, (200, 180, 230), "la")
texto(d, "tela de baixo (espelho) · sem roupa, comandos dele",
      480, 528, 15, LAV)
tela.convert("RGB").save(OUT / "197-baixo-comandos-dele.png")

# ---------- 198 attract: demonstracao em rotacao ----------
tela = Image.new("RGBA", (960, 540), (12, 6, 28, 255))
d = fundo(tela)
# palco da Usina simplificado: letreiro + piso
texto(d, "USINA DO METAL", 480, 118, 44, (255, 90, 180))
d.rectangle([0, 452, 960, 540], fill=(8, 4, 20, 255))
d.line([(0, 452), (960, 452)], fill=(255, 220, 150, 160),
       width=3)
for i in range(-6, 7):
    d.line([(480 + i * 70, 452), (480 + i * 165, 540)],
           fill=(255, 255, 255, 26))
colar(tela, sprite("darkness", 14, 330), 330, 452)
colar(tela, sprite("alex", 0, 330, -1), 640, 452)
d = ImageDraw.Draw(tela, "RGBA")
# HUD retrato opcao A simplificado
retrato(tela, "darkness", 24, 24, 64, OURO)
retrato(tela, "alex", 872, 24, 64, VERM)
d.rectangle([96, 30, 430, 48], fill=(74, 222, 128, 255),
            outline=(255, 255, 255, 255))
d.rectangle([530, 30, 864, 48], fill=(74, 222, 128, 255),
            outline=(255, 255, 255, 255))
texto(d, "60", 480, 52, 40, (255, 255, 255))
# faixa da demonstracao
d.rectangle([180, 470, 780, 514], fill=(10, 5, 26, 235),
            outline=OURO + (255,), width=2)
texto(d, "DEMONSTRAÇÃO · APERTE A PARA JOGAR", 480, 492, 24,
      OURO)
texto(d, "attract em rotação: pares e cenários variados, "
         "sem tocar no placar", 480, 528, 15, LAV)
tela.convert("RGB").save(OUT / "198-attract-rotacao.png")
print("renders 196-198 gerados (espelho, nao captura)")
