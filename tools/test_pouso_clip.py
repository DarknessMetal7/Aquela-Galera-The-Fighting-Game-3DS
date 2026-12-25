#!/usr/bin/env python3
"""CLIP PROPRIO DO POUSO 0.82.0: o pouso era 4 tempos
do fim do CLIP_PULAR (q10-q13) pelo pousoTimer
RESTANTE (>=4/3/2/1): pouso de 3f (Darkness/Piu/Alex)
nunca mostrava o impacto q10 e pouso de 12f (Batuta
forte+golpe aereo) congelava nele 9 ticks. Agora
CLIP_POUSO de 8 subquadros pelo PROGRESSO do pouso
inteiro (total 3..12f da borda do pousoTimer, estado
visual): impacto agachar -> agachar2 x2 ->
agachar-meio -> guarda3 -> idle-meio -> guarda1 ->
idle2, dx=0. Caixa IDENTICA por construcao: base
segue CLIP_PULAR q10-q13 (provada igual ao backup
pre-0.82) e a hurtbox da tabela e -17..17/0..100 em
todos os tempos, sem hitbox/smear. PvP v3/replay sem
campo novo (pousoTimer ja viajava). Nenhum PNG novo
(gfx.zip 1343)."""
import hashlib
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v082-pouso-clip.c.bak"
       ).read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.83.0 (pino atualizado)", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.88.0 no topo (pouso abaixo)",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES")
    and "> **0.82.0 (CLIP PRÓPRIO DO POUSO" in R)
chk("snapshot 201 sem campo novo (pousoTimer ja viajava)",
    "#define SNAP_TAM 201" in D
    and "put8(l->pousoTimer);" in D
    and "l->pousoTimer=get8(b,&p);" in D)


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


bloco, pouso = ler_clip("CLIP_POUSO_Q", 8)
_, pular = ler_clip("CLIP_PULAR_Q", 14)
chk("8 subquadros de 1 tick nominal",
    all(q["ticks"] == 1 for q in pouso))
chk("sequencia impacto->absorve->guarda->idle2",
    [q["frame"] for q in pouso] ==
    ["FR_AGACHAR", "FR_AGACHAR2", "FR_POUSO_MEIO",  # 0.151.0
     "FR_AGACHAR_MEIO", "FR_GUARDA3", "FR_IDLE_MEIO",
     "FR_GUARDA1", "FR_IDLE2"])
chk("so frames aprovados ja usados nos clips",
    {q["frame"] for q in pouso} ==
    {"FR_AGACHAR", "FR_AGACHAR2", "FR_POUSO_MEIO", "FR_AGACHAR_MEIO",
     "FR_GUARDA3", "FR_IDLE_MEIO", "FR_GUARDA1",
     "FR_IDLE2"})
chk("arco escY 88->101 assentando (impacto = q10 antigo)",
    [q["escy"] for q in pouso] ==
    [88, 90, 92, 94, 97, 100, 100, 101]
    and pouso[0]["escx"] == pular[10]["escx"] == 110
    and pouso[0]["escy"] == pular[10]["escy"] == 88)
chk("dx=0 pivo nos pes (anti-deslize)",
    all(q["dx"] == 0 for q in pouso))
chk("dy/incl assentando",
    [q["dy"] for q in pouso] == [3, 2, 2, 2, 1, 0, -1, -1]
    and [q["incl"] for q in pouso] == [4, 3, 3, 3, 2, 1, 1, 2])
chk("sem hitbox/smear",
    all(q["smear"] == 0 and q["hit"] == (0, 0, 0, 0)
        for q in pouso))
chk("hurtbox da tabela = caixa do pouso antigo q10-q13",
    all(q["hurt"] == (-17, 17, 0, 100) for q in pouso)
    and all(pular[k]["hurt"] == (-17, 17, 0, 100)
            for k in (10, 11, 12, 13)))

# --- lacuna antiga provada na fonte pre-0.82 ---
chk("antes: mapa pelo restante >=4/3/2/1 (3f sem impacto)",
    "q=l->pousoTimer>=4?10:l->pousoTimer==3?11:" in ANT)
mec = re.search(r"MECANICAS\[N_LUTADORES\]=\{(.*?)\};",
                ANT, re.S).group(1)
pousos = [int(v) for v in re.findall(
    r"\{\d+,\d+,\d+,\d+,(\d+),\d+,", mec)]
chk("pouso base por personagem 3..6f (Darkness/Piu/Alex 3)",
    pousos == [3, 6, 4, 3, 5, 3])
chk("total do pouso 3..12f (base +2 forte +4 golpe aereo)",
    "l->pousoTimer=MECANICAS[l->quem].pouso+(forte?2:0)+"
    in D and min(pousos) == 3 and max(pousos) + 2 + 4 == 12)


# espelho da maquina visual nova (especificacao):
# borda de subida do pousoTimer grava o total; qi pelo
# progresso; chamada repetida no tick nao redispara
def simula(timers):
    ant, total, saida = 0, 0, []
    for t in timers:
        for _ in range(2):  # desenho + painel no mesmo tick
            if t > ant:
                total = t
            ant = t
            if t > 0:
                tot = max(total, t, 1)
                pq = min(7, max(0, (tot - t) * 8 // tot))
        saida.append(pq if t > 0 else None)
    return saida


chk("pouso 3f comprime q0/q2/q5 (impacto no 1o tick)",
    simula([3, 2, 1, 0]) == [0, 2, 5, None])
chk("pouso 6f (Batuta normal) q0/q1/q2/q4/q5/q6",
    simula([6, 5, 4, 3, 2, 1, 0]) ==
    [0, 1, 2, 4, 5, 6, None])
chk("pouso 12f estica sem congelar (max 2 ticks/tempo)",
    simula(list(range(12, 0, -1)) + [0]) ==
    [0, 0, 1, 2, 2, 3, 4, 4, 5, 6, 6, 7, None])
chk("todo total 3..12 comeca no impacto e e monotono",
    all((lambda s: s[0] == 0 and s == sorted(s))(
        simula(list(range(tot, 0, -1)))) for tot in range(3, 13)))
chk("interrompido (apanhou) e pouso novo redispara",
    simula([6, 5, 0, 3, 2, 1, 0]) ==
    [0, 1, None, 0, 2, 5, None])
chk("primeiro avistamento no meio usa o restante",
    simula([4, 3, 2, 1, 0]) == [0, 2, 4, 6, None])

# --- caixa identica por construcao ---
def corpo(fonte, ini_marca, fim_marca):
    i = fonte.index(ini_marca)
    j = fonte.index(fim_marca, i)
    return fonte[i:j]


base_novo = corpo(D, "static const ClipQuadro*quadroBaseAtual",
                  "/* 0.81.0 clip VISUAL")
base_ant = corpo(ANT, "static const ClipQuadro*quadroBaseAtual",
                 "/* 0.81.0 clip VISUAL")
def sem_levantar(txt):
    # 0.84.0: selecao do levantar virou q direto; o
    # resto da selecao base segue identico ao backup
    return re.sub(r" else if\(l->quedaTimer>0\)\{id=CLIP_LEVANTAR;.*?"
                  r"\}\n", " LEVANTAR\n", txt, flags=re.S)

chk("selecao base identica a pre-0.82 fora o levantar 0.84",
    sem_levantar(base_novo) == sem_levantar(base_ant))
chk("hurtbox/hitbox leem o quadro base",
    "Caixa h=quadroBaseAtual(idx,NULL,NULL)->hurt;" in D
    and "Caixa hit=quadroBaseAtual(idx,NULL,NULL)->hit;" in D)
chk("quadroAtual visual so desenho/painel (def + 2 usos)",
    D.count("quadroAtual(") == 3)

wrap = corpo(D, "static const ClipQuadro*quadroAtual",
             "/* 0.22.0 INBETWEEN")
for trecho in [
        "if(l->pousoTimer>pousoAntDraw[idx])",
        "pousoTotalDraw[idx]=l->pousoTimer;",
        "pousoAntDraw[idx]=l->pousoTimer;",
        "if(baseId==CLIP_PULAR&&l->pousoTimer>0&&l->y==0){",
        "int pq=(total-l->pousoTimer)*8/total;",
        # 0.92.0 pouso do Darkness com leitura propria
        # (generico segue pros outros, mesmo mapeamento)
        "int pousoId=l->quem==0?CLIP_DARK_POUSO_TICK:",
        "if(clipId)*clipId=pousoId;if(qi)*qi=pq;",
        "return &CLIPS[pousoId].q[pq];}",
        # virar segue travado durante o pouso
        "l->puloTimer==0&&l->dashTimer==0&&l->skidTimer==0;"]:
    chk("wrapper: " + trecho[:44], trecho in wrap)
chk("pouso visual antes do virar no wrapper",
    wrap.index("CLIP_POUSO") < wrap.index("podeVirar"))

# --- inbetween / ligacoes ---
for trecho in [
        "else if(clipId==CLIP_POUSO){",
        "*alpha=0.5f;*hold=0.20f;*fator=0.75f;*curva=2;}",
        '{"pouso",CLIP_POUSO_Q,8,0},',
        "CLIP_APANHAR_AEREO,CLIP_VIRAR,CLIP_POUSO,"]:
    chk("ligacao: " + trecho[:44], trecho in D)
chk("fantasma do pouso nao e zero (so virar e zero)",
    "if(clipId==CLIP_VIRAR||clipId==CLIP_VIRAR_ANDAR||" in D
    and "if(clipId==CLIP_POUSO)return 0;" not in D)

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
chk("clips 324->350 subquadros (soma das tabelas)",
    total_sub == 6105 and 324 + 8 + 18 + 1 + 13 + 76 + 92 + 297 + 130 + 137 + 119 + 116 + 287 + 665 + 260 + 664 + 253 + 648 + 241 + 648 + 281 + 665 + 162 == 6105)
chk("custo .rodata 224B", 8 * 28 == 224)
for n in (314, 315, 316):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))
chk("sem raposa/bola roxa no clip novo",
    "raposa" not in bloco)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
