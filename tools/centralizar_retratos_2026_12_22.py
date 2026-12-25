#!/usr/bin/env python3
"""2026-12-22 (feedback do Guigo na captura da dificuldade):
o rosto ficava deslocado pra direita no quadro da tela de
baixo do 3DS. Recentraliza o rosto de TODOS os retratos
64x64 no centro do quadro (x=32), sem esticar nem mudar
proporcao/roupa/rosto: principais por recorte novo do f29
(x maior, +4px pra baixo), novos provisorios regenerados do
f00 (mesma receita da 0.157.0) e deslocados com fundo
proprio. Sombra nao tem retrato PNG: o busto por codigo ja
nasce centrado (cabeca cx=35 no quadro 6..64 da tela de
baixo). Idempotente: sempre deriva da fonte, nunca do
retrato ja centralizado."""
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
LADO = 64
FUNDO = (26, 12, 48, 255)
# (nome, x do recorte 64x64 no f29) -- rosto no centro
PRINCIPAIS = (("darkness", 40), ("batuta", 32),
              ("nuscas", 30), ("piu", 35), ("mushi", 32),
              ("alex", 34))
# (nome, deslocamento x em px no retrato 64x64)
NOVOS = (("joao", 4), ("jonathan", -14), ("rafael", -6),
         ("gil", -16), ("pv", -14))


def retrato_novo(slug):
    """Receita original 0.157.0 (cabeca/ombros do f00)."""
    im = Image.open(GFX / f"{slug}_f00.png").convert("RGBA")
    lado = min(im.width, int(im.height * 0.62))
    cx = im.width // 2
    x0 = max(0, cx - lado // 2)
    rec = im.crop((x0, 0, x0 + lado, lado))
    fundo = Image.new("RGBA", (LADO, LADO), FUNDO)
    fundo.alpha_composite(rec.resize((LADO, LADO), Image.LANCZOS))
    return fundo


def main():
    for nome, x in PRINCIPAIS:
        origem = Image.open(GFX / f"{nome}_f29.png").convert("RGBA")
        rec = origem.crop((x, 0, x + LADO, LADO))
        retrato = Image.new("RGBA", (LADO, LADO), (0, 0, 0, 0))
        retrato.alpha_composite(rec, (0, 4))  # rosto +4 p/ baixo
        retrato.save(GFX / f"retrato_{nome}.png", optimize=True)
        print(f"retrato_{nome}.png: f29 x={x} rosto centrado")
    for nome, dx in NOVOS:
        base = retrato_novo(nome)
        retrato = Image.new("RGBA", (LADO, LADO), FUNDO)
        retrato.alpha_composite(base, (dx, 4))
        retrato.save(GFX / f"retrato_{nome}.png", optimize=True)
        print(f"retrato_{nome}.png: f00 dx={dx} rosto centrado")
    nomes = [n for n, _ in PRINCIPAIS] + [n for n, _ in NOVOS]
    (GFX / "retratos.t3s").write_text(
        "--atlas -f rgba8888 -z auto\n"
        + "\n".join(f"retrato_{n}.png" for n in nomes) + "\n")
    print("retratos.t3s: 11 retratos, ordem intacta")


if __name__ == "__main__":
    main()
