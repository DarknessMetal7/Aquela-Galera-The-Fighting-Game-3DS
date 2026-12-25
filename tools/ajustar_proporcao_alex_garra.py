#!/usr/bin/env python3
"""0.24.3: todos na proporcao do Darkness + Alex poser +
Darkness de garra (nunca punho).

Le os sprites ORIGINAIS de dentro do gfx.zip atual (antes de
regenerar), aplica e escreve em gfx/:

1. Proporcao: aperto horizontal de cada lutador ate a largura
   do idle ficar igual a do Darkness (95x208 = 0,457 de
   largura/altura). Batuta x0,731, Nuscas/Piu x0,819,
   Mushi x0,709, Alex x0,693. Altura intacta (pes/FR_FRAC nao
   mudam); a escala da ficha no main.c vira 1,02 pra todos.
2. Alex: camiseta preta "METAL" com caveira sai; entra paleto
   cinza-azulado aberto + camiseta branca (lapela reta), sem
   estampa. Feito por mascara de cor no torso (quadros caidos
   so recolore/apaga a estampa, sem faixa da camiseta).
3. Darkness: maos em garra arranhando (dedos abertos curvos +
   unha roxa) sobre os punhos fechados dos quadros de golpe/
   guarda/corrida/vitoria/idle. Canvas ganha 16px simetricos
   so nesses quadros (centro preservado).

Nao dobra: se o idle do Alex ja estiver apertado (largura
!= 137 no zip), aborta sem escrever nada. Depois de rodar,
regenerar o gfx.zip (gfx/ + icon/banner/banner.wav/RSF, 297).
"""
import io
import math
import sys
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
LARGURA_REF = 95          # idle do Darkness: 95x208
IDLE_ORIGINAL = {"darkness": 95, "batuta": 130, "nuscas": 116,
                 "piu": 116, "mushi": 134, "alex": 137}
FATOR = {n: LARGURA_REF / w for n, w in IDLE_ORIGINAL.items()}

# maos do Darkness por quadro: (x, y, angulo_graus, comprimento)
# angulo 0 = pra frente (direita), 90 = pra baixo, -90 = pra cima
GARRAS = {
    # idle/guarda de bracos cruzados: pontas de garra visiveis
    0: [(66, 62, 25, 10), (45, 72, 115, 9)],
    1: [(68, 61, 25, 10), (47, 55, 115, 9)],
    2: [(68, 61, 25, 10), (46, 72, 115, 9)],
    4: [(69, 59, 25, 10), (48, 71, 115, 9)],
    6: [(67, 60, 25, 10), (45, 72, 115, 9)],
    14: [(61, 59, 25, 10), (40, 70, 115, 9)],
    16: [(64, 57, 25, 10), (42, 65, 115, 9)],
    20: [(40, 55, 155, 10), (27, 52, 65, 9)],
    21: [(42, 53, 155, 10), (28, 51, 65, 9)],
    29: [(66, 62, 25, 10), (45, 72, 115, 9)],
    30: [(62, 62, 25, 10), (45, 72, 115, 9)],
    31: [(62, 62, 25, 10), (45, 72, 115, 9)],
    45: [(62, 62, 25, 10), (45, 72, 115, 9)],
    # andar: maos abertas pra baixo viram garra relaxada
    3: [(38, 109, 80, 10), (87, 109, 80, 10)],
    5: [(38, 107, 80, 10), (85, 106, 80, 10)],
    9: [(43, 108, 80, 10), (91, 107, 80, 10)],
    32: [(56, 110, 80, 10), (104, 108, 80, 10)],
    33: [(61, 111, 80, 10), (103, 109, 80, 10)],
    # correr: punhos viram garra pra frente/baixo
    7: [(135, 74, 30, 13), (34, 74, 60, 11)],
    8: [(137, 69, 30, 13), (37, 72, 60, 11)],
    10: [(137, 74, 30, 13), (36, 74, 60, 11)],
    34: [(166, 87, 15, 14), (58, 82, 45, 12)],
    35: [(184, 76, 15, 14), (62, 70, 45, 12)],
    # pular: maos pra baixo
    11: [(23, 71, 70, 11), (108, 100, 60, 11)],
    12: [(23, 70, 70, 11), (107, 98, 60, 11)],
    13: [(23, 69, 70, 11), (106, 97, 60, 11)],
    36: [(43, 125, 70, 11), (123, 133, 50, 11)],
    # golpe: arranhao (f15/f37), chute (f17/f38), especial (f19)
    15: [(154, 28, 5, 16), (33, 60, 35, 12)],
    37: [(144, 95, 10, 16), (40, 58, 40, 12)],
    17: [(10, 72, 60, 11), (107, 21, -20, 11)],
    38: [(105, 108, 30, 12), (22, 95, 70, 11)],
    19: [(102, 50, 0, 13)],
    # defesa/agachado/vitoria
    18: [(92, 14, -55, 12), (80, 24, -25, 11)],
    22: [(99, 12, -55, 12), (85, 24, -25, 11)],
    23: [(112, 50, -30, 11)],
    42: [(146, 140, 30, 12), (107, 184, 80, 11)],
    28: [(20, 7, -85, 10), (128, 7, -95, 10)],
    40: [(24, 94, 70, 11), (113, 80, 40, 11)],
    41: [(76, 48, 10, 11)],
}
# f39/f44 ja nascem de mao aberta em garra; f24/25/26/43 caido
# no chao (mao aberta apoiada); f27 provocacao de dedos.


def desenhar_garra(im, x, y, angulo, comp):
    d = ImageDraw.Draw(im)
    for i, da in enumerate((-28, -9, 9, 28)):
        a = math.radians(angulo + da)
        comp_i = comp * (0.8 if i in (0, 3) else 1.0)
        mx = x + math.cos(a) * comp_i * 0.55
        my = y + math.sin(a) * comp_i * 0.55
        a2 = a + math.radians(24)  # dedo curva pra baixo
        tx = mx + math.cos(a2) * comp_i * 0.48
        ty = my + math.sin(a2) * comp_i * 0.48
        d.line([(x, y), (mx, my), (tx, ty)],
               fill=(30, 16, 22, 255), width=7, joint="curve")
        d.line([(x, y), (mx, my), (tx, ty)],
               fill=(219, 164, 122, 255), width=4, joint="curve")
        nx, ny = tx + math.cos(a2) * 8, ty + math.sin(a2) * 8
        px = math.cos(a2 + math.pi / 2) * 2.6
        py = math.sin(a2 + math.pi / 2) * 2.6
        d.polygon([(tx + px, ty + py), (tx - px, ty - py), (nx, ny)],
                  fill=(150, 76, 235, 255), outline=(38, 10, 66, 255))
    d.ellipse([x - 5, y - 5, x + 5, y + 5],
              fill=(219, 164, 122, 255))


def alex_paleto(im):
    """Camiseta metal -> paleto aberto + camiseta branca."""
    a = np.array(im).astype(int)
    h, w = a.shape[:2]
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    mx, mn = a[..., :3].max(2), a[..., :3].min(2)
    yy = np.arange(h)[:, None]
    caido = w > h * 1.35
    limite = h * (0.95 if caido else 0.62)
    camisa = (al > 160) & (mx < 100) & (mx - mn < 40) & (yy < limite)
    rot, n = ndimage.label(camisa)
    if n:
        tam = ndimage.sum(camisa, rot, range(1, n + 1))
        maior = int(np.argmax(tam)) + 1
        camisa = np.isin(rot, [maior] +
                         [i + 1 for i, s in enumerate(tam) if s > 250])
    linhas = np.where(camisa.any(1))[0]
    if not len(linhas):
        return im
    y0, y1 = linhas.min(), linhas.max()
    # estampa clara (caveira/texto) encostada na camisa
    clara = (al > 160) & (mn > 62) & (mx - mn < 48) & \
            (yy > y0 + 3) & (yy < limite)
    estampa = ndimage.binary_dilation(
        clara & ndimage.binary_dilation(camisa, iterations=7),
        iterations=1) & (al > 160)
    saida = a.copy()
    luz = np.clip((0.3 * r + 0.59 * g + 0.11 * b) / 100, 0, 1)
    for c, base, topo in ((0, 38, 84), (1, 42, 88), (2, 58, 112)):
        saida[..., c] = np.where(camisa, base + (topo - base) * luz,
                                 saida[..., c])  # paleto cinza-azulado
    for c, v in enumerate((52, 56, 78)):
        saida[..., c] = np.where(estampa, v, saida[..., c])
    if not caido:
        # camiseta branca: faixa central reta (lapela), afunila
        linhas_ok, centros, larguras = [], [], []
        for y in range(y0, y1 + 1):
            xs = np.where(camisa[y] | estampa[y])[0]
            if len(xs) < 16:
                continue
            linhas_ok.append(y)
            centros.append(np.median(xs))
            larguras.append(xs.max() - xs.min())
        if linhas_ok:
            k = max(3, len(linhas_ok) // 3)
            cx_topo = float(np.median(centros[:k]))
            cx_base = float(np.median(centros[-k:]))
            larg = float(np.median(larguras))
            camiseta = np.zeros_like(camisa)
            for y in linhas_ok:
                frac = (y - y0) / max(1, y1 - y0)
                cx = cx_topo + (cx_base - cx_topo) * frac
                metade = max(5, larg * 0.24 * (1.25 - 0.85 * frac))
                x0 = max(0, int(cx - metade))
                x1 = min(w - 1, int(cx + metade))
                camiseta[y, x0:x1 + 1] = (camisa[y, x0:x1 + 1] |
                                          estampa[y, x0:x1 + 1])
            for c, v in enumerate((240, 238, 232)):
                sombra = 1 - 0.08 * (yy - y0) / max(1, y1 - y0)
                saida[..., c] = np.where(camiseta, v * sombra,
                                         saida[..., c])
            lapela = camiseta & ~ndimage.binary_erosion(camiseta,
                                                        iterations=2)
            for c, v in enumerate((22, 25, 40)):
                saida[..., c] = np.where(lapela, v, saida[..., c])
    return Image.fromarray(np.clip(saida, 0, 255).astype("uint8"),
                           "RGBA")


def main():
    with zipfile.ZipFile(BASE / "gfx.zip") as z:
        nomes = set(z.namelist())
        def original(nome):
            return Image.open(io.BytesIO(
                z.read(f"gfx/{nome}.png"))).convert("RGBA")
        idle_alex = original("alex_f00")
        if idle_alex.width != IDLE_ORIGINAL["alex"]:
            sys.exit("gfx.zip ja esta ajustado (idle Alex "
                     f"{idle_alex.width}px != 137): nada escrito.")
        for nome, fator in FATOR.items():
            for f in range(46):
                im = original(f"{nome}_f{f:02d}")
                if nome == "alex":
                    im = alex_paleto(im)
                    # correcoes: f17 faixa vazava pra perna
                    # levantada; f43 bloco branco retangular
                    if f in (17, 43):
                        a = np.array(im).astype(int)
                        mn = a[..., :3].min(2)
                        mx = a[..., :3].max(2)
                        yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
                        if f == 17:
                            alvo = (a[..., 3] > 160) & (mn > 170) & \
                                (mx - mn < 45) & (xx >= 90) & (yy >= 72)
                            cor = (38, 62, 78)
                        else:
                            alvo = (a[..., 3] > 160) & (mn > 205) & \
                                (mx - mn < 30) & (yy >= 112)
                            cor = (52, 56, 78)
                        for c, v in enumerate(cor):
                            a[..., c] = np.where(alvo, v, a[..., c])
                        im = Image.fromarray(
                            a.astype("uint8"), "RGBA")
                if nome == "darkness" and f in GARRAS:
                    pad = 16
                    tela = Image.new("RGBA",
                                     (im.width + 2 * pad, im.height),
                                     (0, 0, 0, 0))
                    tela.paste(im, (pad, 0), im)
                    for x, y, ang, comp in GARRAS[f]:
                        desenhar_garra(tela, x + pad, y, ang, comp)
                    im = tela
                if fator != 1.0:
                    im = im.resize((max(1, round(im.width * fator)),
                                    im.height), Image.LANCZOS)
                im.save(GFX / f"{nome}_f{f:02d}.png")
            print(nome, "fator", round(fator, 3),
                  "idle", round(IDLE_ORIGINAL[nome] * fator), "px")
    print("OK: gfx/ ajustado; regenerar gfx.zip (297 arquivos)")


if __name__ == "__main__":
    main()
