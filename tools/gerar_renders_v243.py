#!/usr/bin/env python3
"""Renders-espelho 0.24.3 (NAO e captura do 3DS): todos na
proporcao do Darkness (escala 1,02 e idle 95x208 pra todos),
Alex de paleto poser + camiseta branca sem camisa metal e
Darkness arranhando de garra (nunca punho). Sprites reais do
gfx/ ja ajustados, mesma geometria do main.c."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from PIL import Image, ImageDraw, ImageFont
from gerar_renders_v21 import (BOLD, CHAO, altura, palco, sombra,
                               hud, salvar, colar)
from gerar_renders_v22 import faixa

ALT = altura(1.02)  # 353,85 pra todos
NOMES = ("DARKNESS", "BATUTA", "NUSCAS", "PIU", "MUSHI", "ALEX")
ARQ = ("darkness", "batuta", "nuscas", "piu", "mushi", "alex")
CORES = ((170, 90, 255), (255, 150, 50), (74, 222, 128),
         (56, 189, 248), (255, 220, 60), (255, 90, 40))


def cena107():
    # elenco mesma linha: mesma altura, mesma largura de idle
    tela = palco()
    d = ImageDraw.Draw(tela, "RGBA")
    fator = 0.70
    for q in range(6):
        cx = 85 + q * 158
        alt = ALT * fator
        sombra(tela, cx, round(76 * ALT / 350 * fator))
        colar(tela, f"{ARQ[q]}_f00.png", cx, alt,
              1 if q < 3 else -1, 1.0)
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
               anchor="ma", stroke_width=2, stroke_fill=(5, 3, 16))
        d.text((cx, CHAO + 27), "1,02 - 353,9px",
               font=ImageFont.truetype(BOLD, 17), fill=CORES[q],
               anchor="ma", stroke_width=2, stroke_fill=(5, 3, 16))
    d.line([0, CHAO, 960, CHAO], fill=(255, 220, 150, 220), width=3)
    faixa(tela, "RENDER-ESPELHO 0.24.3 - todos na proporcao do "
                "Darkness (x0,70)")
    salvar(tela, "107-elenco-mesma-proporcao.png")


def cena108():
    # Alex poser em varias poses: paleto + camiseta branca
    tela = palco("cenario_treino.png")
    d = ImageDraw.Draw(tela, "RGBA")
    poses = [(0, "guarda"), (15, "golpe"), (17, "chute"),
             (28, "vitoria")]
    for i, (f, rotulo) in enumerate(poses):
        cx = 130 + i * 235
        sombra(tela, cx, 72)
        colar(tela, f"alex_f{f:02d}.png", cx, ALT * 0.78, 1,
              1.0 if f != 15 else 0.9183)
        d.text((cx, CHAO + 8), rotulo,
               font=ImageFont.truetype(BOLD, 20), fill="white",
               anchor="ma", stroke_width=2, stroke_fill=(5, 3, 16))
    hud(tela, "ALEX", "ALEX",
        "RENDER-ESPELHO 0.24.3 - Alex paleto poser, sem camisa metal",
        hp=(1.0, 1.0))
    salvar(tela, "108-alex-paleto-poser.png")


def cena109():
    # Darkness arranhando: antecipacao, arranhao e garra x3
    tela = palco()
    d = ImageDraw.Draw(tela, "RGBA")
    poses = [(37, "antecipacao"), (15, "arranhao (A)"),
             (19, "garra das trevas")]
    for i, (f, rotulo) in enumerate(poses):
        cx = 180 + i * 300
        sombra(tela, cx, 72)
        colar(tela, f"darkness_f{f:02d}.png", cx, ALT * 0.80, 1,
              1.0 if f == 37 else 0.9183 if f == 15 else 0.9712)
        d.text((cx, CHAO + 8), rotulo,
               font=ImageFont.truetype(BOLD, 20), fill="white",
               anchor="ma", stroke_width=2, stroke_fill=(5, 3, 16))
    hud(tela, "DARKNESS", "DARKNESS",
        "RENDER-ESPELHO 0.24.3 - Darkness garra arranhando, nunca punho",
        hp=(1.0, 1.0))
    salvar(tela, "109-darkness-garra-arranhao.png")


def cena110():
    # luta: arranhao do Darkness no Alex de paleto, mesmo tamanho
    tela = palco()
    sombra(tela, 330, 77)
    sombra(tela, 640, 77)
    colar(tela, "darkness_f15.png", 330, ALT, 1, 0.9183)
    colar(tela, "alex_f20.png", 640, ALT, -1, 0.9375, flash=True)
    hud(tela, "DARKNESS", "ALEX",
        "RENDER-ESPELHO 0.24.3 - mesmo tamanho, garra x paleto poser",
        hp=(1.0, 0.82))
    salvar(tela, "110-luta-garra-alex-paleto.png")


if __name__ == "__main__":
    cena107(); cena108(); cena109(); cena110()
