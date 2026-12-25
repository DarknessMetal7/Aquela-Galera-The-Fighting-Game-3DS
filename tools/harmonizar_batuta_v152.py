#!/usr/bin/env python3
"""0.152.0 BATUTA chute/agachar na paleta aprovada
(paridade R36S v2.33.0): f23 (agachar), f38
(chute2) e f49 (chute meio) mediam sat mediana
0,50-0,52 e lum 75-78, contra a guarda aprovada
f00 com 0,35/48 -- pele laranja clara fora da
folha D. Harmoniza por codigo: dessatura 30% e
escurece com gamma suave ate sat ~0,37/lum 48-53,
preservando canvas, alfa exato e silhueta (so a
cor muda). Backup em tools/batuta_f*-antes-v152.
"""
import colorsys
import statistics
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
ALVOS = [23, 38, 49]


def stats(im):
    px = [c for c in im.getdata() if c[3] > 200]
    sats = [colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)[1]
            for r, g, b, a in px]
    lums = [.299 * r + .587 * g + .114 * b for r, g, b, a in px]
    return statistics.median(sats), statistics.median(lums)


for f in ALVOS:
    p = BASE / "gfx" / f"batuta_f{f}.png"
    im = Image.open(p).convert("RGBA")
    alfa_antes = im.getchannel("A").tobytes()
    s0, l0 = stats(im)
    px = []
    for r, g, b, a in im.getdata():
        if a == 0:
            px.append((r, g, b, a))
            continue
        h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        s *= 0.72                      # dessatura pra folha D
        v = v ** 1.45 * 0.90           # escurece sem achatar
        rr, gg, bb = colorsys.hsv_to_rgb(h, s, min(v, 1.0))
        px.append((round(rr * 255), round(gg * 255),
                   round(bb * 255), a))
    im.putdata(px)
    assert im.getchannel("A").tobytes() == alfa_antes
    im.save(p)
    s1, l1 = stats(im)
    print(f"batuta_f{f}: sat {s0:.2f}->{s1:.2f} "
          f"lum {l0:.1f}->{l1:.1f} alfa igual")
print("harmonizar_batuta_v152: OK")
