#!/usr/bin/env python3
"""OTIMIZACAO DE TEXTURA (3DS 0.143.0, leva do
Mushi 6/6): medido antes (test_orcamento_textura)
LB 25,6MB mas empacotado ~32,1MB -- o atlas novo
mushi3 (+1MB) estouraria o empacotado pra ~33,1MB,
acima do heap linear de 32MB do libctru.

Alavanca sem tocar sprite aprovado de lutador:
os 3 cenarios (bar/terror/treino) de 640x360 pra
448x252 (ainda acima dos 400x240 da tela de cima;
o desenho ja escala por subtex e o cenario leva
veu escuro + NEAREST pixel). Atlas cenarios:
empacotado 3,0 -> 1,0MB, LB 2,0 -> 1,0MB. Com o
mushi3: LB 25,6MB, empacotado ~31,1MB < 32MB.

Resize LANCZOS + quantizacao pra 64 cores (os
originais ja tinham <=64 cores; mantem o visual
pixel chapado e o erro RGBA5551 <=5/255).
Originais no backup
tools/sprites-mushi-antes-v143-desenho-e.zip.
Logo/banner/icone/retratos/sprites aprovados
intactos byte a byte."""
import pathlib

from PIL import Image

BASE = pathlib.Path(__file__).resolve().parent.parent
GFX = BASE / 'gfx'

for nome in ('cenario_bar.png', 'cenario_terror.png',
             'cenario_treino.png'):
    caminho = GFX / nome
    im = Image.open(caminho).convert('RGB')
    assert im.size == (640, 360), (nome, im.size)
    im = im.resize((448, 252), Image.LANCZOS)
    im = im.quantize(colors=64).convert('RGB')
    im.save(caminho)
    cores = len(im.getcolors(maxcolors=1000000))
    print(f'{nome}: 640x360 -> 448x252, {cores} cores')
print('cenarios otimizados; atlas empacotado '
      '3,0 -> 1,0MB estimado')
