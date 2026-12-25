#!/usr/bin/env python3
"""Retratos fixos do HUD Opcao A (0.24.4, escolha do Guigo
2026-12-17): quadrado de rosto/ombros abaixo da ponta externa
da barra de vida, foto FIXA (sem animacao), nome ao lado.

Gera gfx/retrato_<lutador>.png 64x64 a partir do sprite
existente f29 (idle/retrato) de cada lutador, recorte quadrado
nativo SEM redimensionar (sem esticar, sem borrao de upscale):
o jogo desenha 64px em ~31px reais da tela de cima (reducao).
O fundo roxo escuro (26,12,48) e a moldura amarela (esquerda)/
vermelha (direita) sao desenhados pelo main.c, igual ao
render-espelho Mobile 157. O Assombrado nao tem sprite: o
busto da sombra e desenhado por codigo no mesmo quadrado.

Recortes conferidos visualmente um a um (rosto inteiro, cabelo/
bone/bandana dentro, ombros embaixo, punho so na beirada):
x = inicio do quadrado 64x64 no topo do f29.
"""
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
LADO = 64
# ordem = indice do lutador no main.c (FICHAS 0..5)
# (nome, x, y): 0.24.7 Alex/Nuscas/Mushi revertidos ao
# visual original (sem margem do chapeu/touca da 0.24.6);
# recortes reconferidos um a um no f29 novo
# 2026-12-22 rosto CENTRADO no quadro (feedback do Guigo na
# tela de baixo): x maior + retrato 4px pra baixo; ver
# tools/centralizar_retratos_2026_12_22.py (todos os 11).
RECORTES = (
    ("darkness", 40, 0),
    ("batuta", 32, 0),
    ("nuscas", 30, 0),
    ("piu", 35, 0),
    ("mushi", 32, 0),
    ("alex", 34, 0),
)


def main():
    nomes = []
    for nome, x, y in RECORTES:
        origem = GFX / f"{nome}_f29.png"
        im = Image.open(origem).convert("RGBA")
        assert x + LADO <= im.width and y + LADO <= im.height, \
            (nome, im.size, x, y)
        rec = im.crop((x, y, x + LADO, y + LADO))
        retrato = Image.new("RGBA", (LADO, LADO), (0, 0, 0, 0))
        retrato.alpha_composite(rec, (0, 4))
        assert retrato.size == (LADO, LADO)
        # rosto de verdade no recorte (nao e quadrado vazio)
        caixa = retrato.getchannel("A").getbbox()
        assert caixa and caixa[2] - caixa[0] >= 48 \
            and caixa[3] - caixa[1] >= 50, (nome, caixa)
        destino = GFX / f"retrato_{nome}.png"
        retrato.save(destino)
        nomes.append(destino.name)
        print(f"{destino.name}: 64x64 de {origem.name} x={x} y={y} "
              f"desenho {caixa}")
    t3s = GFX / "retratos.t3s"
    nomes += [f"retrato_{n}.png" for n in
              ("joao", "jonathan", "rafael", "gil", "pv",
               "sombra")]  # 0.176.0: Sombra por ultimo (indice 11)
    t3s.write_text("--atlas -f rgba8888 -z auto\n"
                   + "\n".join(nomes) + "\n")
    print(f"retratos.t3s: atlas com {len(nomes)} retratos")


if __name__ == "__main__":
    main()
