#!/usr/bin/env python3
"""0.54.0 ANIMACAO III -- frames NOVOS f46/f47 por lutador.

Tecnica honesta (nao e desenho do zero, nao e morph): subquadro
intermediario por transformacao LOCALIZADA do sprite aprovado.
Cada linha do sprite desloca um numero INTEIRO de px (sem
re-amostragem, sem borrao): cabeca/rosto/tronco/braco deslocam
cheio (acima de y=56 o deslocamento e constante = traducao
rigida, rosto pixel a pixel identico, so muda de lugar), a
rampa y=56..120 (ombro->quadril) reduz o deslocamento ate
zero e as pernas/pes ficam plantados. Resultado: movimento
secundario de verdade -- o tronco respira/inclina contra as
pernas -- sem deformar rosto, sem derreter (fluxo optico
descartado) e sem tocar o sprite aprovado (arquivo novo).

- f46 IDLE_MEIO: base f30 (idle2), tronco pra frente e sobe
  (respiracao alta / assentamento da recuperacao).
- f47 ANDAR_MEIO: base f09 (passagem, pernas cruzando),
  tronco atrasa pra tras e desce (peso do passo); canvas
  208 de altura com o conteudo em y+2 (mesma ancora do
  FR_FRAC/FR_DY do f09: pes e topo no mesmo lugar).

Amplitude por estilo: Batuta/Mushi firmes (2px), Darkness/
Nuscas/Alex base (3px), Piu saltitante (4px). Canvas com
margem simetrica (centro preservado, nada cortado).
Memoria: f46/f47 entram no sheet2 (rgba5551); a soma de
larguras continua cabendo nas mesmas 2 fileiras de 1024
(3 pro Darkness, ja em 1024x1024) -- atlas nao dobra,
orcamento linear da 0.48.0 mantido (test_inbetween confere
fileiras + area potencia de 2). gfx.zip 304 -> 316.
"""
from pathlib import Path

import numpy as np
from PIL import Image

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
LUTADORES = ["darkness", "batuta", "nuscas", "piu", "mushi",
             "alex"]
# estilo: (dx,dy) idle-meio / andar-meio (px do sprite)
ESTILO = {
    "darkness": ((3, -2), (-3, 2)),
    "batuta": ((2, -1), (-2, 2)),
    "nuscas": ((3, -2), (-3, 1)),
    "piu": ((4, -3), (-4, 3)),
    "mushi": ((2, -1), (-2, 2)),
    "alex": ((3, -2), (-3, 2)),
}
Y0, Y1 = 56, 120  # rampa ombro->quadril


def desloca(img, dx, dy, top_off=0):
    """Deslocamento inteiro por linha, mapeamento inverso
    (sem buraco nem rasgo): linha de saida y le a linha de
    origem y-dy*t(y), deslocada dx*t(y) na horizontal."""
    pad = max(3, abs(dx))
    w, h = img.size
    src = np.asarray(img)
    out = np.zeros((208, w + 2 * pad, 4), dtype=np.uint8)
    for y in range(208):
        t = (1.0 if y <= Y0 else 0.0 if y >= Y1
             else 1.0 - (y - Y0) / (Y1 - Y0))
        sy = round(y - dy * t - top_off)
        sx = round(dx * t)
        if 0 <= sy < h:
            out[y, pad + sx:pad + sx + w] = src[sy]
    return Image.fromarray(out, "RGBA")


for nome in LUTADORES:
    (dx, dy), (ax, ay) = ESTILO[nome]
    base46 = Image.open(GFX / f"{nome}_f30.png").convert("RGBA")
    desloca(base46, dx, dy).save(GFX / f"{nome}_f46.png")
    base47 = Image.open(GFX / f"{nome}_f09.png").convert("RGBA")
    desloca(base47, ax, ay, top_off=2).save(GFX / f"{nome}_f47.png")
    # sheet2 (.t3s): f46/f47 no fim = indices 46/47 (frame-30)
    t3s = GFX / f"{nome}2.t3s"
    linhas = t3s.read_text().splitlines()
    for novo in (f"{nome}_f46.png", f"{nome}_f47.png"):
        if novo not in linhas:
            linhas.append(novo)
    t3s.write_text("\n".join(linhas) + "\n")
    print(nome, "f46", Image.open(GFX / f"{nome}_f46.png").size,
          "f47", Image.open(GFX / f"{nome}_f47.png").size)
print("gerar_frames_meio: OK (12 frames novos, sheet2 atualizado)")
