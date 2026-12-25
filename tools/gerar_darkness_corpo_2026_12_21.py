#!/usr/bin/env python3
"""Darkness 3DS -- CORPO fora dos especiais
(2026-12-21 noite, Nova Regra padrao profissional
integral; letra D do Guigo). A folha de coreografias
dos especiais A-E mostrada as 22:06 aguarda aprovacao:
NENHUMA pose nova de especial entra aqui -- so corpo
(idle/andar/agachar/bloquear/pular/tonto/rolamento/
levantar + taunt/vitoria/cair/queda/esquiva/dash-tras/
apanhar, que reusam esses quadros).

8 intermediarios distintos f187-f194 no atlas
darkness6 existente (8->16 quadros), mesmo gate de
conjunto documentado: so luta solo/selecao carrega;
turma/menu/ending/time 3v3 nao carregam e caem no
frame equivalente (residente dos piores conjuntos
identico). Conta de heap: larguras somam 2693px x
168 = 452.424px de area; prateleira manual cabe em
1024x512 (918/984/791 por fileira de 168, 3x168<=512)
= 1,00MB residente, o MESMO pior caso ja orcado na
expansao. Mesmo se o tex3ds empacotar 1024x1024
(2,00MB), so o par solo paga: 13,75+2,00+3,65 audio
+0,6 cmdbuf = 20,0MB << ~37MB do Old. Heap comum/
malloc intocado, nenhuma textura nova.

Deformacao alinhada faixa a faixa, fonte unica
(tecnica dos meios f66-f71) + acabamento D
(mechas/dobras so sobre cabelo/casaco). Magrinho,
cabelao cacheado roxo, rosto limpo, maos em garra,
uma skin, sem projetil; aprovados e PNGs existentes
intocados. Honestidade: derivado deformado da folha
D aprovada, nao desenho a mao quadro a quadro
completo nem igual ao video. Idempotente.
Folha de contato interna (nao e render oficial):
tools/backup-darkness-corpo-2026-12-21/contato-corpo.png
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
BACKUP = BASE / "tools" / "backup-darkness-corpo-2026-12-21"
sys.path.insert(0, str(BASE / "tools"))
from gerar_darkness_direcao_d_2026_12_21 import desenhar_d  # noqa: E402

ALT = 168
# (novo, fonte, alvo, largura, dx fonte, dx alvo, t, fx D)
PARES = [
    (187, 60, 65, 114, 0, 0, 0.30, 0.40),   # cruzado respiro 2 (idle/taunt/vitoria)
    (188, 9, 3, 147, 0, 0, 0.50, 0.40),     # passagem->andar (andar)
    (189, 23, 42, 143, 0, 0, 0.50, 0.40),   # agachado fundo (agachar/bloq/apanhar)
    (190, 22, 41, 143, 0, 0, 0.50, 0.40),   # bloquear impacto (bloquear)
    (191, 11, 36, 144, 0, 0, 0.50, 0.40),   # pular subida (pular/apanhar ar)
    (192, 59, 20, 158, 6, 0, 0.45, 0.40),   # tonto balanco (tonto)
    (193, 43, 25, 199, 0, 0, 0.50, 0.24),   # rolamento giro (rolar/cair/queda)
    (194, 26, 6, 184, 0, 20, 0.45, 0.34),   # levantar impulso (levantar/esquiva)
]
# prateleiras 1024x512: 918 / 984 / 791 (fileiras de 168)
ORDEM_T3S = [179, 180, 186, 185,
             193, 194, 192, 181, 182, 188,
             191, 189, 190, 184, 183, 187]


def nome(n):
    return f"darkness_f{n:02d}.png"


def centroides(img):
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


def deformar(fonte_img, linhas):
    arr = np.asarray(fonte_img).astype(float)
    out = np.zeros_like(arr)
    xs = np.arange(fonte_img.width)
    for y in range(ALT):
        for c in range(4):
            out[y, :, c] = np.interp(xs, xs - linhas[y],
                                     arr[y, :, c],
                                     left=0, right=0)
    return Image.fromarray(
        np.clip(out, 0, 255).astype(np.uint8), "RGBA")


def meio(fonte, alvo, largura, dxf, dxa, t):
    ca = Image.new("RGBA", (largura, ALT), (0, 0, 0, 0))
    cb = Image.new("RGBA", (largura, ALT), (0, 0, 0, 0))
    ca.alpha_composite(Image.open(
        GFX / nome(fonte)).convert("RGBA"), (dxf, 0))
    cb.alpha_composite(Image.open(
        GFX / nome(alvo)).convert("RGBA"), (dxa, 0))
    diff = np.clip(centroides(cb) - centroides(ca), -45, 45)
    diff = ndimage.gaussian_filter1d(diff, 0.8, mode="nearest")
    linhas = np.interp(np.arange(ALT),
                       np.arange(len(diff)) * 12 + 6, diff) * t
    taper = np.ones(ALT)  # pes ancorados: nao desliza
    taper[-36:] = np.linspace(1, 0.35, 36)
    return deformar(ca, linhas * taper)


if __name__ == "__main__":
    gerados = {}
    for novo, fonte, alvo, largura, dxf, dxa, t, fx in PARES:
        im = meio(fonte, alvo, largura, dxf, dxa, t)
        desenhar_d(im, 0.9, fx)
        gerados[novo] = im
    for novo in sorted(gerados):
        im = gerados[novo]
        alfa = np.asarray(im)[:, :, 3].astype(float)
        medio = float(alfa[alfa > 10].mean())
        assert im.height == ALT and medio >= 220, (novo, medio)
        im.save(GFX / nome(novo))
        print(nome(novo), im.size, "alfa medio", round(medio, 1))
    # prateleira 1024x512 com os 16 quadros do darkness6
    larg = {n: Image.open(GFX / nome(n)).width
            for n in range(179, 195)}
    fileiras = [ORDEM_T3S[:4], ORDEM_T3S[4:10], ORDEM_T3S[10:]]
    somas = [sum(larg[n] for n in f) for f in fileiras]
    assert all(s <= 1024 for s in somas) and 3 * ALT <= 512, somas
    print("prateleiras darkness6 1024x512:", somas,
          "area", sum(larg.values()) * ALT)
    t3s = "--atlas -f rgba5551 -z auto\n" + "".join(
        f"{nome(n)}\n" for n in ORDEM_T3S)
    (GFX / "darkness6.t3s").write_text(t3s)
    cols, cw, ch = 4, 300, 240
    folha = Image.new("RGB", (cols * cw, 2 * ch), (30, 26, 44))
    d = ImageDraw.Draw(folha)
    for i, novo in enumerate(sorted(gerados)):
        im = gerados[novo]
        x, y = (i % cols) * cw, (i // cols) * ch
        folha.paste(im, (x + (cw - im.width) // 2, y + 24), im)
        d.text((x + 8, y + 6),
               f"novo f{novo} {im.width}x{im.height}",
               fill=(255, 255, 0))
    folha.save(BACKUP / "contato-corpo.png")
    print("darkness6.t3s (16 quadros) + folha guardada: OK")
