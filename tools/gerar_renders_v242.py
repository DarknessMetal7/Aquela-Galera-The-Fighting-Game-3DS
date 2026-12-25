#!/usr/bin/env python3
"""Renders-espelho 0.24.2 (NAO e captura do 3DS): Piu no
tamanho certo (escala da ficha 0.88 -> 1.00, altura de luta
326,9 -> 350,0 px virtuais; Mushi/Batuta 1.06 = 361,6,
Darkness 1.02 = 353,9, Nuscas 1.00 = 350,0, Alex 1.04 =
357,7) e rastro afilado do chute no lugar do arco
semicircular grosso. Mesma geometria do main.c
(rastroTrajetoriaM: segmentos curtos com vao atras do pe,
espessura/alfa caindo, raio encolhendo pra cauda voltar pro
corpo, miolo creme + 2 speedlines internas). Sprites e
cenario reais do gfx/, Batuta largura x0.88."""
import math, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from PIL import Image, ImageDraw, ImageFont
from gerar_renders_v21 import (GFX, BOLD, CHAO, altura, palco,
                               sombra, hud, salvar, colar)
from gerar_renders_v22 import faixa
from gerar_renders_v23 import expressao

random.seed(242)
ESCALAS = (1.02, 1.06, 1.00, 1.00, 1.06, 1.04)
ALT = {q: altura(e) for q, e in enumerate(ESCALAS)}
NOMES = ("DARKNESS", "BATUTA", "NUSCAS", "PIU", "MUSHI", "ALEX")
ARQ = ("darkness", "batuta", "nuscas", "piu", "mushi", "alex")
CORES = ((170, 90, 255), (255, 150, 50), (74, 222, 128),
         (56, 189, 248), (255, 220, 60), (255, 90, 40))


def rastro(tela, cx, cy, raio, a_atual, dir_mov, cor, alfa_base,
           esp_base, n_seg, passo, encolhe, y_max):
    """Espelho de rastroTrajetoriaM do main.c."""
    camada = Image.new("RGBA", tela.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    for k in range(n_seg):
        q = k / (n_seg - 1) if n_seg > 1 else 0
        a1 = a_atual - dir_mov * (0.01 + k * passo)
        a0 = a1 - dir_mov * passo * 0.88
        r = raio * (1.0 - encolhe * k)
        esp = esp_base * (1.0 - 0.78 * q)
        alfa = int(alfa_base * (1.0 - 0.85 * q))
        if alfa <= 0 or esp < 0.8:
            continue
        y0 = min(cy + math.sin(a0) * r * 0.92, y_max)
        y1 = min(cy + math.sin(a1) * r * 0.92, y_max)
        d.line([cx + math.cos(a0) * r, y0,
                cx + math.cos(a1) * r, y1],
               fill=cor + (alfa,), width=max(1, round(esp)))
    tela.alpha_composite(camada)


def rastro_chute(tela, cx, alt, cor, pr=0.5, virado=1):
    """Espelho do bloco do golpe (chute em pe) do main.c:
    centro no quadril, raio ate o pe estendido."""
    cx_a = cx - virado * alt * 0.04
    cy_a = CHAO - alt * 0.50
    raio = alt * 0.56
    a_dir = -0.78 - pr * 0.24
    a_c = a_dir if virado > 0 else math.pi - a_dir
    dir_mov = -virado
    rastro(tela, cx_a, cy_a, raio * 0.80, a_c - dir_mov * 0.08,
           dir_mov, cor, 150, 4.0, 4, 0.12, 0.10, CHAO - 2)
    rastro(tela, cx_a, cy_a, raio * 0.62, a_c - dir_mov * 0.16,
           dir_mov, cor, 110, 3.0, 3, 0.12, 0.10, CHAO - 2)
    rastro(tela, cx_a, cy_a, raio, a_c, dir_mov, cor, 225,
           11.0, 6, 0.12, 0.10, CHAO - 2)
    rastro(tela, cx_a, cy_a, raio, a_c, dir_mov,
           (255, 240, 200), 205, 4.5, 5, 0.12, 0.10, CHAO - 2)


def cena103():
    # Piu (1.00, 350,0) no chute rodado ativo contra o Mushi
    # (1.06, 361,6) em guarda: rastro afilado atras do pe,
    # sem meio circulo; sombras 76 x 78,5 (sem desconto)
    tela = palco()
    sombra(tela, 340, 76)
    sombra(tela, 650, 79)
    colar(tela, "piu_f17.png", 340, ALT[3], 1, .9615)
    colar(tela, "mushi_f22.png", 650, ALT[4], -1, .9712)
    rastro_chute(tela, 340, ALT[3], CORES[3])
    expressao(tela, 340, ALT[3], 20, "esforco")
    expressao(tela, 650, ALT[4], 26, "tensao", virado=-1)
    hud(tela, "PIU", "MUSHI",
        "RENDER-ESPELHO 0.24.2 - Piu 1.00: rastro afilado do pe",
        hp=(1.0, 1.0))
    salvar(tela, "103-piu-chute-rastro-mushi.png")


def cena104():
    # elenco na mesma linha do chao, medindo as alturas de
    # luta: reducao uniforme x0,70 pra caberem os 6 lado a
    # lado (a proporcao entre eles e a do jogo); rotulo com
    # escala da ficha e altura real em px virtuais
    tela = palco()
    d = ImageDraw.Draw(tela, "RGBA")
    fator = 0.70
    for q in range(6):
        cx = 85 + q * 158
        alt = ALT[q] * fator
        sombra(tela, cx, round(76 * ALT[q] / 350 * fator))
        colar(tela, f"{ARQ[q]}_f00.png", cx, alt,
              1 if q < 3 else -1, 1.0,
              larg=.88 if q == 1 else 1.0)
        # regua ao lado: do chao ate o topo da altura
        x_regua = cx + 62
        topo = CHAO - alt
        d.line([x_regua, CHAO, x_regua, topo],
               fill=CORES[q] + (235,), width=3)
        d.line([x_regua - 7, topo, x_regua + 7, topo],
               fill=CORES[q] + (235,), width=3)
        d.line([x_regua - 7, CHAO, x_regua + 7, CHAO],
               fill=CORES[q] + (235,), width=3)
        d.text((cx, CHAO + 5), NOMES[q],
               font=ImageFont.truetype(BOLD, 19), fill="white",
               anchor="ma", stroke_width=2,
               stroke_fill=(5, 3, 16))
        d.text((cx, CHAO + 27),
               f"{ESCALAS[q]:.2f} - {ALT[q]:.1f}px".replace(".", ","),
               font=ImageFont.truetype(BOLD, 17),
               fill=CORES[q], anchor="ma", stroke_width=2,
               stroke_fill=(5, 3, 16))
    # linha do chao comum bem marcada
    d.line([0, CHAO, 960, CHAO], fill=(255, 220, 150, 220),
           width=3)
    faixa(tela, "RENDER-ESPELHO 0.24.2 - elenco mesma linha, "
                "regua = altura de luta (x0,70)")
    salvar(tela, "104-elenco-alturas.png")


if __name__ == "__main__":
    cena103(); cena104()
