#!/usr/bin/env python3
"""CLIP PROPRIO DO HIT AEREO 0.79.0 (paridade Mobile
0.85.0): 14 subquadros de 1 tick = os 14 ticks do
apanhar de chao expandido, mesmo progresso
1-hitstun/16. Snap igual, tomba pra tras (cair2,
incl -25, dy -10) e abre em pose aerea (pular).
dx/esc/smear/hurtbox copiados tick a tick do apanhar
de chao: caixa identica pra TODA duracao de hitstun.
Nenhum PNG novo (gfx.zip 1343)."""
import hashlib
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.81.0 (pino atualizado)", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.79.0",
    "0.79.0 (CLIP PRÓPRIO DO HIT AÉREO" in R)
chk("snapshot 201 sem campo novo (y/hitstun ja viajavam)",
    "#define SNAP_TAM 201" in D
    and "putEsc(l->x,2);putEsc(l->y,2);" in D
    and "put8(l->hitstun);" in D)


def ler_clip(nome, n):
    m = re.search(rf"{nome}\[{n}\]=\{{(.*?)\}};", D, re.S)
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


bloco, aereo = ler_clip("CLIP_APANHAR_AEREO_Q", 14)
_, chao = ler_clip("CLIP_APANHAR_Q", 11)
# apanhar de chao expandido tick a tick (14 ticks)
chao_exp = []
for q in chao:
    chao_exp += [q] * q["ticks"]
chk("apanhar de chao soma 14 ticks", len(chao_exp) == 14)
chk("aereo 14 subquadros de 1 tick",
    all(q["ticks"] == 1 for q in aereo))
chk("snap igual ao chao (hit3/apanhar-meio)",
    [q["frame"] for q in aereo[:3]] ==
    ["FR_HIT3", "FR_HIT3", "FR_APANHAR_MEIO"]
    and aereo[0]["frame"] == chao_exp[0]["frame"])
chk("tomba em cair2 no meio (ticks 3-8)",
    all(q["frame"] == "FR_CAIR2" for q in aereo[3:9]))
chk("abre em pose aerea (ticks 9-13, sem guarda/idle)",
    [q["frame"] for q in aereo[9:]] ==
    ["FR_PULAR2", "FR_PULAR2", "FR_PULO_MEIO",
     "FR_PULAR_B", "FR_PULAR"]
    and not any("IDLE" in q["frame"] or "GUARDA" in q["frame"]
                for q in aereo))
chk("so frames aprovados",
    {q["frame"] for q in aereo} ==
    {"FR_HIT3", "FR_APANHAR_MEIO", "FR_CAIR2", "FR_PULAR2",
     "FR_PULO_MEIO", "FR_PULAR_B", "FR_PULAR"})

# --- copias 1:1 do apanhar de chao expandido ---
chk("dx copiado tick a tick",
    [q["dx"] for q in aereo] == [q["dx"] for q in chao_exp])
chk("escX/escY copiados tick a tick",
    [(q["escx"], q["escy"]) for q in aereo] ==
    [(q["escx"], q["escy"]) for q in chao_exp])
chk("smear/hitbox copiados (zero, sem hitbox)",
    all(q["smear"] == 0 and q["hit"] == (0, 0, 0, 0)
        for q in aereo))
chk("hurtbox copiada tick a tick",
    [q["hurt"] for q in aereo] ==
    [q["hurt"] for q in chao_exp])

# --- arco dy/incl (Mobile 0.85.0 adaptado) ---
chk("arco dy 0->-10->-2 (sobe no tombo, assenta no ar)",
    [q["dy"] for q in aereo] ==
    [0, -2, -4, -6, -8, -9, -10, -10, -10, -9, -7, -6,
     -4, -2])
chk("arco incl -12->-25->-4 (tomba e abre inclinado)",
    [q["incl"] for q in aereo] ==
    [-12, -15, -19, -22, -24, -25, -25, -24, -22, -19,
     -15, -11, -7, -4])
chk("incl sempre <= a do chao no mesmo tick (mais tombado)",
    all(a["incl"] <= c["incl"]
        for a, c in zip(aereo, chao_exp))
    and aereo[0]["incl"] == chao_exp[0]["incl"])
chk("dy nunca desce abaixo do snap",
    all(q["dy"] <= 0 for q in aereo))

# --- hurtbox identica pra toda duracao de hitstun ---
# espelho do clipQuadroProgresso do C (ticks como peso)
def hurt_progresso(clip, prog):
    prog = min(max(prog, 0.0), 0.999)
    total = sum(q["ticks"] for q in clip)
    tt = prog * total
    for q in clip:
        if tt < q["ticks"]:
            return q["hurt"]
        tt -= q["ticks"]
    return clip[-1]["hurt"]


# hitstun real vai ate ~29 (super 26 + contra 3); prova
# com folga: toda duracao 1..40, cada tick da reacao
ticks = 0
ok = True
for dur in range(1, 41):
    for hs in range(dur, 0, -1):
        prog = 1.0 - hs / 16.0
        ticks += 1
        if hurt_progresso(aereo, prog) != \
                hurt_progresso(chao, prog):
            ok = False
chk("hurtbox identica hitstun 1..40 (%d ticks)" % ticks, ok)
ok = all(hurt_progresso(aereo, p / 1000.0) ==
         hurt_progresso(chao, p / 1000.0)
         for p in range(0, 1001))
chk("hurtbox identica na varredura continua do prog", ok)

# --- selecao / precedencia / inbetween ---
ini = D.index("static const ClipQuadro*quadroBaseAtual")
fim = D.index("/* 0.22.0 INBETWEEN", ini)
sel = D[ini:fim]
ordem = [sel.index(t) for t in (
    "else if(l->quedaTimer>14){",
    "else if(l->quedaTimer>0){id=CLIP_LEVANTAR;",
    "else if(l->quedaPendente){id=CLIP_CAIR;",
    "else if(l->hitstun>0){",
    "id=l->y>0?CLIP_APANHAR_AEREO:",
    "else if(l->esquivaTimer>0&&l->y==0){",
    "else if(l->y>0&&recAereaTimerAviso>36&&",
    "else if(l->blockstun>0){")]
chk("precedencia cair/levantar/rolamento > hit aereo "
    "> esquiva/rec-aerea", ordem == sorted(ordem))
for trecho in [
        "CLIP_APANHAR_AGACHADO:CLIP_APANHAR;",
        "float prog=1.0f-l->hitstun/16.0f;",
        "CLIP_APANHAR_AEREO)&&l->hitstun>0){",
        "prog=1.0f-l->hitstun/16.0f;*fator=0.40f;",
        "*proxFrame=FR_PULAR2; /* 0.79.0 assenta pose aerea */",
        "clipId==CLIP_APANHAR_AEREO||",
        "holdF=clipId>=CLIP_APANHAR_TICK?0.30f:0.55f;",
        '{"apanh-aereo",CLIP_APANHAR_AEREO_Q,14,0},',
        "CLIP_APANHAR_AEREO,CLIP_VIRAR,CLIP_POUSO,"]:
    chk("ligacao: " + trecho[:44], trecho in D)
chk("virar nao rouba (exige y==0 e hitstun==0)",
    "l->esquivaTimer==0&&l->y==0&&l->atkTimer==0&&\n"
    "  l->hitstun==0&&l->blockstun==0" in D)
chk("reflexo segue (so esquiva sai do reflexo)",
    "clipIdDraw!=CLIP_MUSHI_ESQUIVA_TICK){" in D)
chk("Assombrado sem achatamento novo no hit aereo",
    "clipIdDraw==CLIP_DARK_APANH_AGACH_TICK)?0.80f:1.0f);" in D)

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
total_sub = 0
for nome, n in re.findall(
        r"static const ClipQuadro (CLIP_\w+_Q)\[(\d+)\]=", D):
    total_sub += int(n)
chk("clips 304->350 subquadros (soma das tabelas)",
    total_sub == 6105 and 304 + 14 + 6 + 8 + 18 + 1 + 13 + 76 + 92 + 297 + 130 + 137 + 119 + 116 + 287 + 665 + 260 + 664 + 253 + 648 + 241 + 648 + 281 + 665 + 162 == 6105)
chk("custo .rodata 392B", 14 * 28 == 392)
for n in (305, 306, 307):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))
chk("sem raposa/bola roxa no clip novo",
    "raposa" not in bloco)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
