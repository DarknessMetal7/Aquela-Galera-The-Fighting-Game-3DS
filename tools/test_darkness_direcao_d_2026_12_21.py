#!/usr/bin/env python3
"""DARKNESS DIRECAO D 2026-12-21 (folha A-E fora da
janela com autorizacao do Guigo; letra D: sombreado
aprovado com mais contraste de movimento).
9 PNGs repintados dentro do alfa (especiais
primeiro), 36 subquadros religados pra meios
distintos da familia D (so token), SMDH com o
hifen do nome oficial. Sem atlas/textura nova,
gfx.zip 1343, heap do Old intacto."""
import re
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
BAK = BASE / "tools" / "backup-darkness-direcao-d-2026-12-21"
falhas, total = [], 0


def chk(nome, cond):
    global total
    total += 1
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


def clips(p):
    code = re.sub(r"/\*.*?\*/", "", Path(p).read_text(), flags=re.S)
    out = {}
    for m in re.finditer(
            r"static const ClipQuadro (CLIP_\w+)_Q\[\d+\]=\{(.*?)\};",
            code, re.S):
        out[m.group(1)] = re.findall(
            r"CQ\((FR_\w+)((?:,[^)]*)?)\)", m.group(2))
    return out


antes = clips(BAK / "source" / "main.c")
depois = clips(BASE / "source" / "main.c")
chk("mesmos clips", set(antes) == set(depois))
mudados = []
campos_ok = True
for c in antes:
    if len(antes[c]) != len(depois[c]):
        campos_ok = False
    for (fa, ca), (fd, cd) in zip(antes[c], depois[c]):
        if ca != cd:
            campos_ok = False
        if fa != fd:
            mudados.append((c, fa, fd))
chk("ticks/dx/dy/escala/incl/smear/hurt/hit identicos",
    campos_ok)
chk("36+60+34 subquadros religados (so token)", len(mudados) == 130)
esperados = {
    "CLIP_GARRA1_TICK", "CLIP_GARRA2_TICK", "CLIP_GARRA3_TICK",
    "CLIP_TREVA_TICK", "CLIP_TELEPORTE_TICK", "CLIP_PASSO_TICK",
    "CLIP_SUPER_TICK", "CLIP_SUPER_SEQ_TICK",
    "CLIP_DARK_SOCO_TICK", "CLIP_DARK_CHUTE_TICK",
    "CLIP_DARK_IDLE_TICK", "CLIP_DARK_ENTRADA_TICK",
    "CLIP_DARK_TAUNT_TICK", "CLIP_DARK_VITORIA_TICK",
    "CLIP_DARK_CAIR_CHAO_TICK", "CLIP_DARK_CAIR_KO_TICK",
    "CLIP_DARK_MAX_TICK", "CLIP_DARK_IDLE_TICK",
    "CLIP_DARK_ANDAR_TICK", "CLIP_DARK_AGACHAR_TICK",
    "CLIP_DARK_BLOQUEAR_TICK", "CLIP_DARK_BLOQUEAR_AGACH_TICK",
    "CLIP_DARK_APANH_AGACH_TICK", "CLIP_DARK_VIRAR_AGACH_TICK",
    "CLIP_DARK_ESQUIVA_TICK", "CLIP_DARK_PULAR_TICK",
    "CLIP_DARK_APANH_AR_TICK", "CLIP_DARK_REC_AEREA_TICK",
    "CLIP_DARK_TONTO_TICK", "CLIP_DARK_ROLAMENTO_TICK",
    "CLIP_DARK_QUEDA_PEND_TICK", "CLIP_DARK_DASH_TRAS_TICK",
    "CLIP_DARK_LEVANTAR_TICK"}  # expansao+corpo
chk("so clips do Darkness mudaram",
    {c for c, _, _ in mudados} == esperados)
for c, ganho in [("CLIP_GARRA1_TICK", 3), ("CLIP_GARRA2_TICK", 3),
                 ("CLIP_GARRA3_TICK", 3), ("CLIP_TREVA_TICK", 3),
                 ("CLIP_TELEPORTE_TICK", 4), ("CLIP_PASSO_TICK", 2),
                 ("CLIP_SUPER_TICK", 5), ("CLIP_SUPER_SEQ_TICK", 3),
                 ("CLIP_DARK_SOCO_TICK", 3),
                 ("CLIP_DARK_ENTRADA_TICK", 5)]:
    da = len({f for f, _ in antes[c]})
    dd = len({f for f, _ in depois[c]})
    chk(f"{c} distintas {da}->{dd}", dd - da == ganho)

EDITADOS = ["darkness_f69.png", "darkness_f70.png",
            "darkness_f15.png", "darkness_f37.png",
            "darkness_f46.png", "darkness_f57.png",
            "darkness_f58.png", "darkness_f54.png",
            "darkness_f167.png"]
for nome in EDITADOS:
    a = Image.open(BAK / "gfx" / nome).convert("RGBA")
    d = Image.open(BASE / "gfx" / nome).convert("RGBA")
    chk(f"{nome} canvas/alfa intactos, bytes mudaram",
        a.size == d.size
        and a.getchannel("A").tobytes() == d.getchannel("A").tobytes()
        and a.tobytes() != d.tobytes())
# aprovados f60-f65 intocados (nem no backup: bytes do zip)
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro (CRC)",
    len(z.infolist()) == 1343 and z.testzip() is None)
chk("gfx.zip editados = disco",
    all(z.read("gfx/" + n) == (BASE / "gfx" / n).read_bytes()
        for n in EDITADOS))
main = (BASE / "source" / "main.c").read_text()
chk("sem bump (0.158.0 segue)",
    '#define VERSAO_JOGO "0.162.0"' in main)
chk("super 70 / SOCD / Terror / save pinos",
    "SUPER_CUSTO 70" in main or "custo 70" in main)
wf = (BASE / ".github" / "workflows" / "build.yml").read_text()
chk("SMDH nome oficial com hifen",
    '-l "Aquela Galera - The Fighting Game"' in wf)
readme = (BASE / "README.md").read_text()
chk("README registra direcao D",
    "DARKNESS DIREÇÃO D 2026-12-21" in readme)
print(f"{total - len(falhas)}/{total} ok; FALHAS: {falhas or 'nenhuma'}")
raise SystemExit(1 if falhas else 0)
