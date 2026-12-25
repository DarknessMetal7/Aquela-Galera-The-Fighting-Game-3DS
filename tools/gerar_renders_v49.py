#!/usr/bin/env python3
"""Renders-espelho 212-214 (0.49.0 BALANCEAMENTO POR
SIMULACAO, NAO sao capturas do 3DS): 212 matriz de
confrontos da simulacao (2000 partidas/confronto,
lendo os numeros do main.c via test_balanceamento);
213 antes (0.48.0) x depois (0.49.0) por lutador com
retratos reais do gfx/; 214 luta-espelho Piu x Batuta
na Usina com sprites reais e os ajustes escritos.
Layout 960x540."""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
OUT = BASE / "renders"
sys.path.insert(0, str(BASE / "tools"))
import test_balanceamento as tb  # noqa: E402

src = (BASE / "source" / "main.c").read_text()
assert '#define VERSAO_JOGO "0.49.0"' in src
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21)
LAV = (216, 180, 254)
BRANCO = (248, 246, 255)
VERDE = (74, 222, 128)
VERMELHO = (248, 113, 113)
FUNDO = (12, 7, 28, 255)
NOMES = [f["nome"] for f in tb.FICHAS]
ARQUIVOS = ["darkness", "batuta", "nuscas", "piu", "mushi", "alex"]
# 0.48.0, mesmo modelo/seed (documentado no teste)
ANTES = [52.1, 43.6, 59.5, 35.1, 33.4, 77.0]
geral, matriz = tb.simular(n=2000, exp_vel=1.0, seed=42)
DEPOIS = [g * 100 for g in geral]


def fonte(tam):
    return ImageFont.truetype(BOLD, tam)


def rotulo(d, x, y, texto, cor=OURO, tam=26):
    d.text((x + 2, y + 2), texto, font=fonte(tam), fill=(0, 0, 0))
    d.text((x, y), texto, font=fonte(tam), fill=cor)


def sprite(nome, frame, altura, espelho=False):
    img = Image.open(GFX / f"{nome}_f{frame:02d}.png").convert("RGBA")
    larg = round(img.width * altura / img.height)
    img = img.resize((larg, altura), Image.LANCZOS)
    if espelho:
        img = img.transpose(Image.FLIP_LEFT_RIGHT)
    return img


def retrato(nome, tam):
    img = Image.open(GFX / f"retrato_{nome}.png").convert("RGBA")
    return img.resize((tam, tam), Image.LANCZOS)


# 212: matriz de confrontos
tela = Image.new("RGBA", (960, 540), FUNDO)
d = ImageDraw.Draw(tela)
rotulo(d, 32, 20, "Balanceamento 0.49.0 — matriz da simulação", BRANCO, 32)
rotulo(d, 32, 60, "linha vence a coluna · 2000 partidas/confronto · "
       "render-espelho", LAV, 20)
x0, y0, cw, ch = 232, 110, 98, 56
for j, nome in enumerate(NOMES):
    rotulo(d, x0 + j * cw + 6, y0 - 26, nome[:4], OURO, 20)
rotulo(d, x0 + 6 * cw + 10, y0 - 26, "GERAL", OURO, 20)
for i, nome in enumerate(NOMES):
    y = y0 + i * ch
    tela.alpha_composite(retrato(ARQUIVOS[i], 48), (32, y + 4))
    rotulo(d, 88, y + 14, nome, BRANCO, 20)
    for j in range(6):
        x = x0 + j * cw
        if i == j:
            d.rectangle([x, y, x + cw - 6, y + ch - 6], fill=(40, 30, 70))
            rotulo(d, x + 34, y + 12, "—", LAV, 24)
        else:
            v = matriz[i][j] * 100
            cor = VERDE if v >= 50 else VERMELHO
            alfa = min(200, int(abs(v - 50) * 9) + 45)
            d.rectangle([x, y, x + cw - 6, y + ch - 6],
                        fill=cor + (alfa,) if False else
                        tuple(int(c * alfa / 255 + 18) for c in cor))
            rotulo(d, x + 22, y + 12, f"{v:.0f}%", BRANCO, 24)
    rotulo(d, x0 + 6 * cw + 14, y + 12, f"{DEPOIS[i]:.1f}%".replace(".", ","),
           OURO, 24)
rotulo(d, 32, 492, "antes: 33,4–77,0% · depois: 44,6–54,9% · "
       "Darkness intocado (âncora)", LAV, 21)
tela.convert("RGB").save(OUT / "212-balanceamento-matriz.png")

# 213: antes x depois por lutador
tela = Image.new("RGBA", (960, 540), FUNDO)
d = ImageDraw.Draw(tela)
rotulo(d, 32, 20, "Vitórias na simulação — antes × depois", BRANCO, 32)
rotulo(d, 32, 60, "cinza = 0.48.0 · verde = 0.49.0 · faixa ideal 40–60%",
       LAV, 20)
bx, bw = 300, 520  # barra de 0 a 100%
d.rectangle([bx + int(bw * .40), 100, bx + int(bw * .60), 486],
            fill=(30, 60, 44))
for v in (0, 25, 50, 75, 100):
    x = bx + int(bw * v / 100)
    d.line([x, 100, x, 486], fill=(90, 70, 140), width=1)
    rotulo(d, x - 14, 492, f"{v}%", LAV, 18)
for i, nome in enumerate(NOMES):
    y = 108 + i * 63
    tela.alpha_composite(retrato(ARQUIVOS[i], 52), (32, y))
    rotulo(d, 96, y + 12, nome, BRANCO, 22)
    d.rectangle([bx, y + 4, bx + int(bw * ANTES[i] / 100), y + 22],
                fill=(120, 112, 150))
    d.rectangle([bx, y + 28, bx + int(bw * DEPOIS[i] / 100), y + 46],
                fill=VERDE)
    rotulo(d, bx + int(bw * ANTES[i] / 100) + 8, y,
           f"{ANTES[i]:.1f}%".replace(".", ","), LAV, 19)
    rotulo(d, bx + int(bw * DEPOIS[i] / 100) + 8, y + 24,
           f"{DEPOIS[i]:.1f}%".replace(".", ","), VERDE, 19)
tela.convert("RGB").save(OUT / "213-balanceamento-antes-depois.png")

# 214: luta-espelho Piu x Batuta na Usina
fundo = Image.open(GFX / "cenario_bar.png").convert("RGBA")
tela = fundo.resize((960, 540), Image.LANCZOS)
piu = sprite("piu", 15, 340)
batuta = sprite("batuta", 20, 380, espelho=True)
tela.alpha_composite(piu, (190, 118))
tela.alpha_composite(batuta, (560, 130))
d = ImageDraw.Draw(tela)
d.rectangle([0, 0, 960, 64], fill=(10, 6, 24))
rotulo(d, 24, 14, "Piu × Batuta — o confronto mais ajustado", BRANCO, 28)
# barras de vida proporcionais (95 x 130)
for x, nome, hp, cor in ((40, "PIU 95", 95, (56, 189, 248)),
                         (560, "BATUTA 130", 130, (255, 150, 50))):
    d.rectangle([x, 76, x + 360, 100], fill=(40, 16, 24))
    d.rectangle([x, 76, x + int(360 * hp / 130), 100], fill=cor)
    rotulo(d, x + 8, 78, nome, BRANCO, 19)
d.rectangle([0, 462, 960, 540], fill=(10, 6, 24))
rotulo(d, 24, 470, "Piu: vida 90→95 · soco 4→5 · chute 6→7 · nota 10→11",
       (125, 211, 252), 21)
rotulo(d, 24, 500, "Batuta: vel 2,7→2,85 · Prensa 16→15 · Agarrão 18→17 "
       "(vida 130 fica)", (255, 190, 120), 21)
tela.convert("RGB").save(OUT / "214-luta-piu-batuta-balanceamento.png")
print("renders 212-214 gerados; depois:",
      " ".join(f"{n} {v:.1f}%" for n, v in zip(NOMES, DEPOIS)))
