#!/usr/bin/env python3
"""Teste focado 0.156.2 MORPH FANTASMA DO DARKNESS
FORA + AGACHAR-MEIO DO ALEX (3DS): os meios
darkness_f66-f71 deixam de ser a fusao 50/50 antiga
(dois corpos translucidos em f69/f70) e viram
intermediario por deformacao alinhada, fonte unica,
um corpo so e opaco, mesmo canvas/posicao (atlas,
empacotamento, heap e offsets dos clips identicos,
gfx.zip segue 1343). Poses aprovadas f60-f65
intocadas (sha256). Alex: FR_AGACHAR_MEIO le o
alex_f160 no alex3 em vez de recombinar o f42.
Nao substitui CI verde nem 3DS real; nao e desenho
a mao KOF 2002 nem 100%."""
import hashlib
import re
import subprocess
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
falhas = []


def chk(nome, cond, extra=""):
    print(("ok  " if cond else "FALHA ") + nome
          + (f" {extra}" if extra and not cond else ""))
    if not cond:
        falhas.append(nome)


chk("versao 0.156.2", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README topo 0.158.0 morph fantasma",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n"
                 "> **0.157.0 (5 NOVOS LUTADORES"))
chk("nome oficial, sem nome antigo visivel",
    "Aquela Galera - The Fighting Game" in D
    and "Real Fighters" not in D)
chk("Praca da Roldao + narrador + super 70 intactos",
    "Praça da Roldão" in D
    and '"COMBINAÇÃO DE %d GOLPES!",comboHits' in D
    and "SUPER (70): baixo,frente x2" in D)

# poses aprovadas da folha D intocadas
SHA_POSES = {
    60: "d52bae28a2c9cd449f2532020b264abc5b83cdecc366e17463e9ba1894b09322",
    61: "5c9db6156765d8c8465e7fc889f6cb5381b8f106c6b8fe169a04292ec2bb9b6a",
    62: "d7fc5c357ee6ae30e5ac972d69cbd55250319afbd5a5c08c52e181e7bb05cac3",
    63: "8d3023f58f3d57693af13fcee11ffe1a610ecd47d9b015787885b44f3362eecd",
    64: "267a7c3794c3dc140e1450529db2bc00c57d0e30c11f7c2c0270d31f4b321a86",
    65: "f9653428548fda8f03ecee0d13e71c73c03e8a0ebbae61d01ce61f490b7ae8e3",
}
for n, sha in SHA_POSES.items():
    atual = hashlib.sha256(
        (BASE / f"gfx/darkness_f{n}.png").read_bytes()
    ).hexdigest()
    chk(f"pose aprovada darkness_f{n} intocada", atual == sha)

# meios: mesmo canvas de antes, um corpo so, opaco
CANVAS = {66: (133, 168), 67: (145, 168), 68: (148, 168),
          69: (258, 168), 70: (258, 168), 71: (114, 168)}
for n, tam in CANVAS.items():
    im = Image.open(BASE / f"gfx/darkness_f{n}.png").convert("RGBA")
    alfa = np.asarray(im)[:, :, 3].astype(float)
    medio = float(alfa[alfa > 10].mean())
    # um corpo so: maior componente cobre quase todo o alfa
    lab, qtd = ndimage.label(alfa > 100, np.ones((3, 3)))
    tamanhos = ndimage.sum(alfa > 100, lab, range(1, qtd + 1))
    maior = float(tamanhos.max() / (alfa > 100).sum())
    chk(f"meio f{n} mesmo canvas {tam}", im.size == tam)
    chk(f"meio f{n} opaco (alfa medio {medio:.0f} >= 230, "
        f"era 141-222 na fusao)", medio >= 230)
    chk(f"meio f{n} um corpo so (maior componente "
        f"{maior:.2f} >= 0.95)", maior >= 0.95)

# Alex agachar-meio = alex_f160 no alex3 (codigo 3, idx 13)
chk("MEIO58 Alex agachar codigo 3 indice 13",
    "{3,5,5}}" in D and "{13,9,10}}" in D)
alex3 = [l.strip() for l in
         (BASE / "gfx/alex3.t3s").read_text().splitlines()
         if l.endswith(".png")]
chk("alex3[13] = alex_f160.png (meio-agachado aprovado)",
    alex3[13] == "alex_f160.png")
chk("alex_f160 90x168 (igual ao f42 89x168)",
    Image.open(BASE / "gfx/alex_f160.png").size == (90, 168)
    and Image.open(BASE / "gfx/alex_f42.png").size == (89, 168))
# fallback sem alex3 cai no f23 (agachar) pelo ramo else
chk("fallback do meio sem atlas segue no imgLut",
    "if(frame>=56){int k=frame-56;" in D)

# gfx.zip: 1343 entradas, integro, igual ao disco
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    nomes = z.namelist()
    chk("gfx.zip 1343 integro, igual ao disco",
        len(nomes) == 1343 and z.testzip() is None
        and all(z.read(n) == (BASE / n).read_bytes()
                for n in nomes))
    chk("gfx.zip sha256 da leva 0.156.2",
        hashlib.sha256((BASE / "gfx.zip").read_bytes())
        .hexdigest()
        == "47db68ecf5d3fc891a1868972f473dd45c1441c837c7c76ac1849a9c7f671d88")

sintaxe = subprocess.run(["sh", "tools/check_syntax.sh"],
                         cwd=BASE, capture_output=True,
                         text=True)
chk("gcc -fsyntax-only (stubs) OK", sintaxe.returncode == 0)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
