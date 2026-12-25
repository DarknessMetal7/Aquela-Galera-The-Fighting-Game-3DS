#!/usr/bin/env python3
"""Renders-espelho SEM overlay de expressao (NAO e captura
do 3DS): o overlay por codigo sobre o rosto
(desenharExpressaoM: sobrancelha/olho/boca grossos) foi
removido do main.c porque virava rabisco; a expressao mora
so nos sprites sutis de tools/expressoes_faciais.py
(serio idle, esforco golpe, dor apanhando, sorriso so
taunt/vitoria). Aqui NADA e desenhado sobre o rosto; o
unico desenho por codigo da cena 105 e o suor do Piu
atrapalhado, espelhando a geometria nova do
desenharEstiloM (gotas atras/acima da cabeca)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from PIL import ImageDraw
from gerar_renders_v21 import (CHAO, altura, palco, sombra,
                               colar, impacto, hud, salvar)


def suor_piu(tela, cx, virado):
    """Espelho do suor no desenharEstiloM: gx=cx-virado*
    (64+g2*10), gy=pes-altura*0.92-g2*10 (pes=CHAO, bob=0)."""
    d = ImageDraw.Draw(tela, "RGBA")
    for g2 in range(3):
        gx = cx - virado * (64 + g2 * 10)
        gy = CHAO - altura(1.0) * 0.92 - g2 * 10
        d.polygon([(gx, gy - 9), (gx - 5, gy + 5),
                   (gx + 5, gy + 5)], fill=(125, 211, 252, 225))
        d.ellipse([gx - 5, gy + 2, gx + 5, gy + 10],
                  fill=(125, 211, 252, 225))


def cena105():  # golpe esforco x hit dor, rosto limpo
    tela = palco()
    sombra(tela, 345); sombra(tela, 545)
    colar(tela, "alex_f15.png", 345, altura(1.04), 1, .9183)
    colar(tela, "piu_f20.png", 545, altura(1.0), -1, .9375)
    suor_piu(tela, 545, -1)
    impacto(tela, 468, CHAO - 262, 1, 1.15, (255, 90, 40))
    hud(tela, "ALEX", "PIU",
        "RENDER-ESPELHO - sem overlay: esforco e dor so no sprite",
        hp=(1.0, .78))
    salvar(tela, "105-luta-sem-overlay-expressao.png")


def cena106():  # elenco em guarda serio, sem rabisco
    tela = palco("cenario_treino.png")
    nomes = [("alex", 1.04, 1.0), ("batuta", 1.06, .88),
             ("darkness", 1.02, 1.0), ("mushi", 1.06, 1.0),
             ("nuscas", 1.0, 1.0), ("piu", 1.0, 1.0)]
    for i, (quem, esc, larg) in enumerate(nomes):
        cx = 105 + i * 150
        sombra(tela, cx, 62)
        colar(tela, f"{quem}_f00.png", cx, altura(esc) * .82, 1,
              1.0, larg=larg)
    hud(tela, "AQUELA GALERA", "",
        "RENDER-ESPELHO - elenco serio, nenhum overlay no rosto")
    salvar(tela, "106-elenco-sem-overlay-expressao.png")


if __name__ == "__main__":
    cena105(); cena106()
