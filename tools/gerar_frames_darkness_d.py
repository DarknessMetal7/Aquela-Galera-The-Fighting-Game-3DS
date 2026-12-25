#!/usr/bin/env python3
"""0.126.0 DESENHO NOVO DO DARKNESS (opcao D aprovada
pelo Guigo em 2026-12-19: sombreado suave, rosto
limpo) -- gera os frames f60-f71 do Darkness a
partir da folha D oficial
(~/workspace/jogo-luta-3ds/opcoes/
desenho-novo-darkness/opcao-d-darkness-quadro-a-
quadro.png): 6 poses da folha (bracos cruzados ->
abrindo pras garras -> garra agachada -> avanco de
garra -> cruzados) + 6 quadros intermediarios
novos por morph alinhado no eixo do corpo entre
poses vizinhas (incl. cruzados->cruzados do idle).
Recorte: fundo escuro neutro da folha separado por
cor (saturacao/luminancia) + fechamento + maior
componente; sombra do chao cortada; altura 168
(fonte acima da altura na tela do 3DS); maos sempre em garra,
sem bola roxa, sem raposa, magrinho. So o
Darkness (quem==0); os outros 5 nao ganham frame
novo. Imprime eixo/dx de cada frame pra tabela."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage

BASE = Path(__file__).resolve().parent.parent
FOLHA = (BASE.parent / "opcoes/desenho-novo-darkness"
         / "opcao-d-darkness-quadro-a-quadro.png")
# faixas x das 6 poses na folha D (2048x307)
FAIXAS = [(150, 355), (415, 665), (705, 975),
          (1020, 1290), (1320, 1770), (1775, 1980)]
# eixo do corpo (x na pose recortada, antes da
# escala): cabeca/tronco; no avanco (pose 4) o eixo
# e o quadril avancando, pra garra alcancar a frente
# sem o corpo teleportar pra cima do oponente
EIXO = [112, 128, 140, 144, 312, 117]
# 168px de fonte: na tela de cima do 3DS o lutador
# tem ~157px de altura, entao nao perde nitidez
# visivel e o atlas novo darkness3 cabe em
# 1024x512 RGBA5551 (1MB) em vez de dobrar o
# darkness2 (2MB -> 4MB) -- leve no Old 3DS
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


def recortar(a, x0, x1):
    crop = a[:, x0:x1]
    lum = crop.mean(axis=2)
    sat = crop.max(axis=2) - crop.min(axis=2)
    fg = (sat > 12) | (lum < 19) | (lum > 44)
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
    alpha = (keep * 255).astype(np.uint8)
    # borda suave de 1px (sombreado suave da opcao D,
    # sem halo do fundo escuro)
    alpha = ndimage.gaussian_filter(
        alpha.astype(float), 0.7)
    alpha = np.clip(alpha * 1.25, 0, 255).astype(np.uint8)
    img = Image.fromarray(
        np.dstack([crop.astype(np.uint8), alpha]), 'RGBA')
    return img.crop(img.getchannel('A').getbbox())


def preparar(img, eixo):
    # corta a sombra do chao colada nas botas
    img = img.crop((0, 0, img.width, img.height - 7))
    s = ALT / img.height
    img = img.resize((round(img.width * s), ALT),
                     Image.LANCZOS)
    return img, eixo * s


def morph(a, eixo_a, b, eixo_b, t=0.5):
    """Quadro intermediario novo: as duas poses
    alinhadas pelo eixo do corpo/pes, fundidas no
    meio do caminho (premultiplicado, sem fantasma
    de fundo). Devolve (imagem, eixo)."""
    W = 420
    eixo_canvas = 190
    ca = Image.new('RGBA', (W, ALT), (0, 0, 0, 0))
    cb = Image.new('RGBA', (W, ALT), (0, 0, 0, 0))
    ca.alpha_composite(a, (round(eixo_canvas - eixo_a), 0))
    cb.alpha_composite(b, (round(eixo_canvas - eixo_b), 0))
    A = np.array(ca).astype(float)
    B = np.array(cb).astype(float)
    for X in (A, B):
        X[..., :3] *= X[..., 3:] / 255.0
    out = A * (1 - t) + B * t
    alpha = out[..., 3:]
    rgb = np.where(alpha > 1,
                   out[..., :3] * 255 / np.maximum(alpha, 1), 0)
    img = Image.fromarray(np.dstack(
        [np.clip(rgb, 0, 255), alpha]).astype(np.uint8),
        'RGBA')
    bbox = img.getchannel('A').getbbox()
    return img.crop(bbox), eixo_canvas - bbox[0]


if __name__ == '__main__':
    a = np.array(Image.open(FOLHA).convert('RGB')).astype(int)
    poses = []
    for (x0, x1), eixo in zip(FAIXAS, EIXO):
        poses.append(preparar(recortar(a, x0, x1), eixo))
    frames = list(poses)  # f60-f65 poses da folha D
    for i in range(6):     # f66-f71 intermediarios
        frames.append(morph(*poses[i],
                            *poses[(i + 1) % 6]))
    for k, (img, eixo) in enumerate(frames):
        nome = f'darkness_f{60 + k}.png'
        img.save(BASE / 'gfx' / nome)
        # correcao de dx do clip: eixo fora do centro
        # da imagem (desenho escala 354/208, dx*2.4)
        corr = -round((eixo - img.width / 2)
                      * (354 / ALT) / 2.4)
        print(nome, img.size, 'eixo', round(eixo, 1),
              'dx_corr', corr)
