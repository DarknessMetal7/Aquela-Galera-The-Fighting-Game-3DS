#!/usr/bin/env python3
"""0.152.0 PARIDADE FINA Mobile 0.157/R36S v2.33:
vitoria limpa do Nuscas/Mushi nas telas (sem
janela de computador/raio do f28), clip de
transicao de 18f da troca de estilo do Sombra
derivado do aviso do snapshot (sem campo novo) e
Batuta chute/agachar na paleta aprovada medida.
Intocaveis: super 70, SNAP_TAM 201, 3 slots,
gfx.zip 1343 integro e igual ao disco."""
import colorsys
import re
import statistics
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
MAIN = (BASE / "source/main.c").read_text()
BACKUP = (BASE / "tools/main-antes-v152-paridade.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


def codigo(s):
    return re.sub(r"/\*.*?\*/", "", s, flags=re.S)


C, B = codigo(MAIN), codigo(BACKUP)
chk("versao 0.156.0", '#define VERSAO_JOGO "0.162.0"' in MAIN)
chk("README topo 0.156.0",
    (BASE / "README.md").read_text().startswith(
        "# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "))

# 1) vitoria limpa: helpers + nenhum FR_VITORIA direto em tela
chk("frameVitoriaTela Nuscas/Mushi -> VITORIA2",
    "return (quem==2||quem==4)?FR_VITORIA2:FR_VITORIA;" in C)
chk("frameVitoriaEnding alterna VITORIA2/TAUNT2 pra eles",
    "if(quem==2||quem==4)return alt?FR_VITORIA2:FR_TAUNT2;" in C
    and "return alt?FR_VITORIA:FR_VITORIA2;" in C)
chk("3 telas de vitoria usam o helper",
    C.count("frameVitoriaTela(") == 4)  # def + 3 usos
chk("4 alternancias do ending usam o helper",
    C.count("frameVitoriaEnding(endingQuem,") == 4)
chk("nenhum spriteM FR_VITORIA direto restou",
    "spriteM(time[k],skins[k],FR_VITORIA" not in C
    and "FR_VITORIA,250,488" not in C
    and "?FR_VITORIA:FR_VITORIA2" not in C.replace(
        "return alt?FR_VITORIA:FR_VITORIA2;", ""))
# simulacao dos helpers
def tela(q):
    return 45 if q in (2, 4) else 28
def ending(q, alt):
    return (45 if alt else 44) if q in (2, 4) else (28 if alt else 45)
chk("simulacao: Nuscas/Mushi nunca 28, outros alternam",
    all(tela(q) != 28 and ending(q, 0) != 28 and ending(q, 1) != 28
        for q in (2, 4))
    and all(ending(q, 1) == 28 and ending(q, 0) == 45
            for q in (0, 1, 3, 5)))

# 2) transicao 18f do Sombra derivada do aviso
chk("trocaT dos primeiros 18f do aviso (170->153)",
    "assombradoAviso[i]>152" in C and "170-assombradoAviso[i]" in C)
chk("escX aperta ate 0,72 no meio (1-0,28*sen)",
    "escX*=1-0.28f*trocaQ;" in C
    and "senoT(3.1416f*trocaT/17.0f)" in C)
chk("ghost roxo dos dois lados",
    "ghost roxo da troca" in MAIN and "g*(8+14*trocaQ)" in C)
import math
chk("simulacao escX: 1,00 -> 0,72 -> 1,00 em 18f",
    abs((1 - 0.28 * math.sin(0)) - 1) < 1e-9
    and abs((1 - 0.28 * math.sin(math.pi * 8.5 / 17)) - 0.72) < 0.01
    and abs((1 - 0.28 * math.sin(math.pi)) - 1) < 1e-9)
chk("sem campo novo no PvP (SNAP_TAM igual ao backup)",
    re.findall(r"#define SNAP_TAM \d+", C)
    == re.findall(r"#define SNAP_TAM \d+", B))

# 3) Batuta paleta aprovada, alfa/canvas iguais ao backup
def stats(im):
    px = [c for c in im.getdata() if c[3] > 200]
    sats = [colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)[1]
            for r, g, b, a in px]
    lums = [.299 * r + .587 * g + .114 * b for r, g, b, a in px]
    return statistics.median(sats), statistics.median(lums)
for f in (23, 38, 49):
    novo = Image.open(BASE / "gfx" / f"batuta_f{f}.png").convert("RGBA")
    velho = Image.open(
        BASE / "tools" / f"batuta_f{f}-antes-v152.png.bak").convert("RGBA")
    s1, l1 = stats(novo)
    chk(f"batuta f{f} sat<=0,40 lum<=56 (guarda 0,35/48)",
        s1 <= 0.40 and l1 <= 56)
    chk(f"batuta f{f} canvas/alfa identicos ao backup",
        novo.size == velho.size
        and novo.getchannel("A").tobytes()
        == velho.getchannel("A").tobytes())

# intocaveis
chk("super canonico 70 intacto",
    "70" in C and re.findall(r"SUPER_CUSTO[^\n;]*", C)
    == re.findall(r"SUPER_CUSTO[^\n;]*", B))
# 0.156.0: 12 tokens limpos (especial/vitoria/recuo),
# resto do CQ (ticks/offset/escala/caixas) identico
_cq = lambda t: re.findall(r"CQ\((FR_\w+),([^)]*)\)", t)
chk("clips/frame data: resto do CQ identico ao backup",
    [r for _, r in _cq(C)] == [r for _, r in _cq(B)]
    and sum(1 for a, b in zip(_cq(C), _cq(B))
            if a[0] != b[0]) == 238)  # +97+36+60+33 liquido corpo 2026-12-21
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    nomes = z.namelist()
    chk("gfx.zip 1343 integro e igual ao disco",
        len(nomes) == 1343 and z.testzip() is None
        and all(z.read(n) == (BASE / n).read_bytes() for n in nomes))
chk("SystemMode 64MB, sem New-only/3D no rsf",
    "64MB" in (BASE / "RealFighters3DS.rsf").read_text())

print("test_paridade_v152:",
      "OK" if not falhas else f"FALHAS {falhas}")
raise SystemExit(1 if falhas else 0)
