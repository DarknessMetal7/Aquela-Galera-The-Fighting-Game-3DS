#!/usr/bin/env python3
"""0.170.0 correr do Alex 7->9 + bloq-troca sem hash repetido.

Confere: versao, auditoria dos 39 clips tick do Alex
(901 slots/ticks, nenhuma repeticao consecutiva de token
nem de hash incl. fechamento dos loops -- antes era 1 de
hash no bloq-troca), correr 18 slots/18 ticks com 9
distintas token/hash, bloq-troca 7 slots com 6 distintas
de token (segue) / 6 de hash (antes 5), linhas trocadas com FR_MEIO_A00/
A01/A02 e demais campos identicos ao backup pre-v170
(ticks/hurt/hit/dx/dy/esc/incl intactos, andar/pular e
demais clips intactos), PNGs novos no alex.t3s (indices
34/35/36; meio_alex cheio, segue 26) e no gfx.zip,
imgLut/spriteT com teto 290, rota quem==5 pro atlas alex
com fallback pra pose repetida sem atlas, guarda da
Sombra sem ler MEIO_EQ_T fora da tabela, ATLAS_N1[5]=37,
atlas alex segue 1024x1024 no maxrects e skyline 887
(heap sem aumento nos dois modelos), salto medio do correr menor, log persistente e
narrador presentes. Host, nao prova aparelho/CI.
"""
import hashlib, re, statistics, zipfile
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parent.parent
SRC = (BASE / "source/main.c").read_text()
BAK = (BASE / "tools/main-antes-v170-correr-alex-2026-12-23.c.bak").read_text()
ok = tot = 0

def chk(cond, nome):
    global ok, tot
    tot += 1
    if cond:
        ok += 1
    else:
        print("FALHA:", nome)

chk('#define VERSAO_JOGO "0.173.0"' in SRC, "versao 0.173.0")  # bump v173 Sombra
chk("0.170.0 LOCAL" in (BASE / "README.md").read_text(),
    "README topo 0.170.0")
chk("FR_MEIO_A00=288,FR_MEIO_A01,FR_MEIO_A02" in SRC,
    "enum meios Alex")
chk("frame>301)frame=301" in SRC, "imgLut teto 301")  # v173 Sombra
chk("pose>301)return" in SRC, "spriteT teto 301")  # v173 Sombra
chk("if(quem==5&&k>=32&&k<=34)" in SRC, "rota meios Alex quem==5 k32-34")  # v171 teto
chk("imgAtlasOk(sheets[5],k+2,37)" in SRC,
    "meios Alex nos indices 34/35/36 do alex")
chk("return imgLut(quem,k==32?230:k==33?8:56)" in SRC,
    "fallback sem atlas alex")
chk("return imgLut(quem,k==40?222:k==41?33:k==37?222:k==34?56:" in SRC,
    "fallback A02 pros outros quem")
chk("{18,35,20,21,22,37}" in SRC, "ATLAS_N1 Alex 37")
chk("pose==290?56:(pose%2==0)?230:8" in SRC,  # v173 Sombra explicito antes
    "Sombra normaliza meios 282+ sem sair da tabela")
chk("else if(pose>=270)" in SRC, "MEIO_EQ_T so 270-281")
chk('"sdmc:/aquela-galera.log"' in
    (BASE / "source/log_jogo.c").read_text(), "log persistente sdmc")
chk("combinação de %d golpes" in SRC, "narrador combinacao presente")

def clips_alex(src):
    out = {}
    for m in re.finditer(
            r"static const ClipQuadro (CLIP_ALEX_\w+)\[(\d+)\]=\{(.*?)\};",
            src, re.S):
        rows = re.findall(r"CQ\((FR_\w+),([\d,-]+)\)", m.group(3))
        assert len(rows) == int(m.group(2)), m.group(1)
        out[m.group(1)] = rows
    return out

loop = {}
for m in re.finditer(r'\{"([\w-]+)",(CLIP_ALEX_\w+)_Q,(\d+),(\d)\}', SRC):
    loop[m.group(2) + "_Q"] = int(m.group(4))

# token -> arquivo do Alex (quem==5), seguindo o imgLut:
# base fNN, AD f56-67, transicoes f159-168, var (k>=50
# desloca -6), meio generico/tick meio_alex, meios novos
# no atlas alex; especiais 56-59 e D_PULAR pelo equivalente real
def arquivo(tok, enum):
    v = enum[tok]
    if v <= 55:
        return "alex_f%02d.png" % v
    if v == 56:
        return "alex_f160.png"
    if v == 57:
        return "alex_f44.png"
    if v == 58:
        return "alex_f45.png"
    if v == 59:
        return "alex_f40.png"
    if 96 <= v <= 107:
        return "alex_f%02d.png" % (56 + v - 96)
    if 159 <= v <= 168:
        return "alex_f%d.png" % v
    if 179 <= v <= 194:  # DARK6_EQ (so Darkness tem o atlas)
        eq = [69, 64, 68, 63, 71, 66, 25, 167,
              71, 9, 23, 22, 11, 59, 43, 26][v - 179]
        return arquivo({x: k for k, x in enum.items()}[eq], enum)
    if 195 <= v <= 255:
        k = v - 195
        return "alex_var%02d.png" % (k - 6 if k >= 50 else k)
    if 256 <= v <= 281:
        return "meio_alex_%02d.png" % (v - 256)
    if 288 <= v <= 290:
        return "meio_alex_%02d.png" % (26 + v - 288)
    return None

def enum_de(src):
    start = src.find("enum { FR_IDLE")
    block = re.sub(r"/\*.*?\*/", "", src[start:src.find("};", start)],
                   flags=re.S)
    enum, val = {}, -1
    for part in block[block.find("{") + 1:].split(","):
        part = part.strip()
        if not part:
            continue
        if "=" in part:
            name, v = part.split("=")
            val = int(v)
        else:
            name, val = part, val + 1
        enum[name.strip()] = val
    return enum

ENUM, ENUM_BAK = enum_de(SRC), enum_de(BAK)
_hash = {}
def hash_tok(tok, enum):
    arq = arquivo(tok, enum)
    assert arq and (BASE / "gfx" / arq).exists(), (tok, arq)
    if arq not in _hash:
        _hash[arq] = hashlib.md5(
            (BASE / "gfx" / arq).read_bytes()).hexdigest()
    return _hash[arq]

def repeticoes(clips, enum):
    rep_tok = rep_hash = 0
    for nome, rows in clips.items():
        toks = [r[0] for r in rows]
        rng = range(len(toks)) if loop.get(nome) \
            else range(len(toks) - 1)
        rep_tok += sum(1 for i in rng
                       if toks[i] == toks[(i + 1) % len(toks)])
        rep_hash += sum(
            1 for i in rng
            if hash_tok(toks[i], enum) ==
            hash_tok(toks[(i + 1) % len(toks)], enum))
    return rep_tok, rep_hash

novo_c, velho_c = clips_alex(SRC), clips_alex(BAK)
chk(len(novo_c) == 39, "39 clips tick do Alex")
chk(sum(len(v) for v in novo_c.values()) == 901, "901 slots")
chk(sum(int(r[1].split(",")[0]) for v in novo_c.values()
        for r in v) == 901, "901 ticks")
chk(repeticoes(velho_c, ENUM_BAK) == (0, 1),
    "antes: 0 repeticao token, 1 de hash (bloq-troca)")
chk(repeticoes(novo_c, ENUM) == (0, 0),
    "depois: sem repeticao consecutiva token/hash")
for nome in novo_c:
    chk([r[1] for r in novo_c[nome]] ==
        [r[1] for r in velho_c[nome]],
        nome + " ticks/hurt/hit/dx/dy/esc/incl intactos")
    if nome not in ("CLIP_ALEX_CORRER_TICK_Q",
                    "CLIP_ALEX_BLOQ_TROCA_TICK_Q"):
        chk([r[0] for r in novo_c[nome]] ==
            [r[0] for r in velho_c[nome]], nome + " poses intactas")

correr, correr_v = (novo_c["CLIP_ALEX_CORRER_TICK_Q"],
                    velho_c["CLIP_ALEX_CORRER_TICK_Q"])
chk(len(correr) == 18, "correr 18 slots")
chk(all(int(r[1].split(",")[0]) == 1 for r in correr), "18 ticks de 1")
chk(len({r[0] for r in correr}) == 9, "correr 9 distintas token")
chk(len({r[0] for r in correr_v}) == 7, "correr antes 7 distintas")
chk(len({hash_tok(r[0], ENUM) for r in correr}) == 9,
    "correr 9 hashes distintos")
chk([correr[i][0] for i in (5, 6, 14, 15)] ==
    ["FR_MEIO_A00", "FR_MEIO_A01"] * 2, "meios nas linhas 5/6 x2")
chk(all(correr[i][0] == correr_v[i][0] for i in range(18)
        if i not in (5, 6, 14, 15)), "correr demais poses intactas")

bloq, bloq_v = (novo_c["CLIP_ALEX_BLOQ_TROCA_TICK_Q"],
                velho_c["CLIP_ALEX_BLOQ_TROCA_TICK_Q"])
chk(len(bloq) == 7, "bloq-troca 7 slots")
chk(len({r[0] for r in bloq}) == 6 and
    len({r[0] for r in bloq_v}) == 6, "bloq token segue 6 distintas")
chk(len({hash_tok(r[0], ENUM) for r in bloq}) == 6 and
    len({hash_tok(r[0], ENUM_BAK) for r in bloq_v}) == 5,
    "bloq hash 5->6 distintas")
chk(bloq[3][0] == "FR_MEIO_A02" and
    all(bloq[i][0] == bloq_v[i][0] for i in range(7) if i != 3),
    "bloq so o slot 3 muda")

andar = novo_c["CLIP_ALEX_ANDAR_TICK_Q"]
chk(len(andar) == 30 and len({r[0] for r in andar}) == 12 and
    len({hash_tok(r[0], ENUM) for r in andar}) == 12,
    "andar segue 12 distintas token/hash em 30")
pular = novo_c["CLIP_ALEX_PULAR_TICK_Q"]
chk(len(pular) == 26 and len({r[0] for r in pular}) == 13 and
    len({hash_tok(r[0], ENUM) for r in pular}) == 12,
    "pular segue 13 token/12 hash em 26")

t3s = (BASE / "gfx/alex.t3s").read_text().splitlines()
chk("rgba5551" in t3s[0], "alex rgba5551")
chk(t3s[-3:] == ["meio_alex_26.png", "meio_alex_27.png",
                  "meio_alex_28.png"], "alex com meios no fim")
chk(len(t3s) == 38, "alex 37 frames")
meio_t3s = (BASE / "gfx/meio_alex.t3s").read_text().splitlines()
chk(len(meio_t3s) == 27, "meio_alex segue 26 frames (cheio)")
for arq in ("meio_alex_26.png", "meio_alex_27.png", "meio_alex_28.png"):
    p = BASE / "gfx" / arq
    chk(p.exists() and Image.open(p).height == 120, arq + " altura 120")
z = zipfile.ZipFile(BASE / "gfx.zip")
zn = set(z.namelist())
chk(all("gfx/meio_alex_%d.png" % i in zn for i in (26, 27, 28)),
    "gfx.zip com os meios novos")
chk(z.read("gfx/alex.t3s").decode().splitlines()[-3:] ==
    ["meio_alex_26.png", "meio_alex_27.png", "meio_alex_28.png"],
    "gfx.zip com alex.t3s atualizado")
chk(len(zn) == 1612, "gfx.zip 1612 entradas")  # v173 +4 meios Sombra

def cabe(rects, W, H, chave):
    livres = [(0, 0, W, H)]
    for w, h in sorted(rects, key=chave):
        melhor = None
        for x, y, fw, fh in livres:
            if w <= fw and h <= fh:
                nota = (min(fw - w, fh - h), max(fw - w, fh - h))
                if melhor is None or nota < melhor[0]:
                    melhor = (nota, x, y)
        if melhor is None:
            return False
        _, x, y = melhor
        novos = []
        for fx, fy, fw, fh in livres:
            if x >= fx + fw or x + w <= fx or y >= fy + fh or y + h <= fy:
                novos.append((fx, fy, fw, fh)); continue
            if x > fx: novos.append((fx, fy, x - fx, fh))
            if x + w < fx + fw: novos.append((x + w, fy, fx + fw - (x + w), fh))
            if y > fy: novos.append((fx, fy, fw, y - fy))
            if y + h < fy + fh: novos.append((fx, y + h, fw, fy + fh - (y + h)))
        livres = [a for a in novos if not any(
            b is not a and a[0] >= b[0] and a[1] >= b[1] and
            a[0] + a[2] <= b[0] + b[2] and a[1] + a[3] <= b[1] + b[3]
            for b in novos)]
    return True

def skyline(rects):
    prateleiras = []
    for w, h in sorted(rects, key=lambda t: -t[1]):
        for i, (uso, alt) in enumerate(prateleiras):
            if uso + w + 1 <= 1024:
                prateleiras[i] = (uso + w + 1, alt)
                break
        else:
            prateleiras.append((w + 1, h + 1))
    return sum(a for _, a in prateleiras)

chaves = (lambda r: -r[1], lambda r: -r[0], lambda r: -(r[0] * r[1]))
rects = [Image.open(BASE / "gfx" / a).size for a in t3s[1:]]
rects_antes = rects[:-3]
chk(any(cabe(rects, 1024, 1024, k) for k in chaves),
    "alex cabe 1024x1024 maxrects (heap sem aumento)")
chk(any(cabe(rects_antes, 1024, 1024, k) for k in chaves),
    "alex ja era 1024x1024 antes (sem degrau novo)")
chk(not any(cabe(rects_antes, 1024, 512, k) for k in chaves),
    "alex ja nao cabia em 1024x512 antes")
chk(skyline(rects) == 887 and skyline(rects_antes) == 887,
    "alex skyline 887 antes e depois")
meio_rects = [Image.open(BASE / "gfx" / a).size for a in meio_t3s[1:]]
chk(not any(cabe(meio_rects + [(129, 120)], 1024, 512, k)
            for k in chaves),
    "meio_alex cheio: nem 1 meio de 129px cabe em 1024x512")
print("alex area %d -> %d, skyline %d; meio_alex area %d" % (
    sum(w * h for w, h in rects_antes),
    sum(w * h for w, h in rects), skyline(rects),
    sum(w * h for w, h in meio_rects)))

def silhueta(arq, W=720, H=440):
    im = Image.open(BASE / "gfx" / arq).convert("RGBA")
    w = max(1, round(im.width * H / im.height))
    im = im.resize((w, H))
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    canvas.alpha_composite(im, ((W - w) // 2, 0))
    return [v > 28 for v in canvas.getchannel("A").getdata()]

def saltos(rows, enum, ciclo=True):
    sils = [silhueta(arquivo(r[0], enum)) for r in rows]
    n = len(sils) if ciclo else len(sils) - 1
    out = []
    for i in range(n):
        a, b = sils[i], sils[(i + 1) % len(sils)]
        uniao = sum(1 for x, y in zip(a, b) if x or y)
        dif = sum(1 for x, y in zip(a, b) if x != y)
        out.append(dif / uniao if uniao else 0.0)
    return out

sa, sd = saltos(correr_v, ENUM_BAK), saltos(correr, ENUM)
print("correr salto medio %.3f->%.3f max %.3f->%.3f" %
      (statistics.mean(sa), statistics.mean(sd), max(sa), max(sd)))
chk(statistics.mean(sd) < statistics.mean(sa),
    "correr salto medio menor")
chk(max(sd) <= max(sa) + 1e-9, "correr salto max nao piora")
ba, bd = saltos(bloq_v, ENUM_BAK, False), saltos(bloq, ENUM, False)
print("bloq salto medio %.3f->%.3f max %.3f->%.3f" %
      (statistics.mean(ba), statistics.mean(bd), max(ba), max(bd)))
chk(min(bd) > 0.1, "bloq sem salto congelado")
chk(max(bd) <= max(ba) + 0.002, "bloq salto max praticamente igual")

print("correr/bloq Alex v170: %d/%d ok" % (ok, tot))
raise SystemExit(0 if ok == tot else 1)
