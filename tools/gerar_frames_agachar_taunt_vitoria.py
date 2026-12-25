#!/usr/bin/env python3
"""0.58.0 ANIMAÇÃO VI — frames NOVOS f56–f58
(agachar/taunt/vitória), mesma técnica honesta das
0.54.0/0.55.0/0.57.0: subquadro intermediário por
transformação LOCALIZADA do sprite aprovado
(deslocamento inteiro por linha, sem re-amostragem nem
borrão; cabeça/rosto em tradução rígida pixel a pixel;
rampa ombro→quadril y=56..120; pernas/pés plantados
idênticos abaixo de y=120). Não é desenho do zero nem
morph.

- f56 AGACHAR_MEIO: base f42 (agachar2), tronco recua
  e sobe = meio da descida (entre f46 e f42), meio da
  subida de volta e assentamento no fundo.
- f57 TAUNT_MEIO: base f44 (taunt2), tronco avança e
  sobe = meio entre taunt2 e taunt na ida, no fundo e
  na volta.
- f58 VITÓRIA_MEIO: base f45 (vitória2), tronco avança
  e sobe = meio entre vitória2 e vitória, idem.

Amplitude por estilo (igual 0.54.0): Batuta/Mushi
firmes 2px, Darkness/Nuscas/Alex 3px, Piu saltitante
4px. Canvas 208 de altura, margem simétrica =
amplitude (centro preservado, nada cortado).

Memória (o gargalo, orçamento justo): 15 PNGs novos
(5 lutadores × 3) e NENHUM atlas dobra de classe de
área nem abre fileira shelf nova de 1024 — distribuição
conferida por área E por fileiras na ordem do .t3s:
- Darkness dividido: f56 no sheet2 (última fileira
  819+192=1011), f57/f58 no sheet1 (626+150+134=910;
  área +59,1k da folga de 76,1k);
- Batuta: os 3 no sheet1 (folga de área enorme,
  última fileira 79+289=368);
- Nuscas: os 3 no sheet2 (área +58,2k da folga de
  82,7k; última fileira 191+280=471) — no sheet1 a
  última fileira já está em 1020 e abriria outra;
- Piu/Mushi: os 3 no sheet1 (última fileira
  587+274=861 / 612+260=872);
- Alex: NENHUM frame novo — os dois atlas dele estão
  a 3,4k/1,8k da classe de área (512k), qualquer frame
  de 208px dobraria uma classe (+1MB de textura). Ele
  recombina os equivalentes f42/f44/f45 pelo imgLut,
  com os mesmos subquadros/transformações dos outros.
Limite inferior por área igual ao da 0.57.0 (texturas
~22,1MB, linear ~26MB) e pior caso shelf igual
(~30MB < teto de 32MB). test_inbetween confere
área+fileiras dos 12 atlas; tex3ds real só o build
confirma. gfx.zip 364→379.
"""
import math
from pathlib import Path

import numpy as np
from PIL import Image

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
LUTADORES = ["darkness", "batuta", "nuscas", "piu",
             "mushi"]  # alex: sem folga, recombina
AMP = {"darkness": 3, "batuta": 2, "nuscas": 3,
       "piu": 4, "mushi": 2}
# frame novo -> (base, sinal dx, dy)
NOVOS = {56: (42, -1, -2), 57: (44, 1, -2),
         58: (45, 1, -2)}
# frame novo -> atlas por lutador ("" = sheet1, "2" = 2)
ATLAS = {
    "darkness": {56: "2", 57: "", 58: ""},
    "batuta": {56: "", 57: "", 58: ""},
    "nuscas": {56: "2", 57: "2", 58: "2"},
    "piu": {56: "", 57: "", 58: ""},
    "mushi": {56: "", 57: "", 58: ""},
}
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


def classe_e_fileiras(nome, suf):
    linhas = (GFX / f"{nome}{suf}.t3s") \
        .read_text().splitlines()
    sizes = [Image.open(GFX / ln).size
             for ln in linhas[1:] if ln.endswith(".png")]
    area = sum(w * h for w, h in sizes)
    classe = 1 << math.ceil(math.log2(area))
    fileiras, atual, rowh = 1, 0, 0
    for w, h in sizes:
        if atual + w > 1024:
            fileiras += 1
            atual, rowh = 0, 0
        atual += w
        rowh = max(rowh, h)
    return classe, fileiras


# prova de orçamento ANTES de escrever: classe e
# fileiras de cada atlas tocado têm que ficar iguais
antes = {}
for nome in LUTADORES + ["alex"]:
    for suf in ("", "2"):
        antes[(nome, suf)] = classe_e_fileiras(nome, suf)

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
                 for n in (56, 57, 58)],
          [ATLAS[nome][n] or "1" for n in (56, 57, 58)])

for (nome, suf), esperado in antes.items():
    obtido = classe_e_fileiras(nome, suf)
    assert obtido == esperado, (nome, suf, esperado,
                                obtido)
print("orçamento provado: 12 atlas sem dobrar classe "
      "nem abrir fileira (Alex intocado)")
print("gerar_frames_agachar_taunt_vitoria: OK "
      "(15 frames novos)")
