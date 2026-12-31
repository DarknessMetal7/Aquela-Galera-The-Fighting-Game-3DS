#!/usr/bin/env python3
"""Teste host walk/run SEM TREMIDA 3DS (2026-12-31, sem aparelho).

Confere: altura bbox CONSTANTE e baseline fixa nos 42 slots
128x104 de cada lutador (atlas/heap identicos), contato mais
largo que a passagem nos dois meios, salto de centroide entre
quadros vizinhos contido, fontes distintas (sem pingue-pongue
de 2 poses), clips andar/correr com ticks/dx/dy/esc/incl/
smear/hurt/hit intactos vs backup pre-correcao (hitbox e
0,65x), dy senoidal continuo + variante desligada no
andar/correr no main.c, intro herdando o clip de andar.
"""
import json
import pathlib
import re
import sys
import zipfile

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAIN = ROOT / "3ds/source/main.c"
BACKUP = ROOT / "3ds/tools/backup-antes-sem-tremida-2026-12-31.zip"
OLD = ROOT / "docs/walk-cycle-2026-12-31-manifest.json"
NEW = ROOT / "docs/walk-run-sem-tremida-2026-12-31/manifest.json"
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


def frame_png(char, frame):
    m = re.match(r"FR_X[A-Z]+?(\d+)_(\d+)$", frame)
    return GFX / f"extra_{char}{m.group(1)}_{m.group(2)}.png"


def measure(png):
    im = Image.open(png).convert("RGBA")
    a = im.getchannel("A")
    bb = a.getbbox()
    h = bb[3] - bb[1]
    px = a.load()
    pts = [(x, y) for y in range(bb[1], bb[3])
           for x in range(bb[0], bb[2]) if px[x, y] > 40]
    cx = sum(p[0] for p in pts) / len(pts)
    cols = sorted({x for y in range(bb[3] - max(3, int(h * 0.10)), bb[3])
                   for x in range(bb[0], bb[2]) if px[x, y] > 40})
    cl, s, prev = [], None, None
    for x in cols:
        if s is None:
            s = prev = x
        elif x - prev > 3:
            cl.append((s, prev)); s = x
        prev = x
    if s is not None:
        cl.append((s, prev))
    cl = [c for c in cl if c[1] - c[0] >= 2]
    stance = (((cl[-1][0] + cl[-1][1]) - (cl[0][0] + cl[0][1])) / 2 / h
              if len(cl) >= 2 else 0.0)
    return {"size": im.size, "h": h, "base": bb[3], "cx": cx,
            "stance": stance}


def main():
    text = MAIN.read_text(errors="ignore")
    backup = zipfile.ZipFile(BACKUP).read(
        "main.c.antes-sem-tremida").decode(errors="ignore")
    old = json.loads(OLD.read_text())
    new = json.loads(NEW.read_text())
    check("SEM_TREMIDA_2026_12_31" in text and
          "ehAndarCorrerClip" in text and
          "cossenoT(12.5663706f*f)" in text,
          "dy senoidal continuo pela fasePasso no main.c")
    check("if(ehAndarCorrerClip(cid))return base;" in text,
          "variante desligada no andar/correr (sem pop por ciclo)")
    check("passadaCiclo3ds" in text and "50.0f:34.0f" in text,
          "passada 34/50 e 0,65x intactos")
    check("introPoseClip(CLIP_ALEX_ANDAR_TICK" in text and
          "CLIP_DARK_ANDAR_TICK" in text,
          "intro (Alex andando + danca) herda o ciclo novo")
    for char, info in old["personagens"].items():
        for clip, n in ((info["andar_clip"], 30),
                        (info["correr_clip"], 18)):
            novo, velho = clip_rows(text, clip), clip_rows(backup, clip)
            check(len(novo) == n and novo == velho,
                  f"{clip} {n} tempos frame/ticks/dx/dy/esc/incl/"
                  f"smear/hurt/hit intactos")
        for kind, slots, contato, passagem in (
                ("andar", info["wc_slots"], (0, 12), (6, 18)),
                ("correr", info["cr_slots"], (0, 9), (4, 13))):
            ms = [measure(frame_png(char, f)) for f in slots]
            check({m["size"] for m in ms} == {(128, 104)},
                  f"{char} {kind} slots 128x104 (atlas/heap iguais)")
            hs = {m["h"] for m in ms}
            check(len(hs) == 1,
                  f"{char} {kind} altura bbox constante {hs}")
            check({m["base"] for m in ms} == {103},
                  f"{char} {kind} baseline dos pes fixa em 103")
            st = [m["stance"] for m in ms]
            check(min(st[i] for i in contato) >
                  max(st[i] for i in passagem) * 1.08,
                  f"{char} {kind} contato "
                  f"{[round(st[i],2) for i in contato]} > passagem "
                  f"{[round(st[i],2) for i in passagem]}")
            saltos = [abs(ms[(i + 1) % len(ms)]["cx"] - ms[i]["cx"])
                      for i in range(len(ms))]
            check(sum(saltos) / len(saltos) <= 2.6 and
                  max(saltos) <= 9.5,
                  f"{char} {kind} salto centroide medio "
                  f"{sum(saltos)/len(saltos):.2f} max {max(saltos):.2f}px")
            fontes = new["personagens"][char][
                "stats_" + kind]["fontes_distintas"]
            check(fontes >= (8 if kind == "andar" else 6),
                  f"{char} {kind} {fontes} fontes distintas "
                  f"(sem pingue-pongue)")
    print(f"\n{len(falhas)} FALHAS" if falhas else "\nTODOS OK")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
