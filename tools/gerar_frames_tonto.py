#!/usr/bin/env python3
"""0.59.0 ANIMAÇÃO VII — frame NOVO f59 TONTO-MEIO,
mesma técnica honesta das 0.54.0–0.58.0: subquadro
intermediário por transformação LOCALIZADA do sprite
aprovado (deslocamento inteiro por linha, sem
re-amostragem nem borrão; cabeça/rosto em tradução
rígida pixel a pixel; rampa ombro→quadril y=56..120;
pernas/pés plantados idênticos abaixo de y=120).
Não é desenho do zero nem morph.

- f59 TONTO-MEIO: base f40 (hit3), tronco recua e
  desce 2px = fundo do balanço do tonto (mais fundo
  que o f52 apanhar-meio, dy=1), meio da ida e da
  volta do ciclo de tontura/guarda quebrada, que era
  o clip mais fraco (8 tempos recombinando hit/idle,
  sem frame próprio) e vira 12 tempos/36 ticks.

Amplitude por estilo (igual 0.54.0): Batuta/Mushi
firmes 2px, Darkness/Nuscas 3px, Piu saltitante 4px.
Canvas 208 de altura, margem simétrica = amplitude
(centro preservado, nada cortado).

Memória (orçamento provado ANTES de escrever, abaixo):
5 PNGs novos e NENHUM atlas dobra de classe de área —
Darkness sheet2 (819,3k→855,7k da classe 1024k),
Batuta sheet1 (620,7k→643,0k), Nuscas sheet2
(499,8k→520,2k da classe 512k, folga final 4,1k),
Piu sheet1 (724,0k→749,0k), Mushi sheet1
(725,6k→746,2k). Shelf gulosa de 1024 sem trim:
só o sheet2 do Darkness abre fileira (última já em
1011); pelo bbox de alfa (conteúdo real) a última
fileira dele está em 466 e o f59 aparado (~143)
cabe nela (609) sem abrir fileira em nenhum atlas.
Alex: NENHUM frame novo — os dois atlas dele estão
a 3,4k/1,8k da classe e qualquer frame dobraria uma
(+1MB); ele recombina o equivalente f40 pelo imgLut,
com os mesmos subquadros/transformações. Limite
inferior por área igual ao da 0.58.0 (texturas
~22,1MB, linear ~26MB < teto 32MB), SystemMode
64MB, RGBA5551. gfx.zip 379→384.
"""
import math
from pathlib import Path

import numpy as np
from PIL import Image

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
LUTADORES = ["darkness", "batuta", "nuscas", "piu",
             "mushi"]  # alex: sem folga, recombina f40
AMP = {"darkness": 3, "batuta": 2, "nuscas": 3,
       "piu": 4, "mushi": 2}
NOVO, BASE_F, SINAL, DY = 59, 40, -1, 2
ATLAS = {"darkness": "2", "batuta": "", "nuscas": "2",
         "piu": "", "mushi": ""}
Y0, Y1 = 56, 120  # rampa ombro→quadril


def desloca(img, dx, dy):
    """Deslocamento inteiro por linha, mapeamento
    inverso (sem buraco nem rasgo): linha de saída y lê
    a linha de origem y-dy*t(y), deslocada dx*t(y)."""
    pad = abs(dx)
    w, h = img.size
    assert h == 208, (w, h)
    src = np.asarray(img)
    out = np.zeros((208, w + 2 * pad, 4), dtype=np.uint8)
    for y in range(208):
        t = (1.0 if y <= Y0 else 0.0 if y >= Y1
             else 1.0 - (y - Y0) / (Y1 - Y0))
        sy = round(y - dy * t)
        sx = round(dx * t)
        if 0 <= sy < h:
            out[y, pad + sx:pad + sx + w] = src[sy]
    return Image.fromarray(out, "RGBA")


def medidas(nome, suf, extra=None):
    """(classe de área, fileiras shelf sem trim,
    fileiras shelf pelo bbox de alfa) do atlas, com
    um PNG extra opcional (w,h,tw,th) no fim."""
    linhas = (GFX / f"{nome}{suf}.t3s").read_text() \
        .splitlines()
    sizes, trims = [], []
    for ln in linhas[1:]:
        if not ln.endswith(".png"):
            continue
        im = Image.open(GFX / ln).convert("RGBA")
        sizes.append(im.size)
        bb = im.getchannel("A").getbbox()
        trims.append((bb[2] - bb[0], bb[3] - bb[1])
                     if bb else (0, 0))
    if extra:
        sizes.append(extra[:2])
        trims.append(extra[2:])
    area = sum(w * h for w, h in sizes)
    classe = 1 << math.ceil(math.log2(area))

    def fileiras(ws):
        n, atual = 1, 0
        for w, _h in ws:
            if atual + w > 1024:
                n += 1
                atual = 0
            atual += w
        return n
    return classe, fileiras(sizes), fileiras(trims)


# prova de orçamento ANTES de escrever qualquer PNG:
# classe de área igual nos 12 atlas e nenhuma fileira
# nova pelo bbox de alfa; shelf sem trim só abre no
# sheet2 do Darkness (última fileira já em 1011)
antes = {(n, s): medidas(n, s)
         for n in LUTADORES + ["alex"] for s in ("", "2")}
gerados = {}
for nome in LUTADORES:
    amp = AMP[nome]
    img = Image.open(
        GFX / f"{nome}_f{BASE_F:02d}.png").convert("RGBA")
    novo = desloca(img, SINAL * amp, DY)
    bb = novo.getchannel("A").getbbox()
    extra = (novo.width, novo.height,
             bb[2] - bb[0], bb[3] - bb[1])
    suf = ATLAS[nome]
    classe, fil, fil_trim = medidas(nome, suf, extra)
    c0, f0, ft0 = antes[(nome, suf)]
    assert classe == c0, (nome, suf, classe, c0)
    assert fil_trim == ft0, (nome, suf, fil_trim, ft0)
    assert fil == f0 or (nome, suf) == ("darkness", "2"), \
        (nome, suf, fil, f0)
    gerados[nome] = novo
    print(f"{nome}: f59 {extra[0]}x208 no sheet"
          f"{suf or '1'}, classe {classe} igual, "
          f"fileiras trim {ft0} iguais, shelf sem trim "
          f"{f0}->{fil}")
# Alex provado sem folga: qualquer frame dobra classe
for suf in ("", "2"):
    classe, _f, _ft = medidas("alex", suf, (96, 208, 90, 208))
    assert classe > antes[("alex", suf)][0], suf
print("orçamento provado antes de escrever: nenhum "
      "atlas dobra de classe, Alex sem folga")

for nome, novo in gerados.items():
    novo.save(GFX / f"{nome}_f{NOVO}.png")
    t3s = GFX / f"{nome}{ATLAS[nome]}.t3s"
    linhas = t3s.read_text().splitlines()
    arq = f"{nome}_f{NOVO}.png"
    if arq not in linhas:
        linhas.append(arq)
        t3s.write_text("\n".join(linhas) + "\n")
print("gerar_frames_tonto: OK (5 frames novos f59)")
