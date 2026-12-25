#!/usr/bin/env python3
"""CORPO DO PIU NA DIRECAO C (3DS 0.141.0, 5/6,
folha C aprovada pelo Guigo 2026-12-19 21:47:
sombras mais profundas, um pouco mais escura/
contrastada que a D -- respeitar C).

A folha C so tem assinatura/preparacao/golpe
saindo com nota/golpe ativo com rastro de notas/
retorno/guarda; andar/pular/apanhar/cair/chute
desenhados nao existem nela e derivar recortando
tronco/perna viraria Frankenstein -- arte
inventada, nao fazer; ficam pra folha nova
aprovada (recombinacao fina das poses aprovadas).

Harmonizacao das 60 poses restantes f00-f59 pra
paleta C, medida: saturacao mediana das poses
antigas ~0,80 contra ~0,65 da folha C e sombras
mais profundas (luma p10 ~31 contra ~24).
1) CROMA: compressao preservando luma (saturado
   mantem ~80% do croma no pico, rampa 0,30-0,75;
   borda semitransparente despill 55% contra halo),
   mesmo metodo das levas D com forca da C.
2) SOMBRA PROFUNDA: fator de luma 0,85+0,15*l/255
   (escurece mais a sombra que a luz, contraste
   da opcao C), aplicado por canal preservando
   matiz.
Limpeza do teclado/notas: as poses sujas antigas
FR_ESP (f19, teclado grudado + notas) e FR_ESP2
(f39, notas ao redor fora do golpe) continuam no
arquivo, mas nenhum clip do Piu usa FR_ESP/
FR_ESP2 depois da 0.141.0 -- o golpe C (nota so
no golpe) substitui; ver gerar_clips_piu_desenho_c.
Alfa, dimensoes, silhueta, rosto e pose intactos.
Quadros C f60-f71 byte a byte; retrato do HUD
recortado do f29 harmonizado (mesmo recorte
64x64 x25 da Opcao A).

Honestidade: NAO e desenho novo nem quadro a
quadro KOF 2002. Backup:
tools/sprites-piu-antes-v141-desenho-c.zip +
tools/hashes-antes-v141.json (resto do gfx).
So o Piu (5/6): os outros cinco intactos."""
import pathlib

import numpy as np
from PIL import Image

BASE = pathlib.Path(__file__).resolve().parent.parent
GFX = BASE / 'gfx'


def harmonizar(im):
    """Comprime o croma e aprofunda a sombra pra
    paleta C preservando matiz e alfa. Retorna
    (imagem, pixels mudados)."""
    a = np.asarray(im.convert('RGBA')).astype(np.float32)
    rgb = a[..., :3]
    alfa = a[..., 3]
    mx = rgb.max(2)
    mn = rgb.min(2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    rampa = np.clip((sat - 0.30) / 0.45, 0, 1)
    k = 1 - 0.20 * rampa
    borda = (alfa > 0) & (alfa < 210)
    k = np.where(borda, np.minimum(k, 0.55), k)
    luma = (0.299 * rgb[..., 0] + 0.587 * rgb[..., 1]
            + 0.114 * rgb[..., 2])[..., None]
    novo = luma + (rgb - luma) * k[..., None]
    # sombra profunda da opcao C: escurece mais o
    # escuro que o claro (contraste), matiz intacto
    fator = 0.85 + 0.15 * (luma / 255.0)
    novo = novo * fator
    mudados = int(((np.abs(novo - rgb).max(2) > 1)
                   & (alfa > 0)).sum())
    saida = np.dstack([np.clip(novo, 0, 255), alfa])
    return Image.fromarray(saida.astype(np.uint8)), mudados


def main():
    total_harm = 0
    for f in range(60):
        caminho = GFX / f'piu_f{f:02d}.png'
        img, harm = harmonizar(Image.open(caminho))
        img.save(caminho)
        total_harm += harm
        print(f'{caminho.name}: {harm} px harmonizados C')
    # retrato do HUD: mesmo recorte Opcao A (64x64,
    # x25 y0) do f29 ja harmonizado
    origem = Image.open(GFX / 'piu_f29.png').convert('RGBA')
    origem.crop((25, 0, 25 + 64, 64)).save(
        GFX / 'retrato_piu.png')
    print('retrato_piu.png: recorte do f29 harmonizado')
    print(f'total: {total_harm} px harmonizados nas 60 '
          'poses restantes do Piu (f00-f59); '
          'f60-f71 C byte a byte')


if __name__ == '__main__':
    main()
