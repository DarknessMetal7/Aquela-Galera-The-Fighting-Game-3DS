#!/usr/bin/env python3
"""0.143.0 DESENHO NOVO DO MUSHI (6/6, opcao E
aprovada pelo Guigo em 2026-12-19 22:23: luz de
borda quente dourada, dramatica, na direcao de
sombreado suave/rosto limpo) -- gera os frames
mushi_f60-f71 a partir da folha E oficial
(~/workspace/jogo-luta-3ds/opcoes/
desenho-novo-mushi/opcao-e-mushi-quadro-a-quadro.png):
6 poses da folha (assinatura postura de judo de
maos abertas -> preparo agachado buscando a
pegada -> pegada segurando/girando -> solta com
palma estendida (arremesso/empurrao) -> retorno
-> guarda) + 6 quadros intermediarios novos por
deformacao alinhada no eixo do corpo entre poses
vizinhas (incl. guarda->assinatura do idle/taunt).
Recorte: fundo escuro neutro da folha separado
por cor (saturacao/luminancia) + fechamento +
maior componente; sombra do chao cortada; altura
168 (fonte acima da altura na tela do 3DS, atlas
mushi3 RGBA5551 leve no Old 3DS); camiseta
vermelha lisa, SEM avental de tatuador, SEM raio
azul, cabelo preto cacheado, bigode/cavanhaque
leves, magrinho na proporcao do Darkness, rosto
limpo, sem raposa, uma skin. So o Mushi
(quem==4); os outros 5 nao ganham frame novo.
Imprime eixo/dx de cada frame pra tabela."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage

BASE = Path(__file__).resolve().parent.parent
FOLHA = (BASE.parent / "opcoes/desenho-novo-mushi"
         / "opcao-e-mushi-quadro-a-quadro.png")
# faixas x das 6 poses na folha E (2048x307),
# fronteiras nos vales entre as poses (a perna
# estendida da pegada fica com ela, a palma
# estendida do solta fica com ele)
FAIXAS = [(140, 440), (440, 672), (640, 990),
          (990, 1380), (1380, 1680), (1680, 2010)]
# a perna estendida da pegada invade a faixa do
# preparo por baixo e as maos do preparo invadem
# a da pegada por cima: exclusoes (x_abs_ini,
# x_abs_fim, y_ini, y_fim) por pose
EXCLUIR = {1: [(622, 672, 225, 307)],
           2: [(640, 672, 0, 215)]}
# eixo (quadril) em x absoluto da folha
EIXO_FOLHA = [280, 540, 800, 1180, 1530, 1830]
ALT = 168


def fill_small(fg, maxhole=800):
    inv = ~fg
    lab, n = ndimage.label(inv)
    if n == 0:
        return fg
    sizes = ndimage.sum(inv, lab, range(1, n + 1))
    border = set(np.unique(np.concatenate(
        [lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    out = fg.copy()
    for i, s in enumerate(sizes, 1):
        if i not in border and s <= maxhole:
            out[lab == i] = True
    return out


def recortar(a, x0, x1, excluir=()):
    crop = a[:, x0:x1]
    lum = crop.mean(axis=2)
    sat = crop.max(axis=2) - crop.min(axis=2)
    R, G, B = crop[:, :, 0], crop[:, :, 1], crop[:, :, 2]
    # o brilho dourado do fundo da folha E e quente
    # e escuro (R>B, lum<80, sem o vermelho forte da
    # camiseta): fora da mascara, senao vira mancha
    # retangular atras do corpo (conferido visual)
    glow_fundo = (R > B + 10) & (lum < 80) & (R - G < 65)
    fg = ((sat > 12) | (lum < 19) | (lum > 44)) & ~glow_fundo
    fg = ndimage.binary_closing(fg, np.ones((9, 9)))
    fg = ndimage.binary_fill_holes(fg)
    lab, n = ndimage.label(fg, np.ones((3, 3)))
    sizes = ndimage.sum(fg, lab, range(1, n + 1))
    fg = lab == (1 + int(np.argmax(sizes)))
    bg_like = (sat <= 8) & (lum >= 20) & (lum <= 42)
    fg = fg & ~bg_like
    fg = ndimage.binary_closing(fg, np.ones((5, 5)))
    fg = fill_small(fg)
    lab, n = ndimage.label(fg, np.ones((3, 3)))
    sizes = ndimage.sum(fg, lab, range(1, n + 1))
    keep = np.zeros_like(fg)
    for i, s in enumerate(sizes, 1):
        if s >= 250:
            keep |= lab == i
    for ex0, ex1, ey0, ey1 in excluir:
        keep[ey0:ey1, ex0 - x0:ex1 - x0] = False
    # brilho dourado residual dentro da mascara vira
    # alfa pela forca do brilho (aura dramatica da
    # opcao E sem mancha de borda dura); corpo opaco
    glow = (R > B + 10) & (lum < 95) & (R - G < 55)
    alpha = np.where(keep, 255.0, 0.0)
    alpha = np.where(
        keep & glow,
        np.clip((lum - 26) / 55, 0.08, 1) * 255, alpha)
    alpha = ndimage.gaussian_filter(alpha, 0.9)
    alpha = np.clip(alpha * 1.2, 0, 255).astype(np.uint8)
    img = Image.fromarray(
        np.dstack([crop.astype(np.uint8), alpha]), 'RGBA')
    bbox = img.getchannel('A').getbbox()
    return img.crop(bbox), bbox[0]


def preparar(img, eixo):
    # corta a sombra do chao colada nos tenis
    img = img.crop((0, 0, img.width, img.height - 7))
    s = ALT / img.height
    img = img.resize((round(img.width * s), ALT),
                     Image.LANCZOS)
    return img, eixo * s


def _centroides(img):
    alfa = np.asarray(img)[..., 3] > 100
    out = []
    for y0 in range(0, ALT, 12):
        _, xs = np.where(alfa[y0:y0 + 12])
        out.append(xs.mean() if len(xs) else np.nan)
    out = np.array(out, float)
    ok = ~np.isnan(out)
    out[~ok] = np.interp(np.where(~ok)[0],
                         np.where(ok)[0], out[ok])
    return out


def morph(a, eixo_a, b, eixo_b, t=0.5):
    """Quadro intermediario novo por DEFORMACAO
    ALINHADA: a pose A anda metade do caminho pra
    pose B faixa a faixa (centroide do alfa por
    faixa de 12px, suavizado), sem fundir os dois
    corpos -- um corpo so, rosto limpo, sem membro
    extra. Devolve (imagem, eixo)."""
    W = 420
    eixo_canvas = 190
    ca = Image.new('RGBA', (W, ALT), (0, 0, 0, 0))
    cb = Image.new('RGBA', (W, ALT), (0, 0, 0, 0))
    ca.alpha_composite(a, (round(eixo_canvas - eixo_a), 0))
    cb.alpha_composite(b, (round(eixo_canvas - eixo_b), 0))
    diff = np.clip(_centroides(cb) - _centroides(ca),
                   -50, 50)
    diff = ndimage.gaussian_filter1d(diff, 0.8,
                                     mode='nearest')
    linhas = np.interp(np.arange(ALT),
                       np.arange(len(diff)) * 12 + 6, diff)
    arr = np.asarray(ca).astype(float)
    out = np.zeros_like(arr)
    xs = np.arange(W)
    for y in range(ALT):
        for c in range(4):
            out[y, :, c] = np.interp(
                xs, xs + linhas[y] * t, arr[y, :, c],
                left=0, right=0)
    # limpa respingo solto da deformacao (componente
    # de alfa pequeno e desligado do corpo)
    alfa = out[..., 3] > 40
    lab, n = ndimage.label(alfa, np.ones((3, 3)))
    if n > 1:
        sizes = ndimage.sum(alfa, lab, range(1, n + 1))
        maior = 1 + int(np.argmax(sizes))
        for i, s in enumerate(sizes, 1):
            if i != maior and s < 120:
                out[lab == i] = 0
    img = Image.fromarray(
        np.clip(out, 0, 255).astype(np.uint8), 'RGBA')
    bbox = img.getchannel('A').getbbox()
    eixo = eixo_canvas - linhas.mean() * t - bbox[0]
    return img.crop(bbox), eixo


if __name__ == '__main__':
    a = np.array(Image.open(FOLHA).convert('RGB')).astype(int)
    poses = []
    for i, ((x0, x1), eixo_folha) in enumerate(
            zip(FAIXAS, EIXO_FOLHA)):
        img, dx_bbox = recortar(
            a, x0, x1, EXCLUIR.get(i, ()))
        poses.append(preparar(img, eixo_folha - x0 - dx_bbox))
    frames = list(poses)  # f60-f65 poses da folha E
    for i in range(6):     # f66-f71 intermediarios
        frames.append(morph(*poses[i],
                            *poses[(i + 1) % 6]))
    for k, (img, eixo) in enumerate(frames):
        nome = f'mushi_f{60 + k}.png'
        img.save(BASE / 'gfx' / nome)
        corr = -round((eixo - img.width / 2)
                      * (354 / ALT) / 2.4)
        print(nome, img.size, 'eixo', round(eixo, 1),
              'dx_corr', corr)
