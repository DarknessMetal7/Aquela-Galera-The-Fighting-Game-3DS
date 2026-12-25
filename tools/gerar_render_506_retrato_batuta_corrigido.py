#!/usr/bin/env python3
"""Render-espelho 506: retrato do Batuta corrigido.

Mesma cena do 505, espelhando somente o interior do quadro
do retrato da direita para o Batuta encarar o centro da tela,
igual ao retratoM(..., esp=1) do jogo. O 505 esqueceu esse
espelho. Nao e captura de aparelho.
"""
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
ORIGEM = BASE / "renders/505-visual-fluido-darkness-batuta.png"
SAIDA = BASE / "renders/506-retrato-batuta-corrigido.png"
# Quadro do HUD em 856,62..936,142; interior sem a moldura.
QUADRO_INTERIOR = (859, 65, 934, 140)


def main():
    img = Image.open(ORIGEM).convert("RGB")
    assert img.size == (960, 540), img.size
    retrato = img.crop(QUADRO_INTERIOR)
    img.paste(retrato.transpose(Image.FLIP_LEFT_RIGHT),
              QUADRO_INTERIOR[:2])
    img.save(SAIDA)
    print(SAIDA, img.size)


if __name__ == "__main__":
    main()
