#!/usr/bin/env python3
"""Walk/run KOF refeito 3DS (2026-12-31, local, sem subir).

Substitui o wc/cr anterior (pernas espelhadas/espremidas, tronco
congelado, braços na guarda) por ciclo montado só com poses
inteiras já existentes no atlas 3DS:

- contato A: pose larga do clip ANDAR (perna da frente plantada,
  braço oposto à frente, tronco da própria pose);
- descida: poses ANDAR de abertura decrescente e corpo mais baixo;
- passagem: pose estreita ANDAR/IDLE (pés juntos, corpo alto);
- subida: poses de abertura crescente;
- contato oposto: pernas naturais de pose ENTRADA/DASH_TRAS/
  ESQUIVA/CORRER (outra perna à frente, ponta do pé para a
  frente, SEM espelhar nem espremer) com tronco/guarda de pose
  BLOQUEAR/IDLE/ANDAR transplantado na cintura (braços em guarda
  oposta, tronco diferente a cada quadro: nada congelado);
- correr: mesmo desenho com poses CORRER/DASH e tronco inclinado.

Os 24+18 quadros vão para os MESMOS slots extra já usados pelo
wc/cr (manifesto walk-cycle-2026-12-31), canvas 128x104: atlas e
heap idênticos, nenhum PNG novo. main.c não muda: clips andar
(30 tempos -> 24, contato 0/15, passagem 7-8/22-23) e correr
(18) já apontam para esses slots; ticks/dx/dy/esc/incl/smear/
hurt/hit, hitbox e 0,65x intactos. Escala uniforme por quadro
(sem espremer): altura-alvo por fase (contato H, descida H-4,
passagem H+2, subida H+1), base dos pés ancorada, cintura no
centro. Fontes lidas do backup pré-wc quando o slot já foi
regravado, então rodar de novo é idempotente.
Jhonatan fora: sem atlas próprio no 3DS, fora do jogável.
Uso: python3 3ds/tools/gerar_walk_run_kof_3ds_2026_12_31.py
"""
import io
import json
import pathlib
import re
import zipfile

from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parents[2]
GFX = ROOT / "3ds/gfx"
BACKUP_MAIN = ROOT / "3ds/tools/main.c.antes-walk-cycle-2026-12-31.bak"
BACKUP_ZIP = ROOT / "3ds/tools/backup-walk-cycle-2026-12-31.zip"
MANIFEST_OLD = ROOT / "docs/walk-cycle-2026-12-31-manifest.json"
OUTDIR = ROOT / "docs/walk-run-kof-2026-12-31"

CHARS = [
    (0, "darkness", ["XD"], "DARK"),
    (1, "batuta", ["XB"], "BATUTA"),
    (2, "nuscas", ["XN"], "NUSCAS"),
    (3, "piu", ["XP"], "PIU"),
    (4, "mushi", ["XMU", "XM"], "MUSHI"),
    (5, "alex", ["XA"], "ALEX"),
    (6, "sombra", ["XS"], None),
    (7, "jao", ["XJ"], "JAO"),
    (9, "rafael", ["XR"], "RAFAEL"),
    (10, "gil", ["XG"], "GIL"),
    (11, "pv", ["XPV"], "PV"),
]
BAD = ("SOCO", "CHUTE", "ESPECIAL", "SUPER", "MAX", "GARRA",
       "AGARRAO", "PRENSA", "PUNHO", "TELEPORTE", "SUMICO",
       "CAIR", "APANHAR", "TONTO", "VITORIA", "TAUNT", "CENA",
       "ROLAMENTO", "LEVANTAR", "HISTORIA", "BLOQUEAR_AGACH",
       "AGACHAR", "ESQUIVA")
# pernas do contato oposto escolhidas a olho nas folhas de
# auditoria (entrada/dash-tras/esquiva/correr, outra perna à
# frente); vazio = maior abertura ENTRADA do pool
LEGS_B = {
    "darkness": ["FR_XD8_20", "FR_XD6_08", "FR_XD5_05"],
    "batuta": ["FR_XB20_02", "FR_XB3_00", "FR_XB23_05"],
    "nuscas": ["FR_XN22_00", "FR_XN8_01", "FR_XN8_00"],
    "piu": ["FR_XP4_06", "FR_XP10_02", "FR_XP17_08"],
    "mushi": ["FR_XM3_12", "FR_XMU20_04", "FR_XMU16_00"],
    "alex": ["FR_XA10_02", "FR_XA22_00", "FR_XA11_00"],
    "sombra": ["FR_XS21_01", "FR_XS23_01", "FR_XS3_00"],
    "jao": ["FR_XJ10_02", "FR_XJ19_12", "FR_XJ10_12"],
    "rafael": ["FR_XR6_22", "FR_XR11_09", "FR_XR19_10"],
    "gil": ["FR_XG4_17", "FR_XG20_10", "FR_XG11_12"],
    "pv": ["FR_XPV9_02", "FR_XPV10_00", "FR_XPV18_17"],
}

EXCLUDE = {
    "piu": {"FR_XP4_04"},          # chute na passagem
    "alex": {"FR_XA15_15"},        # passagem curvada
    "darkness": {"FR_XD6_22", "FR_XD5_05", "FR_XD6_08",
                 "FR_XD11_11", "FR_XD23_11", "FR_XD4_18"},
    "sombra": {"FR_XS18_08"},      # mini-sombra nos pes
    "batuta": {"FR_XB5_20", "FR_XB19_12", "FR_XB19_11"},
    "rafael": {"FR_XR4_12", "FR_XR7_22", "FR_XR9_10", "FR_XR3_00"},
    "mushi": {"FR_XMU15_04"},
}

_z = zipfile.ZipFile(BACKUP_ZIP)
ORIG = {pathlib.Path(n).name: _z.read(n) for n in _z.namelist()}


def frame_file(char, frame):
    m = re.match(r"FR_X[A-Z]+?(\d+)_(\d+)$", frame)
    return f"extra_{char}{m.group(1)}_{m.group(2)}.png" if m else None


def load(char, frame):
    fn = frame_file(char, frame)
    if fn in ORIG:
        return Image.open(io.BytesIO(ORIG[fn])).convert("RGBA")
    p = GFX / fn
    return Image.open(p).convert("RGBA") if p.exists() else None


def parse_clips(text):
    clips, cur = {}, None
    for line in text.splitlines():
        m = re.match(r"static const ClipQuadro (\w+)\[\d+\]=", line)
        if m:
            cur = m.group(1)
            clips[cur] = []
        if cur:
            clips[cur] += re.findall(r"CQ\((\w+)", line)
            if line.rstrip().endswith("};"):
                cur = None
    return clips


def tem_efeito(im):
    """Chama/aura colorida na metade inferior (roxo/ciano/verde
    saturado e brilhante): pose de efeito, fora do ciclo."""
    import colorsys
    px = im.load()
    n = 0
    for y in range(im.height // 2, im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a < 40:
                continue
            h, sat, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            if sat > 0.55 and v > 0.55 and (0.44 < h < 0.53 or
                                            0.69 < h < 0.89):
                n += 1
    return n > 220


def metrics(im):
    a = im.split()[3]
    bb = a.getbbox()
    if not bb:
        return None
    x0, y0, x1, y1 = bb
    h = y1 - y0
    px = a.load()
    fy = int(y1 - 0.14 * h)
    xs = [x for y in range(fy, y1) for x in range(x0, x1)
          if px[x, y] > 40]
    span = (max(xs) - min(xs)) / h if xs else 0.0
    # stance: distancia entre clusters dos pes (metrica do teste)
    cols = sorted({x for y in range(y1 - max(3, int(h * 0.10)), y1)
                   for x in range(x0, x1) if px[x, y] > 40})
    cl, start, prev = [], None, None
    for x in cols:
        if start is None:
            start = prev = x
        elif x - prev > 3:
            cl.append((start, prev)); start = x
        prev = x
    if start is not None:
        cl.append((start, prev))
    cl = [c for c in cl if c[1] - c[0] >= 2]
    stance = ((cl[-1][0] + cl[-1][1]) - (cl[0][0] + cl[0][1])) / 2 / h \
        if len(cl) >= 2 else 0.0
    return {"h": h, "span": round(span, 3), "stance": round(stance, 3),
            "base": y1, "top": y0}


def pool(char, codes, prefix, clips):
    fam = {}
    for cn, frames in clips.items():
        for fr in frames:
            fam.setdefault(fr, set()).add(cn)
    rows = []
    for fr, cns in fam.items():
        if not any(re.match(rf"FR_{c}\d", fr) for c in codes):
            continue
        fams = set()
        for cn in cns:
            if prefix and not cn.startswith(f"CLIP_{prefix}_"):
                continue
            if prefix is None and not re.match(
                    r"CLIP_[A-Z_]+(_Q|_TICK_Q)$", cn):
                continue
            core = cn[5:]
            if prefix:
                core = core[len(prefix) + 1:]
            core = re.sub(r"(_TICK)?_Q$", "", core)
            if any(b in core for b in BAD):
                fams.add("__BAD__")
                continue
            fams.add(core)
        if not fams or "__BAD__" in fams:
            continue
        im = load(char, fr)
        if im is None:
            continue
        if tem_efeito(im) or fr in EXCLUDE.get(char, ()):
            continue
        m = metrics(im)
        if m and m["h"] >= 70:
            rows.append({"fr": fr, "fams": sorted(fams), **m})
    return rows


def pick(rows, fams, n, span_desc=True, h_min=78, exclude=(),
         key="span"):
    sel = [r for r in rows if any(f in r["fams"] for f in fams)
           and r["h"] >= h_min and r["fr"] not in exclude]
    sel.sort(key=lambda r: r[key], reverse=span_desc)
    # distintos por abertura (evita variantes quase iguais)
    out, seen = [], []
    for r in sel:
        if any(abs(r["span"] - s) < 0.015 and
               abs(r["h"] - hh) < 3 for s, hh in seen):
            continue
        out.append(r)
        seen.append((r["span"], r["h"]))
        if len(out) >= n:
            break
    return out


def waist_center(im, wy):
    px = im.split()[3].load()
    pts = [x for y in range(max(0, wy - 4), min(im.height, wy + 5))
           for x in range(im.width) if px[x, y] > 40]
    return sum(pts) / len(pts) if pts else im.width / 2


def maior_componente(im):
    """Mantem so o maior componente alfa (remove mao/efeito
    solto do transplante)."""
    a = im.split()[3]
    px = a.load()
    pts = {(x, y) for y in range(im.height) for x in range(im.width)
           if px[x, y] > 40}
    best = []
    while pts:
        seed = pts.pop()
        stack, comp = [seed], [seed]
        while stack:
            x, y = stack.pop()
            for nb in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1),
                       (x + 1, y + 1), (x - 1, y - 1),
                       (x + 1, y - 1), (x - 1, y + 1)):
                if nb in pts:
                    pts.remove(nb)
                    stack.append(nb)
                    comp.append(nb)
        if len(comp) > len(best):
            best = comp
    keep = set(best)
    out = im.copy()
    op = out.load()
    for y in range(im.height):
        for x in range(im.width):
            if op[x, y][3] > 40 and (x, y) not in keep:
                op[x, y] = (0, 0, 0, 0)
    return out


def transplant(legs_im, torso_im, waist_frac=0.52):
    """Pernas naturais da pose oposta + tronco/guarda de outra
    pose existente, alinhados na cintura. Sem espelhar/espremer."""
    lb = legs_im.split()[3].getbbox()
    tb = torso_im.split()[3].getbbox()
    wy_l = int(lb[1] + waist_frac * (lb[3] - lb[1]))
    wy_t = int(tb[1] + waist_frac * (tb[3] - tb[1]))
    dx = int(waist_center(legs_im, wy_l) -
             waist_center(torso_im, wy_t))
    dy = wy_l - wy_t
    out = Image.new("RGBA", legs_im.size, (0, 0, 0, 0))
    legs_layer = Image.new("RGBA", legs_im.size, (0, 0, 0, 0))
    legs_layer.alpha_composite(
        legs_im.crop((0, wy_l + 2, legs_im.width, legs_im.height)),
        (0, wy_l + 2))
    out.alpha_composite(maior_componente(legs_layer), (0, 0))
    torso_layer = Image.new("RGBA", torso_im.size, (0, 0, 0, 0))
    torso_layer.alpha_composite(
        torso_im.crop((0, 0, torso_im.width, wy_t + 4)), (0, 0))
    out.alpha_composite(maior_componente(torso_layer), (dx, dy))
    return out


def normalize(im, target_h, base_y=103):
    """Escala uniforme (nunca espreme), cintura no centro,
    base dos pés ancorada."""
    bb = im.split()[3].getbbox()
    h = bb[3] - bb[1]
    scale = target_h / h  # altura exata da fase, uniforme
    nw, nh = max(1, round(im.width * scale)), \
        max(1, round(im.height * scale))
    scaled = im.resize((nw, nh), Image.LANCZOS)
    sbb = scaled.split()[3].getbbox()
    wy = int(sbb[1] + 0.52 * (sbb[3] - sbb[1]))
    cx = waist_center(scaled, wy)
    canvas = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
    canvas.alpha_composite(scaled, (round(64 - cx),
                                    round(base_y - sbb[3])))
    px = canvas.load()
    for y in range(104):
        for x in range(128):
            if px[x, y][3] < 8:
                px[x, y] = (0, 0, 0, 0)
    return canvas


def phase_target(slot, total, base_h):
    """Altura-alvo: contato H, descida H-4, passagem H+2,
    subida H+1 (bob do quadril 2x por ciclo)."""
    half = total // 2
    p = (slot % half) / half  # 0 contato, .5 passagem, 1 contato
    import math
    bob = -2.0 * math.sin(math.pi * min(p * 2, 1.0)) if p < 0.5 \
        else 1.0 * math.sin(math.pi * (p - 0.5) * 2)
    if p == 0:
        bob = 0.0
    return base_h + bob


def build_cycle(char, rows, total, fam_a, fam_torso, legs_b_frames):
    """Retorna lista de (imagem, descricao) com total quadros."""
    half = total // 2
    a_desc = pick(rows, fam_a, half, span_desc=True, h_min=82,
                  key="stance")   # contato->pass
    a_asc = list(reversed(a_desc))                     # pass->contato
    # passagem: mais estreitas da familia A
    narrow = sorted([r for r in rows
                     if any(f in r["fams"] for f in fam_a + ["IDLE", "VIRAR", "POUSO"])
                     and r["h"] >= 84 and r["stance"] > 0.05],
                    key=lambda r: r["stance"])[:4]
    # troncos guarda (braços opostos/guarda), alturas variadas
    torsos = [r for r in pick(rows, fam_torso, 24, span_desc=True,
                              h_min=82) if r["span"] <= 0.85][:12]
    if not torsos:
        torsos = a_desc
    base_h = a_desc[0]["h"] if a_desc else 90
    base_h = max(86, min(94, base_h))

    def whole(row, slot):
        return normalize(load(char, row["fr"]),
                         phase_target(slot, total, base_h),
                         103 if total == 24 else 102)

    def composite(legs_frame, torso_row, slot):
        legs = load(char, legs_frame)
        torso = load(char, torso_row["fr"])
        return normalize(transplant(legs, torso),
                         phase_target(slot, total, base_h),
                         103 if total == 24 else 102)

    frames = []
    # metade A: contato A -> descida -> passagem (poses inteiras,
    # abertura decrescente; ultimo da metade = passagem estreita)
    seq_a = a_desc[:]
    while len(seq_a) < half:
        seq_a.append(seq_a[-1])
    if narrow:
        seq_a[-1] = narrow[0]
    for i, row in enumerate(seq_a[:half]):
        frames.append((whole(row, i), f"A {row['fr']}"))
    # metade B: subida (pernas opostas, abertura crescente) ->
    # contato oposto no fim da metade... na verdade contato
    # oposto abre a segunda metade do ciclo de 24 (slot 12):
    # slots half..half+half-1 = contatoB -> descidaB -> passagemB
    # e o retorno a contatoA fecha o loop. Para isso a primeira
    # metade acima ja foi contatoA->passagemA; subidaA fica nos
    # ultimos slots da metade A via abertura crescente apos a
    # passagem: reordena metade A como contato,descida,passagem
    # no meio, subida no fim.
    frames = []
    q = half // 2  # passagem no slot q da metade
    legs_cycle = [f for f in legs_b_frames
                  if load(char, f) and not tem_efeito(load(char, f))
                  and f not in EXCLUDE.get(char, ())]
    if not legs_cycle:
        legs_cycle = [r["fr"] for r in
                      pick(rows, ["ENTRADA", "DASH_TRAS", "CORRER"],
                           3, span_desc=True)]
    # metade A: contatoA -> descida -> passagem (inteiras,
    # abertura decrescente), subida ja com pernas opostas
    # (compostos, abertura crescente) ate o contato oposto
    down = seq_a[:q + 1]
    for i, row in enumerate(down):
        frames.append((whole(row, i), f"A {row['fr']}"))
    for i in range(q + 1, half):
        legs = legs_cycle[(half - i) % len(legs_cycle)]
        torso = torsos[i % len(torsos)]
        frames.append((composite(legs, torso, i),
                       f"B subida pernas {legs} tronco {torso['fr']}"))
    # metade B: contato oposto -> descida -> passagem (compostos
    # e pose estreita), subida com poses inteiras A crescentes
    half_b = []
    for i in range(half):
        if i < q:
            legs = legs_cycle[i % len(legs_cycle)]
            torso = torsos[(i + 3) % len(torsos)]
            half_b.append((composite(legs, torso, half + i),
                           f"B pernas {legs} tronco {torso['fr']}"))
        elif i == q:
            row = narrow[1] if len(narrow) > 1 else seq_a[-1]
            half_b.append((whole(row, half + i),
                           f"passagem {row['fr']}"))
        else:
            row = a_asc[min(i - q - 1, len(a_asc) - 1)]
            half_b.append((whole(row, half + i), f"A {row['fr']}"))
    frames += half_b
    return frames, base_h


def main():
    clips = parse_clips(BACKUP_MAIN.read_text(errors="ignore"))
    old = json.loads(MANIFEST_OLD.read_text())
    OUTDIR.mkdir(parents=True, exist_ok=True)
    manifest = {"personagens": {}}
    sheet_rows = []
    for quem, char, codes, prefix in CHARS:
        rows = pool(char, codes, prefix, clips)
        info = old["personagens"][char]
        walk, base_h = build_cycle(
            char, rows, 24, ["ANDAR"], ["BLOQUEAR", "IDLE", "ANDAR"],
            LEGS_B.get(char, []))
        run, _ = build_cycle(
            char, rows, 18, ["CORRER"],
            ["CORRER", "BLOQUEAR", "ANDAR"], LEGS_B.get(char, []))
        for (im, _desc), slot in zip(walk, info["wc_slots"]):
            im.save(GFX / frame_file(char, slot))
        for (im, _desc), slot in zip(run, info["cr_slots"]):
            im.save(GFX / frame_file(char, slot))
        manifest["personagens"][char] = {
            "quem": quem, "altura_base": base_h,
            "andar": [d for _i, d in walk],
            "correr": [d for _i, d in run],
            "wc_slots": info["wc_slots"],
            "cr_slots": info["cr_slots"],
        }
        sheet_rows.append((char, walk, run))
        print(char, "andar24+correr18 gravados, altura", base_h)
    (OUTDIR / "manifest.json").write_text(
        json.dumps(manifest, indent=1, ensure_ascii=False))
    # folha de prova: andar 24 + correr 18 por lutador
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
    sheet.save(OUTDIR / "folha-walk-run-3ds.png")
    # GIFs andar/correr (quadros do jogo, nao captura)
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
    print("folha+GIFs em", OUTDIR)


if __name__ == "__main__":
    main()
