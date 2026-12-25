#!/usr/bin/env python3
"""0.141.0 DESENHO NOVO DO PIU (5/6, opcao C
aprovada pelo Guigo em 2026-12-19 21:47: sombras
mais profundas, um pouco mais escura/contrastada
que a D -- respeitar C, nao converter pra D) --
gera os frames piu_f60-f71 a partir da folha C
oficial (~/workspace/jogo-luta-3ds/opcoes/
desenho-novo-piu/opcao-c-piu-quadro-a-quadro.png):
6 poses da folha (assinatura relaxada/boba
apontando o dedo de maos livres -> preparacao
agachado armando o soco -> golpe saindo com nota
musical no punho -> golpe ativo com rastro de
notas -> retorno -> guarda) + 6 quadros
intermediarios novos por deformacao alinhada no
eixo do corpo entre poses vizinhas (incl.
guarda->assinatura do idle/taunt). Recorte:
fundo escuro neutro da folha separado por cor
(saturacao/luminancia) + fechamento + maior
componente; sombra do chao cortada; altura 168
(fonte acima da altura na tela do 3DS, atlas
piu3 RGBA5551 leve no Old 3DS); bone azul/branco
pra tras, camiseta e jeans azuis, CORDAO
DOURADO RETO, simetrico e centrado com pingente
no centro do peito em todos os quadros (nunca
torto, sem embleminha na manga), nota musical SO
nos quadros do golpe, nenhum teclado grudado no
corpo, magrinho na proporcao do Darkness, rosto
limpo, sem raposa, uma skin. So o Piu (quem==3);
os outros 5 nao ganham frame novo. Imprime
eixo/dx de cada frame pra tabela."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage

BASE = Path(__file__).resolve().parent.parent
FOLHA = (BASE.parent / "opcoes/desenho-novo-piu"
         / "opcao-c-piu-quadro-a-quadro.png")
# faixas x das 6 poses na folha C (2048x308);
# golpe/ativo divididos em 1050 (a nota do golpe
# fica com ele, as notas do ativo com o ativo)
FAIXAS = [(175, 420), (420, 620), (620, 1050),
          (1050, 1470), (1470, 1700), (1700, 1970)]
# eixo (quadril) em x absoluto da folha
EIXO_FOLHA = [275, 515, 790, 1210, 1550, 1850]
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
    # borda suave de 1px (sombras profundas da opcao C,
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
    frames = list(poses)  # f60-f65 poses da folha C
    for i in range(6):     # f66-f71 intermediarios
        frames.append(morph(*poses[i],
                            *poses[(i + 1) % 6]))
    for k, (img, eixo) in enumerate(frames):
        nome = f'piu_f{60 + k}.png'
        img.save(BASE / 'gfx' / nome)
        # correcao de dx do clip: eixo fora do centro
        # da imagem (desenho escala 354/208, dx*2.4)
        corr = -round((eixo - img.width / 2)
                      * (354 / ALT) / 2.4)
        print(nome, img.size, 'eixo', round(eixo, 1),
              'dx_corr', corr)
