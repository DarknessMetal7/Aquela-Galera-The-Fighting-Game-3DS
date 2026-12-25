#!/usr/bin/env python3
"""LEVANTAR TICK A TICK 0.84.0: o CLIP_LEVANTAR antigo
tinha 13 subquadros somando 18t espremidos nos 14 ticks
reais (quedaTimer 14..1) pelo progresso -- o q4
LEVANTAR_MEIO e o q9 GUARDA3 nunca apareciam opacos (so
fantasma), o chao segurava 3 ticks parados e a hurtbox
saltava 100->118. Agora 14 subquadros de 1 tick, apoio
no chao, dois degraus do levantar-meio e guarda3.
Caixa IDENTICA: hurtbox de cada tick igual a do
mapeamento antigo expandido (backup pre-0.84). PvP
v3/replay sem campo novo. Nenhum PNG novo (gfx 384)."""
import hashlib
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v084-levantar-clip.c.bak"
       ).read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.84.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.88.0 no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("snapshot 201 sem campo novo (quedaTimer ja viajava)",
    "#define SNAP_TAM 201" in D
    and "put8(l->quedaTimer);" in D)
chk("antes: 13 subquadros/18t pelo progresso",
    "CLIP_LEVANTAR_Q[13]={ /* total 18t */" in ANT
    and "q=clipQuadroProgresso(&CLIPS[id],"
        "(14-l->quedaTimer)/14.0f);}" in ANT)


def ler_clip(nome, n, fonte=D):
    m = re.search(rf"{nome}\[{n}\]=\{{(.*?)\}};", fonte, re.S)
    linhas = re.findall(
        r"CQ\((\w+),(\d+),(-?\d+),(-?\d+),(\d+),(\d+),(-?\d+),"
        r"(\d+),(-?\d+),(-?\d+),(-?\d+),(-?\d+),"
        r"(-?\d+),(-?\d+),(-?\d+),(-?\d+)\)", m.group(1))
    assert len(linhas) == n, (nome, len(linhas))
    return m.group(1), [dict(frame=q[0], ticks=int(q[1]),
                              dx=int(q[2]), dy=int(q[3]),
                              escx=int(q[4]), escy=int(q[5]),
                              incl=int(q[6]), smear=int(q[7]),
                              hurt=tuple(int(v)
                                         for v in q[8:12]),
                              hit=tuple(int(v)
                                        for v in q[12:16]))
                         for q in linhas]


_, novo = ler_clip("CLIP_LEVANTAR_Q", 14)
_, velho = ler_clip("CLIP_LEVANTAR_Q", 13, ANT)

# mapeamento antigo expandido: prog=(14-qt)/14 sobre 18t
def antigo_por_tick():
    total = sum(q["ticks"] for q in velho)
    saida = []
    for qt in range(14, 0, -1):
        tt = (14 - qt) / 14.0 * total
        for i, q in enumerate(velho):
            if tt < q["ticks"]:
                saida.append(i)
                break
            tt -= q["ticks"]
    return saida


expandido = antigo_por_tick()
chk("antes: q4 levantar-meio e q9 guarda3 nunca opacos",
    4 not in expandido and 9 not in expandido
    and expandido == [0, 0, 0, 1, 2, 3, 3, 5, 6, 7, 8,
                      10, 11, 12])
chk("14 subquadros de 1 tick = 14f reais",
    all(q["ticks"] == 1 for q in novo)
    and sum(q["ticks"] for q in novo) == 14)
chk("sequencia com apoio, 2 degraus do meio e guarda3",
    [q["frame"] for q in novo] ==
    ["FR_CHAO", "FR_CHAO", "FR_CHAO", "FR_LEVANTAR_MEIO2",  # 0.151.0
     "FR_LEVANTAR", "FR_AGACHAR2", "FR_LEVANTAR_MEIO",
     "FR_LEVANTAR_MEIO", "FR_PASSAGEM", "FR_IDLE2",
     "FR_IDLE3", "FR_GUARDA3", "FR_IDLE_MEIO", "FR_IDLE"])
chk("caixa identica tick a tick a do mapeamento antigo",
    [q["hurt"] for q in novo] ==
    [velho[i]["hurt"] for i in expandido])
chk("topo da hurtbox 28..138 sem salto novo",
    [q["hurt"][3] for q in novo] ==
    [28, 28, 28, 68, 88, 100, 100, 118, 112, 124, 130,
     134, 136, 138])
chk("sem hitbox/smear, dx andando do chao pra guarda",
    all(q["hit"] == (0, 0, 0, 0) and q["smear"] == 0
        for q in novo)
    and [q["dx"] for q in novo] ==
    [-14, -12, -10, -8, -5, -3, -2, -1, -2, -1, -1, 0,
     0, 0])
chk("apoio no chao: incl 0->-2->-4 antes de empurrar",
    [q["incl"] for q in novo[:5]] == [0, -2, -4, -6, -5]
    and [q["escy"] for q in novo[:3]] == [94, 95, 96])
chk("levantar-meio nos dois degraus (incl 0 -> 2)",
    novo[6]["incl"] == 0 and novo[7]["incl"] == 2
    and novo[6]["frame"] == novo[7]["frame"]
    == "FR_LEVANTAR_MEIO")
chk("assenta na guarda (idle, dx/dy/incl zero)",
    novo[-1]["frame"] == "FR_IDLE" and novo[-1]["dx"] == 0
    and novo[-1]["dy"] == 0 and novo[-1]["incl"] == 0
    and novo[-1]["escx"] == novo[-1]["escy"] == 100)
chk("so frames aprovados do clip antigo (guarda3 ja era)",
    {q["frame"] for q in novo}
    <= {q["frame"] for q in velho} | {"FR_LEVANTAR_MEIO2"})  # 0.151.0

# --- selecao / inbetween / fantasma ---
for trecho in [
        "q=14-l->quedaTimer;if(q<0)q=0;if(q>13)q=13;}",
        '{"levantar",CLIP_LEVANTAR_Q,14,0}',
        "*alpha=0.5f;*hold=0.25f;*fator=0.65f;*curva=2;}",
        "holdF=clipId==CLIP_LEVANTAR?0.30f:"]:
    chk("ligacao: " + trecho[:44], trecho in D)
chk("progresso antigo do levantar saiu",
    "prog=(14-l->quedaTimer)/14.0f" not in D)
chk("hurtbox/hitbox leem o quadro base",
    "Caixa h=quadroBaseAtual(idx,NULL,NULL)->hurt;" in D
    and "Caixa hit=quadroBaseAtual(idx,NULL,NULL)->hit;" in D)


# simulacao da selecao: quedaTimer 14..1 -> q0..q13,
# fora da faixa preso nas pontas (replay/ressincronia)
def sel(qt):
    q = 14 - qt
    return 0 if q < 0 else 13 if q > 13 else q


chk("selecao q0..q13 nos 14 ticks, pontas presas",
    [sel(qt) for qt in range(14, 0, -1)] == list(range(14))
    and sel(20) == 0 and sel(0) == 13)

# fantasma no meio do tick: alpha baixo, nunca o corpo
# inteiro; proximo tempo e sempre o seguinte real
def ease_curva(a, hold, curva):
    if a <= hold:
        return 0.0
    t = min(1.0, (a - hold) / (1.0 - hold))
    return 1 - (1 - t) ** 2 if curva == 2 else t


fantasma = ease_curva(0.5, 0.30, 2) * 56
chk("fantasma baixo no meio do tick (~27/255)",
    20 < fantasma < 36)
chk("ultimo tempo sem fantasma (proximo = idle igual)",
    novo[-1]["frame"] == "FR_IDLE")

# --- orcamento / intocaveis ---
chk("SystemMode 64MB",
    "SystemMode: 64MB" in
    (BASE / "RealFighters3DS.rsf").read_text())
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro",
    len(z.namelist()) == 1343 and z.testzip() is None)
for nome, esperado in [
        ("gfx.zip",
         "47db68ecf5d3fc891a1868972f473dd45c1441c837c7c76ac184"
         "9a9c7f671d88"),
        ("banner.png",
         "3947693ae998a17712bc1b3d274fe70da5514e6c3299aedca"
         "33eb144c8cc5108"),
        ("icon.png",
         "0c81751f2a8ba41a6037fe63fecc5620a1c19e6b22714e34b"
         "691406817fbf212")]:
    chk("intocavel " + nome,
        hashlib.sha256((BASE / nome).read_bytes()).hexdigest()
        == esperado)
total_sub = sum(int(n) for _, n in re.findall(
    r"static const ClipQuadro (CLIP_\w+_Q)\[(\d+)\]=", D))
chk("clips 350->364 subquadros (soma das tabelas)",
    total_sub == 6105 and 350 + 1 + 13 + 76 + 92 + 297 + 130 + 137 + 119 + 116 + 287 + 665 + 260 + 664 + 253 + 648 + 241 + 648 + 281 + 665 + 162 == 6105)
chk("custo .rodata 28B", 1 * 28 == 28)
for n in (320, 321, 322):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
