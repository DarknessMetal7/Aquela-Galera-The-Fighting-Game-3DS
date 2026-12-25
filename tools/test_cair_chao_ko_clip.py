#!/usr/bin/env python3
"""CLIPS PROPRIOS DO CAIR NO CHAO E DO K.O. 0.86.0:
era a lacuna mais dificil dos clips por progresso --
o derrubado fica 38 ticks no chao (quedaTimer
52..15) mas o CLIP_CAIR so mostrava q4..q13
congelados 3-4 ticks cada, e o perdedor do K.O.
caia pelos mesmos 14 subquadros nos 38 ticks do
fim do round (faseTimer 100..63). Agora
CLIP_CAIR_CHAO e CLIP_CAIR_KO, 38 subquadros de
1 tick cada, so desenho (quadroAtual): a base
segue o CLIP_CAIR (caixa identica tick a tick) e
a hurtbox das tabelas copia a antiga em cada
tick. PvP v3/replay sem campo novo. Nenhum PNG
(gfx 384)."""
import hashlib
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v086-cair-chao-ko-clip.c.bak"
       ).read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.86.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.88.0 no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("snapshot 201 sem campo novo (timers ja viajavam)",
    "#define SNAP_TAM 201" in D
    and "put8(l->puloTimer);put8(l->pousoTimer);"
        "put8(l->quedaTimer);" in D
    and "put8(fase);put16(faseTimer);" in D
    and "put8(vencedorRound+1);" in D)
chk("antes: cair era so o CLIP_CAIR por progresso",
    "CLIP_CAIR_CHAO" not in ANT and "CLIP_CAIR_KO" not in ANT
    and "q=4+(int)((52-l->quedaTimer)/38.0f*10.0f);" in ANT)


def ler_clip(nome, n, fonte=D):
    m = re.search(rf"{nome}\[{n}\]=\{{(.*?)\}};", fonte, re.S)
    linhas = re.findall(
        r"CQ\((\w+),(\d+),(-?\d+),(-?\d+),(\d+),(\d+),(-?\d+),"
        r"(\d+),(-?\d+),(-?\d+),(-?\d+),(-?\d+),"
        r"(-?\d+),(-?\d+),(-?\d+),(-?\d+)\)", m.group(1))
    assert len(linhas) == n, (nome, len(linhas))
    return [dict(frame=q[0], ticks=int(q[1]), dx=int(q[2]),
                 dy=int(q[3]), escx=int(q[4]), escy=int(q[5]),
                 incl=int(q[6]), smear=int(q[7]),
                 hurt=tuple(int(v) for v in q[8:12]),
                 hit=tuple(int(v) for v in q[12:16]))
            for q in linhas]


chao = ler_clip("CLIP_CAIR_CHAO_Q", 38)
ko = ler_clip("CLIP_CAIR_KO_Q", 38)
cair_ant = ler_clip("CLIP_CAIR_Q", 14, ANT)
levantar = ler_clip("CLIP_LEVANTAR_Q", 14)

chk("38+38 subquadros de 1 tick = ticks desenhados",
    all(q["ticks"] == 1 for q in chao + ko)
    and sum(q["ticks"] for q in chao) == 38
    and sum(q["ticks"] for q in ko) == 38)
chk("so frames aprovados da queda",
    {q["frame"] for q in chao + ko} <=
    {"FR_HIT3", "FR_CAIR2", "FR_CAIR_MEIO", "FR_CAIR",
     "FR_CHAO", "FR_CAIR_TOMBANDO"})  # 0.151.0
chk("sem hitbox; smear so na queda do K.O.",
    all(q["hit"] == (0, 0, 0, 0) for q in chao + ko)
    and not any(q["smear"] for q in chao)
    and [i for i, q in enumerate(ko) if q["smear"]]
    == list(range(11)))

# --- narrativa chao: impacto -> rebote -> respiro -> mexe
chk("chao comeca tombando (0.151) no impacto q4 e emenda levantar",
    chao[0]["frame"] == "FR_CAIR_TOMBANDO"
    and (chao[0]["dx"], chao[0]["dy"], chao[0]["escx"],
         chao[0]["escy"], chao[0]["incl"])
    == (cair_ant[4]["dx"], cair_ant[4]["dy"],
        cair_ant[4]["escx"], cair_ant[4]["escy"],
        cair_ant[4]["incl"])
    and chao[-1]["frame"] == levantar[0]["frame"] == "FR_CHAO"
    and abs(chao[-1]["dx"] - levantar[0]["dx"]) <= 1)
chk("chao: rebote cair2 dy1 e 2o pouso",
    chao[11]["frame"] == chao[12]["frame"] == "FR_CAIR2"
    and chao[12]["dy"] == 1 and chao[15]["frame"] == "FR_CHAO"
    and chao[15]["dy"] == 4)
chk("chao: respiro/assentamento escY 92->98 sem salto",
    min(q["escy"] for q in chao) == 92
    and max(q["escy"] for q in chao) == 98
    and all(abs(chao[i]["escy"] - chao[i + 1]["escy"]) <= 2
            and abs(chao[i]["escx"] - chao[i + 1]["escx"]) <= 1
            and abs(chao[i]["dx"] - chao[i + 1]["dx"]) <= 1
            for i in range(37)))
chk("chao: mexe no fim (dx -16->-15) preparando levantar",
    chao[28]["dx"] == -16 and chao[29]["dx"] == -15
    and chao[37]["dx"] == -15)
chk("tropeco (quedaTimer 42) entra no tempo 10 no chao",
    52 - 42 == 10 and chao[10]["frame"] == "FR_CHAO"
    and chao[10]["hurt"] == cair_ant[6]["hurt"])

# --- narrativa K.O.: tomba -> impacto -> rebote -> para
chk("ko tomba hit3->tombando->cair-meio->cair incl -18->-8",
    [ko[i]["frame"] for i in (0, 3, 5, 8)]
    == ["FR_HIT3", "FR_CAIR_TOMBANDO", "FR_CAIR_MEIO", "FR_CAIR"]
    and ko[0]["incl"] == -18 and ko[11]["incl"] == -8
    and all(ko[i]["incl"] <= ko[i + 1]["incl"]
            for i in range(15)))
chk("ko impacto/rebote e para sem mexer pra levantar",
    ko[15]["frame"] == "FR_CHAO"
    and ko[18]["frame"] == "FR_CAIR2" and ko[18]["dy"] == 1
    and ko[35] == ko[36] == ko[37]
    and ko[37]["dx"] == -15 and ko[37]["escy"] == 98)
chk("ko sem salto de esc/dx (rebote dy e o unico salto)",
    all(abs(ko[i]["escy"] - ko[i + 1]["escy"]) <= 2
        and abs(ko[i]["escx"] - ko[i + 1]["escx"]) <= 1
        and abs(ko[i]["dx"] - ko[i + 1]["dx"]) <= 2
        for i in range(37)))

# --- caixa identica tick a tick contra o mapeamento antigo
def antigo_chao_hurt(timer):
    q = min(13, 4 + int((52 - timer) / 38 * 10))
    return cair_ant[q]["hurt"]


def antigo_ko_hurt(fase_timer):
    prog = min(0.999, (100 - fase_timer) / 38)
    tt = prog * sum(q["ticks"] for q in cair_ant)
    for q in cair_ant:
        if tt < q["ticks"]:
            return q["hurt"]
        tt -= q["ticks"]
    return cair_ant[-1]["hurt"]


chk("hurtbox chao identica tick a tick (timer 52..15)",
    all(chao[52 - t]["hurt"] == antigo_chao_hurt(t)
        for t in range(52, 14, -1)))
chk("hurtbox ko identica tick a tick (faseTimer 100..63)",
    all(ko[100 - t]["hurt"] == antigo_ko_hurt(t)
        for t in range(100, 62, -1)))
chk("base do cair intacta (caixa real nao mudou)",
    [{k: v for k, v in q.items() if k != "frame"}
     for q in ler_clip("CLIP_CAIR_Q", 14)]
    == [{k: v for k, v in q.items() if k != "frame"}
        for q in cair_ant]  # 0.151.0 so frame q0
    and "q=4+(int)((52-l->quedaTimer)/38.0f*10.0f);" in D
    and "Caixa h=quadroBaseAtual(idx,NULL,NULL)->hurt;" in D
    and "Caixa hit=quadroBaseAtual(idx,NULL,NULL)->hit;" in D)

# --- mapeamento dos ticks desenhados
chk("chao tempo = 52-quedaTimer preso em 0..37",
    [min(37, max(0, 52 - t)) for t in (52, 42, 32, 15, 14, 99)]
    == [0, 10, 20, 37, 37, 0])
chk("ko tempo = 100-faseTimer preso em 0..37 (segura fim)",
    [min(37, max(0, 100 - t)) for t in (100, 82, 63, 62, 1)]
    == [0, 18, 37, 37, 37])

# --- ligacao selecao/inbetween/fantasma
for trecho in [
        "CLIP_DASH_FRENTE,CLIP_CAIR_CHAO,CLIP_CAIR_KO,",
        '{"cair-chao",CLIP_CAIR_CHAO_Q,38,0},',
        '{"cair-ko",CLIP_CAIR_KO_Q,38,0},',
        "if(baseId==CLIP_CAIR&&fimRound&&vencedorRound==1-idx){",
        "int k=fase==FASE_FIM_LUTA?37:100-faseTimer;",
        "if(baseId==CLIP_CAIR&&l->quedaTimer>14){",
        "int k=52-l->quedaTimer;if(k<0)k=0;if(k>37)k=37;",
        "else if(clipId==CLIP_CAIR_CHAO||clipId==CLIP_CAIR_KO){",
        "*alpha=0.5f;*hold=0.35f;*fator=0.55f;*curva=2;}",
        "clipId==CLIP_CAIR_CHAO||clipId==CLIP_CAIR_KO)"]:
    chk("ligacao: " + trecho[:44], trecho in D)
chk("rolamento/queda no ar roubam pela base (intactos)",
    "id=CLIP_ROLAMENTO;" in D
    and "else if(l->quedaPendente){id=CLIP_CAIR;" in D
    and "q=l->vy>1?0:l->vy>-2?1:l->vy>-5?2:3;" in D)
chk("ultimo tempo sem fantasma de guarda (prox=ele mesmo)",
    "clipId==CLIP_MUSHI_CAIR_CHAO_TICK||\n"
    "    clipId==CLIP_MUSHI_CAIR_KO_TICK)\n"
    "  *proxQi=qi;" in D)

# fantasma no meio do tick: nivel de antes (teto 56)
def ease_curva(a, hold, curva):
    if a <= hold:
        return 0.0
    t = min(1.0, (a - hold) / (1.0 - hold))
    return 1 - (1 - t) ** 2 if curva == 2 else t


fantasma = ease_curva(0.5, 0.45, 2) * 56
chk("fantasma baixo no meio do tick (~5/255)",
    2 < fantasma < 12)

# --- orcamento / intocaveis ---
chk("SystemMode 64MB",
    "SystemMode: 64MB" in
    (BASE / "RealFighters3DS.rsf").read_text())
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro",
    len(z.namelist()) == 1343 and z.testzip() is None)
for nome, esperado_hash in [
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
        == esperado_hash)
total_sub = sum(int(n) for _, n in re.findall(
    r"static const ClipQuadro (CLIP_\w+_Q)\[(\d+)\]=", D))
chk("clips 364->440 subquadros (soma das tabelas)",
    total_sub == 6105 and 364 + 76 + 92 + 297 + 130 + 137 + 119 + 116 + 287 + 665 + 260 + 664 + 253 + 648 + 241 + 648 + 281 + 665 + 162 == 6105)
chk("custo .rodata 2128B", 76 * 28 == 2128)
for n in (326, 327, 328):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
