#!/usr/bin/env python3
"""0.156.2 MORPH FANTASMA DO DARKNESS FORA -- regenera
os intermediarios darkness_f66-f71 da folha D aprovada
(poses f60-f65 intocadas) por DEFORMACAO ALINHADA
faixa a faixa, fonte unica, a mesma tecnica dos
lutadores seguintes (gerar_frames_batuta_d.py em
diante). O Darkness foi o primeiro (0.126.0) e os
meios dele ainda eram a fusao 50/50 das duas poses:
nas poses distantes (f69 agachado->avanco e f70
avanco->cruzados) apareciam DOIS corpos translucidos
sobrepostos (alfa medio 145/141 contra ~238 das
poses; f66-f68/f71 204-222). Agora um corpo so,
opaco (alfa medio >=233), maos em garra, sem punho
fechado, sem bola roxa, sem raposa, magrinho.

Sem PNG novo e sem heap novo: mesmos arquivos, mesmo
canvas de cada meio (133/145/148/258/258/114 x 168),
mesma posicao do corpo no canvas (colocacao das
poses recuperada da fusao antiga: dxA/dxB abaixo
reconstroem o morph antigo com erro medio <0,25 no
alfa), entao atlas darkness3, empacotamento, heap
linear e offsets dx dos clips ficam identicos.
Excecao f70: a garra do avanco ja encosta na borda
direita do canvas (x=256/258); deformar do lugar
antigo cortava os dedos, entao a pose A entra 20px
a esquerda e o deslocamento por faixa e limitado a
40 (era 50) -- garra inteira dentro do canvas.

Nao e desenho a mao quadro a quadro KOF 2002: folha
gerada na direcao D aprovada + intermediario derivado
por deformacao, igual aos outros cinco.
Backup dos meios antigos:
tools/sprites-antes-v1562-morph-darkness.zip."""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
ALT = 168
# (meio, pose A, pose B, dxA, dxB, limite do diff)
PARES = [
    (66, 60, 61, 10, 0, 50),    # cruzado -> abrindo
    (67, 61, 62, 7, 0, 50),     # abrindo -> garras
    (68, 62, 63, 2, 0, 50),     # garras -> agachado
    (69, 63, 64, 100, 0, 50),   # agachado -> avanco
    (70, 64, 65, -20, 115, 40),  # avanco -> cruzados
    (71, 65, 60, 0, 4, 50),     # cruzados -> cruzado
]


def centroides(img):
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


def meio(m, a, b, dxa, dxb, cap):
    atual = Image.open(GFX / f"darkness_f{m}.png")
    W = atual.width
    assert atual.height == ALT
    ca = Image.new("RGBA", (W, ALT), (0, 0, 0, 0))
    cb = Image.new("RGBA", (W, ALT), (0, 0, 0, 0))
    ca.alpha_composite(
        Image.open(GFX / f"darkness_f{a}.png")
        .convert("RGBA"), (dxa, 0))
    cb.alpha_composite(
        Image.open(GFX / f"darkness_f{b}.png")
        .convert("RGBA"), (dxb, 0))
    diff = np.clip(centroides(cb) - centroides(ca),
                   -cap, cap)
    diff = ndimage.gaussian_filter1d(diff, 0.8,
                                     mode="nearest")
    linhas = np.interp(np.arange(ALT),
                       np.arange(len(diff)) * 12 + 6, diff)
    arr = np.asarray(ca).astype(float)
    out = np.zeros_like(arr)
    xs = np.arange(W)
    for y in range(ALT):
        for c in range(4):
            out[y, :, c] = np.interp(
                xs, xs + linhas[y] * 0.5, arr[y, :, c],
                left=0, right=0)
    img = Image.fromarray(
        np.clip(out, 0, 255).astype(np.uint8), "RGBA")
    assert img.size == atual.size
    img.save(GFX / f"darkness_f{m}.png")
    alfa = np.asarray(img)[:, :, 3].astype(float)
    print(f"darkness_f{m}.png", img.size,
          "alfa medio", round(float(alfa[alfa > 10].mean()), 1))


if __name__ == "__main__":
    for par in PARES:
        meio(*par)
    print("gerar_frames_darkness_meios_v1562: OK "
          "(6 meios, mesmo canvas, poses f60-f65 intactas)")
