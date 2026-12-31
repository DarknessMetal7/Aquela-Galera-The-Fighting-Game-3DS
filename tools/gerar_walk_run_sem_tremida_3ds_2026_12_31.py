#!/usr/bin/env python3
"""Walk/run SEM TREMIDA 3DS (2026-12-31, local, sem subir).

Correcao da reclamacao do Guigo (melhorando, mas tremidos e
faltando sprites no andar/correr) sobre o walk/run KOF refeito:

Diagnostico medido no ciclo anterior (slots wc24/cr18):
- pernas B giravam em periodo 3 (legs_cycle[i%3]) com abertura
  alternando larga/estreita (ex. Alex 0,50/0,49/0,68/0,49/0,45/
  0,69; Mushi 0,54/0,56/0,72...): a passada abria/fechava sem
  relacao com contato/descida/passagem/subida = tremida;
- a passagem A (pes juntos) nem entrava: down ia ate o slot 6
  com a 7a pose mais larga e a estreita ficava fora; a subida A
  saltava da passagem 0,20 pra 0,49 num quadro;
- altura bbox variava 4px por fase (H-2..H+1) SOMADA ao dy do
  clip (andar 0..-4, correr +1..-7): bob dobrado, pe plantado
  flutuando; tronco trocava de fonte a cada slot B sem criterio
  de continuidade (centroide saltava ate ~10-18px do canvas).

Correcao, so com poses reais existentes, mesmos 42 slots
128x104 por lutador (atlas/heap identicos, nenhum PNG novo),
sem fantasma/crossfade/espelho de metade/espremer:
- sequencia refeita contato -> descida -> passagem (pes juntos)
  -> subida -> contato oposto -> descida -> passagem -> subida,
  com alvo de abertura por slot e escolha por programacao
  dinamica (DP ciclica) minimizando salto de centroide/tronco/
  cintura/largura/pes entre quadros vizinhos + erro de abertura;
  pernas B ordenadas pela abertura (subida abre, descida fecha),
  tronco B muda com continuidade (nunca o mesmo seguido, nunca
  congelado);
- altura bbox CONSTANTE por lutador (sem bob de fase no asset;
  o bob fica so no dy senoidal continuo do codigo), baseline
  dos pes fixa em 103, cintura ancorada no centro, escala
  uniforme (proporcao intacta);
- fontes lidas do backup pre-wc (idempotente, igual ao gerador
  anterior, do qual reusa pool/transplant/LEGS_B).
Jhonatan fora (sem atlas proprio, fora do jogavel).
Uso: python3 3ds/tools/gerar_walk_run_sem_tremida_3ds_2026_12_31.py
"""
import importlib.util
import json
import math
import pathlib

from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parents[2]
GFX = ROOT / "3ds/gfx"
OUTDIR = ROOT / "docs/walk-run-sem-tremida-2026-12-31"

spec = importlib.util.spec_from_file_location(
    "walkrun", ROOT / "3ds/tools/gerar_walk_run_kof_3ds_2026_12_31.py")
wr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wr)

# alvo de abertura (fracao da abertura de contato) por slot
ALVO24 = [1.00, .92, .84, .76, .68, .60, .40, .56, .66, .76,
          .85, .94, 1.00, .92, .84, .76, .68, .60, .40, .56,
          .66, .76, .85, .94]
ALVO18 = [1.00, .88, .76, .64, .42, .58, .72, .86, .95,
          1.00, .88, .76, .64, .42, .58, .72, .86, .95]
# tipo por slot: A=pose inteira familia A, N=passagem estreita,
# B=composto pernas opostas + tronco guarda
TIPO24 = (["A"] * 6 + ["N"] + ["B"] * 11 + ["N"] + ["A"] * 5)
TIPO18 = (["A"] * 4 + ["N"] + ["B"] * 8 + ["N"] + ["A"] * 4)


def normalize_const(im, target_h, base_y=103):
    """Escala uniforme, altura bbox EXATA, cintura no centro,
    baseline fixa. Itera 1x pra fechar a altura apos o resize."""
    cur = im
    for _ in range(3):
        bb = cur.split()[3].getbbox()
        h = bb[3] - bb[1]
        if h == target_h and cur.size == (128, 104) and bb[3] == base_y:
            break
        scale = target_h / h
        nw = max(1, round(cur.width * scale))
        nh = max(1, round(cur.height * scale))
        scaled = cur.resize((nw, nh), Image.LANCZOS)
        sbb = scaled.split()[3].getbbox()
        wy = int(sbb[1] + 0.52 * (sbb[3] - sbb[1]))
        cx = wr.waist_center(scaled, wy)
        canvas = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
        canvas.alpha_composite(scaled, (round(64 - cx),
                                        round(base_y - sbb[3])))
        px = canvas.load()
        for y in range(104):
            for x in range(128):
                if px[x, y][3] < 8:
                    px[x, y] = (0, 0, 0, 0)
        cur = canvas
    return cur


def measure(im):
    a = im.split()[3]
    bb = a.getbbox()
    h = bb[3] - bb[1]
    px = a.load()
    pts = [(x, y) for y in range(bb[1], bb[3])
           for x in range(bb[0], bb[2]) if px[x, y] > 40]
    cx = sum(p[0] for p in pts) / len(pts)
    torso = [x for x, y in pts
             if bb[1] + .22 * h <= y <= bb[1] + .50 * h]
    waist = [x for x, y in pts
             if bb[1] + .45 * h <= y <= bb[1] + .62 * h]
    feet = [x for x, y in pts if y >= bb[3] - 6]
    m = wr.metrics(im)
    return {"bb": bb, "h": h, "w": bb[2] - bb[0], "cx": cx,
            "torso": sum(torso) / len(torso) if torso else cx,
            "waist": sum(waist) / len(waist) if waist else cx,
            "feet": sum(feet) / len(feet) if feet else cx,
            "stance": m["stance"], "span": m["span"]}


def salto(a, b):
    """Custo de troca de pose: o que o olho le como tremida."""
    dcx = abs(a["cx"] - b["cx"])
    return (1.6 * dcx + (4.0 * (dcx - 3.0) ** 2 if dcx > 3 else 0) +
            1.6 * abs(a["torso"] - b["torso"]) +
            1.0 * abs(a["waist"] - b["waist"]) +
            0.35 * abs(a["w"] - b["w"]) +
            0.5 * abs(a["feet"] - b["feet"]) +
            14.0 * abs(a["stance"] - b["stance"]))


def build_cycle(char, rows, total, fam_a, fam_torso, legs_b, base_h):
    # base_h: altura-base ja aprovada do lutador (manifest KOF),
    # igual andar/correr pra nao mudar de tamanho entre estados
    alvo = ALVO24 if total == 24 else ALVO18
    tipo = TIPO24 if total == 24 else TIPO18
    a_rows = [r for r in rows if any(f in r["fams"] for f in fam_a)
              and r["h"] >= 80 and r["stance"] > 0.12
              and 0.35 <= r["span"] <= 0.98]
    narrow = [r for r in rows
              if any(f in r["fams"]
                     for f in fam_a + ["ANDAR", "IDLE", "VIRAR", "POUSO"])
              and r["h"] >= 82 and 0.10 <= r["stance"] <= 0.40
              and 0.32 <= r["span"] <= 0.85]
    torsos = [r for r in wr.pick(rows, fam_torso, 24, span_desc=True,
                                 h_min=80) if r["span"] <= 0.85][:12]
    if not torsos:
        torsos = a_rows[:8]
    legs = [f for f in legs_b
            if wr.load(char, f) and not wr.tem_efeito(wr.load(char, f))
            and f not in wr.EXCLUDE.get(char, ())]
    if not legs:
        legs = [r["fr"] for r in wr.pick(
            rows, ["ENTRADA", "DASH_TRAS", "CORRER"], 3, span_desc=True)]

    # candidatos normalizados (cache por fonte)
    cache = {}

    def cand_whole(row):
        key = ("A", row["fr"])
        if key not in cache:
            im = normalize_const(wr.load(char, row["fr"]), base_h)
            cache[key] = {"im": im, "desc": f"A {row['fr']}",
                          "src": row["fr"], "tronco": row["fr"],
                          "pernas": row["fr"], **measure(im)}
        return cache[key]

    def cand_comp(legs_fr, torso_row):
        key = ("B", legs_fr, torso_row["fr"])
        if key not in cache:
            im = normalize_const(
                wr.transplant(wr.load(char, legs_fr),
                              wr.load(char, torso_row["fr"])), base_h)
            cache[key] = {"im": im,
                          "desc": f"B pernas {legs_fr} tronco {torso_row['fr']}",
                          "src": key, "tronco": torso_row["fr"],
                          "pernas": legs_fr, **measure(im)}
        return cache[key]

    pool_a = [cand_whole(r) for r in a_rows]
    pool_n = [cand_whole(r) for r in narrow]
    pool_b = [cand_comp(lf, tr) for lf in legs for tr in torsos]
    for pool in (pool_a, pool_n, pool_b):
        pool[:] = [c for c in pool
                   if c["bb"][0] >= 1 and c["bb"][2] <= 127
                   and abs(c["h"] - base_h) <= 1]
    pool_a[:] = [c for c in pool_a if c["stance"] >= 0.25]
    pool_b[:] = [c for c in pool_b if c["stance"] >= 0.30]
    contato = max([c["stance"] for c in pool_a + pool_b] or [0.6])
    contato = max(contato, 0.45)

    # candidatos por slot: mais perto do alvo de abertura
    por_slot = []
    for i in range(total):
        pool = {"A": pool_a, "N": pool_n, "B": pool_b}[tipo[i]]
        alvo_st = alvo[i] * contato
        if alvo[i] >= 0.99:
            # contato: so as poses mais largas da familia do slot
            # (correr do Jao/Rafael escolhia contato estreito)
            ordenado = sorted(pool, key=lambda c: -c["stance"])[:14]
        else:
            ordenado = sorted(pool,
                              key=lambda c: abs(c["stance"] - alvo_st))[:48]
        por_slot.append(ordenado)

    def custo_slot(i, c):
        peso = 70.0 * (2.5 if tipo[i] == "N" else
                       6.0 if alvo[i] >= 0.99 else 1.0)
        return peso * abs(c["stance"] - alvo[i] * contato)

    def custo_troca(a, b):
        c = salto(a, b)
        if a["src"] == b["src"]:
            c += 60.0          # mesma pose seguida: congelado
        elif a["tronco"] == b["tronco"] and a["pernas"] == b["pernas"]:
            c += 60.0
        elif a["tronco"] == b["tronco"]:
            c += 3.0           # tronco repetido: so se compensar
        return c

    # DP ciclica com penalidade iterativa de reuso: sem ela o
    # otimo e pingue-pongue entre 2 poses parecidas (fontes
    # distintas caiam pra 5/24 = faltando sprite de novo).
    penalidade = {}
    caminho = None
    melhor_global = None

    def objetivo(cam):
        from collections import Counter
        v = sum(custo_slot(i, c) for i, c in enumerate(cam))
        v += sum(custo_troca(cam[i], cam[(i + 1) % total])
                 for i in range(total))
        for chave, peso in (("src", 22.0), ("tronco", 8.0),
                            ("pernas", 5.0)):
            for _k, n in Counter(str(c[chave]) for c in cam).items():
                v += peso * max(0, n - 1) ** 1.5
        return v

    for rodada in range(16):
        melhor = None
        for ini in por_slot[0][:10]:
            dp = {id(ini): (custo_slot(0, ini) +
                            penalidade.get(str(ini["src"]), 0.0), [ini])}
            for i in range(1, total):
                novo = {}
                for c in por_slot[i]:
                    best = None
                    for pcusto, cam in dp.values():
                        v = (pcusto + custo_slot(i, c) +
                             custo_troca(cam[-1], c) +
                             penalidade.get(str(c["src"]), 0.0) +
                             0.35 * penalidade.get("T:" + c["tronco"], 0.0) +
                             0.25 * penalidade.get("P:" + c["pernas"], 0.0))
                        if best is None or v < best[0]:
                            best = (v, cam + [c])
                    novo[id(c)] = best
                dp = novo
            for custo, cam in dp.values():
                total_c = custo + custo_troca(cam[-1], cam[0])
                if melhor is None or total_c < melhor[0]:
                    melhor = (total_c, cam)
        caminho = melhor[1]
        obj = objetivo(caminho)
        if melhor_global is None or obj < melhor_global[0]:
            melhor_global = (obj, caminho)
        for c in caminho:
            penalidade[str(c["src"])] = \
                penalidade.get(str(c["src"]), 0.0) + 22.0
            penalidade["T:" + c["tronco"]] = \
                penalidade.get("T:" + c["tronco"], 0.0) + 22.0
            penalidade["P:" + c["pernas"]] = \
                penalidade.get("P:" + c["pernas"], 0.0) + 22.0
    caminho = melhor_global[1]
    frames = [(c["im"], c["desc"]) for c in caminho]
    stats = {
        "altura_base": base_h,
        "altura_min": min(c["h"] for c in caminho),
        "altura_max": max(c["h"] for c in caminho),
        "base_min": min(c["bb"][3] for c in caminho),
        "base_max": max(c["bb"][3] for c in caminho),
        "stance": [round(c["stance"], 3) for c in caminho],
        "salto_cx_max": round(max(
            abs(caminho[(i + 1) % total]["cx"] - caminho[i]["cx"])
            for i in range(total)), 2),
        "salto_cx_medio": round(sum(
            abs(caminho[(i + 1) % total]["cx"] - caminho[i]["cx"])
            for i in range(total)) / total, 2),
        "salto_tronco_max": round(max(
            abs(caminho[(i + 1) % total]["torso"] - caminho[i]["torso"])
            for i in range(total)), 2),
        "fontes_distintas": len({str(c["src"]) for c in caminho}),
        "troncos_distintos": len({c["tronco"] for c in caminho}),
    }
    return frames, stats


def main():
    clips = wr.parse_clips(wr.BACKUP_MAIN.read_text(errors="ignore"))
    old = json.loads(wr.MANIFEST_OLD.read_text())
    OUTDIR.mkdir(parents=True, exist_ok=True)
    manifest = {"personagens": {}}
    sheet_rows = []
    for quem, char, codes, prefix in wr.CHARS:
        rows = wr.pool(char, codes, prefix, clips)
        info = old["personagens"][char]
        base_h = json.loads((ROOT / "docs/walk-run-kof-2026-12-31"
                             / "manifest.json").read_text()
                            )["personagens"][char]["altura_base"]
        walk, st_w = build_cycle(char, rows, 24, ["ANDAR"],
                                 ["BLOQUEAR", "IDLE", "ANDAR"],
                                 wr.LEGS_B.get(char, []), base_h)
        run, st_r = build_cycle(char, rows, 18, ["CORRER"],
                                ["CORRER", "BLOQUEAR", "ANDAR"],
                                wr.LEGS_B.get(char, []), base_h)
        for (im, _d), slot in zip(walk, info["wc_slots"]):
            im.save(GFX / wr.frame_file(char, slot))
        for (im, _d), slot in zip(run, info["cr_slots"]):
            im.save(GFX / wr.frame_file(char, slot))
        manifest["personagens"][char] = {
            "quem": quem,
            "andar": [d for _i, d in walk],
            "correr": [d for _i, d in run],
            "wc_slots": info["wc_slots"],
            "cr_slots": info["cr_slots"],
            "stats_andar": st_w, "stats_correr": st_r,
        }
        sheet_rows.append((char, walk, run))
        print(char, "andar saltoCx max/med", st_w["salto_cx_max"],
              st_w["salto_cx_medio"], "h", st_w["altura_min"],
              st_w["altura_max"], "| correr", st_r["salto_cx_max"],
              st_r["salto_cx_medio"], "h", st_r["altura_min"],
              st_r["altura_max"])
    (OUTDIR / "manifest.json").write_text(
        json.dumps(manifest, indent=1, ensure_ascii=False))
    cols, cell = 24, 132
    sheet = Image.new("RGB", (cols * cell, len(sheet_rows) * 2 * 124),
                      (32, 32, 40))
    d = ImageDraw.Draw(sheet)
    for r, (char, walk, run) in enumerate(sheet_rows):
        for j, (im, _desc) in enumerate(walk):
            x, y = j * cell, r * 248
            sheet.paste(im, (x + 2, y + 16), im)
            d.text((x + 2, y + 2), f"{char} w{j + 1:02d}",
                   fill=(255, 255, 120))
        for j, (im, _desc) in enumerate(run):
            x, y = j * cell, r * 248 + 124
            sheet.paste(im, (x + 2, y + 16), im)
            d.text((x + 2, y + 2), f"{char} r{j + 1:02d}",
                   fill=(160, 220, 255))
    sheet.save(OUTDIR / "folha-walk-run-sem-tremida-3ds.png")
    for char, walk, run in sheet_rows:
        for name, seq, dur in (("andar", walk, 83), ("correr", run, 67)):
            frames = []
            for im, _desc in seq:
                bg = Image.new("RGB", (256, 208), (32, 32, 40))
                big = im.resize((256, 208), Image.NEAREST)
                bg.paste(big, (0, 0), big)
                frames.append(bg)
            frames[0].save(OUTDIR / f"{name}-{char}.gif",
                           save_all=True, append_images=frames[1:],
                           duration=dur, loop=0)
    print("folha+GIFs+manifest em", OUTDIR)


if __name__ == "__main__":
    main()
