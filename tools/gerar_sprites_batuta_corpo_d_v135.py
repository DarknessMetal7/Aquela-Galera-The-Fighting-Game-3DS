#!/usr/bin/env python3
"""CORPO DO BATUTA NA DIRECAO D (3DS 0.135.0,
2/6, folha D aprovada pelo Guigo 2026-12-19
20:28: luz de borda fria discreta, sombreado
suave, rosto limpo).

A folha D so tem poses em pe de guarda/preparacao/
carga/punho/retorno; andar/pular/apanhar/cair/
chute desenhados nao existem nela e derivar
recortando tronco/perna viraria Frankenstein --
arte inventada, nao fazer; ficam pra folha nova
aprovada (recombinacao fina das poses aprovadas).

Quebra de cor medida: saturacao mediana das
poses aprovadas f00-f59 ~0,32-0,44 (picos de
efeito a parte) contra 0,27-0,34 nos quadros D
f60-f71. Sair do idle D pra andar/apanhar/cair
estourava de cor. Harmoniza as 60 poses
restantes dele pra paleta D sem redesenhar:
compressao de croma preservando luma (saturado
mantem ~78% do croma no pico, rampa 0,30-0,75;
borda semitransparente despill 55% contra halo).
Alfa, dimensoes, silhueta, rosto e pose intactos.
Quadros D f60-f71 byte a byte; retrato do HUD
recortado do f29 harmonizado (mesmo recorte
64x64 x20 da Opcao A).

Honestidade: NAO e desenho novo nem quadro a
quadro KOF 2002. Backup:
tools/sprites-batuta-antes-v135-desenho-d.zip +
tools/hashes-antes-v135.json (resto do gfx).
So o Batuta (2/6): os outros cinco intactos."""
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
    mx = rgb.max(2)
    mn = rgb.min(2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    rampa = np.clip((sat - 0.30) / 0.45, 0, 1)
    k = 1 - 0.22 * rampa
    borda = (alfa > 0) & (alfa < 210)
    k = np.where(borda, np.minimum(k, 0.55), k)
    luma = (0.299 * rgb[..., 0] + 0.587 * rgb[..., 1]
            + 0.114 * rgb[..., 2])[..., None]
    novo = luma + (rgb - luma) * k[..., None]
    mudados = int(((np.abs(novo - rgb).max(2) > 1)
                   & (alfa > 0)).sum())
    saida = np.dstack([np.clip(novo, 0, 255), alfa])
    return Image.fromarray(saida.astype(np.uint8)), mudados


def main():
    total = 0
    for f in range(60):
        caminho = GFX / f'batuta_f{f:02d}.png'
        img, mudados = harmonizar(Image.open(caminho))
        img.save(caminho)
        total += mudados
        print(f'{caminho.name}: {mudados} pixels '
              'harmonizados pra paleta D')
    # retrato do HUD: mesmo recorte Opcao A (64x64,
    # x20 y0) do f29 ja harmonizado
    origem = Image.open(GFX / 'batuta_f29.png').convert('RGBA')
    origem.crop((20, 0, 20 + 64, 64)).save(
        GFX / 'retrato_batuta.png')
    print('retrato_batuta.png: recorte do f29 harmonizado')
    print(f'total: {total} pixels nas 60 poses '
          'restantes do Batuta (f00-f59); '
          'f60-f71 D byte a byte')


if __name__ == '__main__':
    main()
