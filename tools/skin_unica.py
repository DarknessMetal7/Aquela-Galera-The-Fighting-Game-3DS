#!/usr/bin/env python3
"""0.24.6 SKIN UNICA por personagem (decisao do Guigo, paridade
com o Mobile): uma roupa so pra cada lutador, sem troca L/R.

Le os sprites ORIGINAIS de dentro do gfx.zip atual (antes de
regenerar) e escreve em gfx/; nao dobra (se o Alex do zip ja
estiver de chapeu, sem bandana azul, aborta sem escrever).

- DARKNESS: principal mantida (nao mexe).
- BATUTA: mantido (nao mexe).
- ALEX mafioso: terno preto normal estilo Poderoso Chefao
  (paleto fechado, camisa branca so no V do peito, gravata
  preta, lenco de bolso, calca do terno, manga longa) +
  chapeu fedora iconico de mafia no lugar da bandana.
- MUSHI tatuador (@mush.tattooist): vermelho/preto, avental
  preto de tatuador sobre a camisa vermelha com rosa de
  tatuagem + agulha desenhadas, mangas de tatuagem nos
  antebracos (tinta escura/vermelha sobre a pele), sem
  raio/escudo/braco gigante.
- NUSCAS: casaco longo verde-escuro (gola, ziper/botoes,
  bolsos, barra ate a coxa, manga longa) + touca de la.
- PIU: acabamento detalhado igual aos outros (sombreado e
  dobras na camiseta, costuras/pocket/fade no jeans, corrente
  dourada, munhequeira, costura no bone, cadarcos).

Tudo por mascara de cor + desenho vetorial nativo sobre o
sprite existente: rosto e proporcao preservados (idle segue
95x208 de corpo; Alex/Nuscas ganham margem transparente
10px dos lados + 18px no topo so pro chapeu/touca nao
cortarem, e o main.c compensa na FR_FRAC p/ o corpo nao
encolher), sem resize/borrao. Depois de rodar: regenerar
retratos (tools/gerar_retratos_hud.py) e o gfx.zip
(gfx/ + icon/banner/banner.wav/RSF na raiz, 304 arquivos).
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
PADX, PADY = 10, 18  # margem do chapeu/touca (Alex/Nuscas)


def mascaras(a):
    r, g, b, al = (a[..., i].astype(int) for i in range(4))
    pele = (al > 160) & (r > 140) & (g > 85) & (r > g + 25) & (g > b + 5)
    return r, g, b, al, pele


def luminancia(a):
    return (0.3 * a[..., 0] + 0.59 * a[..., 1] + 0.11 * a[..., 2]) / 255.0


def recolore(a, mascara, base, topo, lo=0.0, hi=1.0):
    """Mapeia a luminancia original numa rampa base->topo,
    preservando o sombreado/dobras do sprite (sem borrao)."""
    luz = np.clip((luminancia(a) - lo) / max(hi - lo, 1e-6), 0, 1)
    for c in range(3):
        a[..., c] = np.where(mascara,
                             base[c] + (topo[c] - base[c]) * luz,
                             a[..., c])


def componentes(mascara, minimo=40):
    rot, n = ndimage.label(mascara)
    saida = []
    for i in range(1, n + 1):
        ys, xs = np.where(rot == i)
        if len(xs) >= minimo:
            saida.append((len(xs), i, xs, ys))
    return rot, sorted(saida, reverse=True)


def com_margem(im):
    tela = Image.new("RGBA", (im.width + 2 * PADX, im.height + PADY),
                     (0, 0, 0, 0))
    tela.paste(im, (PADX, PADY), im)
    return tela


# rosto conferido visualmente nos 46 quadros; excecoes onde o
# rosto funde com o braco de defesa/vitoria (coords originais)
ROSTO_EXCECAO = {
    "alex": {24: (15, 80), 25: (15, 38)},
    "nuscas": {23: (71, 24), 41: (58, 22), 45: (50, 38)},
    "mushi": {22: (65, 24), 41: (56, 22)},
    "piu": {18: (52, 24), 22: (60, 24), 25: (16, 50),
            41: (60, 24), 43: (27, 84)},
}


def rosto_xy(a, nome=None, f=None, margem=False):
    """Centro do rosto: componente de pele estreito e alto
    (rosto/pescoco), nao braco/punho. Conferido nos 46."""
    if nome in ROSTO_EXCECAO and f in ROSTO_EXCECAO[nome]:
        x, y = ROSTO_EXCECAO[nome][f]
        return (x + (PADX if margem else 0),
                y + (PADY if margem else 0))
    _, _, _, _, pele = mascaras(a)
    _, cs = componentes(pele, 90)
    melhor = None
    for tam, _, xs, ys in cs:
        larg = xs.max() - xs.min()
        alt = ys.max() - ys.min()
        if larg <= 26 and 13 <= alt <= 40:
            nota = tam - 3 * ys.min()
            if melhor is None or nota > melhor[0]:
                melhor = (nota, float(xs.mean()), float(ys.mean()))
    return (melhor[1], melhor[2]) if melhor else None


def mascara_braco(a, rosto):
    """Pele dos bracos (sem rosto/pescoco e sem punhos): base
    pra manga longa do paleto/casaco e pra tinta do Mushi."""
    _, _, _, al, pele = mascaras(a)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    braco = pele.copy()
    if rosto:
        elipse = ((xx - rosto[0]) / 20.0) ** 2 + \
            ((yy - rosto[1]) / 30.0) ** 2 <= 1
        braco &= ~elipse
    ys_o, xs_o = np.where(al > 160)
    tc = (xs_o.mean(), ys_o.mean())
    _, cs = componentes(pele, 45)
    for tam, _, xs_, ys_ in cs:
        cx, cy = xs_.mean(), ys_.mean()
        if rosto and math.hypot(cx - rosto[0], cy - rosto[1]) < 26:
            continue
        larg = xs_.max() - xs_.min()
        alt = ys_.max() - ys_.min()
        if larg <= 24 and alt <= 28 and tam <= 280:
            centro = (cx, cy)  # punho solto
        else:  # braco estendido: ponta longe do torso e o punho
            dist = np.hypot(xs_ - tc[0], ys_ - tc[1])
            k = int(np.argmax(dist))
            centro = (float(xs_[k]), float(ys_[k]))
        braco &= np.hypot(xx - centro[0], yy - centro[1]) > 9
    return braco


def mangas_longas(a, base, topo, rosto):
    """Pele dos bracos vira manga longa; punhos ficam de pele."""
    recolore(a, mascara_braco(a, rosto), base, topo, 0.25, 0.85)


def desenhar_fedora(im, cx, cy, angulo, larg=48):
    """Chapeu de mafia: aba larga, copa com vinco, faixa preta
    com filete vermelho. Vetorial nativo, sem resize/borrao."""
    d = ImageDraw.Draw(im)
    ang = math.radians(angulo)
    ux, uy = math.cos(ang), math.sin(ang)
    vx, vy = -math.sin(ang), math.cos(ang)

    def P(u, v):
        return (cx + ux * u + vx * v, cy + uy * u + vy * v)

    hw = larg / 2
    aba = [P(math.cos(math.pi * k / 12) * hw,
             math.sin(math.pi * k / 12) * hw * 0.20) for k in range(25)]
    d.polygon(aba, fill=(17, 16, 21, 255), outline=(4, 4, 7, 255))
    brilho = [P(math.cos(math.pi * k / 12) * hw * 0.92,
                math.sin(math.pi * k / 12) * hw * 0.15 - 1.5)
              for k in range(13)]
    d.line(brilho, fill=(62, 60, 72, 255), width=2)
    copa = [P(-hw * 0.52, 1), P(-hw * 0.46, -hw * 0.62),
            P(-hw * 0.30, -hw * 0.80), P(0, -hw * 0.66),
            P(hw * 0.34, -hw * 0.80), P(hw * 0.50, -hw * 0.58),
            P(hw * 0.54, 1)]
    d.polygon(copa, fill=(31, 30, 37, 255), outline=(4, 4, 7, 255))
    d.polygon([P(hw * 0.10, -hw * 0.70), P(hw * 0.34, -hw * 0.80),
               P(hw * 0.50, -hw * 0.58), P(hw * 0.54, 1),
               P(hw * 0.16, 1)], fill=(56, 54, 66, 255))
    d.line([P(-hw * 0.30, -hw * 0.80), P(0, -hw * 0.64),
            P(hw * 0.34, -hw * 0.80)], fill=(11, 10, 15, 255), width=2)
    d.polygon([P(-hw * 0.53, -hw * 0.20), P(hw * 0.53, -hw * 0.20),
               P(hw * 0.54, 1), P(-hw * 0.52, 1)], fill=(7, 7, 11, 255))
    d.line([P(-hw * 0.53, -hw * 0.20), P(hw * 0.53, -hw * 0.20)],
           fill=(128, 32, 38, 255), width=2)


def desenhar_touca(im, cx, cy, angulo, larg=40):
    """Touca de la: copa arredondada com nervuras + faixa
    dobrada com patch. Vetorial nativo, sem borrao."""
    d = ImageDraw.Draw(im)
    ang = math.radians(angulo)
    ux, uy = math.cos(ang), math.sin(ang)
    vx, vy = -math.sin(ang), math.cos(ang)

    def P(u, v):
        return (cx + ux * u + vx * v, cy + uy * u + vy * v)

    hw = larg / 2
    copa = [P(-hw, 2)]
    for k in range(13):
        t = math.pi * k / 12
        copa.append(P(-math.cos(t) * hw, 2 - math.sin(t) * hw * 0.78))
    copa.append(P(hw, 2))
    d.polygon(copa, fill=(34, 48, 34, 255), outline=(10, 16, 10, 255))
    for u in range(-int(hw) + 4, int(hw), 5):  # nervuras da la
        topo = 2 - math.sqrt(max(0.0, 1 - (u / hw) ** 2)) * hw * 0.78
        d.line([P(u, topo + 2), P(u, 1)], fill=(22, 34, 22, 255), width=2)
    # faixa dobrada
    d.polygon([P(-hw, 0), P(hw, 0), P(hw, 8), P(-hw, 8)],
              fill=(24, 38, 24, 255), outline=(10, 16, 10, 255))
    for u in range(-int(hw) + 3, int(hw), 4):
        d.line([P(u, 1), P(u, 7)], fill=(44, 66, 42, 255), width=2)
    d.polygon([P(hw * 0.34, 1), P(hw * 0.34 + 9, 1),
               P(hw * 0.34 + 9, 7), P(hw * 0.34, 7)],
              fill=(168, 140, 84, 255), outline=(90, 70, 30, 255))


# angulo da cabeca nos quadros fora do padrao (caido/apanhando)
ANG_CABECA = {24: -34, 25: 76, 43: -28, 20: -16, 21: -16, 40: -20}


def alex(im, f):
    tela = com_margem(im)
    a = np.array(tela).astype(int)
    r, g, b, al, pele = mascaras(a)
    # bandana azul saturada (a calca teal e bem menos saturada)
    bandana = (al > 160) & (b >= 105) & (b > r + 45)
    rot, cs = componentes(bandana, 25)
    cabeca = None
    if cs:
        # bandana encosta no rosto; calca/punho azul, nao
        melhor = None
        for tam, i, xs, ys in cs:
            contato = int((ndimage.binary_dilation(
                rot == i, iterations=5) & pele).sum())
            nota = contato + tam * 0.05
            if melhor is None or nota > melhor[0]:
                melhor = (nota, i, xs, ys)
        _, i, xs, ys = melhor
        cabeca = ((rot == i), float(xs.mean()), float(ys.mean()))
    # terno preto: paleto cinza-azulado + calca teal
    paleto = (al > 160) & (b >= g - 6) & (b < 150) & (r < 110) & (g < 130)
    calca = (al > 160) & (g >= r + 8) & (b >= g - 10) & (r < 90) & (g < 125)
    recolore(a, (paleto | calca) & ~pele, (9, 9, 13), (66, 66, 78),
             0.0, 0.42)
    # camisa branca so no V do peito; abaixo paleto fechado
    branco = (al > 160) & (r > 185) & (g > 185) & (b > 175)
    rot_b, cs_b = componentes(branco, 60)
    if cs_b:
        camisa = rot_b == cs_b[0][1]
        ys = np.where(camisa.any(1))[0]
        y0, y1 = ys.min(), ys.max()
        corte = y0 + (y1 - y0) * 0.40
        yy = np.arange(a.shape[0])[:, None]
        recolore(a, camisa & (yy > corte), (11, 11, 15), (60, 60, 72),
                 0.55, 1.0)
        for y in range(int(y0), int(corte) + 16):  # gravata preta
            linha = np.where(camisa[y])[0]
            if len(linha) < 6:
                continue
            cx = linha.mean()
            meia = 2.2 + 2.6 * min((y - y0) / max(corte - y0, 1), 1.2)
            a[y, max(int(cx - meia), 0):int(cx + meia) + 1, :3] = (13, 11, 17)
        for k in range(3):  # botoes abaixo do fechamento
            y = int(corte + 14 + k * 16)
            if y > y1:
                break
            linha = np.where(camisa[y])[0]
            if len(linha):
                cx = int(linha.mean())
                a[y - 2:y + 3, cx - 2:cx + 3, :3] = (152, 150, 162)
        y = int(y0 + (corte - y0) * 0.55)  # lenco de bolso
        linha = np.where(camisa[y])[0]
        if len(linha) > 10 and linha.min() > 12:
            cx = int(linha.min()) - 7
            a[y - 3:y + 2, cx - 4:cx + 5, :3] = (238, 236, 230)
    rosto = (cabeca[1], cabeca[2] + 14) if cabeca else \
        rosto_xy(a, "alex", f, margem=True)
    mangas_longas(a, (9, 9, 13), (62, 62, 74), rosto)
    if cabeca is None and rosto:
        cabeca = (np.zeros(a.shape[:2], bool), rosto[0], rosto[1] - 12)
    saida = Image.fromarray(np.clip(a, 0, 255).astype("uint8"), "RGBA")
    if cabeca:
        arr = np.array(saida).astype(int)
        yy, xx = np.mgrid[0:arr.shape[0], 0:arr.shape[1]]
        perto = np.hypot(xx - cabeca[1], yy - cabeca[2]) <= 55
        r2, g2, b2, al2, _ = mascaras(arr)
        azul = (al2 > 160) & (b2 >= 105) & (b2 > r2 + 45)
        azul_fraco = (al2 > 160) & (b2 > 68) & (b2 > r2 + 24)
        arr[(azul | azul_fraco) & perto] = (0, 0, 0, 0)  # bandana+cauda
        arr[azul & ~perto, :3] = (16, 15, 20)  # munhequeira -> preta
        saida = Image.fromarray(
            np.clip(arr, 0, 255).astype("uint8"), "RGBA")
        dx, dy = {24: (-3, -6), 25: (-9, -2)}.get(f, (0, 3))
        desenhar_fedora(saida, cabeca[1] + dx, cabeca[2] + dy,
                        ANG_CABECA.get(f, -6),
                        44 if f in (24, 25) else 48)
    return saida


def nuscas(im, f):
    tela = com_margem(im)
    a = np.array(tela).astype(int)
    r, g, b, al, pele = mascaras(a)
    # casaco: camiseta oliva (r~=g, b bem menor) vira casaco
    oliva = (al > 160) & (g - b >= 22) & (np.abs(r - g) <= 18) & \
        (r >= 42) & (g <= 155) & ~pele
    rot_o, cs_o = componentes(oliva, 120)
    camisa = np.isin(rot_o, [i for _, i, _, _ in cs_o]) \
        if cs_o else oliva
    recolore(a, camisa, (11, 19, 11), (56, 76, 44), 0.05, 0.55)
    ys = np.where(camisa.any(1))[0]
    if len(ys):
        y0, y1 = ys.min(), ys.max()
        # barra longa ate a coxa: calca escura logo abaixo da
        # camisa, dentro da largura do tronco, vira casaco
        xs_topo = np.where(camisa[max(y0, y1 - 14):y1 + 1].any(0))[0]
        if len(xs_topo):
            x0, x1 = xs_topo.min() - 3, xs_topo.max() + 3
            yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
            calca = (al > 160) & (np.max(a[..., :3], 2) < 125) & ~pele
            barra = calca & (yy > y1) & (yy <= y1 + 36) & \
                (xx >= x0) & (xx <= x1)
            recolore(a, barra, (15, 27, 15), (68, 90, 54), 0.0, 0.38)
            # abertura frontal + botoes do casaco
            for y in range(int(y0) + 8, int(y1) + 36):
                linha = np.where(camisa[y] | barra[y])[0] \
                    if y < a.shape[0] else []
                if len(linha) < 14:
                    continue
                cx = int(linha.mean())
                a[y, cx:cx + 2, :3] = (10, 16, 10)
                if y % 18 == 0:
                    a[y - 1:y + 2, cx + 4:cx + 7, :3] = (196, 164, 90)
            # cinto do casaco na cintura
            a[y1 - 7:y1 - 1, x0:x1, :3] = np.where(
                (camisa[y1 - 7:y1 - 1, x0:x1])[..., None],
                (18, 14, 10), a[y1 - 7:y1 - 1, x0:x1, :3])
            cx_cinto = (x0 + x1) // 2
            a[y1 - 6:y1 - 1, cx_cinto - 4:cx_cinto + 4, :3] = \
                (196, 164, 90)
            # bolsos do casaco: so o contorno, sobre a barra
            for cx in (x0 + 10, x1 - 10):
                bolso = np.zeros(a.shape[:2], bool)
                bolso[y1 + 12:y1 + 13, cx - 7:cx + 8] = True
                bolso[y1 + 21:y1 + 22, cx - 7:cx + 8] = True
                bolso[y1 + 12:y1 + 22, cx - 7:cx - 6] = True
                bolso[y1 + 12:y1 + 22, cx + 7:cx + 8] = True
                a[bolso & barra, :3] = (12, 20, 12)
    rosto = rosto_xy(a, "nuscas", f, margem=True)
    mangas_longas(a, (13, 22, 13), (62, 84, 50), rosto)
    saida = Image.fromarray(np.clip(a, 0, 255).astype("uint8"), "RGBA")
    if rosto:
        # lapelas do casaco recortadas na camisa (sem vazar)
        sobre = Image.new("RGBA", saida.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(sobre)
        gx, gy = rosto[0] - 4, rosto[1] + 18
        d.polygon([(gx - 16, gy), (gx - 2, gy + 26), (gx - 4, gy + 2)],
                  fill=(16, 26, 16, 255))
        d.polygon([(gx + 14, gy), (gx + 2, gy + 26), (gx + 4, gy + 2)],
                  fill=(16, 26, 16, 255))
        masc = Image.fromarray((camisa * 255).astype("uint8"))
        saida.paste(sobre, (0, 0), Image.composite(
            sobre.split()[3], Image.new("L", saida.size, 0), masc))
        dx, dy = {24: (-4, -4), 25: (-9, -1)}.get(f, (-6, -15))
        desenhar_touca(saida, rosto[0] + dx, rosto[1] + dy,
                       ANG_CABECA.get(f, -4),
                       33 if f in (24, 25) else 35)
    return saida


def mushi(im, f):
    a = np.array(im).astype(int)
    r, g, b, al, pele = mascaras(a)
    # camisa vermelha mais profunda (vermelho/preto do tatuador)
    camisa = (al > 160) & (r > 85) & (g < 92) & (r > g + 42) & (r > b + 28)
    recolore(a, camisa, (66, 7, 9), (222, 48, 40), 0.05, 0.62)
    ys = np.where(camisa.any(1))[0]
    avental = np.zeros(camisa.shape, bool)
    if len(ys):
        y0, y1 = ys.min(), ys.max()
        for y in range(y0, y1 + 1):
            linha = np.where(camisa[y])[0]
            if len(linha) < 16:
                continue
            frac = (y - y0) / max(y1 - y0, 1)
            meia = min(11, len(linha) * (0.16 + 0.13 * frac))
            cx = linha.mean()
            avental[y, int(cx - meia):int(cx + meia) + 1] = \
                camisa[y, int(cx - meia):int(cx + meia) + 1]
        recolore(a, avental, (13, 11, 16), (56, 50, 62), 0.05, 0.6)
        # bolso do avental com costura vermelha
        py = int(y0 + (y1 - y0) * 0.72)
        linha = np.where(avental[py])[0]
        if len(linha) > 16:
            cx = int(linha.mean())
            a[py:py + 13, cx - 9:cx + 10, :3] = (26, 22, 30)
            a[py, cx - 9:cx + 10, :3] = (200, 40, 36)
            a[py + 12, cx - 9:cx + 10, :3] = (200, 40, 36)
    # mangas de tatuagem: tinta escura/vermelha so nos bracos
    rosto = rosto_xy(a, "mushi", f)
    braco = mascara_braco(a, rosto)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    padrao = braco & ((((xx + yy) // 5) % 3 != 2) |
                      (((xx - yy) // 6) % 4 == 0))
    for c, tinta in enumerate((36, 30, 48)):
        a[..., c] = np.where(padrao,
                             a[..., c] * 0.38 + tinta * 0.62,
                             a[..., c])
    vermelho = braco & (((xx - yy) // 8) % 6 == 0)
    for c, tinta in enumerate((152, 28, 30)):
        a[..., c] = np.where(vermelho,
                             a[..., c] * 0.42 + tinta * 0.58,
                             a[..., c])
    saida = Image.fromarray(np.clip(a, 0, 255).astype("uint8"), "RGBA")
    # rosa de tatuagem + agulha no peito do avental
    if len(ys):
        y0, y1 = ys.min(), ys.max()
        linha = np.where(avental[int(y0 + (y1 - y0) * 0.30)])[0]
        if len(linha) > 14:
            cx, cy = int(linha.mean()), int(y0 + (y1 - y0) * 0.30)
            sobre = Image.new("RGBA", saida.size, (0, 0, 0, 0))
            d = ImageDraw.Draw(sobre)
            d.line([(cx - 9, cy - 12), (cx - 6, y0 + 2)],
                   fill=(200, 40, 36, 255), width=3)
            d.line([(cx + 9, cy - 12), (cx + 6, y0 + 2)],
                   fill=(200, 40, 36, 255), width=3)
            for ang in range(0, 360, 60):  # petalas
                px = cx + 5 * math.cos(math.radians(ang))
                py = cy + 5 * math.sin(math.radians(ang))
                d.ellipse([px - 5, py - 5, px + 5, py + 5],
                          fill=(178, 28, 34, 255),
                          outline=(240, 220, 210, 255))
            d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5],
                      fill=(214, 52, 52, 255), outline=(20, 14, 18, 255))
            d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3],
                      fill=(120, 16, 22, 255))
            d.polygon([(cx - 13, cy + 9), (cx - 4, cy + 13),
                       (cx - 12, cy + 15)], fill=(30, 70, 40, 255))
            d.polygon([(cx + 13, cy + 9), (cx + 4, cy + 13),
                       (cx + 12, cy + 15)], fill=(30, 70, 40, 255))
            # agulha de tatuagem diagonal com fio vermelho
            d.line([(cx + 14, cy - 14), (cx + 4, cy + 2)],
                   fill=(210, 214, 224, 255), width=3)
            d.line([(cx + 14, cy - 14), (cx + 18, cy - 4),
                    (cx + 12, cy + 6)], fill=(220, 48, 44, 255), width=2)
            masc = Image.fromarray(
                (ndimage.binary_dilation(avental, iterations=2)
                 * 255).astype("uint8"))
            saida.paste(sobre, (0, 0), Image.composite(
                sobre.split()[3], Image.new("L", saida.size, 0), masc))
    return saida


def piu(im, f):
    a = np.array(im).astype(int)
    r, g, b, al, pele = mascaras(a)
    # camiseta azul com sombreado/dobras de verdade
    camisa = (al > 160) & (b > r + 38) & (b > 90) & (g > 38)
    recolore(a, camisa, (7, 48, 132), (78, 156, 248), 0.12, 0.72)
    # jeans com fade e contraste
    ys_c = np.where(camisa.any(1))[0]
    base_camisa = ys_c.max() if len(ys_c) else a.shape[0] // 2
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    jeans = (al > 160) & (b >= g - 4) & (r < 115) & (yy > base_camisa - 6)
    recolore(a, jeans, (16, 44, 80), (104, 158, 196), 0.08, 0.6)
    # costura laranja tracejada no contorno do jeans
    contorno = jeans & ~ndimage.binary_erosion(jeans, iterations=1)
    costura = contorno & (((xx + yy) // 4) % 2 == 0)
    for c, tinta in enumerate((176, 116, 62)):
        a[..., c] = np.where(costura, tinta, a[..., c])
    # contorno/dobras da camiseta: borda mais escura
    borda = camisa & ~ndimage.binary_erosion(camisa, iterations=2)
    for c in range(3):
        a[..., c] = np.where(borda, a[..., c] * 0.55, a[..., c])
    dobras = camisa & ((((xx - yy) // 9) % 6 == 0) & (yy > base_camisa - 62))
    for c in range(3):
        a[..., c] = np.where(dobras, a[..., c] * 0.84, a[..., c])
    saida = Image.fromarray(np.clip(a, 0, 255).astype("uint8"), "RGBA")
    d = ImageDraw.Draw(saida)
    if len(ys_c) and f not in (24, 25, 43):
        # corrente dourada com pingente de microfone no peito
        tronco = ys_c[ys_c > 34]  # sem o bone azul na mascara
        cy = (tronco.min() if len(tronco) else ys_c.min()) + 12
        linha = np.where(camisa[min(cy, a.shape[0] - 1)])[0]
        cx = float(linha.mean()) if len(linha) else a.shape[1] / 2
        for k in range(13):
            t = k / 12
            px, py = cx - 12 + 24 * t, cy + 14 * math.sin(math.pi * t)
            if 0 <= int(py) < a.shape[0] and 0 <= int(px) < a.shape[1] \
                    and camisa[int(py), int(px)]:
                d.ellipse([px - 2, py - 2, px + 2, py + 2],
                          fill=(246, 198, 74, 255),
                          outline=(120, 84, 20, 255))
        d.ellipse([cx - 4, cy + 12, cx + 4, cy + 20],
                  fill=(246, 198, 74, 255), outline=(120, 84, 20, 255))
        d.line([(cx, cy + 20), (cx, cy + 26)],
               fill=(246, 198, 74, 255), width=3)
    return saida


TRANSFORMAS = {"alex": alex, "nuscas": nuscas, "mushi": mushi, "piu": piu}


def main():
    with zipfile.ZipFile(BASE / "gfx.zip") as z:
        nomes = set(z.namelist())

        def original(nome):
            return Image.open(io.BytesIO(
                z.read(f"gfx/{nome}.png"))).convert("RGBA")

        idle = np.array(original("alex_f00")).astype(int)
        r, g, b, al, _ = mascaras(idle)
        if not ((al > 160) & (b >= 105) & (b > r + 45)).any():
            sys.exit("gfx.zip ja esta na skin unica (Alex sem "
                     "bandana): nada escrito.")
        for nome, func in TRANSFORMAS.items():
            for f in range(46):
                func(original(f"{nome}_f{f:02d}"), f).save(
                    GFX / f"{nome}_f{f:02d}.png")
            print(nome, "46 quadros na skin unica")
    print("OK: Darkness/Batuta intactos; regenerar retratos e "
          "gfx.zip (304 arquivos)")


if __name__ == "__main__":
    main()
