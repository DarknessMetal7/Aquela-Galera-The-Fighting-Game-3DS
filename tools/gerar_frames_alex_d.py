#!/usr/bin/env python3
"""0.139.0 DESENHO NOVO DO ALEX (4/6, opcao D
aprovada pelo Guigo em 2026-12-19 21:22:
sombreado suave, rosto limpo, luz de borda azul
fria) -- gera os frames alex_f56-f67 a partir da
folha D oficial (~/workspace/jogo-luta-3ds/
opcoes/desenho-novo-alex/opcao-d-alex-quadro-a-
quadro.png): 6 poses da folha (assinatura poser
apontando -> preparacao baixa -> avanco/sumico
com fantasmas azuis -> corte pelas costas com
arco azul -> retorno -> guarda) + 6 quadros
intermediarios novos por deformacao alinhada no
eixo do corpo entre poses vizinhas (incl.
guarda->assinatura do idle/taunt). Recorte:
fundo escuro neutro da folha separado por cor
(saturacao/luminancia) + fechamento + maior
componente; sombra do chao cortada; altura 168
(fonte acima da altura na tela do 3DS, atlas
alex3 RGBA5551 leve no Old 3DS); bandana azul,
camiseta preta lisa SEM escrita METAL, sem
paleto mafioso/chapeu/chama, calca cargo azul,
magrinho na proporcao do Darkness, sem raposa,
uma skin. So o Alex (quem==5); os outros 5 nao
ganham frame novo. Imprime eixo/dx de cada
frame pra tabela."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage

BASE = Path(__file__).resolve().parent.parent
FOLHA = (BASE.parent / "opcoes/desenho-novo-alex"
         / "opcao-d-alex-quadro-a-quadro.png")
# faixas x das 6 poses na folha D (2048x307);
# corte/retorno divididos em 1415 (o arco azul
# encosta no punho do retorno)
FAIXAS = [(175, 420), (420, 620), (615, 1005),
          (1005, 1415), (1415, 1700), (1700, 1970)]
# eixo (quadril) em x absoluto da folha; no
# avanco o eixo e o corpo principal da frente,
# os fantasmas azuis ficam atras dele
EIXO_FOLHA = [275, 515, 920, 1140, 1530, 1845]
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
    bbox = img.getchannel('A').getbbox()
    return img.crop(bbox), bbox[0]


def preparar(img, eixo):
    # corta a sombra do chao colada nas botas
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
    corpos -- a fusao 50/50 gerava cabeca/braco
    duplo conferido visualmente (carga->punho).
    Um corpo so, barba/rosto limpos, sem membro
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
    img = Image.fromarray(
        np.clip(out, 0, 255).astype(np.uint8), 'RGBA')
    bbox = img.getchannel('A').getbbox()
    # eixo do corpo apos a deformacao (a imagem anda
    # -linhas*t) na coordenada do recorte
    eixo = eixo_canvas - linhas.mean() * t - bbox[0]
    return img.crop(bbox), eixo


if __name__ == '__main__':
    a = np.array(Image.open(FOLHA).convert('RGB')).astype(int)
    poses = []
    for (x0, x1), eixo_folha in zip(FAIXAS, EIXO_FOLHA):
        img, dx_bbox = recortar(a, x0, x1)
        poses.append(preparar(img, eixo_folha - x0 - dx_bbox))
    frames = list(poses)  # f56-f61 poses da folha D
    for i in range(6):     # f62-f67 intermediarios
        frames.append(morph(*poses[i],
                            *poses[(i + 1) % 6]))
    for k, (img, eixo) in enumerate(frames):
        nome = f'alex_f{56 + k}.png'
        img.save(BASE / 'gfx' / nome)
        # correcao de dx do clip: eixo fora do centro
        # da imagem (desenho escala 354/208, dx*2.4)
        corr = -round((eixo - img.width / 2)
                      * (354 / ALT) / 2.4)
        print(nome, img.size, 'eixo', round(eixo, 1),
              'dx_corr', corr)
