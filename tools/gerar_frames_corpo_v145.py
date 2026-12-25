#!/usr/bin/env python3
"""0.145.0 DESENHO NOVO DO RESTANTE DO CORPO dos
seis (correr/agachar/bloquear/guarda-virar, com
dash/esquiva/tonto fechando pelos mesmos slots;
pedido do Guigo, direcoes aprovadas Darkness D,
Batuta D, Nuscas D, Alex D, Piu C, Mushi E) --
gera os frames a partir das folhas novas
opcoes/desenho-novo-<personagem>/
corpo-correr-agachar-bloquear-guarda.png
(2048x1232, 4 linhas CORRER/AGACHAR/BLOQUEAR/
GUARDA x 6 quadros, geradas a partir das folhas
corpo-andar-pular-apanhar-cair.png da 0.144.0).

TEXTURA: atlas novo nao cabia (empacotado
~31,1MB de 32MB na 0.144.0), entao SUBSTITUI os
frames existentes dos mesmos slots (19 por
lutador; Alex 17 fisicos -- f56/f59 dele sao da
assinatura e o logico recombina f42/f40, que ja
sao desenho novo; 112 PNGs, nenhum arquivo novo,
gfx.zip segue 463):
 correr   f07=q1 f08=q2 f35=q3 f34=q4 f10=q5
          (f09 passagem/f47 meio ja sao da
          0.144.0; dash frente/tras e virar-
          correr leem estes slots)
 agachar  f56=q2 f42=q3 f23=q4 (profundo;
          esquiva/dash-tras/pouso leem f42/f23)
 bloquear f53=q2 f41=q3 f22=q4
 guarda   f00=q1 f01=q2 f06=q3 f02=q4 (virar:
          tres-quartos de costas) f30=q5
          f31=q6 f46=meio(q1,q2)
 tonto    f59=meio(apanhar q3 da folha
          0.144.0, guarda q5) -- intermediario
          derivado, fonte unica sem membro duplo
Intermediarios so nos slots "meio" que ja havia
(f46/f59), por deformacao alinhada faixa a
faixa (padrao gerar_frames_corpo_v144, de onde
recortar/no_canvas/morph sao reusados).
Nao e desenho a mao quadro a quadro KOF 2002:
folhas geradas + intermediarios derivados.

Normalizacao: UMA escala por personagem
(guarda q1 -> 162px no canvas 168, joelhos
dobrados igual pros seis; pose usada mais alta
que o canvas encolhe so o necessario pra caber),
pes/chao na base, altura igual pra todos na
proporcao do Darkness. FR_FRAC/FR_DY dos slots <30 viram 1/0
no main.c (tools/aplicar_v145_corpo.py).
Ticks/caixas dos clips nao mudam (so o PNG do
slot): caixa identica tick a tick por construcao.

Identidade conferida folha a folha: Darkness
cabelao roxo cacheado, bigode+cavanhaque,
lapis/sombra, so garras sem punho/bola roxa;
Batuta barba/degrade/alargador/tatuagem/regata+
bermuda pretas; Nuscas verde/oliva sem
computador/janela/casaco/touca; Alex bandana
azul, preta lisa sem METAL/paleto/chapeu/chama;
Piu cordao reto/centrado, bone pra tras, sem
teclado/nota; Mushi vermelha sem avental/raio
azul; todos magrinhos, rosto limpo, uma skin,
sem raposa. Backup dos 112 PNGs antigos:
tools/sprites-antes-v145-corpo.zip."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gerar_frames_corpo_v144 as g

BASE = g.BASE
ALT = g.ALT
LINHAS = ["correr", "agachar", "bloquear", "guarda"]
MAPA = {
    7: ("correr", 0), 8: ("correr", 1),
    35: ("correr", 2), 34: ("correr", 3),
    10: ("correr", 4),
    56: ("agachar", 1), 42: ("agachar", 2),
    23: ("agachar", 3),
    53: ("bloquear", 1), 41: ("bloquear", 2),
    22: ("bloquear", 3),
    0: ("guarda", 0), 1: ("guarda", 1),
    6: ("guarda", 2), 2: ("guarda", 3),
    30: ("guarda", 4), 31: ("guarda", 5),
    46: ("meio", ("guarda", 0), ("guarda", 1)),
    59: ("tonto",),
}


def extrair(personagem, folha_nome, linhas):
    folha = (BASE.parent / "opcoes"
             / f"desenho-novo-{personagem}" / folha_nome)
    a = np.array(Image.open(folha).convert("RGB")).astype(int)
    poses = {}
    for r, linha in enumerate(linhas):
        band = a[r * 308:(r + 1) * 308, 90:]
        lab, n = ndimage.label(g.mascara(band),
                               np.ones((3, 3)))
        comps = []
        for i in range(1, n + 1):
            ys, xs = np.where(lab == i)
            if len(xs) >= 800 and ys.max() - ys.min() > 60:
                comps.append((xs.min(), xs.max()))
        comps.sort()
        assert len(comps) == 6, (personagem, linha,
                                 len(comps))
        bounds = ([0]
                  + [(comps[i][1] + comps[i + 1][0]) // 2
                     for i in range(5)]
                  + [band.shape[1]])
        poses[linha] = [g.recortar(band, bounds[i],
                                   bounds[i + 1])
                        for i in range(6)]
    return poses


if __name__ == "__main__":
    for personagem in g.PERSONAGENS:
        poses = extrair(
            personagem,
            "corpo-correr-agachar-bloquear-guarda.png",
            LINHAS)
        # escala unica: guarda q1 -> 162 no canvas
        ref = poses["guarda"][0].height
        escala = 162 / ref

        def no_canvas_cap(img):
            esc = escala
            if img.height * esc > ALT:
                esc = ALT / img.height
            return g.no_canvas(img, esc)

        canvas = {(linha, i): no_canvas_cap(poses[linha][i])
                  for linha in LINHAS for i in range(6)}
        # tonto-meio: apanhar q3 da folha da 0.144.0
        # na escala dela (andar q1 -> ALT, igual v144)
        antigas = g.extrair(personagem)
        esc_antiga = ALT / antigas["andar"][0].height
        apanhar_q3 = g.no_canvas(antigas["apanhar"][2],
                                 esc_antiga)
        for slot, destino in sorted(MAPA.items()):
            if personagem == "alex" and slot in (56, 59):
                # f56/f59 do Alex sao da assinatura;
                # o logico recombina f42/f40 (novos)
                continue
            if destino[0] == "meio":
                img = g.morph(canvas[destino[1]],
                              canvas[destino[2]])
            elif destino[0] == "tonto":
                img = g.morph(apanhar_q3,
                              canvas[("guarda", 4)])
            else:
                img = canvas[destino]
            nome = f"{personagem}_f{slot:02d}.png"
            img.save(BASE / "gfx" / nome)
            print(nome, img.size, destino)
        print(personagem, "escala", round(escala, 3),
              "guarda q1", ref)
