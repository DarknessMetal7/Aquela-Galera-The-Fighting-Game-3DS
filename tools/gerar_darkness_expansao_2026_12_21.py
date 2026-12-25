#!/usr/bin/env python3
"""Darkness 3DS -- EXPANSAO de entradas (2a rodada,
2026-12-21, Nova Regra padrao profissional integral;
letra D escolhida pelo Guigo: sombreado aprovado com
mais contraste de movimento).

A 1a rodada esgotou os slots do atlas (f19/f39 usados).
Conta de heap que autoriza esta leva (prova local,
tools/test_darkness_expansao_2026_12_21.py):
- atlas novo darkness6 com 8 quadros 168px RGBA5551:
  area 245.448 px; prateleira manual cabe em
  512x512 (0,50MB: 258+133+114 / 258+199 /
  203+148+148, 3 fileiras de 168), mas a simulacao
  maxrects do projeto estima 1024x512, entao o
  orcamento usa o pior caso: 1,00MB residente.
- darkness6 SO carrega no conjunto luta solo/selecao
  (par residente 13,75MB -> <=14,75MB de textura;
  +audio ~3,65 + cmdbuf ~0,6 = <=19,0MB de linear,
  contra ~37MB estimados no Old: margem >=18MB).
- turma/titulo/intro/ending/menu e time 3v3 (piores
  conjuntos, 28,5-30,5MB) NAO carregam o darkness6:
  residente deles identico; nesses conjuntos os
  quadros novos caem no frame equivalente (imgLut).
- custo embutido: 8 PNGs no gfx.zip e t3x zlib
  estimado ~0,12MB a mais na imagem do executavel.
Sem isso a margem dos piores conjuntos (~2,4MB
estimados) nao provava; com o gate, prova.

Quadros novos f179-f186 (especiais/MAX/entrada/
cair-KO/idle primeiro), intermediarios DISTINTOS
por deformacao alinhada faixa a faixa, fonte unica
(a tecnica dos meios f66-f71), + acabamento D
(mechas do cabelao cacheado roxo/dobras do casaco
so sobre pixel escuro/roxo: rosto limpo e maos em
garra intactos). Magrinho, uma skin, nunca punho
fechado, nunca projetil; aprovados f60-f65 e todos
os PNGs existentes intocados. Honestidade: derivado
deformado da folha D aprovada, nao desenho a mao
quadro a quadro completo nem igual ao video.
Idempotente: le sempre dos PNGs fonte em gfx/.
Folha de contato interna (nao e render oficial):
tools/backup-darkness-expansao-2026-12-21/contato-expansao.png
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
BACKUP = BASE / "tools" / "backup-darkness-expansao-2026-12-21"
sys.path.insert(0, str(BASE / "tools"))
from gerar_darkness_direcao_d_2026_12_21 import desenhar_d  # noqa: E402

ALT = 168
# (novo, fonte, alvo, largura, dx fonte, dx alvo, t, fx D)
PARES = [
    (179, 69, 64, 258, 0, 0, 0.55, 0.40),   # meio agach->avanco, garra a caminho
    (181, 68, 63, 148, 0, 0, 0.55, 0.40),   # garras baixando p/ agachado
    (183, 71, 60, 114, 0, 0, 0.55, 0.40),   # cruzado respirando (idle/entrada/MAX)
    (184, 66, 61, 133, 0, 0, 0.55, 0.40),   # abrindo, meio caminho (entrada)
    (186, 167, 54, 203, 16, 0, 0.50, 0.24),  # tombando -> cair-meio (cair/K.O.)
]
# (novo, fonte, largura, perfil dx por faixa de 12px, fx D)
PERFIS = [
    # avanco sustentado: cabelo/casaco voando pra tras, pes e garra firmes
    (180, 64, 258, [-7, -8, -7, -5, -3, -6, -9, -10, -8, -5, -2, 0, 0, 0], 0.40),
    # agachado varrendo: tronco/garra varrem pra frente, pes firmes
    (182, 63, 148, [-3, -3, -2, 2, 6, 9, 10, 8, 5, 2, 0, 0, 0, 0], 0.40),
    # chao assentando: cabelo assenta, braco relaxa no chao
    (185, 25, 199, [0, 0, 0, 0, 0, -4, -6, -5, -2, 2, 3, 2, 0, 0], 0.20),
]
ORDEM_T3S = [179, 184, 183, 180, 185, 186, 181, 182]  # prateleiras 512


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
        GFX / f"darkness_f{fonte}.png").convert("RGBA"), (dxf, 0))
    cb.alpha_composite(Image.open(
        GFX / f"darkness_f{alvo}.png").convert("RGBA"), (dxa, 0))
    diff = np.clip(centroides(cb) - centroides(ca), -45, 45)
    diff = ndimage.gaussian_filter1d(diff, 0.8, mode="nearest")
    linhas = np.interp(np.arange(ALT),
                       np.arange(len(diff)) * 12 + 6, diff) * t
    taper = np.ones(ALT)  # pes ancorados: nao desliza
    taper[-36:] = np.linspace(1, 0.35, 36)
    return deformar(ca, linhas * taper)


def perfil(fonte, largura, prof):
    ca = Image.new("RGBA", (largura, ALT), (0, 0, 0, 0))
    ca.alpha_composite(Image.open(
        GFX / f"darkness_f{fonte}.png").convert("RGBA"), (0, 0))
    linhas = np.interp(np.arange(ALT),
                       np.arange(len(prof)) * 12 + 6, prof)
    return deformar(ca, linhas)


if __name__ == "__main__":
    gerados = {}
    for novo, fonte, alvo, largura, dxf, dxa, t, fx in PARES:
        im = meio(fonte, alvo, largura, dxf, dxa, t)
        desenhar_d(im, 0.9, fx)
        gerados[novo] = im
    for novo, fonte, largura, prof, fx in PERFIS:
        im = perfil(fonte, largura, prof)
        desenhar_d(im, 0.9, fx)
        gerados[novo] = im
    for novo in sorted(gerados):
        im = gerados[novo]
        alfa = np.asarray(im)[:, :, 3].astype(float)
        medio = float(alfa[alfa > 10].mean())
        assert im.height == ALT and medio >= 220, (novo, medio)
        im.save(GFX / f"darkness_f{novo}.png")
        print(f"darkness_f{novo}.png", im.size,
              "alfa medio", round(medio, 1))
    t3s = "--atlas -f rgba5551 -z auto\n" + "".join(
        f"darkness_f{n}.png\n" for n in ORDEM_T3S)
    (GFX / "darkness6.t3s").write_text(t3s)
    # folha de contato interna (guardada, nao oficial)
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
    folha.save(BACKUP / "contato-expansao.png")
    print("darkness6.t3s + folha de contato guardada: OK")
