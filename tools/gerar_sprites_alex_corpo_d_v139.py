#!/usr/bin/env python3
"""CORPO DO ALEX NA DIRECAO D (3DS 0.139.0, 4/6,
folha D aprovada pelo Guigo 2026-12-19 21:22:
sombreado suave, rosto limpo, luz de borda azul
fria).

A folha D so tem assinatura/preparacao/avanco
com fantasmas/corte/retorno/guarda; andar/pular/
apanhar/cair/soco/chute desenhados nao existem
nela e derivar recortando tronco/perna viraria
Frankenstein -- arte inventada, nao fazer; ficam
pra folha nova aprovada (recombinacao fina das
poses aprovadas).

Duas limpezas nas 56 poses restantes f00-f55:
1) ESTAMPA FORA: a camiseta antiga tinha caveira
   + escrita METAL (o Guigo aprovou camiseta
   preta lisa, sem METAL, sem paleto/chapeu/
   chama). Componentes claros e dessaturados
   (cinza da estampa; pele e jeans sao
   saturados, dentes/olhos e sola do tenis
   poupados) sao preenchidos pela cor vizinha
   da camiseta (inpaint pelo vizinho mais perto
   + blur local). A chama laranja do f19
   (FR_ESP) continua no arquivo, mas nenhum clip
   do Alex usa FR_ESP depois da 0.139.0 (o corte
   D substitui; ver gerar_clips_alex_desenho_d).
2) PALETA D: compressao leve de croma
   preservando luma (saturado mantem ~88% do
   croma no pico, rampa 0,30-0,75; borda
   semitransparente despill 55% contra halo),
   mesmo metodo do Nuscas 0.137.0.
Alfa, dimensoes, silhueta, rosto e pose
intactos. Quadros D f56-f67 byte a byte;
retrato do HUD recortado do f29 limpo (mesmo
recorte 64x64 x22 da Opcao A).

Honestidade: NAO e desenho novo nem quadro a
quadro KOF 2002. Backup:
tools/sprites-alex-antes-v139-desenho-d.zip +
tools/hashes-antes-v139.json (resto do gfx).
So o Alex (4/6): os outros cinco intactos."""
import pathlib

import numpy as np
from PIL import Image
from scipy import ndimage

BASE = pathlib.Path(__file__).resolve().parent.parent
GFX = BASE / 'gfx'


def apagar_estampa(im):
    """Apaga caveira+METAL da camiseta. Retorna
    (imagem, pixels apagados)."""
    a = np.asarray(im.convert('RGBA')).astype(np.float32)
    rgb, alfa = a[..., :3], a[..., 3]
    mx, mn = rgb.max(2), rgb.min(2)
    sat = (mx - mn) / np.maximum(mx, 1)
    luma = (0.299 * rgb[..., 0] + 0.587 * rgb[..., 1]
            + 0.114 * rgb[..., 2])
    masc = (alfa > 200) & (sat < 0.26) & (luma > 52)
    lab, n = ndimage.label(masc, np.ones((3, 3)))
    keep = np.zeros_like(masc)
    h = im.height
    for i in range(1, n + 1):
        comp = lab == i
        ys, _ = np.where(comp)
        if comp.sum() < 12:
            continue
        if ys.min() > h * 0.90:
            continue  # sola do tenis
        if ys.mean() < h * 0.22 and comp.sum() < 60:
            continue  # dentes/olhos
        keep |= comp
    keep = (ndimage.binary_dilation(keep, np.ones((5, 5)))
            & (alfa > 200) & (sat < 0.45))
    if not keep.any():
        return im, 0
    _, idx = ndimage.distance_transform_edt(
        keep, return_indices=True)
    novo = rgb.copy()
    novo[keep] = rgb[tuple(idx)][keep]
    blur = ndimage.gaussian_filter(novo, (1.0, 1.0, 0))
    novo[keep] = blur[keep]
    saida = np.dstack([np.clip(novo, 0, 255), alfa])
    return (Image.fromarray(saida.astype(np.uint8)),
            int(keep.sum()))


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
    k = 1 - 0.12 * rampa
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
    total_apag = total_harm = 0
    for f in range(56):
        caminho = GFX / f'alex_f{f:02d}.png'
        img, apag = apagar_estampa(Image.open(caminho))
        img, harm = harmonizar(img)
        img.save(caminho)
        total_apag += apag
        total_harm += harm
        print(f'{caminho.name}: {apag} px de estampa '
              f'apagados, {harm} px harmonizados D')
    # retrato do HUD: mesmo recorte Opcao A (64x64,
    # x22 y0) do f29 ja limpo
    origem = Image.open(GFX / 'alex_f29.png').convert('RGBA')
    origem.crop((22, 0, 22 + 64, 64)).save(
        GFX / 'retrato_alex.png')
    print('retrato_alex.png: recorte do f29 limpo')
    print(f'total: {total_apag} px de estampa fora, '
          f'{total_harm} px harmonizados nas 56 poses '
          'restantes do Alex (f00-f55); '
          'f56-f67 D byte a byte')


if __name__ == '__main__':
    main()
