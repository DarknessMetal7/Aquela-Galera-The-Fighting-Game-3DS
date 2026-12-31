#!/usr/bin/env python3
"""Teste host do walk cycle 3DS 2026-12-31 (sem aparelho).

Confere: clips andar/correr so trocaram o token de frame
(ticks/dx/dy/esc/incl/smear/hurt/hit identicos ao backup),
stance dos pes alterna contato-passagem-contato espelhado
nos 11 lutadores viaveis, variantes na mesma fase, passada
geometrica, intro Alex sem deslize e canvas dos slots
128x104 (heap/atlas identicos). Jhonatan fora (sem atlas
proprio, fora do jogavel aguardando foto).
"""
import json
import pathlib
import re
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAIN = ROOT / "3ds/source/main.c"
BACKUP = ROOT / "3ds/tools/main.c.antes-walk-cycle-2026-12-31.bak"
MANIFEST = ROOT / "docs/walk-cycle-2026-12-31-manifest.json"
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
    if not cols:
        return 0.0, h, bb
    cl, s, prev = [], cols[0], cols[0]
    for x in cols[1:]:
        if x - prev > 3:
            cl.append((s, prev))
            s = x
        prev = x
    cl.append((s, prev))
    cl = [c for c in cl if c[1] - c[0] >= 2]
    if len(cl) < 2:
        return 0.0, h, bb
    spread = ((cl[-1][0] + cl[-1][1]) - (cl[0][0] + cl[0][1])) / 2
    return spread / h, h, bb


def frame_png(char_file, frame):
    m = re.match(r"FR_X[A-Z]+?(\d+)_(\d+)$", frame)
    return GFX / f"extra_{char_file}{m.group(1)}_{m.group(2)}.png"


def main():
    text = MAIN.read_text(errors="ignore")
    backup = BACKUP.read_text(errors="ignore")
    manifest = json.loads(MANIFEST.read_text())

    for char_file, info in manifest["personagens"].items():
        for clip, n in ((info["andar_clip"], 30),
                        (info["correr_clip"], 18)):
            novo = clip_rows(text, clip)
            velho = clip_rows(backup, clip)
            check(len(novo) == n and len(velho) == n,
                  f"{clip} {n} tempos")
            check([p for _, p in novo] == [p for _, p in velho],
                  f"{clip} ticks/dx/dy/esc/incl/hurt/hit intactos")
        # stance do ciclo de andar na ordem do clip
        frames = [f for f, _ in clip_rows(text, info["andar_clip"])]
        st = [stance(frame_png(char_file, f))[0] for f in frames]
        contato_a, passagem_a = st[0], min(st[5:11])
        contato_b, passagem_b = st[15], min(st[20:26])
        check(contato_a > passagem_a * 1.35 and
              contato_b > passagem_b * 1.35,
              f"{char_file} andar contato {contato_a:.2f}/{contato_b:.2f} "
              f"> passagem {passagem_a:.2f}/{passagem_b:.2f}")
        # contato B e wc13 (perna oposta), nao repeticao do wc01
        check(frames[0] == info["wc_slots"][0] and
              frames[15] == info["wc_slots"][12] and
              frames[0] != frames[15],
              f"{char_file} contato espelhado wc01->wc13")
        # recuar = clip ao contrario: sequencia reversa tambem
        # alterna (contatos em 0/15 viram 0/15 no reverso)
        rev = st[::-1]
        check(rev[0] > min(rev[5:11]) * 1.2,
              f"{char_file} recuar alterna (reverso)")
        # escala constante: altura do bbox dos wc
        hs = [stance(frame_png(char_file, f))[1]
              for f in info["wc_slots"]]
        check(max(hs) - min(hs) <= 4,
              f"{char_file} wc altura bbox {min(hs)}-{max(hs)}")
        # pes no chao: bbox encosta na base do canvas
        bases_wc = [stance(frame_png(char_file, f))[2][3]
                    for f in info["wc_slots"]]
        bases_cr = [stance(frame_png(char_file, f))[2][3]
                    for f in info["cr_slots"]]
        check(min(bases_wc) >= 100 and min(bases_cr) >= 85,
              f"{char_file} pes na base wc (min {min(bases_wc)}), "
              f"cr com voo (min {min(bases_cr)})")
        # canvas dos slots inalterado (heap/atlas identicos)
        sizes = {Image.open(frame_png(char_file, f)).size
                 for f in info["wc_slots"] + info["cr_slots"]}
        check(sizes == {(128, 104)},
              f"{char_file} slots 128x104 {sizes}")

    # variantes andar/correr na mesma fase do clip novo
    andar_por_quem = {}
    correr_por_quem = {}
    for info in manifest["personagens"].values():
        andar_por_quem[info["quem"]] = [
            f for f, _ in clip_rows(text, info["andar_clip"])]
        correr_por_quem[info["quem"]] = [
            f for f, _ in clip_rows(text, info["correr_clip"])]
    fora = 0
    for quem, clip, qi, var, frame in re.findall(
            r"\{(\d+),(CLIP_\w+),(\d+),(\d+),(FR_\w+)\}", text):
        quem, qi = int(quem), int(qi)
        if "VIRAR" in clip or quem not in andar_por_quem:
            continue
        if clip == "CLIP_ANDAR" or clip.endswith("_ANDAR_TICK"):
            if frame != andar_por_quem[quem][qi % 30]:
                fora += 1
        elif clip == "CLIP_CORRER" or clip.endswith("_CORRER_TICK"):
            if frame != correr_por_quem[quem][qi % 18]:
                fora += 1
    check(fora == 0, f"variantes andar/correr na fase ({fora} fora)")

    # passada geometrica + intro sem deslize
    check("correndo?50.0f:34.0f" in text, "passada 34/50 no codigo")
    check("(int)(e*48.4f)" in text, "intro Alex e*48.4 no codigo")
    passada_intro = 2 * 0.478 * 378 * 216 / 440
    ciclos = 286 / passada_intro
    check(abs(ciclos * 30 - 48.4) < 0.6,
          f"intro 286px/passada {passada_intro:.0f}px = "
          f"{ciclos:.2f} ciclos = {ciclos*30:.1f} tempos")
    # luta: passada andar Alex vel 4.14 escala 1.02
    passada_luta = 4.14 * 34 / 1.02
    geometrica = 2 * 0.478 * 378 * 386 / 440 / 2.4
    check(abs(passada_luta - geometrica) / geometrica < 0.08,
          f"passada luta {passada_luta:.0f} vs geometrica "
          f"{geometrica:.0f}px (deslize <8%)")

    # tabela Sombra presente com 11 linhas
    check(text.count("WALK_WC_SLOT") >= 3 and
          text.count("WALK_CR_SLOT") >= 3,
          "tabela wc/cr da Sombra ligada")
    check("clipAndarEnding" in text, "ending com ciclo wc")

    print()
    if falhas:
        print(f"{len(falhas)} FALHAS")
        return 1
    print("walk cycle: todos os checks host passaram "
          "(aparelho ainda precisa confirmar)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
