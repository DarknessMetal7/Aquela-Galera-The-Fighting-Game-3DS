#!/usr/bin/env python3
"""0.57.0 ANIMACAO V -- frames NOVOS f52-f55 por lutador
(reacoes: apanhar/bloquear/cair/levantar), mesma tecnica
honesta da 0.54.0/0.55.0: subquadro intermediario por
transformacao LOCALIZADA do sprite aprovado (deslocamento
inteiro por linha, sem re-amostragem nem borrao; cabeca/
rosto em traducao rigida pixel a pixel; rampa
ombro->quadril y=56..120; pernas/pes plantados identicos
abaixo de y=120). Nao e desenho do zero nem morph.

- f52 APANHAR_MEIO: base f40 (hit3), tronco recua e desce
  = impacto aprofundando (entre f40 e f20) e meio da
  volta pra guarda.
- f53 BLOQUEAR_MEIO: base f41 (block2), tronco recua e
  desce absorvendo (entre guarda3 e block2) e meio da
  volta.
- f54 CAIR_MEIO: base f43 (cair2), tronco recua e desce
  assentando (entre cair2 e cair, e entre cair2 e chao).
- f55 LEVANTAR_MEIO: base f42 (agachar2), tronco avanca
  e sobe = meio do levantar (entre agachar2 e passagem).

Amplitude por estilo (igual 0.54.0): Batuta/Mushi firmes
2px, Darkness/Nuscas/Alex 3px, Piu saltitante 4px. Canvas
208 de altura (bases ja sao 208), margem simetrica =
amplitude (centro preservado, nada cortado).

Memoria (o gargalo): 24 PNGs novos, mas NENHUM atlas
dobra de classe -- distribuicao por lutador conferida por
area (classe potencia de 2) E por fileiras shelf de 1024
na ordem do .t3s (nenhuma fileira nova):
- Darkness dividido: f52/f55 no sheet2 (idx 21/22),
  f53/f54 no sheet1 (idx 31/32) -- sheet1 dele ja esta
  a 86% da classe 1024x1024, os 4 juntos cruzariam;
- Nuscas/Piu/Mushi: os 4 no sheet1 (idx 31-34) -- no
  sheet2 cruzariam a classe de area (Nuscas/Piu) ou
  abririam fileira nova (Mushi);
- Batuta/Alex: os 4 no sheet2 (idx 21-24 / 22-25),
  dentro da folga de area e da ultima fileira.
Limite inferior por area igual ao da 0.55.0 (texturas
~22,1MB, linear ~26MB) e pior caso shelf igual (~30MB
< teto 32MB). test_inbetween confere area+fileiras dos
12 atlas; tex3ds real so o build confirma.
gfx.zip 340->364.
"""
from pathlib import Path

import numpy as np
from PIL import Image

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
LUTADORES = ["darkness", "batuta", "nuscas", "piu", "mushi",
             "alex"]
AMP = {"darkness": 3, "batuta": 2, "nuscas": 3, "piu": 4,
       "mushi": 2, "alex": 3}
# frame novo -> (base, sinal dx, dy)
NOVOS = {52: (40, -1, 1), 53: (41, -1, 1),
         54: (43, -1, 2), 55: (42, 1, -2)}
# frame novo -> atlas por lutador ("" = sheet1, "2" = sheet2)
ATLAS = {
    "darkness": {52: "2", 53: "", 54: "", 55: "2"},
    "batuta": {52: "2", 53: "2", 54: "2", 55: "2"},
    "nuscas": {52: "", 53: "", 54: "", 55: ""},
    "piu": {52: "", 53: "", 54: "", 55: ""},
    "mushi": {52: "", 53: "", 54: "", 55: ""},
    "alex": {52: "2", 53: "2", 54: "2", 55: "2"},
}
Y0, Y1 = 56, 120  # rampa ombro->quadril


def desloca(img, dx, dy):
    """Deslocamento inteiro por linha, mapeamento inverso
    (sem buraco nem rasgo): linha de saida y le a linha de
    origem y-dy*t(y), deslocada dx*t(y) na horizontal."""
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


for nome in LUTADORES:
    amp = AMP[nome]
    for novo, (base, sinal, dy) in NOVOS.items():
        img = Image.open(
            GFX / f"{nome}_f{base:02d}.png").convert("RGBA")
        desloca(img, sinal * amp, dy).save(
            GFX / f"{nome}_f{novo}.png")
        t3s = GFX / f"{nome}{ATLAS[nome][novo]}.t3s"
        linhas = t3s.read_text().splitlines()
        arq = f"{nome}_f{novo}.png"
        if arq not in linhas:
            linhas.append(arq)
            t3s.write_text("\n".join(linhas) + "\n")
    print(nome, [Image.open(GFX / f"{nome}_f{n}.png").size
                 for n in (52, 53, 54, 55)],
          [ATLAS[nome][n] or "1" for n in (52, 53, 54, 55)])
print("gerar_frames_reacao: OK (24 frames novos)")
