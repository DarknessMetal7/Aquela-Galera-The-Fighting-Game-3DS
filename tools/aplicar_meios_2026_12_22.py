#!/usr/bin/env python3
"""0.163.0 aplica os meios de gerar_meios_2026_12_22.py
no source/main.c (manifest tools/meios_2026_12_22.json):
- genericos: insere 1 subquadro FR_MEIO_Gnn dividindo os
  ticks da linha A (total do clip identico; dx/dy/esc/incl
  e hurtbox interpolados A->B, hitbox zero dos dois lados);
- tick dos 6: troca so o token da linha var/meio por
  FR_MEIO_Tnn (ticks/caixas/transformacao identicos);
- enum FR_MEIO_* 256..281 + ClipQuadro.frame short +
  tabelas de equivalente sem atlas (turma/time).
Idempotente: se FR_MEIO_G00 ja existe, nao reaplica."""
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
P = BASE / "source/main.c"
src = P.read_text()
if "FR_MEIO_G00" in src:
    print("aplicar_meios: ja aplicado, nada a fazer")
    raise SystemExit
man = json.loads((BASE / "tools/meios_2026_12_22.json")
                 .read_text())
NAMES = ["darkness", "batuta", "nuscas", "piu", "mushi",
         "alex"]

# enum + struct
src = src.replace(
    " FR_VAR_D_GARRAS_BAIXANDO=255 };",
    " FR_VAR_D_GARRAS_BAIXANDO=255,\n"
    " /* 0.163.0 meios novos (warp de silhueta fonte\n"
    "  * unica, atlas meio_<lutador> gate solo/selecao;\n"
    "  * G = generico A->B, T = tick A->C por lutador) */\n"
    " FR_MEIO_G00=256,FR_MEIO_G01,FR_MEIO_G02,FR_MEIO_G03,\n"
    " FR_MEIO_G04,FR_MEIO_G05,FR_MEIO_G06,FR_MEIO_G07,\n"
    " FR_MEIO_G08,FR_MEIO_G09,FR_MEIO_G10,FR_MEIO_G11,\n"
    " FR_MEIO_G12,FR_MEIO_G13,\n"
    " FR_MEIO_T00=270,FR_MEIO_T01,FR_MEIO_T02,FR_MEIO_T03,\n"
    " FR_MEIO_T04,FR_MEIO_T05,FR_MEIO_T06,FR_MEIO_T07,\n"
    " FR_MEIO_T08,FR_MEIO_T09,FR_MEIO_T10,FR_MEIO_T11 };",
    1)
src = src.replace(
    "typedef struct { unsigned char frame,ticks; short dx,dy;",
    "typedef struct { short frame; /* 0.163.0 meios 256+ */\n"
    " unsigned char ticks; short dx,dy;", 1)

ROW = re.compile(
    r"CQ\((FR_\w+),(\d+),(-?\d+),(-?\d+),(\d+),(\d+),"
    r"(-?\d+),(\d+),(-?\d+),(-?\d+),(-?\d+),(-?\d+),"
    r"(-?\d+),(-?\d+),(-?\d+),(-?\d+)\)")


def fmt_row(tok, ticks, f):
    return ("CQ(%s,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,"
            "%d,%d,%d,%d)" % (tok, ticks, *f))


def editar_clip(src, cname, fn):
    m = re.search(r"(static const ClipQuadro " + cname +
                  r"\[)(\d+)(\]=\{)(.*?)(\};)", src, re.S)
    assert m, cname
    rows = [(r.group(1), int(r.group(2)),
             tuple(map(int, r.groups()[2:])))
            for r in ROW.finditer(m.group(4))]
    assert len(rows) == int(m.group(2)), cname
    rows2 = fn(rows)
    corpo = ",\n ".join(fmt_row(t, tk, f)
                         for t, tk, f in rows2)
    novo = (m.group(1) + str(len(rows2)) + m.group(3)
            + "\n " + corpo + m.group(5))
    src = src[:m.start()] + novo + src[m.end():]
    # tabela CLIPS: n acompanha
    base = cname[:-2]
    src, cnt = re.subn(
        r'(\{"[\w-]+",' + base + r"_Q,)\d+(,\d\})",
        r"\g<1>" + str(len(rows2)) + r"\g<2>", src, count=1)
    assert cnt == 1, base
    return src


# genericos: agrupar por clip (linha original)
por_clip = {}
for k, g in enumerate(man["genericos"]):
    por_clip.setdefault(g["clip"], []).append((k, g))
for cname, itens in por_clip.items():
    def fn(rows, itens=itens):
        out = []
        mapa = {g["linha"]: (k, g) for k, g in itens}
        for i, (tok, ticks, f) in enumerate(rows):
            if i in mapa:
                k, g = mapa[i]
                assert tok == g["de"], (cname, i, tok, g)
                prox = rows[(i + 1) % len(rows)]
                assert prox[0] == g["para"], (cname, i)
                assert ticks >= 2
                out.append((tok, ticks - 1, f))
                meio_f = tuple(
                    int(round((f[j] + prox[2][j]) / 2))
                    if j < 10 else 0 for j in range(14))
                out.append((f"FR_MEIO_G{k:02d}", 1, meio_f))
            else:
                out.append((tok, ticks, f))
        return out
    src = editar_clip(src, cname, fn)

# tick: troca de token
for nome in NAMES:
    por = {}
    for k, t in enumerate(man["tick"][nome]):
        por.setdefault(t["clip"], []).append((k, t))
    for cname, itens in por.items():
        def fn(rows, itens=itens):
            out = list(rows)
            for k, t in itens:
                i = t["linha"]
                assert out[i][0] == t["troca"], \
                    (cname, i, out[i][0], t)
                out[i] = (f"FR_MEIO_T{k:02d}", out[i][1],
                          out[i][2])
            return out
        src = editar_clip(src, cname, fn)

# tabelas de equivalente sem atlas meio
eq_g = ",".join(str(g["de_tok"])
                for g in man["genericos"])
linhas_eq = []
for nome in NAMES:
    linhas_eq.append(" {" + ",".join(
        str(t["troca_tok"]) for t in man["tick"][nome])
        + "}")
tabelas = (
    "/* 0.163.0 equivalente sem atlas meio (turma/time/\n"
    " * heap): generico volta pra pose A; tick volta pro\n"
    " * token var/meio que a linha tinha */\n"
    f"static const short MEIO_EQ_G[14]={{ {eq_g} }};\n"
    "static const short MEIO_EQ_T[6][12]={\n"
    + ",\n".join(linhas_eq) + "};\n")
src = src.replace(
    "static int imgAtlasOk(C2D_SpriteSheet sheet,int idx,int n){",
    tabelas +
    "static int imgAtlasOk(C2D_SpriteSheet sheet,int idx,int n){",
    1)
P.write_text(src)
print("aplicar_meios_2026_12_22: OK",
      len(man["genericos"]), "genericos,",
      sum(len(v) for v in man["tick"].values()), "tick")
