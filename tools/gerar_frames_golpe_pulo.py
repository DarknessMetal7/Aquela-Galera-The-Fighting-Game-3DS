#!/usr/bin/env python3
"""0.55.0 ANIMACAO IV -- frames NOVOS f48-f51 por lutador
(golpes + pulo), mesma tecnica honesta da 0.54.0: subquadro
intermediario por transformacao LOCALIZADA do sprite
aprovado (deslocamento inteiro por linha, sem re-amostragem
nem borrao; cabeca/rosto em traducao rigida pixel a pixel;
rampa ombro->quadril y=56..120; pernas/pes plantados
identicos). Nao e desenho do zero nem morph.

- f48 SOCO_MEIO: base f14 (antecipacao do soco/garra),
  tronco avanca e desce carregando = meio da antecipacao
  (entre f14 e o preparo f37) e meio da volta na
  recuperacao. Darkness: garra ligada a mao, sem soco e
  sem bola roxa (so desloca com o braco).
- f49 CHUTE_MEIO: meio da antecipacao do chute. Base por
  lutador = a mais estreita entre antecipacao f16 (tronco
  avanca: Darkness/Piu) e preparo f38 (tronco recua:
  Batuta/Nuscas/Mushi/Alex) -- pose intermediaria igual,
  largura menor no atlas.
- f50 ESP_MEIO: idem no especial, base f18 (avanca) ou
  f39 (recua, so Batuta).
- f51 PULO_MEIO: base f36 (pulo esticado), tronco pra
  frente e sobe = subida-meio; na descida o clip reaproveita
  com transformacao de assentamento (sem frame extra).

Amplitude por estilo (igual 0.54.0): Batuta/Mushi firmes
2px, Darkness/Nuscas/Alex 3px, Piu saltitante 4px. Canvas
208 de altura, margem simetrica = amplitude (centro
preservado, nada cortado).

Memoria: f48-f50 no sheet2; f51 no sheet1 (indice 30,
imgLut trata) exceto Alex, cujo sheet1 cruzaria a classe
de atlas por area (520860+72*208 > 512x1024) -- o dele vai
pro sheet2 (indice 21). Limite inferior por area igual ao
da 0.54.0 (texturas ~22,1MB, linear ~26MB); no pior caso
de fileiras shelf de 1024 (altura 208) Nuscas/Piu/Alex
sheet2 vao a 3 fileiras (+1MB cada em RGBA5551) = linear
~29MB < teto 32MB. test_inbetween confere fileiras e
area; tex3ds real so o build confirma. gfx.zip 316->340.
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
# frame novo -> {lutador: (base, sinal dx)}; dy por frame
BASES = {
    48: {n: (14, 1) for n in LUTADORES},
    49: {"darkness": (16, 1), "batuta": (38, -1),
         "nuscas": (38, -1), "piu": (16, 1),
         "mushi": (38, -1), "alex": (38, -1)},
    50: {"darkness": (18, 1), "batuta": (39, -1),
         "nuscas": (18, 1), "piu": (18, 1),
         "mushi": (18, 1), "alex": (18, 1)},
    51: {n: (36, 1) for n in LUTADORES},
}
DY = {48: 1, 49: 1, 50: 1, 51: -2}
Y0, Y1 = 56, 120  # rampa ombro->quadril


def desloca(img, dx, dy):
    """Deslocamento inteiro por linha, mapeamento inverso
    (sem buraco nem rasgo): linha de saida y le a linha de
    origem y-dy*t(y), deslocada dx*t(y) na horizontal.
    Bases com altura <208 (antecipacoes) ganham topo
    transparente ate 208 (mesma ancora dos pes)."""
    pad = abs(dx)
    w, h = img.size
    src = np.asarray(img)
    out = np.zeros((208, w + 2 * pad, 4), dtype=np.uint8)
    topo = 208 - h
    for y in range(208):
        t = (1.0 if y <= Y0 else 0.0 if y >= Y1
             else 1.0 - (y - Y0) / (Y1 - Y0))
        sy = round(y - dy * t) - topo
        sx = round(dx * t)
        if 0 <= sy < h:
            out[y, pad + sx:pad + sx + w] = src[sy]
    return Image.fromarray(out, "RGBA")


for nome in LUTADORES:
    amp = AMP[nome]
    for novo in (48, 49, 50, 51):
        base, sinal = BASES[novo][nome]
        img = Image.open(
            GFX / f"{nome}_f{base:02d}.png").convert("RGBA")
        desloca(img, sinal * amp, DY[novo]).save(
            GFX / f"{nome}_f{novo}.png")
        # f51 no sheet1 (indice 30), menos Alex (sheet2/21)
        atlas = "2" if novo < 51 or nome == "alex" else ""
        t3s = GFX / f"{nome}{atlas}.t3s"
        linhas = t3s.read_text().splitlines()
        arq = f"{nome}_f{novo}.png"
        if arq not in linhas:
            linhas.append(arq)
            t3s.write_text("\n".join(linhas) + "\n")
    print(nome, [Image.open(GFX / f"{nome}_f{n}.png").size
                 for n in (48, 49, 50, 51)])
print("gerar_frames_golpe_pulo: OK (24 frames novos)")
