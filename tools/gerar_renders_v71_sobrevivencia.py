#!/usr/bin/env python3
"""Renders-espelho 281-283 (0.71.0 MODO SOBREVIVENCIA,
NAO sao capturas do 3DS): 281 menu 9 itens + selecao
onda 1 fixa; 282 luta onda 6 (Darkness penultimo) com
HUD onda/pontos; 283 fim da corrida com recorde.
Sprites reais de gfx/ sem deformar, HUD simplificado.
Guardados (Regra 3 imagens/3h)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"; OUT = BASE / "renders"
src = (BASE / "source/main.c").read_text()
assert '#define VERSAO_JOGO "0.71.0"' in src
assert "prepararSobrevivencia" in src
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21); BRANCO = (248, 246, 255)
VERM = (248, 113, 113); VERDE = (74, 222, 128)
ROXO = (139, 92, 246); AZUL = (96, 200, 250)
CINZA = (200, 180, 230)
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
def caixa(d, x, y, w, h, borda=ROXO, fundo=(8, 2, 20, 215)):
    d.rectangle([x, y, x + w, y + h], fill=fundo, outline=borda,
                width=3)
def selo(d, s):
    d.rectangle([14, 500, 14 + 11 * len(s), 530],
                fill=(0, 0, 0, 200), outline=OURO, width=2)
    texto(d, 22, 505, s, OURO, 17)
def colar(img, sp, cx, pes):
    img.alpha_composite(sp, (round(cx - sp.width / 2),
                             pes - sp.height))
def cenario(nome="cenario_bar.png"):
    img = Image.open(GFX / nome).convert("RGBA")
    return img.resize((960, 540), Image.LANCZOS)
def hud(d, ne, ve, nd, vd, onda, pontos):
    for x, nome, vida, lado in ((24, ne, ve, 0), (936, nd, vd, 1)):
        w = 360; x0 = x if lado == 0 else x - w
        caixa(d, x0, 18, w, 44)
        d.rectangle([x0 + 8, 44, x0 + 8 + (w - 16) * vida, 54],
                    fill=(82, 230, 142))
        texto(d, x0 + 10 if lado == 0 else x0 + w - 10, 22, nome,
              BRANCO, 20, "la" if lado == 0 else "ra")
    texto(d, 480, 20, "47", OURO, 30, "ma")
    texto(d, 34, 70, f"SOBREVIVENCIA - ONDA {onda}", OURO, 19)
    texto(d, 926, 70, f"PONTOS {pontos:06d}", OURO, 19, "ra")

# 281 menu 9 itens + selecao onda 1 fixa
img = cenario("cenario_terror.png"); d = ImageDraw.Draw(img, "RGBA")
d.rectangle([0, 0, 960, 540], fill=(8, 4, 24, 175))
texto(d, 480, 26, "MODO SOBREVIVENCIA", OURO, 36, "ma")
itens = [("ARCADE", "1v1 - 2v2 - 3v3 + chefao"),
         ("VS", "CPU ou jogador"),
         ("SOBREVIVENCIA", "ondas sem fim - cura ao vencer"),
         ("TREINO", "aprenda os golpes"),
         ("DESAFIOS", "35 sequencias"),
         ("REPLAY", "ultima luta"),
         ("PONTUACOES", "recordes"),
         ("OPCOES", "tempo, som e cenario"),
         ("CREDITOS", "quem fez o jogo")]
for i, (nome, desc) in enumerate(itens):
    y = 84 + i * 40; sel = i == 2
    caixa(d, 60, y, 500, 34, OURO if sel else ROXO,
          (80, 20, 90, 230) if sel else (8, 2, 20, 200))
    texto(d, 84, y + 6, nome, BRANCO if sel else CINZA, 20)
    texto(d, 544, y + 9, desc, OURO if sel else CINZA, 14, "ra")
colar(img, sprite("darkness", 0, 245), 720, 470)
colar(img, sprite("batuta", 0, 235, True), 875, 470)
caixa(d, 600, 84, 320, 44, OURO)
texto(d, 760, 94, "ONDA 1: BATUTA (fixa)", OURO, 19, "ma")
caixa(d, 600, 140, 320, 76, VERDE)
texto(d, 760, 150, "1 round por onda", VERDE, 18, "ma")
texto(d, 760, 176, "cura +30% ao vencer", VERDE, 18, "ma")
texto(d, 480, 458, "ciclo de 7: amigos > Darkness > Assombrado",
      CINZA, 19, "ma")
selo(d, "281 espelho: sobrevivencia menu e selecao")
img.save(OUT / "281-sobrevivencia-menu-selecao.png")

# 282 onda 6: Darkness penultimo, vida carregada
img = cenario(); d = ImageDraw.Draw(img, "RGBA")
hud(d, "MUSHI", 0.62, "DARKNESS", 0.85, 6, 18450)
colar(img, sprite("mushi", 0, 320), 300, 470)
colar(img, sprite("darkness", 14, 320, True), 660, 470)
caixa(d, 230, 92, 500, 44, OURO)
texto(d, 480, 102, "ONDA 6 - DARKNESS PENULTIMO", OURO, 22, "ma")
caixa(d, 180, 452, 600, 38, VERDE)
texto(d, 480, 460, "vida carregada: venceu, curou +30%, seguiu",
      VERDE, 19, "ma")
selo(d, "282 espelho: sobrevivencia onda 6 HUD")
img.save(OUT / "282-sobrevivencia-onda-hud.png")

# 283 fim da corrida: recorde novo
img = cenario("cenario_terror.png"); d = ImageDraw.Draw(img, "RGBA")
d.rectangle([0, 0, 960, 540], fill=(0, 0, 0, 185))
colar(img, sprite("alex", 28, 330), 250, 488)
texto(d, 655, 84, "FIM DA SOBREVIVENCIA", OURO, 34, "ma")
texto(d, 655, 136, "caiu na onda 9", BRANCO, 24, "ma")
texto(d, 655, 176, "ondas vencidas: 8", CINZA, 23, "ma")
texto(d, 655, 210, "pontos: 031250", CINZA, 23, "ma")
texto(d, 655, 248, "NOVO RECORDE!", OURO, 30, "ma")
caixa(d, 470, 320, 370, 56, OURO, (109, 40, 217, 255))
texto(d, 655, 334, "DE NOVO (A)", BRANCO, 26, "ma")
caixa(d, 520, 392, 270, 48, ROXO)
texto(d, 655, 403, "MENU (B)", BRANCO, 24, "ma")
texto(d, 480, 462, "recorde salvo no SD (arquivo proprio RFSV1)",
      CINZA, 18, "ma")
selo(d, "283 espelho: sobrevivencia fim e recorde")
img.save(OUT / "283-sobrevivencia-fim-recorde.png")
print("renders 281-283 ok")
