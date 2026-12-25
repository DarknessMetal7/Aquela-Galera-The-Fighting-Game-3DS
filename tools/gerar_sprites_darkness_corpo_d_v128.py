#!/usr/bin/env python3
"""CORPO DO DARKNESS NA DIRECAO D (3DS 0.128.0,
paridade Mobile 0.133.0).

A folha D aprovada pelo Guigo (2026-12-19 18:00:
sombreado suave, rosto limpo) so tem poses em pe;
andar/pular/apanhar/cair desenhados nao existem
nela e derivar recortando tronco/perna viraria
Frankenstein -- arte inventada, nao fazer; ficam
pra folha nova aprovada.

A lacuna real auditada no 3DS e a QUEBRA de cor
entre o idle D novo e o corpo restante: medido
nos sprites, o roxo das poses aprovadas f00-f59
tem saturacao mediana 0,67-0,94 (cabelo/chama
neon, halo roxo na borda do alfa) contra
0,39-0,52 nos quadros D f60-f71. Sair do idle
cruzado D pra andar/apanhar/cair/bloquear
estourava de cor.

Este script harmoniza as 60 poses restantes dele
(f00-f59) pra paleta D, sem redesenhar nada --
mesma formula do Mobile 0.133.0: compressao de
croma preservando luma (roxo/magenta mantem 52%
do croma no pico, rampa 0,30-0,75; resto saturado
82%, rampa 0,45-0,85; borda semitransparente roxa
despill 40% contra o halo). Alfa, dimensoes,
silhueta, rosto e pose intactos; cabelo segue
roxo, so sem neon. Quadros D f60-f71 ficam byte
a byte; o retrato do HUD e recortado do f29
harmonizado (mesmo recorte 64x64 x24 da Opcao A).

Honestidade: NAO e desenho novo nem quadro a
quadro KOF 2002 -- e a recombinacao fina das
poses aprovadas agora na mesma paleta do D.
Backup: tools/sprites-darkness-antes-v128-corpo-d.zip
+ tools/hashes-antes-v128.json (resto do gfx).
So o Darkness (1/6): os outros cinco intactos.
"""
import pathlib

import numpy as np
from PIL import Image

BASE = pathlib.Path(__file__).resolve().parent.parent
GFX = BASE / 'gfx'


def harmonizar(im):
    """Comprime o croma pra paleta D preservando
    luma e alfa. Retorna (imagem, pixels mudados)."""
    a = np.asarray(im.convert('RGBA')).astype(np.float32)
    rgb = a[..., :3]
    alfa = a[..., 3]
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    mx = rgb.max(2)
    mn = rgb.min(2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    roxo = (b >= r) & (r >= g) & (b > g + 8)

    def rampa(s0, s1):
        return np.clip((sat - s0) / (s1 - s0), 0, 1)

    k = np.ones_like(sat)
    k = np.where(roxo, 1 - 0.48 * rampa(0.30, 0.75), k)
    k = np.where(~roxo, 1 - 0.18 * rampa(0.45, 0.85), k)
    borda = (alfa > 0) & (alfa < 210) & roxo
    k = np.where(borda, np.minimum(k, 0.40), k)
    luma = (0.299 * r + 0.587 * g + 0.114 * b)[..., None]
    novo = luma + (rgb - luma) * k[..., None]
    mudados = int(((np.abs(novo - rgb).max(2) > 1)
                   & (alfa > 0)).sum())
    saida = np.dstack([np.clip(novo, 0, 255), alfa])
    return Image.fromarray(saida.astype(np.uint8)), mudados


def main():
    total = 0
    for f in range(60):
        caminho = GFX / f'darkness_f{f:02d}.png'
        img, mudados = harmonizar(Image.open(caminho))
        img.save(caminho)
        total += mudados
        print(f'{caminho.name}: {mudados} pixels '
              'harmonizados pra paleta D')
    # retrato do HUD: mesmo recorte Opcao A (64x64,
    # x24 y0) do f29 ja harmonizado
    origem = Image.open(GFX / 'darkness_f29.png').convert('RGBA')
    origem.crop((24, 0, 24 + 64, 64)).save(
        GFX / 'retrato_darkness.png')
    print('retrato_darkness.png: recorte do f29 harmonizado')
    print(f'total: {total} pixels nas 60 poses '
          'restantes do Darkness (f00-f59); '
          'f60-f71 D byte a byte')


if __name__ == '__main__':
    main()
