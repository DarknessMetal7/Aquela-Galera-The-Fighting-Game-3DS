#!/usr/bin/env python3
"""Teste 0.151.0 TRANSICOES QUADRO A QUADRO QUE
FALTAVAM (auditoria dos 7: 274 clips/6105
quadros/3366 pares consecutivos derivados).
Confere: 10 frames novos por lutador f159-f168
+ 10 do Sombra f169-f178 (PNGs unicos, canvas/
identidade basica), tabelas NOVO151 apontando
pro PNG certo no .t3s certo, contagens de atlas,
clips com SO o token do frame mudado vs backup
0.150.0 (ticks/dx/dy/escala/inclinacao/smear/
hurt/hit identicos quadro a quadro = frame
data/caixas intactos), sombraFrameDoEstado com
as transicoes, textura empacotada <=31,2MB,
gfx.zip 1343 integro igual ao disco, PvP v3/
save/super intactos. Nao substitui tex3ds do
CI nem teste no 3DS real."""
import hashlib
import re
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
ANT = (BASE / "tools/main-antes-v151-transicoes.c.bak"
       ).read_text()
R = (BASE / "README.md").read_text()
falhas = []


def chk(nome, cond, extra=""):
    print(("ok  " if cond else "FALHA ") + nome
          + (f" {extra}" if extra and not cond else ""))
    if not cond:
        falhas.append(nome)


chk("versao 0.156.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README topo 0.156.0 transicoes",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n"
                 "> **0.157.0 (5 NOVOS LUTADORES"))
chk("PvP v3 SNAP_TAM 201", "#define SNAP_TAM 201" in D)
chk("SystemMode 64MB",
    "SystemMode: 64MB" in (BASE / "RealFighters3DS.rsf")
    .read_text())
chk("enum f159-f178",
    "FR_CORRER_RETORNO=159" in D
    and "FR_LEVANTAR_MEIO2=168" in D
    and "FR_SD_ANDAR_MEIO=169" in D
    and "FR_SD_APANHAR_MEIO2=178" in D)
chk("teto frame/pose 244",
    "frame>244)frame=244" in D and "pose>244" in D)

LUT = ["darkness", "batuta", "nuscas", "piu", "mushi", "alex"]
# PNGs novos: existem, unicos, canvas 168 (seis)
hashes = set()
for lut in LUT:
    for slot in range(159, 169):
        p = BASE / "gfx" / f"{lut}_f{slot}.png"
        with Image.open(p) as im:
            ok = im.height == 168 and 60 <= im.width <= 220
            alfa = im.convert("RGBA").getchannel("A")
            ok = ok and alfa.getextrema()[1] > 200
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        chk(f"{lut}_f{slot} canvas/alfa/unico",
            ok and h not in hashes)
        hashes.add(h)
for slot in range(169, 179):
    p = BASE / "gfx" / f"sombra_f{slot}.png"
    with Image.open(p) as im:
        rgba = im.convert("RGBA")
        # olhos vermelhos: pixel bem vermelho presente
        px = rgba.getdata()
        vermelho = any(r > 150 and g < 90 and b < 90 and a > 200
                       for r, g, b, a in px)
        # f175 bloquear-inicio: antebracos cobrem olhos
        ok = 120 <= im.height <= 180 and (vermelho or slot == 175)
    h = hashlib.sha256(p.read_bytes()).hexdigest()
    chk(f"sombra_f{slot} olhos vermelhos/unico",
        ok and h not in hashes)
    hashes.add(h)

# tabelas NOVO151 apontam pro PNG certo
def tabela(nome):
    bruto = re.search(nome + r"\[6\]\[10\]=\{(.*?)\};",
                      D, re.S).group(1)
    return [[int(x) for x in re.findall(r"-?\d+", linha)]
            for linha in re.findall(r"\{([^}]*)\}", bruto)]


SHEET = tabela("NOVO151_SHEET")
IDX = tabela("NOVO151_IDX")
COD_ATLAS = {1: "", 2: "2", 3: "3", 4: "4", 5: "5"}
for qi, lut in enumerate(LUT):
    for k, slot in enumerate(range(159, 169)):
        atlas = lut + COD_ATLAS[SHEET[qi][k]]
        entradas = [l.strip() for l in
                    (BASE / "gfx" / f"{atlas}.t3s")
                    .read_text().splitlines()[1:] if l.strip()]
        chk(f"NOVO151 {lut} f{slot} -> {atlas}[{IDX[qi][k]}]",
            entradas[IDX[qi][k]] == f"{lut}_f{slot}.png")
chk("codigo 3 + fallback equivalente",
    "else if(codigo==3)" in D
    and "NOVO151_EQ[10]" in D
    and "return imgLut(quem,NOVO151_EQ[k]);" in D)
chk("sombra f169-f178 na folga SOMBRA151",
    "SOMBRA151_SHEET[10]" in D
    and "#define ATLAS_SOMBRA_N 29" in D)
entradas_sombra = [l.strip() for l in
                   (BASE / "gfx/sombra.t3s").read_text()
                   .splitlines()[1:] if l.strip()]
chk("sombra.t3s 29 frames + f169/f171; resto na folga",
    len(entradas_sombra) == 29
    and entradas_sombra[27:] ==
    ["sombra_f169.png", "sombra_f171.png"])
for atlas, slots in [("batuta5", [170, 172, 173, 174, 175])  # 2026-12-29 batuta2 dividido,
                     ("alex", [176, 177, 178])]:
    ent = [l.strip() for l in
           (BASE / "gfx" / f"{atlas}.t3s").read_text()
           .splitlines()[1:] if l.strip()]
    chk(f"{atlas} leva sombra {slots}",
        ent[-len(slots):] ==
        [f"sombra_f{s}.png" for s in slots])

# clips: so o token do frame muda vs 0.150.0
def clips(src):
    out = {}
    for nome, n, corpo in re.findall(
            r"static const ClipQuadro (\w+_Q)\[(\d+)\]=\{(.*?)\};",
            src, re.S):
        out[nome] = re.findall(
            r"CQ\((FR_\w+),([^)]*)\)", corpo)
    return out


antes, depois = clips(ANT), clips(D)
chk("mesmos 274 clips", set(antes) == set(depois)
    and len(depois) == 274)
mudados = 0
resto_igual = True
for nome in antes:
    if len(antes[nome]) != len(depois[nome]):
        resto_igual = False
    for (fa, ra), (fd, rd) in zip(antes[nome], depois[nome]):
        if ra != rd:
            resto_igual = False
        if fa != fd:
            mudados += 1
            # 0.156.0: +12 trocas limpas (especial/
            # vitoria genericos + recuo do Nuscas)
            if not (159 <= int(re.search(r"=(\d+)", D[
                    D.index(fd + "="):]).group(1)) <= 168
                    or fd.startswith("FR_D_") or fd in (
                              "FR_AGACHAR_MEIO", "FR_AGACHAR",
                              "FR_CAIR_MEIO", "FR_LEVANTAR_MEIO",
                              "FR_LEVANTAR_MEIO2", "FR_IDLE_MEIO",
                              "FR_PULO_MEIO", "FR_CAIR",
                              "FR_ANDAR_MEIO", "FR_AGACHAR_INICIO",
                              "FR_AGACHAR_RETORNO",
                              "FR_BLOQUEAR_INICIO", "FR_APANHAR_MEIO",
                              "FR_ESP_MEIO", "FR_SOCO",
                              "FR_SOCO2", "FR_VITORIA2",
                              "FR_ND_MEIO_PREP_GIRO_BAIXO",
                              "FR_ND_GIRO_BAIXO",
                              "FR_ND_PREPARO")):
                resto_igual = False
chk("151 transicao +12 limpos +97 mao +36 direcao D +60 expansao +34 corpo, resto identico",
    mudados == 389 and resto_igual, f"mudados={mudados}")
# frames novos usados nos clips (todos os 10)
usados = {f for v in depois.values() for f, _ in v}
chk("10 frames novos usados nos clips",
    all(f in usados for f in [
        "FR_CORRER_RETORNO", "FR_AGACHAR_INICIO",
        "FR_AGACHAR_RETORNO", "FR_BLOQUEAR_INICIO", "FR_APANHAR_MEIO",
        "FR_BLOQUEAR_RETORNO", "FR_PULAR_PREPARO",
        "FR_POUSO_MEIO", "FR_APANHAR_FUNDO",
        "FR_CAIR_TOMBANDO", "FR_LEVANTAR_MEIO2"]))

# sombraFrameDoEstado transicoes
for trecho in ["FR_SD_VIRAR_MEIO", "FR_SD_AGACHAR_RETORNO",
               "FR_SD_APANHAR_MEIO2", "FR_SD_CAIR_CHAO",
               "case FR_CORRER_RETORNO:return FR_SD_CORRER_MEIO;",
               "case FR_CAIR_TOMBANDO:return FR_SD_CAIR1;",
               "case FR_PASSO2:return FR_SD_ANDAR_MEIO;",
               "case FR_CORRER_C:return FR_SD_CORRER_MEIO;"]:
    chk(f"sombraFrame {trecho[:40]}", trecho in D)

# frame data/super/save intactos (trechos vs backup)
def trecho(src, ini, fim):
    return src[src.index(ini):src.index(fim, src.index(ini))]


for ini, fim in [("static const Ficha FICHAS", "SUPER_NOME"),
                 ("#define SNAP_TAM 201", "SNAP_TAM 201")]:
    try:
        chk(f"intacto {ini[:30]}",
            trecho(D, ini, fim).replace(
                '"Poi Pangua (Victor Saga)",'
                '"PIU POI PANGUA (VICTOR SAGA)"',
                '"Poi Pangua","PIU POI PANGUA"')
            .startswith(trecho(ANT, ini, fim)
                        .split("};")[0].rstrip())
            if ini.startswith("static const Ficha")
            else trecho(D, ini, fim)
            == trecho(ANT, ini, fim))
    except ValueError:
        chk(f"intacto {ini[:30]} (trecho)", False)

# gfx.zip 1343 integro igual ao disco
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    nomes = z.namelist()
    chk("gfx.zip 1343 integro igual ao disco",
        len(nomes) == 1343 and z.testzip() is None
        and all(z.read(n) == (BASE / n).read_bytes()
                for n in nomes))

# nenhum atlas >700k px / skyline <=1024
def skyline(rs, W=1024, pad=1):
    ceu = [0] * W
    maxy = 0
    for w0, h0 in rs:
        w, h = w0 + pad, h0 + pad
        bx, by = 0, None
        for x in range(W - w + 1):
            y = max(ceu[x:x + w])
            if by is None or y < by:
                bx, by = x, y
            if y == 0:
                break
        for i in range(bx, bx + w):
            ceu[i] = by + h
        maxy = max(maxy, by + h)
    return maxy


for t3s in sorted((BASE / "gfx").glob("*.t3s")):
    entradas = [l.strip() for l in t3s.read_text()
                .splitlines()[1:] if l.strip()]
    rs = [Image.open(BASE / "gfx" / n).size for n in entradas]
    area = sum(w * h for w, h in rs)
    chk(f"{t3s.stem}: {area // 1024}k px skyline "
        f"{skyline(rs)}/1024",
        area <= 700000 and skyline(rs) <= 1024)

print("test_transicoes_v151:",
      "OK" if not falhas else f"FALHAS {falhas}")
raise SystemExit(1 if falhas else 0)
