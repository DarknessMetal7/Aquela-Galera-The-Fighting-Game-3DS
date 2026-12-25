#!/usr/bin/env python3
"""Renders-espelho 278-280 (0.70.0 LIMPEZA SOCD,
NAO sao capturas do 3DS): 278 walk-block antes/
depois; 279 tabela dos eixos + diagonal; 280 todas
as fontes sem farm. Sprites reais de gfx/, HUD
simplificado. Guardados (Regra 3 imagens/3h)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"; OUT = BASE / "renders"
src = (BASE / "source/main.c").read_text()
assert '#define VERSAO_JOGO "0.70.0"' in src
assert "limparDirecoesSocd" in src
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21); BRANCO = (248, 246, 255)
VERM = (248, 113, 113); VERDE = (74, 222, 128)
ROXO = (139, 92, 246); AZUL = (96, 200, 250)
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
def hud(d, ne, ve, nd, vd):
    for x, nome, vida, lado in ((24, ne, ve, 0), (936, nd, vd, 1)):
        w = 360; x0 = x if lado == 0 else x - w
        caixa(d, x0, 18, w, 44)
        d.rectangle([x0 + 8, 44, x0 + 8 + (w - 16) * vida, 54],
                    fill=(82, 230, 142))
        texto(d, x0 + 10 if lado == 0 else x0 + w - 10, 22, nome,
              BRANCO, 20, "la" if lado == 0 else "ra")
    texto(d, 480, 20, "99", OURO, 30, "ma")
def seta(d, x, y, dirx, cor):
    d.line([x, y, x + 44 * dirx, y], fill=cor, width=7)
    d.polygon([(x + 44 * dirx, y - 11), (x + 44 * dirx, y + 11),
               (x + 62 * dirx, y)], fill=cor)

# 278 walk-block antes/depois
img = cenario(); d = ImageDraw.Draw(img, "RGBA")
hud(d, "MUSHI", 1.0, "ALEX", 0.85)
d.line([480, 80, 480, 470], fill=OURO, width=3)
colar(img, sprite("mushi", 14, 310), 170, 465)
colar(img, sprite("alex", 2, 310, True), 345, 465)
colar(img, sprite("mushi", 14, 310), 650, 465)
colar(img, sprite("alex", 0, 310, True), 825, 465)
seta(d, 300, 190, -1, AZUL); seta(d, 390, 190, 1, VERM)
seta(d, 780, 190, -1, AZUL); seta(d, 870, 190, 1, VERM)
caixa(d, 60, 92, 360, 42, VERM)
texto(d, 240, 101, "ANTES: tras+frente DEFENDE", VERM, 20, "ma")
caixa(d, 540, 92, 360, 42, VERDE)
texto(d, 720, 101, "DEPOIS: neutro, nao defende", VERDE, 20, "ma")
caixa(d, 150, 452, 660, 38, OURO)
texto(d, 480, 460, "D-pad pra tras + Circle Pad pra frente = neutro",
      OURO, 20, "ma")
selo(d, "278 espelho: SOCD walk-block antes/depois")
img.save(OUT / "278-socd-walk-block-antes-depois.png")

# 279 tabela dos eixos + diagonal intacta
img = cenario("cenario_treino.png"); d = ImageDraw.Draw(img, "RGBA")
hud(d, "DARKNESS", 1.0, "BATUTA", 1.0)
colar(img, sprite("darkness", 0, 320), 135, 470)
colar(img, sprite("batuta", 42, 250, True), 830, 470)
caixa(d, 180, 84, 600, 46, OURO)
texto(d, 480, 94, "DIRECOES OPOSTAS SE ANULAM (SOCD)", OURO, 24, "ma")
linhas = [("ESQUERDA + DIREITA  =  neutro", VERM),
          ("CIMA + BAIXO  =  neutro", VERM),
          ("baixo+tras  =  defende agachado", VERDE),
          ("soltou um lado, o outro volta", AZUL)]
for i, (s, cor) in enumerate(linhas):
    caixa(d, 270, 150 + i * 52, 420, 42, cor)
    texto(d, 480, 159 + i * 52, s, cor, 21, "ma")
selo(d, "279 espelho: SOCD tabela dos eixos")
img.save(OUT / "279-socd-tabela-eixos.png")

# 280 todas as fontes, sem farm
img = cenario("cenario_terror.png"); d = ImageDraw.Draw(img, "RGBA")
hud(d, "PIU", 0.9, "NUSCAS", 0.9)
colar(img, sprite("piu", 0, 300), 140, 470)
colar(img, sprite("nuscas", 0, 310, True), 825, 470)
caixa(d, 205, 84, 550, 46, OURO)
texto(d, 480, 94, "SOCD: TODAS AS FONTES, SEM FARM", OURO, 24, "ma")
linhas = [("D-pad + Circle Pad opostos: neutro", BRANCO),
          ("convidado PvP antigo: host limpa os bits", BRANCO),
          ("buffer frente + tras atual: neutro", BRANCO),
          ("dash/pulo: so direcao ativa no neutro", AZUL),
          ("defesa perfeita/hop: leem o bruto", VERDE)]
for i, (s, cor) in enumerate(linhas):
    caixa(d, 245, 148 + i * 52, 470, 42, cor)
    texto(d, 480, 157 + i * 52, s, cor, 20, "ma")
selo(d, "280 espelho: SOCD fontes sem farm")
img.save(OUT / "280-socd-fontes-sem-farm.png")
print("renders 278-280 ok")
