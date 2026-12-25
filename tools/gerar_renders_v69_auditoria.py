#!/usr/bin/env python3
"""Renders-espelho 275-277 (0.69.0 AUDITORIA CRASH/
PERFORMANCE OLD 3DS II, NAO sao capturas do 3DS):
275 Alex pulo-meio f51 com/sem sheet2 (fallback f12,
sem indice fora do atlas); 276 aviso com contorno
(1 parse, mesmo visual) na luta; 277 painel da
auditoria. Sprites reais de gfx/, HUD simplificado."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"; OUT = BASE / "renders"
src = (BASE / "source/main.c").read_text()
assert '#define VERSAO_JOGO "0.69.0"' in src
assert "ATLAS_N1[6]={35,35,35,39,39,30}" in src
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21); BRANCO = (248, 246, 255)
VERM = (248, 113, 113); VERDE = (74, 222, 128)
ROXO = (139, 92, 246)
def fonte(t): return ImageFont.truetype(BOLD, t)
def sprite(nome, frame, altura, espelho=False):
    img = Image.open(GFX / f"{nome}_f{frame:02d}.png").convert("RGBA")
    img = img.resize((max(1, round(img.width * altura / img.height)),
                      altura), Image.LANCZOS)
    return img.transpose(Image.FLIP_LEFT_RIGHT) if espelho else img
def texto(d, x, y, s, cor=BRANCO, tam=24, ancora="la"):
    d.text((x + 2, y + 2), s, font=fonte(tam), fill=(0, 0, 0),
           anchor=ancora)
    d.text((x, y), s, font=fonte(tam), fill=cor, anchor=ancora)
def contorno(d, x, y, s, cor, cont, tam=54):
    for dx, dy in ((-3, 0), (3, 0), (0, -3), (0, 3)):
        d.text((x + dx, y + dy), s, font=fonte(tam), fill=cont,
               anchor="ma")
    d.text((x, y), s, font=fonte(tam), fill=cor, anchor="ma")
def caixa(d, x, y, w, h, borda=ROXO, fundo=(8, 2, 20, 215)):
    d.rectangle([x, y, x + w, y + h], fill=fundo, outline=borda,
                width=3)
def selo(d, s):
    d.rectangle([14, 500, 14 + 11 * len(s), 530], fill=(0, 0, 0, 200),
                outline=OURO, width=2)
    texto(d, 22, 505, s, OURO, 17)
def colar(img, sp, cx, pes):
    img.alpha_composite(sp, (round(cx - sp.width / 2),
                             pes - sp.height))
def cenario(nome="cenario_bar.png"):
    img = Image.open(GFX / nome).convert("RGBA")
    return img.resize((960, 540), Image.LANCZOS)
def hud(d, ne, ve, nd, vd):
    for x, nome, vida, lado in ((24, ne, ve, 0), (936, nd, vd, 1)):
        w = 360; x0 = x if lado == 0 else x - w
        caixa(d, x0, 18, w, 44)
        d.rectangle([x0 + 8, 44, x0 + 8 + (w - 16) * vida, 54],
                    fill=(82, 230, 142))
        texto(d, x0 + 10 if lado == 0 else x0 + w - 10, 22, nome,
              BRANCO, 20, "la" if lado == 0 else "ra")
    texto(d, 480, 20, "99", OURO, 30, "ma")

# 275 Alex f51: normal (sheet2/21) x sem sheet2 (f12)
img = cenario(); d = ImageDraw.Draw(img, "RGBA")
hud(d, "ALEX", 1.0, "ALEX", 1.0)
colar(img, sprite("alex", 51, 320), 300, 460)
colar(img, sprite("alex", 12, 320, True), 660, 460)
caixa(d, 90, 92, 420, 44, VERDE)
texto(d, 300, 102, "normal: f51 (sheet2/21)", VERDE, 21, "ma")
caixa(d, 450, 92, 420, 44, OURO)
texto(d, 660, 102, "sem sheet2: f12 do sheet1", OURO, 21, "ma")
caixa(d, 180, 462, 600, 36, VERM)
texto(d, 480, 470, "antes: indice 30 num atlas de 30 = fora do limite",
      VERM, 19, "ma")
selo(d, "275 espelho: Alex f51 fallback seguro")
img.save(OUT / "275-alex-f51-sem-sheet2.png")

# 276 aviso com contorno na luta (1 parse, mesmo visual)
img = cenario(); d = ImageDraw.Draw(img, "RGBA")
hud(d, "DARKNESS", 0.8, "ALEX", 0.35)
colar(img, sprite("darkness", 19, 330), 330, 470)
colar(img, sprite("alex", 20, 320, True), 640, 470)
contorno(d, 480, 120, "CONTRA-ATAQUE!", OURO, (90, 40, 0), 52)
caixa(d, 180, 452, 600, 40, VERDE)
texto(d, 480, 461, "contorno: 5 parses -> 1 parse (mesmo visual)",
      VERDE, 20, "ma")
selo(d, "276 espelho: texto com contorno leve")
img.save(OUT / "276-texto-contorno-1-parse.png")

# 277 painel da auditoria
img = cenario(); d = ImageDraw.Draw(img, "RGBA")
d.rectangle([0, 0, 960, 540], fill=(0, 0, 0, 165))
caixa(d, 150, 40, 660, 452, OURO, (14, 7, 30, 238))
texto(d, 480, 58, "AUDITORIA 0.69.0 — OLD 3DS", BRANCO, 34, "ma")
linhas = [
    ("Atlas validado: 1440 casos simulados", VERDE),
    ("Alex f51 sem sheet2 cai no f12 (sem crash)", VERDE),
    ("Save que nao cabe nao grava nada", VERDE),
    ("Texto com contorno: 1 parse", VERDE),
    ("Seno do desenho por tabela (erro < 0,0001)", VERDE),
    ("Nenhum PNG novo · gfx.zip 384 · 64MB", OURO),
    ("Falta: build no CI + teste no 3DS real", VERM),
]
for i, (s, cor) in enumerate(linhas):
    texto(d, 190, 122 + i * 48, "✓ " + s, cor, 23)
colar(img, sprite("darkness", 0, 210), 850, 500)
selo(d, "277 espelho: painel da auditoria")
img.save(OUT / "277-auditoria-crash-perf-painel.png")
print("renders 275-277 ok")
