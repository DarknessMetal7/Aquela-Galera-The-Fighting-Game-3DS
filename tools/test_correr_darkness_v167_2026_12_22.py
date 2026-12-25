#!/usr/bin/env python3
"""0.167.0 correr do Darkness 7->9 poses distintas (3DS).

Confere: versao, clip 18 slots/18 ticks com 9 distintas e sem
repeticao consecutiva (incl. fechamento), linhas 5/6 de cada
metade com FR_MEIO_C00/C01 e demais campos identicos ao backup
pre-v167 (ticks/hurt/hit/dx/dy/esc/incl intactos), PNGs novos
no .t3s e no gfx.zip, imgLut/spriteT com teto 283 e fallback
pra pose repetida sem atlas, atlas meio_darkness segue
1024x1024 no modelo maxrects (heap sem aumento), salto medio
do ciclo menor que o de antes. Host, nao prova aparelho/CI.
"""
import re, statistics, zipfile
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parent.parent
SRC = (BASE / "source/main.c").read_text()
BAK = (BASE / "tools/main-antes-v167-correr-darkness-2026-12-22.c.bak").read_text()
ok = tot = 0

def chk(cond, nome):
    global ok, tot
    tot += 1
    if cond:
        ok += 1
    else:
        print("FALHA:", nome)

chk('#define VERSAO_JOGO "0.173.0"' in SRC, "versao 0.173.0")  # bump v173 Sombra
chk("FR_MEIO_C00=282,FR_MEIO_C01" in SRC, "enum meios correr")
chk("frame>301)frame=301" in SRC, "imgLut teto 301")  # v173 Sombra
chk("pose>301)return" in SRC, "spriteT teto 301")  # v173 Sombra
chk("nMeio=(quem==0||quem==1||quem==2)?28" in SRC, "nMeio Darkness 28")  # v169
chk("return imgLut(quem,k==40?222:k==41?33:k==37?222:k==34?56:" in SRC, "fallback sem atlas")  # v170 Alex

def clip(src):
    m = re.search(r"CLIP_DARK_CORRER_TICK_Q\[18\]=\{(.*?)\};", src, re.S)
    return re.findall(r"CQ\((FR_\w+),([\d,-]+)\)", m.group(1))

novo, velho = clip(SRC), clip(BAK)
chk(len(novo) == 18 and len(velho) == 18, "18 slots")
chk(all(int(r[1].split(",")[0]) == 1 for r in novo), "18 ticks de 1")
chk(len({r[0] for r in novo}) == 9, "9 poses distintas")
chk(len({r[0] for r in velho}) == 7, "antes 7 distintas")
chk(all(novo[i][0] != novo[(i + 1) % 18][0] for i in range(18)),
    "sem repeticao consecutiva/fechamento")
chk([novo[i][0] for i in (5, 6, 14, 15)] ==
    ["FR_MEIO_C00", "FR_MEIO_C01"] * 2, "meios nas linhas 5/6 x2")
chk(all(novo[i][1] == velho[i][1] for i in range(18)),
    "ticks/hurt/hit/dx/dy/esc/incl intactos")
chk(all(novo[i][0] == velho[i][0] for i in range(18)
        if i not in (5, 6, 14, 15)), "demais poses intactas")

t3s = (BASE / "gfx/meio_darkness.t3s").read_text().splitlines()
chk(t3s[-2:] == ["meio_darkness_26.png", "meio_darkness_27.png"],
    "t3s com 26/27 no fim")
chk(len(t3s) == 29, "t3s 28 frames")
for arq in ("meio_darkness_26.png", "meio_darkness_27.png"):
    p = BASE / "gfx" / arq
    chk(p.exists() and Image.open(p).height == 120, arq + " altura 120")
z = set(zipfile.ZipFile(BASE / "gfx.zip").namelist())
chk("gfx/meio_darkness_26.png" in z and
    "gfx/meio_darkness_27.png" in z, "gfx.zip com os meios novos")

# atlas segue 1024x1024 no modelo maxrects do projeto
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
        livres = novos
    return True

rects = [Image.open(BASE / "gfx" / a).size for a in t3s[1:]]
chaves = (lambda r: -r[1], lambda r: -r[0], lambda r: -(r[0] * r[1]))
chk(any(cabe(rects, 1024, 1024, k) for k in chaves),
    "atlas meio_darkness cabe 1024x1024 (heap sem aumento)")
chk(not any(cabe(rects, 1024, 512, k) for k in chaves),
    "atlas ja era 1024x1024 antes (sem degrau novo)")

# salto do ciclo antes/depois (metodo da auditoria)
ARQ = {"FR_CORRER": "darkness_f07.png", "FR_VAR_CORRER": "darkness_var35.png",
       "FR_CORRER_B": "darkness_f08.png", "FR_CORRER3": "darkness_f35.png",
       "FR_CORRER2": "darkness_f34.png", "FR_CORRER_C": "darkness_f10.png",
       "FR_CORRER_RETORNO": "darkness_f159.png",
       "FR_MEIO_C00": "meio_darkness_26.png",
       "FR_MEIO_C01": "meio_darkness_27.png"}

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

print("correr Darkness v167: %d/%d ok" % (ok, tot))
raise SystemExit(0 if ok == tot else 1)
