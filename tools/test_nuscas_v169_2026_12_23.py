#!/usr/bin/env python3
"""0.169.0 correr do Nuscas 7->9 poses distintas (3DS).

Confere: versao, auditoria dos 39 clips tick do Nuscas
(924 slots/ticks, nenhuma repeticao consecutiva de token
incl. fechamento dos loops), clip do correr 18 slots/18
ticks com 9 distintas token/hash e sem repeticao
consecutiva, linhas 5/6 de cada metade com FR_MEIO_N00/N01
e demais campos identicos ao backup pre-v169 (ticks/hurt/
hit/dx/dy/esc/incl intactos, andar/pular e demais clips do
Nuscas intactos), PNGs novos no .t3s e no gfx.zip,
imgLut/spriteT com teto 287, indice 26/27 do meio_nuscas
com guarda pros meios de Darkness/Batuta e fallback pra
pose repetida sem atlas, atlas meio_nuscas segue 1024x512
no modelo maxrects e no skyline da casa (heap sem aumento),
salto medio do ciclo menor que o de antes, log persistente
e narrador presentes. Host, nao prova aparelho/CI.
"""
import hashlib, re, statistics, zipfile
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parent.parent
SRC = (BASE / "source/main.c").read_text()
BAK = (BASE / "tools/main-antes-v169-correr-nuscas-2026-12-23.c.bak").read_text()
ok = tot = 0

def chk(cond, nome):
    global ok, tot
    tot += 1
    if cond:
        ok += 1
    else:
        print("FALHA:", nome)

chk('#define VERSAO_JOGO "0.173.0"' in SRC, "versao 0.173.0")  # bump v173 Sombra
chk("0.169.0 LOCAL" in (BASE / "README.md").read_text(),
    "README topo 0.169.0")
chk("FR_MEIO_N00=286,FR_MEIO_N01" in SRC, "enum meios correr Nuscas")
chk("frame>301)frame=301" in SRC, "imgLut teto 301")  # v173 Sombra
chk("pose>301)return" in SRC, "spriteT teto 301")  # v173 Sombra
chk("nMeio=(quem==0||quem==1||quem==2)?28" in SRC, "nMeio Nuscas 28")
chk("else if(quem==2)idxMeio=k>=30?k-4:(k>=26?99:k)" in SRC,
    "N00/N01 nos indices 26/27 do meio_nuscas, guarda C/B")
chk("if(quem==1)idxMeio=k>=30?99:(k>=28?k-2:k)" in SRC,
    "B00/B01 intactos, guarda N")
chk("return imgLut(quem,k==40?222:k==41?33:k==37?222:k==34?56:" in SRC,  # v170 Alex fallback
    "fallback sem atlas")
chk('"sdmc:/aquela-galera.log"' in
    (BASE / "source/log_jogo.c").read_text(), "log persistente sdmc")
chk("combinação de %d golpes" in SRC, "narrador combinacao presente")

def clips_nuscas(src):
    out = {}
    for m in re.finditer(
            r"static const ClipQuadro (CLIP_NUSCAS_\w+)\[(\d+)\]=\{(.*?)\};",
            src, re.S):
        rows = re.findall(r"CQ\((FR_\w+),([\d,-]+)\)", m.group(3))
        assert len(rows) == int(m.group(2)), m.group(1)
        out[m.group(1)] = rows
    return out

loop = {}
for m in re.finditer(r'\{"([\w-]+)",(CLIP_NUSCAS_\w+)_Q,(\d+),(\d)\}', SRC):
    loop[m.group(2) + "_Q"] = int(m.group(4))

novo_c, velho_c = clips_nuscas(SRC), clips_nuscas(BAK)
chk(len(novo_c) == 39, "39 clips tick do Nuscas")
chk(sum(len(v) for v in novo_c.values()) == 924, "924 slots")
chk(sum(int(r[1].split(",")[0]) for v in novo_c.values()
        for r in v) == 924, "924 ticks")
rep = 0
for nome, rows in novo_c.items():
    toks = [r[0] for r in rows]
    rng = range(len(toks)) if loop.get(nome) else range(len(toks) - 1)
    rep += sum(1 for i in rng if toks[i] == toks[(i + 1) % len(toks)])
chk(rep == 0, "sem repeticao consecutiva em nenhum clip")
# so o correr muda de token; todos os campos numericos intactos
for nome in novo_c:
    chk([r[1] for r in novo_c[nome]] ==
        [r[1] for r in velho_c[nome]],
        nome + " ticks/hurt/hit/dx/dy/esc/incl intactos")
    if nome != "CLIP_NUSCAS_CORRER_TICK_Q":
        chk([r[0] for r in novo_c[nome]] ==
            [r[0] for r in velho_c[nome]], nome + " poses intactas")

novo = novo_c["CLIP_NUSCAS_CORRER_TICK_Q"]
velho = velho_c["CLIP_NUSCAS_CORRER_TICK_Q"]
chk(len(novo) == 18 and len(velho) == 18, "correr 18 slots")
chk(all(int(r[1].split(",")[0]) == 1 for r in novo), "18 ticks de 1")
chk(len({r[0] for r in novo}) == 9, "9 poses distintas")
chk(len({r[0] for r in velho}) == 7, "antes 7 distintas")
chk(all(novo[i][0] != novo[(i + 1) % 18][0] for i in range(18)),
    "sem repeticao consecutiva/fechamento")
chk([novo[i][0] for i in (5, 6, 14, 15)] ==
    ["FR_MEIO_N00", "FR_MEIO_N01"] * 2, "meios nas linhas 5/6 x2")
chk(all(novo[i][0] == velho[i][0] for i in range(18)
        if i not in (5, 6, 14, 15)), "demais poses intactas")
andar = novo_c["CLIP_NUSCAS_ANDAR_TICK_Q"]
chk(len({r[0] for r in andar}) == 12,
    "andar segue 12 distintas/15 (meio piorava o salto)")
pular = novo_c["CLIP_NUSCAS_PULAR_TICK_Q"]
chk(len(pular) == 27 and len({r[0] for r in pular}) == 14,
    "pular segue 14 distintas/27")

t3s = (BASE / "gfx/meio_nuscas.t3s").read_text().splitlines()
chk("rgba5551" in t3s[0], "atlas rgba5551")
chk(t3s[-2:] == ["meio_nuscas_26.png", "meio_nuscas_27.png"],
    "t3s com 26/27 no fim")
chk(len(t3s) == 29, "t3s 28 frames")
for arq in ("meio_nuscas_26.png", "meio_nuscas_27.png"):
    p = BASE / "gfx" / arq
    chk(p.exists() and Image.open(p).height == 120, arq + " altura 120")
z = zipfile.ZipFile(BASE / "gfx.zip")
zn = set(z.namelist())
chk("gfx/meio_nuscas_26.png" in zn and
    "gfx/meio_nuscas_27.png" in zn, "gfx.zip com os meios novos")
chk(z.read("gfx/meio_nuscas.t3s").decode().splitlines()[-2:] ==
    ["meio_nuscas_26.png", "meio_nuscas_27.png"],
    "gfx.zip com t3s atualizado")
chk(len(zn) == 1612, "gfx.zip 1612 entradas")  # v173 +4 meios Sombra

# atlas segue 1024x512: maxrects (com poda de contidos) e
# skyline da casa (prateleiras largura 1024)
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

rects = [Image.open(BASE / "gfx" / a).size for a in t3s[1:]]
rects_antes = rects[:-2]
chaves = (lambda r: -r[1], lambda r: -r[0], lambda r: -(r[0] * r[1]))
chk(any(cabe(rects, 1024, 512, k) for k in chaves),
    "atlas meio_nuscas cabe 1024x512 maxrects (heap sem aumento)")
chk(any(cabe(rects_antes, 1024, 512, k) for k in chaves),
    "atlas ja era 1024x512 antes (sem degrau novo)")
chk(skyline(rects) == 484 and skyline(rects_antes) == 484,
    "skyline 484 antes e depois")
print("meio_nuscas area %d -> %d, skyline %d" % (
    sum(w * h for w, h in rects_antes),
    sum(w * h for w, h in rects), skyline(rects)))

# salto do ciclo antes/depois (metodo da auditoria) + hash
ARQ = {"FR_CORRER": "nuscas_f07.png", "FR_VAR_CORRER": "nuscas_var35.png",
       "FR_CORRER_B": "nuscas_f08.png", "FR_CORRER3": "nuscas_f35.png",
       "FR_CORRER2": "nuscas_f34.png", "FR_CORRER_C": "nuscas_f10.png",
       "FR_CORRER_RETORNO": "nuscas_f159.png",
       "FR_MEIO_N00": "meio_nuscas_26.png",
       "FR_MEIO_N01": "meio_nuscas_27.png"}
hashes = {hashlib.md5((BASE / "gfx" / ARQ[r[0]]).read_bytes()).hexdigest()
          for r in novo}
chk(len(hashes) == 9, "9 hashes distintos no correr")

def silhueta(arq, W=720, H=440):
    im = Image.open(BASE / "gfx" / arq).convert("RGBA")
    w = max(1, round(im.width * H / im.height))
    im = im.resize((w, H))
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    canvas.alpha_composite(im, ((W - w) // 2, 0))
    return [v > 28 for v in canvas.getchannel("A").getdata()]

def saltos(rows):
    sils = [silhueta(ARQ[r[0]]) for r in rows]
    out = []
    for i in range(len(sils)):
        a, b = sils[i], sils[(i + 1) % len(sils)]
        uniao = sum(1 for x, y in zip(a, b) if x or y)
        dif = sum(1 for x, y in zip(a, b) if x != y)
        out.append(dif / uniao if uniao else 0.0)
    return out

sa, sd = saltos(velho), saltos(novo)
print("correr salto medio %.3f->%.3f max %.3f->%.3f" %
      (statistics.mean(sa), statistics.mean(sd), max(sa), max(sd)))
chk(statistics.mean(sd) < statistics.mean(sa), "salto medio menor")
chk(max(sd) <= max(sa) + 1e-9, "salto max nao piora")

print("correr Nuscas v169: %d/%d ok" % (ok, tot))
raise SystemExit(0 if ok == tot else 1)
