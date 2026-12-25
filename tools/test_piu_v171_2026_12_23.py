#!/usr/bin/env python3
"""0.171.0 correr do Piu 7->9 + andar 12->13 distintas.

Confere: versao, auditoria dos 39 clips tick do Piu
(889 slots/ticks, nenhuma repeticao consecutiva de token
nem de hash incl. fechamento dos loops antes e depois;
bloq-troca 6 distintas token/hash em 7 sem congelamento),
correr 18 slots/18 ticks com 9 distintas token/hash
(antes 7), andar 30 slots com 13 distintas (antes 12),
pular segue 13 token/12 hash em 26, linhas trocadas com
FR_MEIO_P00/P01/P02 e demais campos identicos ao backup
pre-v171 (ticks/hurt/hit/dx/dy/esc/incl intactos, demais
clips intactos), PNGs novos no meio_piu.t3s (indices
26/27/28) e no gfx.zip, imgLut/spriteT com teto 293,
nMeio do Piu 29 com idxMeio k>=35->k-9 e fallback pra
pose repetida, rota do Alex limitada a k 32-34, guarda da
Sombra explicita pros meios 291/292/293, meio_piu segue
1024x512 no maxrects e skyline 484 (heap sem aumento nos
dois modelos), salto medio do correr e do andar menor sem
piorar o maximo, Bar-Usina/tela de baixo/sem texto do que
a Sombra copiou/log persistente/narrador presentes.
Host, nao prova aparelho/CI.
"""
import hashlib, re, statistics, zipfile
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parent.parent
SRC = (BASE / "source/main.c").read_text()
BAK = (BASE / "tools/main-antes-v171-correr-piu-2026-12-23.c.bak").read_text()
ok = tot = 0

def chk(cond, nome):
    global ok, tot
    tot += 1
    if cond:
        ok += 1
    else:
        print("FALHA:", nome)

chk('#define VERSAO_JOGO "0.173.0"' in SRC, "versao 0.173.0")
chk("0.171.0 LOCAL" in (BASE / "README.md").read_text(),
    "README topo 0.171.0")
chk("FR_MEIO_P00=291,FR_MEIO_P01,FR_MEIO_P02" in SRC,
    "enum meios Piu")
chk("frame>301)frame=301" in SRC, "imgLut teto 301")
chk("pose>301)return" in SRC, "spriteT teto 301")
chk("(quem==3?29:(quem==4?30:(quem<6?26:(quem==6?18:14))))" in SRC, "nMeio Piu 29")  # v173 Sombra 18
chk("else if(quem==3)idxMeio=k>=35?k-9:(k>=26?99:k)" in SRC,
    "idxMeio Piu k35/36/37 -> 26/27/28")
chk("if(quem==5&&k>=32&&k<=34)" in SRC,
    "rota Alex limitada k32-34 (defeito-irmao)")
chk("return imgLut(quem,k==40?222:k==41?33:k==37?222:k==34?56:" in SRC,
    "fallback P02 -> VAR_ANDAR")
chk("(k==26||k==28||k==30||k==32||k==35||k==38)?230:8" in SRC,
    "fallback P00 -> VAR_CORRER, P01 -> CORRER_B")
chk("pose==293?222:pose==291?230:pose==292?8:" in SRC,
    "Sombra normaliza meios do Piu explicito")
chk("else if(pose>=270)" in SRC, "MEIO_EQ_T so 270-281")
chk('"sdmc:/aquela-galera.log"' in
    (BASE / "source/log_jogo.c").read_text(), "log persistente sdmc")
chk("combinação de %d golpes" in SRC, "narrador combinacao presente")
chk("#define USINA_PRIM_TETO 160" in SRC, "Bar-Usina presente")
chk("C2D_DrawImageAt(img,10,10,0.6f,pt,50.0f/64.0f,50.0f/64.0f)"
    in SRC, "tela de baixo rosto centrado")
chk("texto(70,10,0.58f,COR(255,255,255),f->completo)" in SRC,
    "tela de baixo comandos")
chk('"SOMBRA COPIA' not in SRC, "sem texto do que a Sombra copiou")

def clips_piu(src):
    out = {}
    for m in re.finditer(
            r"static const ClipQuadro (CLIP_PIU_\w+)\[(\d+)\]=\{(.*?)\};",
            src, re.S):
        rows = re.findall(r"CQ\((FR_\w+),([\d,-]+)\)", m.group(3))
        assert len(rows) == int(m.group(2)), m.group(1)
        out[m.group(1)] = rows
    return out

loop = {}
for m in re.finditer(r'\{"([\w-]+)",(CLIP_PIU_\w+)_Q,(\d+),(\d)\}', SRC):
    loop[m.group(2) + "_Q"] = int(m.group(4))

# token -> arquivo do Piu (quem==3), seguindo o imgLut:
# base fNN, assinatura C f60-71, transicoes f159-168,
# var (k>=50 desloca -6), meio generico/tick meio_piu,
# meios novos no fim do meio_piu; especiais 56-59 no piu4
# (MEIO58/TONTO59 quem==3: codigo 4, indices 14/15/16/17)
PIU4 = (BASE / "gfx/piu4.t3s").read_text().splitlines()[1:]
def arquivo(tok, enum):
    v = enum[tok]
    if v <= 55:
        return "piu_f%02d.png" % v
    if v in (56, 57, 58):
        return PIU4[[14, 15, 16][v - 56]]
    if v == 59:
        return PIU4[17]
    if 108 <= v <= 119:
        return "piu_f%02d.png" % (60 + v - 108)
    if 159 <= v <= 168:
        return "piu_f%d.png" % v
    if 179 <= v <= 194:  # DARK6_EQ (so Darkness tem o atlas)
        eq = [69, 64, 68, 63, 71, 66, 25, 167,
              71, 9, 23, 22, 11, 59, 43, 26][v - 179]
        return arquivo({x: k for k, x in enum.items()}[eq], enum)
    if 195 <= v <= 255:
        k = v - 195
        return "piu_var%02d.png" % (k - 6 if k >= 50 else k)
    if 256 <= v <= 281:
        return "meio_piu_%02d.png" % (v - 256)
    if 291 <= v <= 293:
        return "meio_piu_%02d.png" % (26 + v - 291)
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

novo_c, velho_c = clips_piu(SRC), clips_piu(BAK)
chk(len(novo_c) == 39, "39 clips tick do Piu")
chk(sum(len(v) for v in novo_c.values()) == 889, "889 slots")
chk(sum(int(r[1].split(",")[0]) for v in novo_c.values()
        for r in v) == 889, "889 ticks")
chk(repeticoes(velho_c, ENUM_BAK) == (0, 0),
    "antes: sem repeticao consecutiva token/hash")
chk(repeticoes(novo_c, ENUM) == (0, 0),
    "depois: sem repeticao consecutiva token/hash")
for nome in novo_c:
    chk([r[1] for r in novo_c[nome]] ==
        [r[1] for r in velho_c[nome]],
        nome + " ticks/hurt/hit/dx/dy/esc/incl intactos")
    if nome not in ("CLIP_PIU_CORRER_TICK_Q",
                    "CLIP_PIU_ANDAR_TICK_Q"):
        chk([r[0] for r in novo_c[nome]] ==
            [r[0] for r in velho_c[nome]], nome + " poses intactas")

correr, correr_v = (novo_c["CLIP_PIU_CORRER_TICK_Q"],
                    velho_c["CLIP_PIU_CORRER_TICK_Q"])
chk(len(correr) == 18, "correr 18 slots")
chk(all(int(r[1].split(",")[0]) == 1 for r in correr), "18 ticks de 1")
chk(len({r[0] for r in correr}) == 9, "correr 9 distintas token")
chk(len({r[0] for r in correr_v}) == 7, "correr antes 7 distintas")
chk(len({hash_tok(r[0], ENUM) for r in correr}) == 9,
    "correr 9 hashes distintos")
chk([correr[i][0] for i in (5, 6, 14, 15)] ==
    ["FR_MEIO_P00", "FR_MEIO_P01"] * 2, "meios nas linhas 5/6 x2")
chk(all(correr[i][0] == correr_v[i][0] for i in range(18)
        if i not in (5, 6, 14, 15)), "correr demais poses intactas")

andar, andar_v = (novo_c["CLIP_PIU_ANDAR_TICK_Q"],
                  velho_c["CLIP_PIU_ANDAR_TICK_Q"])
chk(len(andar) == 30, "andar 30 slots")
chk(len({r[0] for r in andar}) == 13 and
    len({r[0] for r in andar_v}) == 12, "andar token 12->13 distintas")
chk(len({hash_tok(r[0], ENUM) for r in andar}) == 13 and
    len({hash_tok(r[0], ENUM_BAK) for r in andar_v}) == 12,
    "andar hash 12->13 distintas")
chk([andar[i][0] for i in (9, 24)] == ["FR_MEIO_P02"] * 2,
    "meio andar nos slots 9/24")
chk(all(andar[i][0] == andar_v[i][0] for i in range(30)
        if i not in (9, 24)), "andar demais poses intactas")

bloq = novo_c["CLIP_PIU_BLOQ_TROCA_TICK_Q"]
chk(len(bloq) == 7 and len({r[0] for r in bloq}) == 6 and
    len({hash_tok(r[0], ENUM) for r in bloq}) == 6,
    "bloq-troca segue 6 distintas token/hash em 7 (sem congelar)")
pular = novo_c["CLIP_PIU_PULAR_TICK_Q"]
chk(len(pular) == 26 and len({r[0] for r in pular}) == 13 and
    len({hash_tok(r[0], ENUM) for r in pular}) == 12,
    "pular segue 13 token/12 hash em 26")

t3s = (BASE / "gfx/meio_piu.t3s").read_text().splitlines()
chk("rgba5551" in t3s[0], "meio_piu rgba5551")
chk(t3s[-3:] == ["meio_piu_26.png", "meio_piu_27.png",
                  "meio_piu_28.png"], "meio_piu com meios no fim")
chk(len(t3s) == 30, "meio_piu 29 frames")
for arq in ("meio_piu_26.png", "meio_piu_27.png", "meio_piu_28.png"):
    p = BASE / "gfx" / arq
    chk(p.exists() and Image.open(p).height == 120, arq + " altura 120")
z = zipfile.ZipFile(BASE / "gfx.zip")
zn = set(z.namelist())
chk(all("gfx/meio_piu_%d.png" % i in zn for i in (26, 27, 28)),
    "gfx.zip com os meios novos")
chk(z.read("gfx/meio_piu.t3s").decode().splitlines()[-3:] ==
    ["meio_piu_26.png", "meio_piu_27.png", "meio_piu_28.png"],
    "gfx.zip com meio_piu.t3s atualizado")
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
chk(any(cabe(rects, 1024, 512, k) for k in chaves),
    "meio_piu cabe 1024x512 maxrects (heap sem aumento)")
chk(any(cabe(rects_antes, 1024, 512, k) for k in chaves),
    "meio_piu ja era 1024x512 antes (sem degrau novo)")
chk(not any(cabe(rects_antes, 1024, 256, k) for k in chaves),
    "meio_piu ja nao cabia em 1024x256 antes")
chk(skyline(rects) == 484 and skyline(rects_antes) == 484,
    "meio_piu skyline 484 antes e depois")
print("meio_piu area %d -> %d, skyline %d" % (
    sum(w * h for w, h in rects_antes),
    sum(w * h for w, h in rects), skyline(rects)))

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
aa, ad = saltos(andar_v, ENUM_BAK), saltos(andar, ENUM)
print("andar salto medio %.4f->%.4f max %.3f->%.3f" %
      (statistics.mean(aa), statistics.mean(ad), max(aa), max(ad)))
chk(statistics.mean(ad) < statistics.mean(aa),
    "andar salto medio menor")
chk(max(ad) <= max(aa) + 1e-9, "andar salto max nao piora")

print("correr/andar Piu v171: %d/%d ok" % (ok, tot))
raise SystemExit(0 if ok == tot else 1)
