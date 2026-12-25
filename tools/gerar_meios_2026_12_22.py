#!/usr/bin/env python3
"""0.163.0 MEIOS NOVOS (Guigo 2026-12-22 19:39-19:43:
animacoes pulam pose a pose, faltam quadros do meio,
fluidez/suavidade em cada sprite, bastante quadros).

Intermediarios DISTINTOS reais entre poses consecutivas,
por WARP DE SILHUETA fonte unica (sem crossfade fantasma,
sem repetir pose): a pose A e deformada faixa a faixa
(linhas deslocam em x rumo ao centroide da faixa de B;
colunas deslocam em y rumo ao centroide da coluna de B),
metade do caminho, alfa binarizado no fim (corpo opaco,
um so). NAO e desenho a mao nem igual ao video: e
intermediario derivado declarado, visual aprovado intacto
(poses-base nao sao tocadas; arquivo novo).

Selecao MEDIDA (salto = 1-IoU da silhueta alinhada
centro/pes, altura normalizada 168):
- GENERICOS (novos 7-11 usam direto; principais na base;
  Sombra forma padrao pelo equivalente): piores transicoes
  dos clips amostrados por progresso/ciclo/fase (inserir
  dividindo ticks preserva total/frame data), sem hitbox
  nos dois lados (snap startup->ativo intacto).
- TICK dos 6 principais: piores linhas var/meio entre A e
  C viram o meio A->C (troca so o token da linha: ticks,
  hurt/hit, dx/dy/esc/incl identicos; pose-base nao some).

Saida: gfx/meio_<lutador>.t3s + gfx/meio_<lutador>_NN.png
(atlas proprio, carregado so no par solo/selecao igual ao
var; turma/time nao carregam e caem no equivalente) e
tools/meios_2026_12_22.json (selecao + salto antes/depois).
"""
import json
import re
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
FONTE = BASE / "tools/main-antes-v163-meios-dificuldade-cards.c.bak"
if not FONTE.exists():
    FONTE = BASE / "source/main.c"
SRC = FONTE.read_text()

NAMES = ["darkness", "batuta", "nuscas", "piu", "mushi",
         "alex", "sombra", "joao", "jonathan", "rafael",
         "gil", "pv"]
ASSIN = {0: (60, 60), 1: (72, 60), 2: (84, 60),
         3: (108, 60), 4: (120, 60), 5: (96, 56)}
# equivalente forma-padrao do Sombra (sombraFrameDoEstado)
SD_EQ = {0: 132, 1: 133, 2: 133, 3: 136, 4: 137, 5: 169,
         6: 132, 7: 139, 8: 140, 9: 138, 10: 170, 11: 142,
         12: 143, 13: 144, 14: 135, 15: 157, 16: 135,
         17: 157, 18: 135, 19: 157, 20: 145, 21: 146,
         22: 154, 23: 153, 24: 147, 25: 150, 26: 152,
         27: 135, 28: 134, 30: 132, 31: 133, 32: 137,
         33: 136, 34: 140, 35: 141, 36: 142, 37: 157,
         38: 157, 39: 157, 40: 145, 41: 154, 42: 153,
         43: 148, 44: 134, 45: 157, 46: 132, 47: 138,
         48: 135, 49: 135, 50: 135, 51: 143, 52: 178,
         53: 154, 54: 148, 55: 151, 56: 153, 57: 135,
         58: 134, 59: 156, 159: 170, 160: 173, 161: 174,
         162: 175, 163: 176, 164: 171, 165: 172,
         166: 178, 167: 147, 168: 151}

# ---- parse FR + clips ----
fr = {}
m = re.search(r"enum \{ FR_IDLE=0,(.*?)\};", SRC, re.S)
body = re.sub(r"/\*.*?\*/", "", "FR_IDLE=0," + m.group(1),
              flags=re.S)
val = -1
for part in body.split(","):
    part = part.strip()
    if not part:
        continue
    if "=" in part:
        name, v = part.split("=")
        val = int(v)
    else:
        name = part
        val += 1
    fr[name.strip()] = val
fr_nome = {v: k for k, v in fr.items()}

clips = {}
for m in re.finditer(
        r"static const ClipQuadro (CLIP_\w+)\[(\d+)\]=\{(.*?)\};",
        SRC, re.S):
    name, n, corpo = m.groups()
    rows = re.findall(
        r"CQ\((FR_\w+),(\d+),(-?\d+),(-?\d+),(\d+),(\d+),"
        r"(-?\d+),(\d+),(-?\d+),(-?\d+),(-?\d+),(-?\d+),"
        r"(-?\d+),(-?\d+),(-?\d+),(-?\d+)\)", corpo)
    assert len(rows) == int(n), (name, n, len(rows))
    clips[name] = [(fr[r[0]], int(r[1]), r[0],
                    tuple(map(int, r[2:]))) for r in rows]
loop = {}
for m in re.finditer(r'\{"([\w-]+)",(CLIP_\w+)_Q,(\d+),(\d)\}',
                     SRC):
    loop[m.group(2) + "_Q"] = int(m.group(4))


def png(quem, token):
    nome = NAMES[quem]
    if quem == 6:
        p = GFX / f"sombra_f{token}.png"
        return p if p.exists() else None
    if quem < 6 and token >= 195:
        k = token - 195
        idx = k if quem == 0 else (k if k < 44 else k - 6)
        p = GFX / f"{nome}_var{idx:02d}.png"
        return p if p.exists() else None
    if quem < 6 and 60 <= token < 132:
        base, fb = ASSIN[quem]
        if base <= token < base + 12:
            return GFX / f"{nome}_f{fb + token - base}.png"
        return None
    p = GFX / f"{nome}_f{token}.png"
    return p if p.exists() else None


_cache = {}


def sil_img(img):
    w, h = img.size
    nw = max(1, round(w * 168 / h))
    im2 = img.resize((nw, 168), Image.LANCZOS)
    canvas = np.zeros((168, 340), bool)
    a = np.asarray(im2)[..., 3] > 100
    x0 = (340 - nw) // 2
    if x0 < 0:
        canvas[:, :] = a[:, -x0:-x0 + 340]
    else:
        canvas[:, x0:x0 + nw] = a
    return canvas


def sil(quem, token):
    key = (quem, token)
    if key not in _cache:
        p = png(quem, token)
        _cache[key] = (sil_img(Image.open(p).convert("RGBA"))
                       if p and p.exists() else None)
    return _cache[key]


def salto_sil(a, b):
    if a is None or b is None:
        return None
    u = (a | b).sum()
    return float(1 - (a & b).sum() / u) if u else 0.0


def salto(quem, t1, t2):
    return salto_sil(sil(quem, t1), sil(quem, t2))


def tem_hit(row):
    return any(row[3][10:14])


# ---- selecao generica ----
GENERICO_OK = {
    "CLIP_IDLE_Q", "CLIP_ANDAR_Q", "CLIP_CORRER_Q",
    "CLIP_APANHAR_Q", "CLIP_BLOQUEAR_Q",
    "CLIP_APANHAR_AGACHADO_Q", "CLIP_BLOQUEAR_AGACHADO_Q",
    "CLIP_TONTO_Q", "CLIP_ENTRADA_Q", "CLIP_TAUNT_Q",
    "CLIP_VITORIA_Q", "CLIP_ESQUIVA_Q", "CLIP_DASH_TRAS_Q",
    "CLIP_SKID_Q", "CLIP_ROLAMENTO_Q", "CLIP_REC_AEREA_Q",
    "CLIP_MAX_Q", "CLIP_APANHAR_AEREO_Q",
    "CLIP_APANHAR_TICK_Q", "CLIP_APANHAR_AGACH_TICK_Q",
    "CLIP_APANHAR_AEREO_TICK_Q", "CLIP_BLOQUEAR_TICK_Q",
    "CLIP_BLOQUEAR_AGACH_TICK_Q", "CLIP_CAIR_CHAO_Q",
    "CLIP_CAIR_KO_Q",
}
ESTILOS = [0, 1, 2, 3, 4, 5, 7, 8, 9, 10, 11]
cand = []
for cname in sorted(GENERICO_OK):
    rows = clips[cname]
    n = len(rows)
    rng = range(n) if loop.get(cname) else range(n - 1)
    for i in rng:
        a, b = rows[i], rows[(i + 1) % n]
        if a[0] == b[0] or a[1] < 2:
            continue
        if tem_hit(a) or tem_hit(b):
            continue
        js = [salto(q, a[0], b[0]) for q in ESTILOS]
        js = [j for j in js if j is not None]
        if len(js) < 8:
            continue
        cand.append((float(np.mean(js)), cname, i,
                     a[2], b[2], a[0], b[0]))
cand.sort(reverse=True)
genericos, por_clip, usados = [], {}, []
for score, cname, i, na, nb, ta, tb in cand:
    if score < 0.30 or len(genericos) >= 14:
        break
    if por_clip.get(cname, 0) >= 2:
        continue
    if any(c == cname and abs(i - j) <= 1 for c, j in usados):
        continue
    por_clip[cname] = por_clip.get(cname, 0) + 1
    usados.append((cname, i))
    genericos.append({"clip": cname, "linha": i,
                      "de": na, "para": nb,
                      "de_tok": ta, "para_tok": tb,
                      "salto_medio": round(score, 3)})

# ---- selecao tick dos 6 principais ----
PREFIX = {0: "CLIP_DARK_", 1: "CLIP_BATUTA_",
          2: "CLIP_NUSCAS_", 3: "CLIP_PIU_",
          4: "CLIP_MUSHI_", 5: "CLIP_ALEX_"}
tick_sel = {}
for quem in range(6):
    mine = [c for c in clips if c.startswith(PREFIX[quem])]
    if quem == 0:
        mine += [c for c in clips if c.startswith(
            ("CLIP_GARRA", "CLIP_TREVA", "CLIP_TELEPORTE",
             "CLIP_PASSO", "CLIP_SUPER"))]
    candq = []
    for cname in mine:
        rows = clips[cname]
        n = len(rows)
        for i in range(1, n - 1):
            a, b, c = rows[i - 1], rows[i], rows[i + 1]
            if not (b[0] >= 195 or "MEIO" in b[2]):
                continue
            if a[0] == c[0] or tem_hit(a) or tem_hit(b) \
                    or tem_hit(c):
                continue
            jab = salto(quem, a[0], b[0])
            jbc = salto(quem, b[0], c[0])
            if jab is None or jbc is None:
                continue
            score = max(jab, jbc)
            if score >= 0.35:
                candq.append((score, cname, i, a[2], b[2],
                              c[2], a[0], b[0], c[0],
                              jab, jbc))
    candq.sort(reverse=True)
    sel, pc, us = [], {}, []
    for (score, cname, i, na, nb, nc, ta, tb, tc,
         jab, jbc) in candq:
        if len(sel) >= 12:
            break
        if pc.get(cname, 0) >= 2:
            continue
        if any(c == cname and abs(i - j) <= 2 for c, j in us):
            continue
        pc[cname] = pc.get(cname, 0) + 1
        us.append((cname, i))
        sel.append({"clip": cname, "linha": i, "de": na,
                    "troca": nb, "para": nc, "de_tok": ta,
                    "troca_tok": tb, "para_tok": tc,
                    "salto_antes": [round(jab, 3),
                                    round(jbc, 3)]})
    tick_sel[NAMES[quem]] = sel

# ---- warp de silhueta fonte unica ----
def alinhar(img, W, H):
    """centro/pes no canvas W x H, altura normalizada H."""
    w, h = img.size
    nw = max(1, round(w * H / h))
    im2 = img.resize((nw, H), Image.LANCZOS)
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    canvas.alpha_composite(im2, ((W - nw) // 2, 0))
    return canvas


def centroides_linha(alfa, faixas=14):
    H = alfa.shape[0]
    out = []
    for f in range(faixas):
        y0, y1 = f * H // faixas, (f + 1) * H // faixas
        _, xs = np.where(alfa[y0:y1])
        out.append(xs.mean() if len(xs) else np.nan)
    out = np.array(out, float)
    ok = ~np.isnan(out)
    if ok.sum() >= 2:
        out[~ok] = np.interp(np.where(~ok)[0],
                             np.where(ok)[0], out[ok])
    elif ok.sum() == 1:
        out[:] = out[ok][0]
    else:
        out[:] = alfa.shape[1] / 2
    return out


def centroides_coluna(alfa, faixas=14):
    W = alfa.shape[1]
    out = []
    for f in range(faixas):
        x0, x1 = f * W // faixas, (f + 1) * W // faixas
        ys, _ = np.where(alfa[:, x0:x1])
        out.append(ys.mean() if len(ys) else np.nan)
    out = np.array(out, float)
    ok = ~np.isnan(out)
    if ok.sum() >= 2:
        out[~ok] = np.interp(np.where(~ok)[0],
                             np.where(ok)[0], out[ok])
    elif ok.sum() == 1:
        out[:] = out[ok][0]
    else:
        out[:] = alfa.shape[0] / 2
    return out


def meio_img(img_a, img_b, altura):
    wa = round(img_a.width * altura / img_a.height)
    wb = round(img_b.width * altura / img_b.height)
    W = min(300, max(wa, wb) + 28)
    H = altura
    ca = alinhar(img_a, W, H)
    cb = alinhar(img_b, W, H)
    alfa_a = np.asarray(ca)[..., 3] > 100
    alfa_b = np.asarray(cb)[..., 3] > 100
    cap = max(10.0, W * 0.22)
    # linhas: x rumo a B (metade)
    diff = np.clip(centroides_linha(alfa_b)
                   - centroides_linha(alfa_a), -cap, cap)
    diff = ndimage.gaussian_filter1d(diff, 0.9,
                                     mode="nearest")
    linhas = np.interp(np.arange(H),
                       (np.arange(len(diff)) + 0.5) * H
                       / len(diff), diff) * 0.5
    arr = np.asarray(ca).astype(float)
    tmp = np.zeros_like(arr)
    xs = np.arange(W)
    for y in range(H):
        for c in range(4):
            tmp[y, :, c] = np.interp(xs, xs + linhas[y],
                                     arr[y, :, c],
                                     left=0, right=0)
    # colunas: y rumo a B (metade), sobre o resultado
    alfa_t = tmp[..., 3] > 100
    diffy = np.clip(centroides_coluna(alfa_b)
                    - centroides_coluna(alfa_t),
                    -H * 0.30, H * 0.30)
    diffy = ndimage.gaussian_filter1d(diffy, 0.9,
                                      mode="nearest")
    colunas = np.interp(np.arange(W),
                        (np.arange(len(diffy)) + 0.5) * W
                        / len(diffy), diffy) * 0.5
    out = np.zeros_like(tmp)
    ys = np.arange(H)
    for x in range(W):
        for c in range(4):
            out[:, x, c] = np.interp(ys, ys + colunas[x],
                                     tmp[:, x, c],
                                     left=0, right=0)
    img = np.clip(out, 0, 255).astype(np.uint8)
    # corpo opaco: sem fantasma translucido
    img[..., 3] = np.where(img[..., 3] > 110, 255, 0)
    img[img[..., 3] == 0] = 0
    res = Image.fromarray(img, "RGBA")
    # o warp comprime a largura (faixas puxam pra dentro):
    # devolve a largura media das duas poses, altura e
    # pes intactos -- magrinho, nao espremido
    def bbox_w(im):
        a = np.asarray(im)[..., 3] > 100
        _, xs = np.where(a)
        return (xs.max() - xs.min() + 1) if len(xs) else im.width
    alvo = int(round((bbox_w(ca) + bbox_w(cb)) / 2))
    bb = res.getbbox()
    if bb and alvo > 0:
        corte = res.crop(bb)
        if abs(corte.width - alvo) > 2:
            corte = corte.resize((alvo, corte.height),
                                 Image.LANCZOS)
            W2 = max(W, alvo + 16)
            novo = Image.new("RGBA", (W2, H), (0, 0, 0, 0))
            novo.alpha_composite(
                corte, ((W2 - alvo) // 2, bb[1]))
            res = novo
    return res


ALTURA = {**{q: 120 for q in range(6)}, 6: 168,
          **{q: 74 for q in range(7, 12)}}
manifest = {"genericos": genericos, "tick": tick_sel,
            "medidas": {}}

for quem in range(12):
    nome = NAMES[quem]
    arquivos = []
    medidas = []
    pares = []
    for g in genericos:
        if quem == 6:
            ta = SD_EQ.get(g["de_tok"], 132)
            tb = SD_EQ.get(g["para_tok"], 132)
        else:
            ta, tb = g["de_tok"], g["para_tok"]
        pares.append((ta, tb, "generico"))
    if quem < 6:
        for t in tick_sel[nome]:
            pares.append((t["de_tok"], t["para_tok"], "tick"))
    for k, (ta, tb, tipo) in enumerate(pares):
        pa, pb = png(quem, ta), png(quem, tb)
        assert pa and pa.exists() and pb and pb.exists(), \
            (nome, k, ta, tb, pa, pb)
        img = meio_img(Image.open(pa).convert("RGBA"),
                       Image.open(pb).convert("RGBA"),
                       ALTURA[quem])
        arq = f"meio_{nome}_{k:02d}.png"
        img.save(GFX / arq)
        arquivos.append(arq)
        sm = sil_img(img)
        medidas.append({
            "k": k, "tipo": tipo, "de_tok": ta,
            "para_tok": tb,
            "salto_antes": round(salto(quem, ta, tb), 3),
            "salto_depois": [round(salto_sil(
                sil(quem, ta), sm), 3),
                round(salto_sil(sm, sil(quem, tb)), 3)],
            "tam": list(img.size),
            "alfa_medio": round(float(
                np.asarray(img)[..., 3][
                    np.asarray(img)[..., 3] > 10].mean()), 1),
        })
    (GFX / f"meio_{nome}.t3s").write_text(
        "--atlas -f rgba5551 -z auto\n"
        + "\n".join(arquivos) + "\n")
    manifest["medidas"][nome] = medidas
    antes = [x["salto_antes"] for x in medidas]
    depois = [max(x["salto_depois"]) for x in medidas]
    print(f"{nome}: {len(arquivos)} meios, salto medio "
          f"{np.mean(antes):.3f} -> pior lado medio "
          f"{np.mean(depois):.3f}, max {max(antes):.3f} -> "
          f"{max(depois):.3f}")

(BASE / "tools/meios_2026_12_22.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=1))
print("genericos:", len(genericos))
for g in genericos:
    print(" ", g["clip"], g["linha"], g["de"], "->",
          g["para"], g["salto_medio"])
for nome, sel in tick_sel.items():
    print(nome, "tick:", len(sel))
print("gerar_meios_2026_12_22: OK")
