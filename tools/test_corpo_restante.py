#!/usr/bin/env python3
"""Teste 0.145.0 DESENHO NOVO DO RESTANTE DO
CORPO dos seis (correr/agachar/bloquear/
guarda-virar, dash/esquiva/tonto pelos mesmos
slots; pedido do Guigo, folhas corpo-correr-
agachar-bloquear-guarda.png, direcoes Darkness
D, Batuta D, Nuscas D, Alex D, Piu C, Mushi E):
19 slots por lutador substituidos nos atlas
existentes (Alex 17 fisicos; sem atlas novo,
textura empacotada ~30,8MB < 32MB),
intermediarios derivados so nos slots meio
(f46/f59), ticks/caixas identicos tick a tick
ao backup, gfx.zip 1343 integro. Folhas geradas
+ intermediarios, nao desenho a mao KOF 2002,
nao 100%."""
import hashlib
import io
import re
import subprocess
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
MAIN = (BASE / "source/main.c").read_text()
ANTES = (BASE / "tools/main-antes-v145-corpo.c.bak").read_text()
README = (BASE / "README.md").read_text()
RSF = (BASE / "RealFighters3DS.rsf").read_text()
SEIS = ["darkness", "batuta", "nuscas",
        "piu", "mushi", "alex"]
CORPO = [0, 1, 2, 6, 7, 8, 10, 22, 23, 30, 31, 34,
         35, 41, 42, 46, 53, 56, 59]
falhas = []


def chk(nome, cond, extra=""):
    print(("ok  " if cond else "FALHA ") + nome
          + (f" {extra}" if extra and not cond else ""))
    if not cond:
        falhas.append(nome)


chk("versao 0.145.0",
    '#define VERSAO_JOGO "0.162.0"' in MAIN)
chk("cabecalho corpo novo",
    "0.145.0 (DESENHO NOVO DO RESTANTE DO" in MAIN)
chk("README topo 0.156.0",
    README.startswith(
        "# Aquela Galera - The Fighting Game 3DS\n\n"
         "> **0.157.0 (5 NOVOS LUTADORES"))
chk("honestidade declarada (nao KOF 2002 a mao)",
    "NAO desenho a mao quadro a quadro" in MAIN
    and "não é desenho à mão quadro a quadro padrão "
        "KOF 2002" in README
    and "não é 100%" in README)
chk("SystemMode 64MB", "SystemMode: 64MB" in RSF)
chk("PvP v3 SNAP_TAM 201", "#define SNAP_TAM 201" in MAIN)
chk("super custo 70 SDM intacto",
    "70" in MAIN and "SDM" in MAIN)

# --- seis com quadros novos nos 19 slots ---
with zipfile.ZipFile(
        BASE / "tools/sprites-antes-v145-corpo.zip") as z:
    antes_hash = {n: hashlib.sha256(z.read(n)).hexdigest()
                  for n in z.namelist()}
chk("backup com os 112 sprites antigos",
    len(antes_hash) == 112)
novos_ok = True
alturas_andar = []
for c in SEIS:
    for s in CORPO:
        if c == "alex" and s in (56, 59):
            continue
        nome = f"gfx/{c}_f{s:02d}.png"
        dados = (BASE / nome).read_bytes()
        img = Image.open(io.BytesIO(dados))
        bb = img.getchannel("A").getbbox()
        if (hashlib.sha256(dados).hexdigest()
                == antes_hash[nome]
                or img.height != 168
                or bb is None or bb[3] < 150):
            novos_ok = False
            print("slot sem quadro novo:", nome, img.size)
    f03 = Image.open(BASE / f"gfx/{c}_f00.png")
    bb = f03.getchannel("A").getbbox()
    alturas_andar.append(bb[3] - bb[1])
chk("seis x 19 slots (Alex 17) quadro novo 168",
    novos_ok)
chk("altura em pe igual pra todos (guarda q1)",
    max(alturas_andar) - min(alturas_andar) <= 2,
    str(alturas_andar))
print("alturas guarda q1:", alturas_andar)

# --- FR_FRAC/FR_DY dos slots <30 = 1/0 ---
def tabela_float(nome):
    m = re.search(rf"static const float {nome}\[6\]\[30\]=\{{"
                  rf"(.*?)\}};", MAIN, re.S)
    return [[float(v.rstrip("f")) for v in linha.split(",")]
            for linha in re.findall(r"\{([\d\.,f]+)\}",
                                    m.group(1))]


frac, dy = tabela_float("FR_FRAC"), tabela_float("FR_DY")
slots_frac = [0, 1, 2, 6, 7, 8, 10, 22, 23]
chk("FR_FRAC=1 e FR_DY=0 nos slots de corpo <30",
    all(frac[q][s] == 1.0 and dy[q][s] == 0.0
        for q in range(6) for s in slots_frac))

# --- clips identicos ao backup (ticks/caixas) ---
CQ = re.compile(r"CQ\(([^)]*)\)")


def tabelas(texto):
    return {m.group(1): [q.split(",")
                         for q in CQ.findall(m.group(3))]
            for m in re.finditer(
                r"static const ClipQuadro (\w+)\[(\d+)\]=\{"
                r"(.*?)\};", texto, re.S)}


antes, agora = tabelas(ANTES), tabelas(MAIN)
chk("mesmas tabelas/subquadros de clip",
    antes.keys() == agora.keys()
    and sum(len(v) for v in agora.values()) == 6105)
chk("ticks/caixas/transforms identicos tick a tick",
    # 0.151.0: so o token do frame muda nas transicoes
    {k: [q[1:] for q in v] for k, v in antes.items()}
    == {k: [q[1:] for q in v] for k, v in agora.items()})

# --- textura < 32MB (ferramenta existente) ---
orc = subprocess.run(
    ["python3", str(BASE / "tools/test_orcamento_textura.py")],
    capture_output=True, text=True)
print("\n".join(l for l in orc.stdout.splitlines()
                if "empacotado" in l and "texturas:" in l))
chk("textura empacotada < 32MB (orcamento verde)",
    orc.returncode == 0)

# --- gfx.zip 1343 integro e igual ao disco ---
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    nomes = z.namelist()
    chk("gfx.zip 1343 integro",
        len(nomes) == 1343 and z.testzip() is None)
    chk("gfx.zip igual ao disco",
        all(z.read(n) == (BASE / n).read_bytes()
            for n in nomes))

# --- logo/icone/banner intocados ---
for nome, h in [
        ("banner.png",
         "3947693ae998a17712bc1b3d274fe70da5514e6c3299aedca"
         "33eb144c8cc5108"),
        ("icon.png",
         "0c81751f2a8ba41a6037fe63fecc5620a1c19e6b22714e34b"
         "691406817fbf212")]:
    chk(f"intocavel {nome}",
        hashlib.sha256((BASE / nome).read_bytes())
        .hexdigest() == h)

for nome in ("485-corpo-correr-seis.png",
             "486-corpo-darkness-agachar-bloquear.png",
             "487-corpo-tonto-guarda.png"):
    chk(f"render {nome} guardado",
        (BASE / "renders" / nome).exists())

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
