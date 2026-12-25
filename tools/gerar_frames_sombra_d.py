#!/usr/bin/env python3
"""0.150.0 SOMBRA LETRA D (aprovada pelo Guigo em
2026-12-20) CORPO INTEIRO -- gera sombra_f132-f158
(27 frames, atlas proprio gfx/sombra.t3s RGBA5551)
a partir das folhas na direcao D:
 opcoes/desenho-novo-sombra/
  opcao-d-sombra-quadro-a-quadro.png (folha D
   aprovada: guarda/garra/retorno)
  corpo-andar-pular-apanhar-cair.png
  corpo-correr-agachar-bloquear-assinatura.png
  corpo-correr-agachar-bloquear-guarda.png
   (so o virar de costas da linha GUARDA)
Identidade conferida quadro a quadro: capuz
pontudo pra tras, rosto vazio preto, so dois
olhos vermelhos em fenda (sem rosto humano),
manto/cachecol roxo escuro rasgado, tunica e
calca roxas escuras, faixas nos antebracos/
canelas, pes descalcos, maos sempre em garra
(nunca punho fechado), magrinho na proporcao
do Darkness, uma skin, sem raposa, sem arma.

Recorte: as folhas do Sombra tem fundo roxo
saturado (nao neutro como as dos seis), entao a
mascara dos outros nao serve -- aqui o fundo e
separado por GRADIENTE: regiao de gradiente
baixo ligada a borda da celula = fundo (o brilho
roxo gradual fica no fundo; o contorno/rim do
corpo separa). Celula recortada 3px pra dentro
pra linha separadora nao fechar a celula.
Altura de referencia 168 (guarda em pe = 168,
igual desenho novo dos seis); frame aparado na
altura real da pose (cair/deitado/agachar mais
baixos), pes/chao na base -- o desenho escala
por pngH/168 (ver desenharSombraSprite).

Frames (f132+): guarda/guarda2(D)/assinatura/
assinatura-meio, andar x3, correr x3 (dash le
os mesmos), pular subir/topo/cair, apanhar x2,
cair x2/chao/deitado/levantar/levantar2,
agachar (esquiva le o mesmo achatado), bloquear,
virar (costas), tonto, garra D e retorno D
(taunt da troca de estilo/vitoria/fim de round).
No golpe segue a silhueta do estilo copiado
(identidade dele; frame data/caixas intactos).
Tambem divide piu2/nuscas2/alex2 (mesmos PNGs,
sem tocar pixel) pra textura caber: cada um
empacotava 2,0MB estimado, dividido 1,25MB.
Nao e desenho a mao quadro a quadro KOF 2002:
folhas geradas na direcao D aprovada, poses
selecionadas e recortadas; intermediarios do
clip seguem a transformacao tick a tick de
sempre sobre estes frames."""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

BASE = Path(__file__).resolve().parent.parent
OP = BASE.parent / "opcoes/desenho-novo-sombra"
ALT = 168


def recortar(cell):
    """Uma pose: fundo roxo separado por gradiente
    (regiao suave ligada a borda = fundo)."""
    im = cell.astype(float)
    gx = np.abs(np.diff(im, axis=1)).max(axis=2)
    gy = np.abs(np.diff(im, axis=0)).max(axis=2)
    grad = np.zeros(im.shape[:2])
    grad[:, :-1] = np.maximum(grad[:, :-1], gx)
    grad[:-1, :] = np.maximum(grad[:-1, :], gy)
    lab, _ = ndimage.label(grad < 10)
    border = set(np.unique(np.concatenate(
        [lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fg = ~np.isin(lab, list(border))
    fg[:2, :] = fg[-2:, :] = False
    fg[:, :2] = fg[:, -2:] = False
    fg = ndimage.binary_closing(fg, np.ones((5, 5)))
    fg = ndimage.binary_fill_holes(fg)
    lab, n = ndimage.label(fg, np.ones((3, 3)))
    sizes = ndimage.sum(fg, lab, range(1, n + 1))
    keep = np.zeros_like(fg)
    for i, s in enumerate(sizes, 1):
        if s >= 400:
            keep |= lab == i
    alpha = np.where(keep, 255.0, 0.0)
    alpha = ndimage.gaussian_filter(alpha, 0.9)
    alpha = np.clip(alpha * 1.2, 0, 255).astype(np.uint8)
    img = Image.fromarray(
        np.dstack([cell.astype(np.uint8), alpha]), "RGBA")
    return img.crop(img.getchannel("A").getbbox())


def folha(nome, cols, rows, linhas):
    a = np.array(Image.open(OP / nome).convert("RGB"))
    poses = {}
    for r, linha in enumerate(linhas):
        poses[linha] = [
            recortar(a[rows[r] + 3:rows[r + 1] - 3,
                       cols[c] + 3:cols[c + 1] - 3])
            for c in range(6)]
    return poses


def escalar(img, escala):
    return img.resize(
        (max(1, round(img.width * escala)),
         max(1, round(img.height * escala))),
        Image.LANCZOS)


if __name__ == "__main__":
    p1 = folha("corpo-andar-pular-apanhar-cair.png",
               [192, 480, 787, 1101, 1440, 1754, 2048],
               [0, 305, 617, 928, 1232],
               ["andar", "pular", "apanhar", "cair"])
    p2 = folha(
        "corpo-correr-agachar-bloquear-assinatura.png",
        [124, 416, 717, 1069, 1440, 1754, 2048],
        [0, 307, 618, 923, 1232],
        ["correr", "agachar", "bloquear", "assinatura"])
    d = folha("opcao-d-sombra-quadro-a-quadro.png",
              [124, 416, 717, 1025, 1441, 1755, 2048],
              [0, 307], ["d"])["d"]
    # virar de costas: linha GUARDA q4 da folha guarda
    a = np.array(Image.open(
        OP / "corpo-correr-agachar-bloquear-guarda.png"
    ).convert("RGB"))
    virar = recortar(a[927:1229, 1105:1405])

    # escala unica por folha (guarda em pe -> 168)
    esc = ALT / p2["assinatura"][0].height
    # sombra do chao da folha D colada na base: corta
    d = [im.crop((0, 0, im.width, im.height - 12))
         for im in d]
    esc_d = ALT / d[5].height
    esc_v = ALT / virar.height
    sel = [
        ("GUARDA", p2["assinatura"][0], esc),
        ("GUARDA2", d[5], esc_d),
        ("ASSINATURA", p2["assinatura"][2], esc),
        ("ASSIN_MEIO", p2["assinatura"][1], esc),
        ("ANDAR1", p1["andar"][0], esc),
        ("ANDAR2", p1["andar"][2], esc),
        ("ANDAR3", p1["andar"][4], esc),
        ("CORRER1", p2["correr"][1], esc),
        ("CORRER2", p2["correr"][3], esc),
        ("CORRER3", p2["correr"][5], esc),
        ("PULAR_SUB", p1["pular"][1], esc),
        ("PULAR_TOPO", p1["pular"][2], esc),
        ("PULAR_CAI", p1["pular"][3], esc),
        ("APANHAR1", p1["apanhar"][3], esc),
        ("APANHAR2", p1["apanhar"][4], esc),
        ("CAIR1", p1["cair"][0], esc),
        ("CAIR2", p1["cair"][1], esc),
        ("CAIR_CHAO", p1["cair"][2], esc),
        ("DEITADO", p1["cair"][3], esc),
        ("LEVANTAR", p1["cair"][4], esc),
        ("LEVANTAR2", p1["cair"][5], esc),
        ("AGACHAR", p2["agachar"][2], esc),
        ("BLOQUEAR", p2["bloquear"][3], esc),
        ("VIRAR", virar, esc_v),
        ("TONTO", p1["apanhar"][2], esc),
        ("D_GARRA", d[2], esc_d),
        ("D_RETORNO", d[4], esc_d),
    ]
    assert len(sel) == 27
    nomes = []
    for k, (nome, img, e) in enumerate(sel):
        frame = escalar(img, e)
        arq = f"sombra_f{132 + k}.png"
        frame.save(BASE / "gfx" / arq)
        nomes.append(arq)
        print(arq, nome, frame.size)
    (BASE / "gfx/sombra.t3s").write_text(
        "--atlas -f rgba5551 -z auto\n"
        + "\n".join(nomes) + "\n")
    print("gfx/sombra.t3s", len(nomes), "frames")

    # split piu2/nuscas2/alex2 apos 5 frames (mesmos
    # PNGs): *2 fica f30-f34, *5 leva o resto
    for quem in ("piu", "nuscas", "alex"):
        linhas = (BASE / f"gfx/{quem}2.t3s").read_text(
        ).splitlines()
        entradas = [l.strip() for l in linhas[1:]
                    if l.strip()]
        assert entradas[0] == f"{quem}_f30.png"
        assert not (BASE / f"gfx/{quem}5.t3s").exists() \
            or len(entradas) == 5, quem
        if len(entradas) > 5:
            (BASE / f"gfx/{quem}2.t3s").write_text(
                linhas[0] + "\n"
                + "\n".join(entradas[:5]) + "\n")
            (BASE / f"gfx/{quem}5.t3s").write_text(
                linhas[0] + "\n"
                + "\n".join(entradas[5:]) + "\n")
            print(f"{quem}2 dividido: 5 + "
                  f"{len(entradas) - 5} ({quem}5)")
