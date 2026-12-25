#!/usr/bin/env python3
"""Renders-espelho das expressoes faciais por acao (NAO e
captura do 3DS): sprites reais do gfx/ ja corrigidos por
tools/expressoes_faciais.py, geometria virtual 960x540 e
helpers de gerar_renders_v21.py. Sorriso so taunt/vitoria;
idle serio, golpe esforco, hit dor, block tensao, KO sem
sorriso. Batuta tamanho do Mushi, sem raposa."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from gerar_renders_v21 import (CHAO, altura, palco, sombra,
                               colar, impacto, hud, salvar)

# frac = FR_FRAC (frames_frac.json); f>=30 vale 1.0
def cena83():  # idle serio frente a frente
    tela = palco()
    sombra(tela, 330); sombra(tela, 630)
    colar(tela, "piu_f00.png", 330, altura(.94), 1, 1.0)
    colar(tela, "alex_f00.png", 630, altura(1.04), -1, 1.0)
    hud(tela, "PIU", "ALEX",
        "RENDER-ESPELHO - idle serio, sem sorriso permanente")
    salvar(tela, "83-expressao-idle-serio.png")

def cena84():  # golpe esforco x block tensao
    tela = palco()
    sombra(tela, 345); sombra(tela, 545)
    colar(tela, "mushi_f15.png", 345, altura(1.06), 1, .9183)
    colar(tela, "batuta_f22.png", 545, altura(1.06), -1, .9712,
          larg=.88)
    impacto(tela, 470, CHAO - 255, 1, 1.0)
    hud(tela, "MUSHI", "BATUTA",
        "RENDER-ESPELHO - golpe com esforco, defesa tensa",
        hp=(1.0, .94))
    salvar(tela, "84-expressao-golpe-esforco-block.png")

def cena85():  # hit dor
    tela = palco()
    sombra(tela, 345); sombra(tela, 540)
    colar(tela, "alex_f15.png", 345, altura(1.04), 1, .9183)
    colar(tela, "piu_f20.png", 540, altura(.94), -1, .9375,
          flash=True)
    impacto(tela, 468, CHAO - 262, 1, 1.15, (255, 90, 40))
    hud(tela, "ALEX", "PIU",
        "RENDER-ESPELHO - apanhando com dor, nada de sorriso",
        hp=(1.0, .78))
    salvar(tela, "85-expressao-hit-dor.png")

def cena86():  # taunt: sorriso liberado
    tela = palco()
    sombra(tela, 340); sombra(tela, 620)
    colar(tela, "piu_f27.png", 340, altura(.94), 1, .9808)
    colar(tela, "mushi_f00.png", 620, altura(1.06), -1, 1.0)
    hud(tela, "PIU", "MUSHI",
        "RENDER-ESPELHO - taunt: aqui o sorriso pode")
    salvar(tela, "86-expressao-taunt-sorriso.png")

def cena87():  # vitoria sorriso x KO no chao
    tela = palco()
    sombra(tela, 330); sombra(tela, 610, 110)
    colar(tela, "alex_f28.png", 330, altura(1.04), 1, 1.0)
    colar(tela, "batuta_f25.png", 610, altura(1.06), -1, .3413,
          larg=.88)
    hud(tela, "ALEX", "BATUTA",
        "RENDER-ESPELHO - vitoria sorrindo, KO sem sorriso",
        hp=(.62, 0.0))
    salvar(tela, "87-expressao-vitoria-ko.png")

def cena88():  # elenco idle serio (os 4 corrigidos + 2 serios)
    tela = palco("cenario_treino.png")
    nomes = [("alex", 1.04, 1.0), ("batuta", 1.06, .88),
             ("darkness", 1.02, 1.0), ("mushi", 1.06, 1.0),
             ("nuscas", 1.0, 1.0), ("piu", .94, 1.0)]
    for i, (quem, esc, larg) in enumerate(nomes):
        cx = 105 + i * 150
        sombra(tela, cx, 62)
        colar(tela, f"{quem}_f00.png", cx, altura(esc) * .82, 1,
              1.0, larg=larg)
    hud(tela, "AQUELA GALERA", "",
        "RENDER-ESPELHO - elenco em guarda: todo mundo serio")
    salvar(tela, "88-expressao-elenco-serio.png")

if __name__ == "__main__":
    cena83(); cena84(); cena85(); cena86(); cena87(); cena88()
