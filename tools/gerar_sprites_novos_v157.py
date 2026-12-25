#!/usr/bin/env python3
"""0.157.0 sprites PROVISORIOS dos 5 novos lutadores (3DS).

Sem foto local/folha A-E aprovada: NAO e rosto definitivo.
Derivados dos frames existentes (base de animacao) por
paleta (roupa/cabelo saturado -> matiz propria, pele
preservada) + silhueta (Jonathan gordinho largo, Rafael
magrao estreito; mesma altura de todos) + meia resolucao
(74px de altura, escala 0,44; heap linear do Old 3DS: atlas unico por
lutador ~1MB RGBA5551, carregado so o par da luta).
Familia completa igual aos atuais: f00-f71 + f159-f168
(82 quadros: idle/andar/correr/virar/dash/esquiva/agachar/
bloquear/pular/soco/chute/especial/super/apanhar/cair/
levantar/tonto/entrada/taunt/vitoria/assinatura/transicoes).
Intermediarios sao derivados declarados, nao desenho a mao.
Aguardando folha A-E e veredito do Guigo, um de cada vez.
"""
import colorsys
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
FRAMES = list(range(72)) + list(range(159, 169))

# slug, base, largura (silhueta), matiz alvo (0..1), saturacao x
NOVOS = [
    ("joao", "darkness", 1.00, 0.58, 0.45),      # grunge cinza-azulado
    ("jonathan", "batuta", 1.30, 0.07, 0.95),    # gordinho, terra/laranja
    ("rafael", "nuscas", 0.78, 0.13, 1.05),      # magrao, amarelo
    ("gil", "mushi", 1.05, 0.50, 0.95),          # turquesa
    ("pv", "piu", 0.95, 0.95, 1.00),             # magenta/vermelho
]


def paleta(im, matiz, sat_x):
    im = im.convert("RGBA")
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a < 8:
                continue
            h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            pele = 0.01 < h < 0.13 and r > g > b and v > 0.32 and s < 0.72
            if pele or s < 0.22 or v < 0.10:
                continue
            # matiz propria mantendo variacao de sombreado
            nh = (matiz + (h - 0.5) * 0.10) % 1.0
            ns = min(1.0, s * sat_x)
            nr, ng, nb = colorsys.hsv_to_rgb(nh, ns, v)
            px[x, y] = (int(nr * 255), int(ng * 255), int(nb * 255), a)
    return im


def main():
    for slug, base, larg, matiz, sat_x in NOVOS:
        for f in FRAMES:
            src = GFX / f"{base}_f{f:02d}.png"
            im = Image.open(src).convert("RGBA")
            im = paleta(im, matiz, sat_x)
            nw = max(8, round(im.width * 0.44 * larg))
            nh = max(8, round(im.height * 0.44))
            im = im.resize((nw, nh), Image.LANCZOS)
            im.save(GFX / f"{slug}_f{f:02d}.png", optimize=True)
        # retrato HUD 64x64: cabeca/ombros do f00 provisorio
        im = Image.open(GFX / f"{slug}_f00.png").convert("RGBA")
        lado = min(im.width, int(im.height * 0.62))
        cx = im.width // 2
        rec = im.crop((max(0, cx - lado // 2), 0,
                       max(0, cx - lado // 2) + lado, lado))
        fundo = Image.new("RGBA", (64, 64), (26, 12, 48, 255))
        rec = rec.resize((64, 64), Image.LANCZOS)
        fundo.alpha_composite(rec)
        fundo.save(GFX / f"retrato_{slug}.png", optimize=True)
        # atlas unico do lutador (ordem = indice do imgLut novo)
        linhas = ["--atlas -f rgba5551 -z auto"] + [
            f"{slug}_f{f:02d}.png" for f in FRAMES]
        (GFX / f"{slug}.t3s").write_text("\n".join(linhas) + "\n")
        print(slug, "82 quadros + retrato + t3s (provisorio)")
    # retratos: 6 antigos (ordem de sempre) + 5 novos no fim
    linhas = ["--atlas -f rgba8888 -z auto",
              "retrato_darkness.png", "retrato_batuta.png",
              "retrato_nuscas.png", "retrato_piu.png",
              "retrato_mushi.png", "retrato_alex.png",
              "retrato_joao.png", "retrato_jonathan.png",
              "retrato_rafael.png", "retrato_gil.png",
              "retrato_pv.png"]
    (GFX / "retratos.t3s").write_text("\n".join(linhas) + "\n")
    print("retratos.t3s: 11 retratos")


if __name__ == "__main__":
    main()
