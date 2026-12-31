#!/usr/bin/env python3
"""Teste host walk/run KOF refeito 3DS (2026-12-31, sem aparelho).

Confere: clips andar/correr intactos vs backup pré-wc (ticks/dx/
dy/esc/incl/smear/hurt/hit, hitbox e 0,65x), contato A/B mais
largo que a passagem (razão natural >=1,12; o limiar 1,35 do
teste wc antigo era do ciclo espelhado rejeitado), contato B com
pernas de pose oposta real (manifesto, sem espelhar/espremer),
altura bbox por fase (escala uniforme, faixa <=4px), pés na base,
canvas 128x104 nos mesmos 42 slots/lutador (atlas/heap idênticos).
"""
import json
import pathlib
import re
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAIN = ROOT / "3ds/source/main.c"
BACKUP = ROOT / "3ds/tools/main.c.antes-walk-cycle-2026-12-31.bak"
OLD = ROOT / "docs/walk-cycle-2026-12-31-manifest.json"
NEW = ROOT / "docs/walk-run-kof-2026-12-31/manifest.json"
GFX = ROOT / "3ds/gfx"
falhas = []


def check(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


def clip_rows(text, clip):
    m = re.search(r"static const ClipQuadro " + clip +
                  r"\[\d+\]=\{(.*?)\};", text, re.S)
    assert m, clip
    return re.findall(r"CQ\((\w+),([^)]*)\)", m.group(1))


def stance(png):
    im = Image.open(png).convert("RGBA")
    a = im.getchannel("A")
    bb = a.getbbox()
    h = bb[3] - bb[1]
    y0 = bb[3] - max(3, int(h * 0.10))
    px = a.load()
    cols = sorted({x for y in range(y0, bb[3])
                   for x in range(bb[0], bb[2]) if px[x, y] > 40})
    cl, s, prev = [], None, None
    for x in cols:
        if s is None:
            s = prev = x
        elif x - prev > 3:
            cl.append((s, prev))
            s = x
        prev = x
    if s is not None:
        cl.append((s, prev))
    cl = [c for c in cl if c[1] - c[0] >= 2]
    if len(cl) < 2:
        return 0.0, h, bb
    spread = ((cl[-1][0] + cl[-1][1]) - (cl[0][0] + cl[0][1])) / 2
    return spread / h, h, bb


def frame_png(char, frame):
    m = re.match(r"FR_X[A-Z]+?(\d+)_(\d+)$", frame)
    return GFX / f"extra_{char}{m.group(1)}_{m.group(2)}.png"


def main():
    text = MAIN.read_text(errors="ignore")
    backup = BACKUP.read_text(errors="ignore")
    old = json.loads(OLD.read_text())
    new = json.loads(NEW.read_text())
    check("passadaCiclo3ds" in text and "50.0f:34.0f" in text,
          "passada 34/50 e 0,65x intactos no codigo")
    for char, info in old["personagens"].items():
        for clip, n in ((info["andar_clip"], 30),
                        (info["correr_clip"], 18)):
            novo, velho = clip_rows(text, clip), clip_rows(backup, clip)
            check(len(novo) == n and
                  [p for _, p in novo] == [p for _, p in velho],
                  f"{clip} {n} tempos ticks/dx/dy/esc/hurt/hit intactos")
        frames = [f for f, _ in clip_rows(text, info["andar_clip"])]
        st = [stance(frame_png(char, f))[0] for f in frames]
        ca, pa = st[0], min(st[5:11])
        cb, pb = st[15], min(st[20:26])
        check(ca > pa * 1.12 and cb > pb * 1.12,
              f"{char} contato {ca:.2f}/{cb:.2f} > passagem "
              f"{pa:.2f}/{pb:.2f} (razao natural)")
        desc = new["personagens"][char]["andar"]
        check(desc[12].startswith("B pernas") and
              desc[0].startswith("A "),
              f"{char} contato oposto de pose real: {desc[12]}")
        hs = [stance(frame_png(char, f))[1] for f in info["wc_slots"]]
        check(max(hs) - min(hs) <= 4,
              f"{char} altura bbox wc {min(hs)}-{max(hs)} (escala "
              f"uniforme, bob de fase)")
        bases = [stance(frame_png(char, f))[2][3]
                 for f in info["wc_slots"]]
        check(min(bases) >= 100, f"{char} pes na base (min {min(bases)})")
        sizes = {Image.open(frame_png(char, f)).size
                 for f in info["wc_slots"] + info["cr_slots"]}
        check(sizes == {(128, 104)},
              f"{char} 42 slots 128x104 (atlas/heap identicos)")
        fontes = set(desc)
        check(len(fontes) >= 16,
              f"{char} tronco/poses variam ({len(fontes)} fontes/24)")
    print(f"\n{len(falhas)} FALHAS" if falhas else "\nTODOS OK")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
