#!/usr/bin/env python3
"""0.173.0 correr da forma padrao do Sombra 4->8 distintas.

Confere: versao, auditoria (Sombra sem clips proprios;
228 clips tick dos 6 estilos que ele copia, 5315
slots/ticks, todos os campos numericos e tokens intactos
vs backup pre-v173 -- nenhum clip muda), correr forma
padrao dos 6 estilos 8 distintas token/hash em 18 com 0
repeticao consecutiva (antes 4 distintas, 4 repeticoes),
andar forma padrao segue 4/30, pular 5/26-28, bloq-troca
3/7 na forma padrao e 6/7 na transformada, meios
FR_MEIO_S00..S03 no fim do meio_sombra (indices 14-17) e
no gfx.zip (1612), genericos aparados com conteudo
identico ao backup (centro <=0,5px, pes preservados),
skyline 676->660 e maxrects segue 1024x512 (heap sem
aumento), salto medio/maximo do correr menores, gate dos
meios S so nos clips de correr, fallback pra pose
repetida sem atlas, OOB do meio generico corrigido
(else-if), teto 301, Bar-Usina/SOCO/sem texto do que a
Sombra copiou/log/narrador presentes.
Host, nao prova aparelho/CI.
"""
import hashlib, re, statistics, zipfile
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parent.parent
SRC = (BASE / "source/main.c").read_text()
BAK = (BASE / "tools/main-antes-v173-correr-sombra-2026-12-23.c.bak").read_text()
ok = tot = 0

def chk(cond, nome):
    global ok, tot
    tot += 1
    if cond:
        ok += 1
    else:
        print("FALHA:", nome)

chk('#define VERSAO_JOGO "0.173.0"' in SRC, "versao 0.173.0")
chk("0.173.0 LOCAL" in (BASE / "README.md").read_text(),
    "README topo 0.173.0")
chk("FR_MEIO_S00=298,FR_MEIO_S01,FR_MEIO_S02,FR_MEIO_S03" in SRC,
    "enum meios Sombra")
chk("frame>301)frame=301" in SRC, "imgLut teto 301")
chk("pose>301)return" in SRC, "spriteT teto 301")
chk("(quem==6?18:14)" in SRC, "nMeio Sombra 18")
chk("else if(quem==6)idxMeio=k>=42?k-28:k" in SRC,
    "idxMeio Sombra k42-45 -> 14-17")
chk("return imgLut(quem,k==42?139:k==43?140:170)" in SRC,
    "fallback imgLut S00->C1 S01->C2 S02/S03->CM")
chk("frame==298?FR_SD_CORRER1:frame==299?" in SRC,
    "fallback desenhar S00->C1 S01->C2")
chk("else if(frame>=256)" in SRC and
    "else if(frame>=169)" in SRC,
    "OOB meio generico corrigido (else-if)")
chk("if(pose==FR_VAR_CORRER)return FR_MEIO_S00" in SRC,
    "gate VAR_CORRER -> S00")
chk("pose==291||pose==294)return FR_MEIO_S01" in SRC,
    "gate meio1 irmaos -> S01")
chk("pose==292||pose==295)return FR_MEIO_S02" in SRC,
    "gate meio2 irmaos -> S02")
chk("if(pose==FR_CORRER_RETORNO)return FR_MEIO_S03" in SRC,
    "gate CORRER_RETORNO -> S03")
for clip in ("CLIP_CORRER", "CLIP_DARK_CORRER_TICK",
             "CLIP_BATUTA_CORRER_TICK", "CLIP_NUSCAS_CORRER_TICK",
             "CLIP_ALEX_CORRER_TICK", "CLIP_PIU_CORRER_TICK",
             "CLIP_MUSHI_CORRER_TICK"):
    chk("clipId==" + clip in SRC, "gate clip " + clip)
chk('"sdmc:/aquela-galera.log"' in
    (BASE / "source/log_jogo.c").read_text(), "log persistente sdmc")
chk("combinação de %d golpes" in SRC, "narrador combinacao presente")
chk("#define USINA_PRIM_TETO 160" in SRC, "Bar-Usina presente")
chk('const char*soco="SOCO"' in SRC, "botao SOCO presente")
chk('"SOMBRA COPIA' not in SRC, "sem texto do que a Sombra copiou")
chk("int sombraGolpe=sombra;" in SRC,
    "transformacao em qualquer personagem preservada")

def clips_de(src):
    out = {}
    for m in re.finditer(
            r"static const ClipQuadro (CLIP_\w+)\[(\d+)\]=\{(.*?)\};",
            src, re.S):
        rows = re.findall(r"CQ\((FR_\w+),([\d,-]+)\)", m.group(3))
        assert len(rows) == int(m.group(2)), m.group(1)
        out[m.group(1)] = rows
    return out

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

ENUM = enum_de(SRC)
novo_c, velho_c = clips_de(SRC), clips_de(BAK)
chk(novo_c == velho_c, "todos os clips identicos ao backup (nenhum muda)")
prefixos = ("CLIP_DARK_", "CLIP_BATUTA_", "CLIP_NUSCAS_",
            "CLIP_ALEX_", "CLIP_PIU_", "CLIP_MUSHI_")
tick = {k: v for k, v in novo_c.items()
        if k.startswith(prefixos)}
chk(len(tick) == 228, "228 clips tick dos estilos copiados")
chk(sum(len(v) for v in tick.values()) == 5315, "5315 slots")
chk(sum(int(r[1].split(",")[0]) for v in tick.values()
        for r in v) == 5315, "5315 ticks")
chk(not any("SOMBRA" in k or "ASSOMBRADO" in k for k in novo_c),
    "Sombra sem clips proprios (copia os estilos)")

# forma padrao: mapa antes (colapso) e depois (meios S no
# correr), replicando sombraFrameDoEstado pros tokens de
# locomocao/bloq auditados
SD = {"FR_CORRER": "C1", "FR_VAR_CORRER": "C1",
      "FR_CORRER_B": "C2", "FR_CORRER2": "C2",
      "FR_CORRER3": "C3", "FR_CORRER_C": "CM",
      "FR_CORRER_RETORNO": "CM",
      "FR_ANDAR": "A1", "FR_ANDAR3": "A1", "FR_VAR_ANDAR": "A1",
      "FR_VAR_ANDAR3": "A1", "FR_PASSO1": "A2",
      "FR_VAR_PASSO1": "A2", "FR_ANDAR2": "A2",
      "FR_VAR_ANDAR2": "A2", "FR_PASSAGEM": "A3",
      "FR_ANDAR_MEIO": "A3", "FR_D_ANDAR_PASSAGEM_MEIO": "A3",
      "FR_PASSO2": "AM", "FR_VAR_PASSO2": "AM",
      "FR_BLOCK": "B", "FR_BLOCK2": "B",
      "FR_AGACHAR_INICIO": "AI", "FR_AGACHAR_MEIO": "AG",
      "FR_AGACHAR2": "AG", "FR_AGACHAR": "AG",
      "FR_MEIO_A02": "AG"}
MEIO1 = {"FR_MEIO_C00", "FR_MEIO_B00", "FR_MEIO_N00",
         "FR_MEIO_A00", "FR_MEIO_P00", "FR_MEIO_M00"}
MEIO2 = {"FR_MEIO_C01", "FR_MEIO_B01", "FR_MEIO_N01",
         "FR_MEIO_A01", "FR_MEIO_P01", "FR_MEIO_M01"}
def forma_padrao(clip, tok, depois):
    if "CORRER_TICK" in clip:
        if tok in MEIO1:
            return "S01" if depois else "C1"
        if tok in MEIO2:
            return "S02" if depois else "C2"
        if depois and tok == "FR_VAR_CORRER":
            return "S00"
        if depois and tok == "FR_CORRER_RETORNO":
            return "S03"
    if "ANDAR_TICK" in clip and tok in ("FR_MEIO_P02", "FR_MEIO_M02"):
        return "A1"
    if "ANDAR_TICK" in clip and tok == "FR_MEIO_M03":
        return "A1"
    return SD.get(tok, tok)

ARQ_SD = {"C1": "sombra_f139.png", "C2": "sombra_f140.png",
          "C3": "sombra_f141.png", "CM": "sombra_f170.png",
          "S00": "meio_sombra_14.png", "S01": "meio_sombra_15.png",
          "S02": "meio_sombra_16.png", "S03": "meio_sombra_17.png"}
_hash = {}
def hash_sd(t):
    arq = ARQ_SD[t]
    if arq not in _hash:
        _hash[arq] = hashlib.md5(
            (BASE / "gfx" / arq).read_bytes()).hexdigest()
    return _hash[arq]

for nome in sorted(tick):
    if nome.endswith("_CORRER_TICK_Q") and "VIRAR" not in nome:
        antes = [forma_padrao(nome, r[0], False)
                 for r in tick[nome]]
        depois = [forma_padrao(nome, r[0], True)
                  for r in tick[nome]]
        chk(len(depois) == 18 and len(set(depois)) == 8,
            nome + " forma padrao 8 distintas em 18")
        chk(len(set(hash_sd(t) for t in depois)) == 8,
            nome + " 8 hashes distintos")
        chk(len(set(antes)) == 4, nome + " antes 4 distintas")
        chk(sum(1 for i in range(18)
                if depois[i] == depois[(i + 1) % 18]) == 0,
            nome + " repeticao consecutiva 0 (antes 4)")
        chk(sum(1 for i in range(18)
                if antes[i] == antes[(i + 1) % 18]) == 4,
            nome + " antes 4 repeticoes consecutivas")
        chk(len(set(r[0] for r in tick[nome])) == 9,
            nome + " transformado segue 9 distintas em 18")
    if nome.endswith("_ANDAR_TICK_Q") and "VIRAR" not in nome:
        seq = [forma_padrao(nome, r[0], True) for r in tick[nome]]
        chk(len(seq) == 30 and len(set(seq)) == 4,
            nome + " andar forma padrao segue 4/30 (auditado)")
    if "BLOQ_TROCA" in nome:
        seq = [forma_padrao(nome, r[0], True) for r in tick[nome]]
        chk(len(seq) == 7 and len(set(seq)) == 3,
            nome + " bloq-troca forma padrao segue 3/7")
        chk(len(set(r[0] for r in tick[nome])) == 6,
            nome + " bloq-troca transformado 6/7 sem congelar")
    if nome.endswith("_PULAR_TICK_Q"):
        chk(len(set(r[0] for r in tick[nome])) in (13, 14, 15),
            nome + " pular transformado distintas auditadas")

t3s = (BASE / "gfx/meio_sombra.t3s").read_text().splitlines()
chk("rgba5551" in t3s[0], "meio_sombra rgba5551")
chk(t3s[-4:] == ["meio_sombra_14.png", "meio_sombra_15.png",
                  "meio_sombra_16.png", "meio_sombra_17.png"],
    "meio_sombra com meios S no fim")
chk(len(t3s) == 19, "meio_sombra 18 frames")
for i in range(14, 18):
    p = BASE / "gfx" / ("meio_sombra_%d.png" % i)
    chk(p.exists() and 150 <= Image.open(p).height <= 168,
        p.name + " altura da referencia")
# genericos aparados: conteudo identico ao backup
for i in range(14):
    arq = "meio_sombra_%02d.png" % i
    novo = Image.open(BASE / "gfx" / arq).convert("RGBA")
    velho = Image.open(BASE / "tools" /
                       "backup-meio-sombra-antes-v173-2026-12-23" /
                       arq).convert("RGBA")
    bb = velho.getchannel("A").getbbox()
    chk(novo.tobytes() ==
        velho.crop((bb[0], bb[1], bb[2], velho.height)).tobytes(),
        arq + " aparo com conteudo identico")
    chk(abs((bb[0] + bb[2]) / 2 - velho.width / 2) <= 0.5,
        arq + " centro preservado <=0,5px")
z = zipfile.ZipFile(BASE / "gfx.zip")
zn = set(z.namelist())
chk(all("gfx/meio_sombra_%d.png" % i in zn for i in range(14, 18)),
    "gfx.zip com os meios S")
chk(z.read("gfx/meio_sombra.t3s").decode().splitlines()[-4:] ==
    ["meio_sombra_14.png", "meio_sombra_15.png",
     "meio_sombra_16.png", "meio_sombra_17.png"],
    "gfx.zip com meio_sombra.t3s atualizado")
chk(len(zn) == 1612, "gfx.zip 1612 entradas")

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
rects_antes = [Image.open(BASE / "tools" /
                "backup-meio-sombra-antes-v173-2026-12-23" /
                ("meio_sombra_%02d.png" % i)).size
               for i in range(14)]
chk(any(cabe(rects, 1024, 512, k) for k in chaves),
    "meio_sombra cabe 1024x512 maxrects (heap sem aumento)")
chk(any(cabe(rects_antes, 1024, 512, k) for k in chaves),
    "meio_sombra ja era 1024x512 antes (sem degrau novo)")
chk(skyline(rects_antes) == 676 and skyline(rects) == 660,
    "meio_sombra skyline 676 -> 660")
print("meio_sombra area %d -> %d, skyline %d -> %d" % (
    sum(w * h for w, h in rects_antes),
    sum(w * h for w, h in rects),
    skyline(rects_antes), skyline(rects)))

def silhueta(arq, W=720, H=440):
    im = Image.open(BASE / "gfx" / arq).convert("RGBA")
    w = max(1, round(im.width * H / im.height))
    im = im.resize((w, H))
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    canvas.alpha_composite(im, ((W - w) // 2, 0))
    return [v > 28 for v in canvas.getchannel("A").getdata()]

def saltos(seq):
    sils = [silhueta(ARQ_SD[t]) for t in seq]
    out = []
    for i in range(len(sils)):
        a, b = sils[i], sils[(i + 1) % len(sils)]
        uniao = sum(1 for x, y in zip(a, b) if x or y)
        dif = sum(1 for x, y in zip(a, b) if x != y)
        out.append(dif / uniao if uniao else 0.0)
    return out

sa = saltos(["C1", "C1", "C2", "C3", "C2", "C1", "C2", "CM", "CM"] * 2)
sd = saltos(["C1", "S00", "C2", "C3", "C2", "S01", "S02", "CM", "S03"] * 2)
print("correr forma padrao salto medio %.3f->%.3f max %.3f->%.3f" %
      (statistics.mean(sa), statistics.mean(sd), max(sa), max(sd)))
chk(statistics.mean(sd) < statistics.mean(sa),
    "correr salto medio menor")
chk(max(sd) <= max(sa) + 1e-9, "correr salto max nao piora")

print("correr forma padrao Sombra v173: %d/%d ok" % (ok, tot))
raise SystemExit(0 if ok == tot else 1)
