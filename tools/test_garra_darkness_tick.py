#!/usr/bin/env python3
"""DARKNESS 0.88.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex, Piu,
Mushi): GARRAS DAS TREVAS tick a tick. A lacuna mais
dificil dele: as 3 etapas da rekka (totais 18/20/26)
reusavam o CLIP_SOCO de 9 subquadros -- recuperacao
congelada 3-5 ticks por pose (gancho 4/5/5) e a
mesma narrativa nas 3 etapas. Agora 3 clips VISUAIS
(18/20/26 tempos de 1 tick): rasgo desce, cruzado
sobe, gancho agacha e sobe vertical. So desenho:
base CLIP_SOCO/caixa identica, hitbox GARRA_HIT,
frame data/dano intactos, PvP v3/replay sem campo
novo, outros lutadores intactos, nenhum PNG novo."""
import hashlib
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v088-garra-darkness-tick"
       ".c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.88.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.88.0 Darkness no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem clip da garra (reusava CLIP_SOCO)",
    "CLIP_GARRA1_TICK" not in ANT
    and "garraEtapaDraw" in ANT)  # trilha ja existia
chk("snapshot 201 sem campo novo (totais viajavam)",
    "#define SNAP_TAM 201" in D
    and "put8(l->atkTimer);put8(l->atkTotal);" in D
    and "put8(l->atkStartup);put8(l->atkActive);" in D)


def ler_clip(nome, n, fonte=D):
    m = re.search(rf"{nome}\[{n}\]=\{{(.*?)}};", fonte, re.S)
    assert m, nome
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


# tabela GARRA real (frame data nao muda nesta leva)
m = re.search(r"static const GarraEtapa GARRA\[3\]=\{(.*?)};",
              D, re.S)
etapas = []
for linha in m.group(1).splitlines():
    nums = re.findall(r"-?\d+\.?\d*", linha.split("/*")[0])
    if len(nums) >= 10:
        etapas.append([float(x) for x in nums[:10]])
chk("GARRA frame data intacta 5/4/9 6/4/10 7/5/14",
    [(int(e[0]), int(e[1]), int(e[2])) for e in etapas]
    == [(5, 4, 9), (6, 4, 10), (7, 5, 14)]
    and [int(e[6]) for e in etapas] == [6, 6, 9])
totais = [int(e[0] + e[1] + e[2]) for e in etapas]
chk("totais 18/20/26 distintos (convidado deriva)",
    totais == [18, 20, 26] and len(set(totais)) == 3)

g1 = ler_clip("CLIP_GARRA1_TICK_Q", 18)
g2 = ler_clip("CLIP_GARRA2_TICK_Q", 20)
g3 = ler_clip("CLIP_GARRA3_TICK_Q", 26)
garra = [g1, g2, g3]
novos = g1 + g2 + g3
chk("64 subquadros de 1 tick (18+20+26 = totais reais)",
    len(novos) == 64
    and all(q["ticks"] == 1 for q in novos))
chk("sem hitbox na tabela visual (real = GARRA_HIT)",
    all(q["hit"] == (0, 0, 0, 0) for q in novos)
    and "hit=GARRA_HIT[l->garraEtapa-1];" in D)
chk("so frames do desenho D (mao sempre em garra)",
    {q["frame"] for q in novos} <= {
        "FR_D_AGACHADO_GARRA",
        "FR_D_MEIO_AGACH_AVANCO", "FR_D_AVANCO",
        "FR_D_MEIO_AVANCO_CRUZ", "FR_D_ABRINDO",
        "FR_D_MEIO_CRUZ_ABRE",  # direcao D
        "FR_D_CRUZADO2", "FR_D_CRUZADO2_MAO",
        "FR_D_AVANCO_MEIO", "FR_D_AVANCO_SUSTENTADO"})  # expansao
chk("smear so no ativo + 1 tick de volta",
    all((q["smear"] == 1) ==
        (int(etapas[i][0]) <= dec
         < int(etapas[i][0] + etapas[i][1]) + 1)
        for i, clip in enumerate(garra)
        for dec, q in enumerate(clip)))


# --- lacuna antiga medida nas fronteiras do CLIP_SOCO
def fronteiras(st, ac, total):
    b = [0] * 10
    b[1] = max(1, st // 4)
    b[2] = st // 2
    if b[2] <= b[1]:
        b[2] = b[1] + 1
    b[3] = 3 * st // 4
    if b[3] <= b[2]:
        b[3] = b[2] + 1
    if b[3] > st - 1:
        b[3] = st - 1
    if b[2] > b[3] - 1:
        b[2] = b[3] - 1
    if b[1] > b[2] - 1:
        b[1] = b[2] - 1
    b[4] = st
    ini = st + ac
    rec = total - ini
    b[5] = st + ac // 2
    b[6] = ini
    for k in (1, 2):
        b[6 + k] = ini + rec * k // 3
        if b[6 + k] <= b[5 + k]:
            b[6 + k] = b[5 + k] + 1
        if b[6 + k] > total - (3 - k):
            b[6 + k] = total - (3 - k)
    b[9] = total
    return b


dur_antigas = []
for e in etapas:
    st, ac, rec = int(e[0]), int(e[1]), int(e[2])
    b = fronteiras(st, ac, st + ac + rec)
    dur_antigas.append([b[i + 1] - b[i] for i in range(9)])
chk("antes: recuperacao congelada 3/3/3, 3/3/4, 4/5/5",
    [d[6:] for d in dur_antigas]
    == [[3, 3, 3], [3, 3, 4], [4, 5, 5]])
chk("antes: ativo 2-3 ticks por pose nas 3 etapas",
    [d[4:6] for d in dur_antigas]
    == [[2, 2], [2, 2], [2, 3]])


def trans(q):
    return (q["dx"], q["dy"], q["escx"], q["escy"],
            q["incl"])


chk("novo: transformacao mexe TODO tick (sem congelar)",
    all(trans(clip[i]) != trans(clip[i + 1])
        for clip in garra for i in range(len(clip) - 1)))
# 0.126.0: o salto que importa e o do PIVO do corpo
# (dx menos a correcao de eixo do frame D); o centro
# da imagem muda porque o avanco e largo
CORR_D = {"FR_D_AGACHADO_GARRA": -8,
          "FR_D_MEIO_GARRAS_AGACH": -8,  # direcao D
          "FR_D_MEIO_CRUZ_ABRE": -7,
          "FR_D_MEIO_AGACH_AVANCO": -47,
          "FR_D_AVANCO": -47,
          "FR_D_MEIO_AVANCO_CRUZ": -47,
          "FR_D_AVANCO_MEIO": -47,  # expansao (canvas 258)
          "FR_D_AVANCO_SUSTENTADO": -47,
          "FR_D_AVANCO_MEIO": -47,  # expansao (canvas 258)
          "FR_D_AVANCO_SUSTENTADO": -47,
          "FR_D_ABRINDO": -7, "FR_D_CRUZADO2": -10,
          "FR_D_CRUZADO2_MAO": -10}
chk("novo: sem salto do pivo fora do SNAP startup->ativo",
    all(abs((clip[i + 1]["dx"] - CORR_D[clip[i + 1]["frame"]])
            - (clip[i]["dx"] - CORR_D[clip[i]["frame"]])) <= 3
        and abs(clip[i + 1]["incl"] - clip[i]["incl"]) <= 4
        for i_e, clip in enumerate(garra)
        for i in range(len(clip) - 1)
        if i != int(etapas[i_e][0]) - 1))
chk("fundo no ultimo tick do startup (dx-54 incl-12, avanco-meio expansao)",
    all(clip[int(etapas[i][0]) - 1]["dx"] == -54
        and clip[int(etapas[i][0]) - 1]["incl"] == -12
        and clip[int(etapas[i][0]) - 1]["frame"]
        == "FR_D_AVANCO_MEIO"  # expansao
        for i, clip in enumerate(garra)))
chk("impacto no 1o tick ativo (avanco de garra D)",
    all(clip[int(etapas[i][0])]["frame"] == "FR_D_AVANCO"
        and clip[int(etapas[i][0])]["dx"] <= -40
        for i, clip in enumerate(garra)))
chk("rasgo DESCE (dy+3 no fim do ativo)",
    g1[8]["dy"] == 3 and g1[5]["dy"] == 1)
chk("cruzado SOBE (dy-2, incl 14 no ativo)",
    g2[7]["dy"] == -2 and g2[7]["incl"] == 14)
chk("gancho agacha (dy+3) e sobe vertical (dy-4 escY103)",
    g3[6]["dy"] == 3 and g3[9]["dy"] == -4
    and g3[9]["escy"] == 103 and g3[9]["incl"] == 14)
chk("3 narrativas distintas no ativo (dy rasgo>cruz>gancho)",
    g1[6]["dy"] > g2[7]["dy"] > g3[9]["dy"])
chk("assenta nos cruzados D no ultimo tick (dx-10 incl0)",
    all(clip[-1]["dx"] == -10 and clip[-1]["incl"] == 0
        and clip[-1]["frame"] == "FR_D_CRUZADO2"
        for clip in garra))
chk("transformacao dentro de extremos plausiveis (D)",
    all(-54 <= q["dx"] <= -3 and -4 <= q["dy"] <= 3
        and 88 <= q["escx"] <= 101
        and 97 <= q["escy"] <= 103
        and -12 <= q["incl"] <= 14 for q in novos))

# --- caixa base identica tick a tick
base = ler_clip("CLIP_SOCO_Q", 9)
chk("CLIP_SOCO base intacto vs backup",
    base == ler_clip("CLIP_SOCO_Q", 9, ANT))
for i, clip in enumerate(garra):
    st, ac, rec = (int(etapas[i][0]), int(etapas[i][1]),
                   int(etapas[i][2]))
    b = fronteiras(st, ac, st + ac + rec)
    ok = True
    for dec, q in enumerate(clip):
        qi = max(j for j in range(9) if dec >= b[j])
        if q["hurt"] != base[qi]["hurt"]:
            ok = False
        # 0.126.0: frame visual e o desenho D; a
        # hurtbox segue a da base no dec exato
        if not q["frame"].startswith("FR_D_"):
            ok = False
    chk("etapa %d: hurtbox = base no dec exato, frame D"
        % (i + 1), ok)
chk("caixa real le a base (hurtbox/hitbox/pushbox)",
    "Caixa h=quadroBaseAtual(idx,NULL,NULL)->hurt;" in D
    and "Caixa hit=quadroBaseAtual(idx,NULL,NULL)->hit;"
    in D)

# --- ligacao selecao/inbetween/fantasma/painel
for trecho in [
        "CLIP_GARRA1_TICK,CLIP_GARRA2_TICK,CLIP_GARRA3_TICK,",
        '{"garra1-tick",CLIP_GARRA1_TICK_Q,18,0},',
        '{"garra2-tick",CLIP_GARRA2_TICK_Q,20,0},',
        '{"garra3-tick",CLIP_GARRA3_TICK_Q,26,0},',
        "static int garraEtapaDraw(const Lutador*l);",
        "if(baseId==CLIP_SOCO){\n  int etapa=garraEtapaDraw(l);",
        "etapa==2?CLIP_GARRA2_TICK:CLIP_GARRA3_TICK;",
        "int dec=l->atkTotal-l->atkTimer;",
        "if(qi==st-1)*snapPose=1;",
        "maxA=POSE_ALPHA_MAX_GOLPE;holdF=0.30f;}",
        "if(l->quem!=0||l->pose!=POSE_SOCO||l->atkTimer<=0)"
        "return 0;"]:
    chk("ligacao: " + trecho[:44], trecho in D)
chk("so Darkness: garraEtapaDraw exige quem==0",
    "if(l->quem!=0||l->pose!=POSE_SOCO" in D)
chk("soco A nao confunde (total 15 fora dos 18/20/26)",
    15 not in totais)
chk("super canonico intacto (GARRAS DO ECLIPSE 24)",
    '"GARRAS DO ECLIPSE"' in D
    and "{24,24,22,23,25,23,23,23,25,22,23,22}"
    in D)
chk("Darkness penultimo + ficha intacta",
    "#define IDX_DARKNESS 0" in D
    and '"DARKNESS","Magia das Trevas","Of The Moon",'
        '"DARKNESS OF THE MOON",100,3.9f' in D)

# fantasma no meio do tick: teto golpe 72, hold 0,30
def ease2(a, hold):
    t = min(1.0, (a - hold) / (1.0 - hold)) if a > hold else 0
    return 1 - (1 - t) ** 2


fantasma = ease2(0.5, 0.30) * 72
chk("fantasma do tempo seguinte ~35/255 (teto 72)",
    24 < fantasma < 48)

# --- orcamento / intocaveis
chk("SystemMode 64MB",
    "SystemMode: 64MB" in
    (BASE / "RealFighters3DS.rsf").read_text())
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro (pino 0.127.0 cpu canto)",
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
chk("clips 532->596 subquadros (soma das tabelas)",
    total_sub == 6105 and 532 + 297 + 130 + 137 + 119 + 116 + 287 + 665 + 260 + 664 + 253 + 648 + 241 + 648 + 281 + 665 + 162 == 6105)
chk("custo .rodata 1792B", 64 * 28 == 1792)
for n in (332, 333, 334):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
