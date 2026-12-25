#!/usr/bin/env python3
"""Renders-espelho 266-268 (0.66.0 MODO DESAFIOS, NAO sao
capturas do 3DS): 266 menu com 8 itens (DESAFIOS entre
TREINO e REPLAY); 267 painel do desafio do Darkness
(garra 2/3, chips + dica); 268 DESAFIO COMPLETO do
Assombrado. Sprites reais de gfx/."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
BASE = Path(__file__).resolve().parent.parent
GFX = BASE/"gfx"; OUT = BASE/"renders"
src = (BASE/"source/main.c").read_text()
assert '#define VERSAO_JOGO "0.66.0"' in src
assert '"DESAFIOS"' in src and "DESAFIO COMPLETO!" in src
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21); BRANCO = (248, 246, 255)
VERDE = (74, 222, 128); ROXO = (139, 92, 246)
def fonte(t):
    return ImageFont.truetype(BOLD, t)
def sprite(nome, frame, altura, espelho=False):
    img = Image.open(GFX/f"{nome}_f{frame:02d}.png").convert("RGBA")
    img = img.resize((max(1, round(img.width*altura/img.height)),
                      altura), Image.LANCZOS)
    return img.transpose(Image.FLIP_LEFT_RIGHT) if espelho else img
def texto(d, x, y, s, cor=BRANCO, tam=24, ancora="la"):
    d.text((x+2, y+2), s, font=fonte(tam), fill=(0, 0, 0),
           anchor=ancora)
    d.text((x, y), s, font=fonte(tam), fill=cor, anchor=ancora)
def caixa(d, x, y, w, h, borda=ROXO, fundo=(12, 6, 28, 225)):
    d.rectangle([x, y, x+w, y+h], fill=fundo, outline=borda,
                width=3)
def selo(d, s, x=14):
    d.rectangle([x, 500, x+11*len(s), 530],
                fill=(0, 0, 0, 200), outline=OURO, width=2)
    texto(d, x+8, 505, s, OURO, 17)
def colar(img, sp, cx, pes):
    img.alpha_composite(sp, (round(cx-sp.width/2), pes-sp.height))
def cenario():
    img = Image.open(GFX/"cenario_treino.png").convert("RGBA")
    return img.resize((960, 540), Image.LANCZOS)

# 266 menu com 8 itens
img = cenario(); d = ImageDraw.Draw(img, "RGBA")
d.rectangle([0, 0, 960, 540], fill=(6, 3, 16, 150))
colar(img, sprite("batuta", 30, 273), 618, 530)
colar(img, sprite("alex", 30, 268, True), 884, 530)
colar(img, sprite("darkness", 30, 330), 752, 540)
logo = Image.open(GFX/"logo.png").convert("RGBA")
logo = logo.resize((392, round(392*logo.height/logo.width)),
                   Image.LANCZOS)
img.alpha_composite(logo, (92, 6))
itens = [("ARCADE", "1v1 · 2v2 · 3v3 + chefão"),
         ("VS", "CPU ou jogador"),
         ("TREINO", "aprenda os golpes"),
         ("DESAFIOS", "35 sequências · 7 feitas"),
         ("REPLAY", "jogue uma luta primeiro"),
         ("PONTUAÇÕES", "recordes"),
         ("OPÇÕES", "tempo, som e cenário"),
         ("CRÉDITOS", "quem fez o jogo")]
for i, (nome, desc) in enumerate(itens):
    y = 198+i*40; sel = i == 3
    d.rectangle([48, y, 528, y+36],
                fill=(90, 40, 140, 235) if sel else (24, 14, 48, 220),
                outline=OURO if sel else ROXO, width=2)
    texto(d, 128, y+6, nome, BRANCO if sel else (226, 216, 248), 23)
    texto(d, 488, y+9, desc,
          (255, 238, 238) if sel else (172, 158, 206), 14, "ra")
texto(d, 52, 518, "versão 0.66.0 · A confirma · B sai do jogo",
      (200, 180, 230), 14)
selo(d, "ESPELHO 0.66.0 - nao e captura", 600)
img.convert("RGB").save(OUT/"266-menu-desafios-8-itens.png")

# 267 painel: Darkness garra em sequencia 2/3
img = cenario(); d = ImageDraw.Draw(img, "RGBA")
colar(img, sprite("darkness", 42, 290), 520, 470)
colar(img, sprite("mushi", 23, 260, True), 790, 470)
caixa(d, 18, 196, 384, 124, OURO, (8, 2, 20, 215))
texto(d, 34, 206, "DESAFIO 4/5 · Garras em sequência", OURO, 18)
cx = 34
for i in range(3):
    larg = 72
    feito = i < 2; atual = i == 2
    caixa(d, cx, 236, larg, 36,
          VERDE if feito else OURO if atual else (110, 96, 150),
          (20, 80, 40, 230) if feito else
          (90, 64, 10, 230) if atual else (20, 14, 40, 220))
    texto(d, cx+larg/2, 245, "GARRA",
          (190, 242, 200) if feito else BRANCO, 16, "ma")
    cx += larg+14
    if i < 2:
        texto(d, cx-14, 244, ">", OURO, 17, "ma")
texto(d, 34, 282, "Frente+especial a cada acerto, até o gancho.",
      (216, 180, 254), 15)
texto(d, 34, 302, "feitos 7/35 · START troca · SELECT reposiciona",
      (170, 155, 205), 13)
selo(d, "ESPELHO 0.66.0 - nao e captura")
img.convert("RGB").save(OUT/"267-desafio-painel-garra-darkness.png")

# 268 desafio completo (Assombrado: estilo copiado)
img = cenario(); d = ImageDraw.Draw(img, "RGBA")
colar(img, sprite("alex", 42, 290), 520, 470)
colar(img, sprite("piu", 23, 260, True), 790, 470)
caixa(d, 18, 196, 384, 124, OURO, (8, 2, 20, 215))
texto(d, 34, 206, "DESAFIO 4/5 · Estilo copiado", OURO, 18)
texto(d, 386, 210, "FEITO", VERDE, 14, "ra")
cx = 34
for rotulo in ("SOCO", "ESPECIAL"):
    larg = 22+10*len(rotulo)
    caixa(d, cx, 236, larg, 36, VERDE, (20, 80, 40, 230))
    texto(d, cx+larg/2, 244, rotulo, (190, 242, 200), 16, "ma")
    cx += larg+14
texto(d, 34, 282, "O especial alterna o estilo copiado.",
      (216, 180, 254), 15)
texto(d, 34, 302, "feitos 8/35 · START troca · SELECT reposiciona",
      (170, 155, 205), 13)
texto(d, 480, 120, "DESAFIO COMPLETO!", VERDE, 46, "ma")
selo(d, "ESPELHO 0.66.0 - nao e captura")
img.convert("RGB").save(OUT/"268-desafio-completo-assombrado.png")
print("renders 266-268 ok")
