#!/usr/bin/env python3
"""CORPO DO MUSHI NA DIRECAO E (3DS 0.143.0, 6/6,
folha E aprovada pelo Guigo 2026-12-19 22:23: luz
de borda quente dourada, dramatica, sombreado
suave/rosto limpo).

A folha E so tem assinatura postura de judo/
preparo agachado/pegada/solta com palma/retorno/
guarda; andar/pular/apanhar/cair/chute desenhados
nao existem nela e derivar recortando tronco/
perna viraria Frankenstein -- arte inventada, nao
fazer; ficam pra folha nova aprovada (recombinacao
fina das poses aprovadas).

Harmonizacao das 60 poses restantes f00-f59 pra
direcao E, medida: a folha E tem luz quente
dourada na borda do corpo e brilhos quentes; as
poses antigas sao neutras/frias na borda.
1) BRILHO QUENTE: realce aquece com a luminancia
   (R +5%, B -6% no pico), matiz do resto intacto.
2) LUZ DE BORDA DOURADA: pixels da borda externa
   (a ate 2px do transparente) misturam 35% pra
   dourado (255,190,95) pesado pela luminancia --
   a mesma leitura da folha E, sem mancha de fundo.
Alfa, dimensoes, silhueta, rosto e pose intactos.
Quadros E f60-f71 byte a byte; retrato do HUD
recortado do f00 harmonizado (mesmo recorte
64x64 x22 da Opcao A).

Honestidade: NAO e desenho novo nem quadro a
quadro KOF 2002. Backup:
tools/sprites-mushi-antes-v143-desenho-e.zip +
tools/hashes-antes-v143.json (resto do gfx).
So o Mushi (6/6): os outros cinco intactos."""
import pathlib

import numpy as np
from PIL import Image
from scipy import ndimage

BASE = pathlib.Path(__file__).resolve().parent.parent
GFX = BASE / 'gfx'


def harmonizar(im):
    """Aquece brilho e poe luz de borda dourada da
    direcao E preservando alfa. Retorna (imagem,
    pixels mudados)."""
    a = np.asarray(im.convert('RGBA')).astype(np.float32)
    rgb = a[..., :3]
    alfa = a[..., 3]
    luma = (0.299 * rgb[..., 0] + 0.587 * rgb[..., 1]
            + 0.114 * rgb[..., 2])
    t = (luma / 255.0)[..., None]
    novo = rgb * np.array([1 + 0.05, 1.0, 1 - 0.06]) ** t
    # borda externa: opaco a ate 2px do transparente
    fora = ndimage.binary_dilation(
        alfa < 100, np.ones((5, 5)))
    borda = fora & (alfa > 100)
    peso = (0.35 * (0.4 + 0.6 * luma / 255.0))[..., None]
    dourado = np.array([255.0, 190.0, 95.0])
    novo = np.where(borda[..., None],
                    novo * (1 - peso) + dourado * peso,
                    novo)
    mudados = int(((np.abs(novo - rgb).max(2) > 1)
                   & (alfa > 0)).sum())
    saida = np.dstack([np.clip(novo, 0, 255), alfa])
    return Image.fromarray(saida.astype(np.uint8)), mudados


def main():
    total = 0
    for f in range(60):
        caminho = GFX / f'mushi_f{f:02d}.png'
        img, mud = harmonizar(Image.open(caminho))
        img.save(caminho)
        total += mud
        print(f'{caminho.name}: {mud} px harmonizados E')
    origem = Image.open(GFX / 'mushi_f00.png').convert('RGBA')
    origem.crop((22, 0, 22 + 64, 64)).save(
        GFX / 'retrato_mushi.png')
    print('retrato_mushi.png: recorte do f00 harmonizado')
    print(f'total: {total} px harmonizados nas 60 '
          'poses restantes do Mushi (f00-f59); '
          'f60-f71 E byte a byte')


if __name__ == '__main__':
    main()
