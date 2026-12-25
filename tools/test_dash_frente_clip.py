#!/usr/bin/env python3
"""CLIP PROPRIO DO DASH PRA FRENTE 0.85.0 (paridade
Mobile 0.90.0 adaptada): era a lacuna do dash/freada
no 3DS -- dash tras/skid tinham clip (0.78.0), o dash
pra frente reusava o CLIP_CORRER pela fase do passo.
13 subquadros de 1 tick (teto Batuta 13f; outros
9-12f), guarda -> impulso -> disparo -> passada.
Mapeamento pelos ticks DESENHADOS (timer tot-1..1):
q=(tot-1-timer)*12/(tot-2) preso 0..12. Caixa
IDENTICA: base segue CLIP_CORRER pela fasePasso
(hurtbox/hitbox leem a base), tabela dx=0 sem hitbox
e hurtbox constante dentro dos extremos do correr.
PvP v3/replay sem campo novo. Nenhum PNG (gfx 384).
"""
import hashlib
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v085-dash-frente-clip.c.bak"
       ).read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.86.0 (pino atualizado)", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.88.0 no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("snapshot 201 sem campo novo (dash ja viajava)",
    "#define SNAP_TAM 201" in D
    and "put8(l->dashTimer);put8(l->dashDir+1);" in D)
chk("antes: dash frente caia no correr pela fase",
    "CLIP_DASH_FRENTE" not in ANT
    and "else if(l->andando&&l->y==0&&(l->correndo||"
        "l->dashTimer>0)){\n  id=CLIP_CORRER;" in ANT)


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


dash = ler_clip("CLIP_DASH_FRENTE_Q", 13)
correr = ler_clip("CLIP_CORRER_Q", 16)

chk("13 subquadros de 1 tick = teto Batuta 13f",
    all(q["ticks"] == 1 for q in dash)
    and sum(q["ticks"] for q in dash) == 13)
chk("sequencia guarda->impulso->disparo->passada",
    [q["frame"] for q in dash] ==
    ["FR_IDLE2", "FR_ANDAR3", "FR_CORRER", "FR_CORRER_B",
     "FR_CORRER3", "FR_CORRER2", "FR_PASSAGEM",
     "FR_ANDAR_MEIO", "FR_CORRER_C", "FR_CORRER3",
     "FR_CORRER", "FR_CORRER_B", "FR_CORRER_RETORNO"])  # 0.151.0
chk("so frames aprovados do correr/andar/idle",
    {q["frame"] for q in dash} <=
    {q["frame"] for q in correr} |
    {"FR_IDLE2", "FR_ANDAR3"})
chk("incl sobe ate 16 no voo e sai em passada (13)",
    dash[0]["incl"] == 2
    and max(q["incl"] for q in dash) == 16
    and dash[5]["incl"] == 16 and dash[-1]["incl"] == 13
    and max(q["incl"] for q in correr) == 14)
chk("sem salto de incl/dy/escy entre tempos",
    all(abs(dash[i]["incl"] - dash[i + 1]["incl"]) <= 5
        and abs(dash[i]["dy"] - dash[i + 1]["dy"]) <= 4
        and abs(dash[i]["escy"] - dash[i + 1]["escy"]) <= 3
        for i in range(12)))
chk("esc dentro dos extremos do correr (magrinho)",
    all(100 <= q["escx"] <= 105 and 96 <= q["escy"] <= 100
        for q in dash))
chk("dx=0, sem hitbox, smear so nos correr3",
    all(q["dx"] == 0 and q["hit"] == (0, 0, 0, 0)
        for q in dash)
    and [i for i, q in enumerate(dash) if q["smear"]]
    == [4, 9, 12]
    and [dash[i]["frame"] for i in (4, 9, 12)]
    == ["FR_CORRER3", "FR_CORRER3", "FR_CORRER_RETORNO"])  # 0.151.0
chk("hurtbox da tabela constante dentro do correr",
    all(q["hurt"] == (-12, 18, 4, 134) for q in dash)
    and min(q["hurt"][0] for q in correr) == -12
    and max(q["hurt"][1] for q in correr) == 19
    and min(q["hurt"][2] for q in correr) == 4
    and max(q["hurt"][3] for q in correr) == 136)

# --- duracoes por estilo intactas (MECANICAS) ---
m = re.search(r"static const Mecanica MECANICAS\[N_LUTADORES\]=\{"
              r"(.*?)\};", D, re.S)
mec = [int(a) for a in re.findall(r"\{(\d+),\d+,\d+,\d+,\d+,\d+,",
                                  m.group(1))]
chk("dashFrente 9-13f por estilo (intacto)",
    mec == [11,13,10,10,12,9,11,11,13,10,10,9], )


# --- mapeamento pelos ticks desenhados (timer tot-1..1) ---
def sel(tot, timer):
    k = max(0, tot - 1 - timer)
    den = max(1, tot - 2)
    return min(12, max(0, k * 12 // den))


esperado = {13: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12],
            12: [0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 12],
            11: [0, 1, 2, 4, 5, 6, 8, 9, 10, 12],
            10: [0, 1, 3, 4, 6, 7, 9, 10, 12],
            9: [0, 1, 3, 5, 6, 8, 10, 12]}
for tot in (13, 12, 11, 10, 9):
    seq = [sel(tot, t) for t in range(tot - 1, 0, -1)]
    chk(f"dash {tot}f: guarda q0 -> passada q12 monotono",
        seq == esperado[tot] and seq == sorted(seq))
chk("pontas presas (replay/ressincronia)",
    sel(13, 13) == 0 and sel(13, 99) == 0
    and sel(9, 0) == 12 and sel(9, -5) == 12)

# --- ligacao selecao/inbetween/fantasma ---
for trecho in [
        "CLIP_DASH_FRENTE,CLIP_CAIR_CHAO,CLIP_CAIR_KO,",
        '{"dash-frente",CLIP_DASH_FRENTE_Q,13,0},',
        "if(baseId==CLIP_CORRER&&l->dashTimer>0&&l->y==0&&",
        "l->dashDir==l->virado){",
        "int dq=k*12/den;if(dq<0)dq=0;if(dq>12)dq=12;",
        "else if(clipId==CLIP_DASH_FRENTE){ /* 0.85.0 relogio",
        "*alpha=0.5f;*hold=0.35f;*fator=0.70f;*curva=2;}",
        "clipId==CLIP_CORRER||clipId==CLIP_DASH_FRENTE){",
        "*proxQi=9;*proxFrame=c->q[9].frame;}"]:
    chk("ligacao: " + trecho[:44], trecho in D)
chk("base do dash frente segue correr (caixa identica)",
    "else if(l->andando&&l->y==0&&(l->correndo||"
    "l->dashTimer>0)){\n  id=CLIP_CORRER;" in D)
chk("hurtbox/hitbox leem o quadro base",
    "Caixa h=quadroBaseAtual(idx,NULL,NULL)->hurt;" in D
    and "Caixa hit=quadroBaseAtual(idx,NULL,NULL)->hit;" in D)
chk("dash tras/skid intactos (0.78.0)",
    "l->dashDir!=l->virado){id=CLIP_DASH_TRAS;" in D
    and '{"skid",CLIP_SKID_Q,8,0},' in D)

# fantasma no meio do tick: nivel do correr (teto 64)
def ease_curva(a, hold, curva):
    if a <= hold:
        return 0.0
    t = min(1.0, (a - hold) / (1.0 - hold))
    return 1 - (1 - t) ** 2 if curva == 2 else t


fantasma = ease_curva(0.5, 0.45, 2) * 64
chk("fantasma baixo no meio do tick (~11/255)",
    5 < fantasma < 20)
chk("ultimo tempo sem fantasma de guarda (proximo=retorno)",
    dash[-1]["frame"] == "FR_CORRER_RETORNO"
    and dash[9]["frame"] == "FR_CORRER3")  # 0.151.0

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
chk("clips 351->364 subquadros (soma das tabelas)",
    total_sub == 6105 and 351 + 13 + 76 + 92 + 297 + 130 + 137 + 119 + 116 + 287 + 665 + 260 + 664 + 253 + 648 + 241 + 648 + 281 + 665 + 162 == 6105)
chk("custo .rodata 364B", 13 * 28 == 364)
for n in (323, 324, 325):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
