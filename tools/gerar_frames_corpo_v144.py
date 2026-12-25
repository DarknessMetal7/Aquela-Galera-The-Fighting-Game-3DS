#!/usr/bin/env python3
"""0.144.0 DESENHO NOVO DE ANDAR/PULAR/APANHAR/CAIR
dos seis (pedido do Guigo; direcoes aprovadas
Darkness D, Batuta D, Nuscas D, Alex D, Piu C,
Mushi E) -- gera os frames de corpo a partir das
folhas compartilhadas
opcoes/desenho-novo-<personagem>/
corpo-andar-pular-apanhar-cair.png (2048x1232,
4 linhas ANDAR/PULAR/APANHAR/CAIR x 6 quadros).

TEXTURA: em vez de atlas novo (empacotado estava
~31,1MB de 32MB na 0.143.0), SUBSTITUI os frames
existentes dos mesmos slots (22 por lutador,
132 PNGs, nenhum arquivo novo, gfx.zip segue 463):
 andar   f03=q1 f04=q2 f33=q3 f32=q4 f09=q5
         f47=meio(q5,q6) f05=q6 (sequencia
         completa do ciclo de sempre)
 pular   f36=q2 f51=meio(q2,q3) f12=q3 f11=q4
         f13=q5 (q1 agachado/q6 guarda sao as
         fases agachar/guarda que o clip ja tem)
 apanhar f40=q2 f52=meio(q2,q3) f20=q4 f21=q5
         (q1/q6 guarda = fases de guarda do clip)
 cair    f24=q2 f43=q3 f54=meio(q3,q4) f25=q4
         f55=meio(cair q6, andar q6) f26=q6
         (q1 tombando = fase hit3/cair do clip)
Intermediarios so nos slots "meio" que ja havia,
por deformacao alinhada faixa a faixa, fonte
unica sem membro duplo (padrao gerar_frames_*_d).
Nao e desenho a mao quadro a quadro KOF 2002:
folhas geradas + intermediarios derivados.

Normalizacao: UMA escala por personagem (altura
em pe da folha -> canvas 168, igual ao desenho
assinatura f60-f71; escala da folha varia entre
os seis), pes/chao na base do canvas, altura
igual pra todos na proporcao do Darkness.
FR_FRAC/FR_DY dos slots <30 viram 1/0 no main.c
(tools/aplicar_v144_corpo.py), senao o corpo
encolhia duas vezes. Ticks/caixas dos clips nao
mudam (so o PNG do slot): caixa identica tick a
tick por construcao.

Ressalvas conferidas: cair invertido espelhado
(Batuta q3-q5, Nuscas q3-q4, Alex q1-q5; o q6
ajoelhado do Alex ja olha pra frente, espelhar
poria de costas pro oponente -- fica como esta);
andar variacao sutil, sequencia completa; Piu
cordao reto/centrado, bone pra tras, sem
teclado/nota fora do golpe. Identidade: Darkness
cabelao roxo cacheado, bigode+cavanhaque,
lapis/sombra, so garras sem punho/bola roxa;
Batuta barba/degrade/alargador/tatuagem/regata+
bermuda pretas; Nuscas verde/oliva sem
computador/janela/casaco/touca; Alex bandana
azul, preta lisa sem METAL/paleto/chapeu/chama;
Mushi vermelha sem avental/raio azul; todos
magrinhos, rosto limpo, uma skin, sem raposa.
Backup dos 132 PNGs antigos:
tools/sprites-antes-v144-corpo.zip."""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

BASE = Path(__file__).resolve().parent.parent
ALT = 168
PERSONAGENS = ["darkness", "batuta", "nuscas",
               "piu", "mushi", "alex"]
LINHAS = ["andar", "pular", "apanhar", "cair"]
# cair invertido (cabeca pra direita) espelhado
ESPELHAR = {"batuta": [2, 3, 4], "nuscas": [2, 3],
            "alex": [0, 1, 2, 3, 4]}
# slot -> (linha, quadro 0-5) ou ("meio", a, b)
MAPA = {
    3: ("andar", 0), 4: ("andar", 1),
    33: ("andar", 2), 32: ("andar", 3),
    9: ("andar", 4), 5: ("andar", 5),
    47: ("meio", ("andar", 4), ("andar", 5)),
    36: ("pular", 1), 12: ("pular", 2),
    11: ("pular", 3), 13: ("pular", 4),
    51: ("meio", ("pular", 1), ("pular", 2)),
    40: ("apanhar", 1), 20: ("apanhar", 3),
    21: ("apanhar", 4),
    52: ("meio", ("apanhar", 1), ("apanhar", 2)),
    24: ("cair", 1), 43: ("cair", 2),
    25: ("cair", 3), 26: ("cair", 5),
    54: ("meio", ("cair", 2), ("cair", 3)),
    55: ("meio", ("cair", 5), ("andar", 5)),
}


def fill_small(fg, maxhole=800):
    inv = ~fg
    lab, n = ndimage.label(inv)
    if n == 0:
        return fg
    sizes = ndimage.sum(inv, lab, range(1, n + 1))
    border = set(np.unique(np.concatenate(
        [lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    out = fg.copy()
    for i, s in enumerate(sizes, 1):
        if i not in border and s <= maxhole:
            out[lab == i] = True
    return out


def mascara(band):
    lum = band.mean(axis=2)
    sat = band.max(axis=2) - band.min(axis=2)
    fg = (sat > 12) | (lum < 19) | (lum > 44)
    fg = ndimage.binary_closing(fg, np.ones((9, 9)))
    fg = ndimage.binary_fill_holes(fg)
    bg = (sat <= 8) & (lum >= 20) & (lum <= 42)
    fg = fg & ~bg
    return ndimage.binary_closing(fg, np.ones((5, 5)))


def recortar(band, x0, x1):
    """Uma pose da folha: fundo escuro neutro
    separado por cor, maior componente, buracos
    da roupa preta fechados, sombra do chao
    cortada na base (padrao gerar_frames_*_d)."""
    crop = band[:, x0:x1]
    fg = mascara(crop)
    lab, n = ndimage.label(fg, np.ones((3, 3)))
    sizes = ndimage.sum(fg, lab, range(1, n + 1))
    fg = lab == (1 + int(np.argmax(sizes)))
    lum = crop.mean(axis=2)
    sat = crop.max(axis=2) - crop.min(axis=2)
    bg = (sat <= 8) & (lum >= 20) & (lum <= 42)
    fg = fg & ~bg
    fg = ndimage.binary_closing(fg, np.ones((5, 5)))
    fg = fill_small(fg)
    lab, n = ndimage.label(fg, np.ones((3, 3)))
    sizes = ndimage.sum(fg, lab, range(1, n + 1))
    keep = np.zeros_like(fg)
    for i, s in enumerate(sizes, 1):
        if s >= 250:
            keep |= lab == i
    alpha = np.where(keep, 255.0, 0.0)
    alpha = ndimage.gaussian_filter(alpha, 0.9)
    alpha = np.clip(alpha * 1.2, 0, 255).astype(np.uint8)
    img = Image.fromarray(
        np.dstack([crop.astype(np.uint8), alpha]), "RGBA")
    img = img.crop(img.getchannel("A").getbbox())
    img = img.crop((0, 0, img.width,
                    max(1, img.height - 7)))
    return img.crop(img.getchannel("A").getbbox())


def extrair(personagem):
    folha = (BASE.parent / "opcoes"
             / f"desenho-novo-{personagem}"
             / "corpo-andar-pular-apanhar-cair.png")
    a = np.array(Image.open(folha).convert("RGB")).astype(int)
    poses = {}
    for r, linha in enumerate(LINHAS):
        band = a[r * 308:(r + 1) * 308, 90:]
        lab, n = ndimage.label(mascara(band), np.ones((3, 3)))
        comps = []
        for i in range(1, n + 1):
            ys, xs = np.where(lab == i)
            if len(xs) >= 800 and ys.max() - ys.min() > 60:
                comps.append((xs.min(), xs.max()))
        comps.sort()
        assert len(comps) == 6, (personagem, linha, len(comps))
        bounds = ([0]
                  + [(comps[i][1] + comps[i + 1][0]) // 2
                     for i in range(5)]
                  + [band.shape[1]])
        poses[linha] = [recortar(band, bounds[i], bounds[i + 1])
                        for i in range(6)]
    for i in ESPELHAR.get(personagem, []):
        poses["cair"][i] = poses["cair"][i].transpose(
            Image.FLIP_LEFT_RIGHT)
    return poses


def no_canvas(img, escala):
    """Pose na escala unica do personagem, pes/
    chao na base do canvas de altura ALT."""
    w = max(1, round(img.width * escala))
    h = max(1, round(img.height * escala))
    img = img.resize((w, h), Image.LANCZOS)
    canvas = Image.new("RGBA", (w, ALT), (0, 0, 0, 0))
    canvas.alpha_composite(img, (0, ALT - h))
    return canvas


def _centroides(img):
    alfa = np.asarray(img)[..., 3] > 100
    out = []
    for y0 in range(0, ALT, 12):
        _, xs = np.where(alfa[y0:y0 + 12])
        out.append(xs.mean() if len(xs) else np.nan)
    out = np.array(out, float)
    ok = ~np.isnan(out)
    out[~ok] = np.interp(np.where(~ok)[0],
                         np.where(ok)[0], out[ok])
    return out


def morph(a, b, t=0.5):
    """Quadro intermediario novo por DEFORMACAO
    ALINHADA faixa a faixa (centroide do alfa por
    faixa de 12px): a pose A anda metade do
    caminho pra B, um corpo so, sem membro duplo
    (mesmo padrao dos gerar_frames_*_d)."""
    W = max(a.width, b.width) + 80
    ca = Image.new("RGBA", (W, ALT), (0, 0, 0, 0))
    cb = Image.new("RGBA", (W, ALT), (0, 0, 0, 0))
    ca.alpha_composite(a, ((W - a.width) // 2, 0))
    cb.alpha_composite(b, ((W - b.width) // 2, 0))
    diff = np.clip(_centroides(cb) - _centroides(ca), -50, 50)
    diff = ndimage.gaussian_filter1d(diff, 0.8, mode="nearest")
    linhas = np.interp(np.arange(ALT),
                       np.arange(len(diff)) * 12 + 6, diff)
    arr = np.asarray(ca).astype(float)
    out = np.zeros_like(arr)
    xs = np.arange(W)
    for y in range(ALT):
        for c in range(4):
            out[y, :, c] = np.interp(
                xs, xs + linhas[y] * t, arr[y, :, c],
                left=0, right=0)
    alfa = out[..., 3] > 40
    lab, n = ndimage.label(alfa, np.ones((3, 3)))
    if n > 1:
        sizes = ndimage.sum(alfa, lab, range(1, n + 1))
        maior = 1 + int(np.argmax(sizes))
        for i, s in enumerate(sizes, 1):
            if i != maior and s < 120:
                out[lab == i] = 0
    img = Image.fromarray(
        np.clip(out, 0, 255).astype(np.uint8), "RGBA")
    bb = img.getchannel("A").getbbox()
    img = img.crop((bb[0], 0, bb[2], ALT))
    return img


if __name__ == "__main__":
    for personagem in PERSONAGENS:
        poses = extrair(personagem)
        # escala unica: altura em pe (andar q1) -> ALT
        escala = ALT / poses["andar"][0].height
        canvas = {(linha, i): no_canvas(poses[linha][i], escala)
                  for linha in LINHAS for i in range(6)}
        for slot, destino in sorted(MAPA.items()):
            if destino[0] == "meio":
                img = morph(canvas[destino[1]],
                            canvas[destino[2]])
            else:
                img = canvas[destino]
            nome = f"{personagem}_f{slot:02d}.png"
            img.save(BASE / "gfx" / nome)
            print(nome, img.size, destino)
        print(personagem, "escala", round(escala, 3),
              "altura em pe da folha",
              poses["andar"][0].height)
