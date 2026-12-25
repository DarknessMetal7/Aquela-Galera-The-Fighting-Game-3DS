#!/usr/bin/env python3
"""Limpa respingo roxo destacado dos frames de garra/especial
do Darkness (0.28.1, bug do Guigo: rosto do Alex bugado no
painel ATIVO -- particulas roxas soltas do sprite respingavam
sobre o rosto do defensor).

Remove so componentes DESLIGADOS do corpo (alpha>10, 8-vizinhos)
cuja maioria relevante e roxa (>=30% dos pixels roxos), mais o
halo de alpha baixo em volta deles (dilatacao de 2px, sem tocar
no componente principal). Garra/chama LIGADA a mao (componente
principal), corpo e rosto ficam intactos, sem borrao: pixel
removido vira transparente, nenhum pixel restante muda de cor.

Frames tratados: f15 (soco/garra), f37 (soco2), f19 (especial),
f39 (especial2) e f41 (respingo igual ao lado da mao).
Conferidos e limpos sem mexer: f14/f18 (antecipacao, sem
respingo roxo destacado). Nos demais frames darkness so ha
pontinhos roxos junto ao corpo/garra (f30-f32, f34, f38, f44,
f45), mantidos de proposito.

Backup dos originais em tools/sprites-antes-garra-limpa.zip
(criado uma vez, nunca sobrescrito). Rodar de novo e seguro:
sem respingo, nao altera nada.
"""
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
FRAMES = (15, 19, 37, 39, 41)
BACKUP = BASE / "tools" / "sprites-antes-garra-limpa.zip"


def roxo(p):
    return p[2] > p[0] + 10 and p[2] >= p[1] + 10 and p[2] > 40


def componentes(im):
    w, h = im.size
    px = im.load()
    vistos = set()
    comps = []
    for y in range(h):
        for x in range(w):
            if px[x, y][3] <= 10 or (x, y) in vistos:
                continue
            fila = [(x, y)]
            vistos.add((x, y))
            pts = []
            while fila:
                cx, cy = fila.pop()
                pts.append((cx, cy))
                for dx in (-1, 0, 1):
                    for dy in (-1, 0, 1):
                        nx, ny = cx + dx, cy + dy
                        if (0 <= nx < w and 0 <= ny < h
                                and (nx, ny) not in vistos
                                and px[nx, ny][3] > 10):
                            vistos.add((nx, ny))
                            fila.append((nx, ny))
            comps.append(pts)
    comps.sort(key=len, reverse=True)
    return comps


def limpar(im):
    """Devolve (imagem_limpa, pixels_removidos, componentes)."""
    px = im.load()
    comps = componentes(im)
    principal = set(comps[0])
    apagar = set()
    ncomp = 0
    for pts in comps[1:]:
        nroxo = sum(1 for p in pts if roxo(px[p]))
        if nroxo >= max(1, 0.3 * len(pts)):
            apagar.update(pts)
            ncomp += 1
    if not apagar:
        return im, 0, 0
    # halo: alpha baixo em volta do respingo, sem tocar o corpo
    halo = set()
    for (x, y) in apagar:
        for dx in range(-2, 3):
            for dy in range(-2, 3):
                p = (x + dx, y + dy)
                if p not in principal and p not in apagar:
                    halo.add(p)
    saida = im.copy()
    spx = saida.load()
    removidos = 0
    for (x, y) in apagar | halo:
        if 0 <= x < im.width and 0 <= y < im.height:
            if spx[x, y][3] > 0:
                removidos += 1
            spx[x, y] = (0, 0, 0, 0)
    return saida, removidos, ncomp


def main():
    if not BACKUP.exists():
        with zipfile.ZipFile(BACKUP, "w", zipfile.ZIP_DEFLATED) as z:
            for n in FRAMES:
                nome = f"gfx/darkness_f{n:02d}.png"
                z.write(BASE / nome, nome)
        print("backup criado:", BACKUP.name)
    for n in FRAMES:
        caminho = BASE / "gfx" / f"darkness_f{n:02d}.png"
        im = Image.open(caminho).convert("RGBA")
        limpa, removidos, ncomp = limpar(im)
        if removidos:
            limpa.save(caminho)
        print(f"darkness_f{n:02d}: {ncomp} componentes, "
              f"{removidos} pixels removidos, "
              f"tamanho {im.size} mantido")


if __name__ == "__main__":
    main()
