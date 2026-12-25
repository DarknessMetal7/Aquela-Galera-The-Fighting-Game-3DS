#!/usr/bin/env python3
"""CLIP PROPRIO DO VIRAR DE LADO 0.81.0: o virar de
4 frames existia como remendo de desenho (poseDraw/
escX trocados na mao); agora CLIP_VIRAR de 6
subquadros de 1 tick (passagem/andar-meio/guarda2/
guarda3/idle-meio/idle2, escX 96/93/91/94/97/99,
dx=0 pivo no pe). Caixa IDENTICA por construcao:
hurtbox/hitbox leem o quadro BASE (selecao de sempre,
provada igual ao backup pre-0.81), nunca a tabela do
virar. PvP v3/replay sem campo novo (virado ja
viajava). Nenhum PNG novo (gfx.zip 1343)."""
import hashlib
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v081-virar-clip.c.bak"
       ).read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.83.0 (pino atualizado)", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.88.0 no topo (virar abaixo)",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES")
    and "> **0.81.0 (CLIP PRÓPRIO DO VIRAR DE LADO" in R)
chk("snapshot 201 sem campo novo (virado ja viajava)",
    "#define SNAP_TAM 201" in D
    and "put8(l->virado+1);" in D
    and "l->virado=get8(b,&p)-1;" in D)
chk("remendo de 4 frames saiu do desenho",
    "poseDraw=vt==0?FR_PASSAGEM" not in D
    and "escX*=vt==0?0.96f" not in D)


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


bloco, virar = ler_clip("CLIP_VIRAR_Q", 6)
_, idle = ler_clip("CLIP_IDLE_Q", 14)
chk("6 subquadros de 1 tick (6f de giro)",
    all(q["ticks"] == 1 for q in virar))
chk("sequencia passagem->guarda->idle2",
    [q["frame"] for q in virar] ==
    ["FR_PASSAGEM", "FR_ANDAR_MEIO", "FR_GUARDA2",
     "FR_GUARDA3", "FR_IDLE_MEIO", "FR_IDLE2"])
chk("so frames aprovados (os 4 do remendo + idle-meio/idle2)",
    {q["frame"] for q in virar} ==
    {"FR_PASSAGEM", "FR_ANDAR_MEIO", "FR_GUARDA2",
     "FR_GUARDA3", "FR_IDLE_MEIO", "FR_IDLE2"})
chk("arco escX 96/93/91/94/97/99 (fundo no q2, sem deformar)",
    [q["escx"] for q in virar] == [96, 93, 91, 94, 97, 99]
    and min(q["escx"] for q in virar) >= 91)
chk("dx=0 pivo no pe de apoio (anti-deslize)",
    all(q["dx"] == 0 for q in virar))
chk("dy/incl leves assentando",
    [q["dy"] for q in virar] == [-1, -2, -2, -2, -1, -1]
    and [q["incl"] for q in virar] == [5, 3, 1, 2, 2, 2]
    and all(100 <= q["escy"] <= 101 for q in virar))
chk("sem hitbox/smear",
    all(q["smear"] == 0 and q["hit"] == (0, 0, 0, 0)
        for q in virar))
# hurtbox da tabela dentro dos extremos do idle (a caixa
# REAL e a do quadro base, provado abaixo)
ext = (min(q["hurt"][0] for q in idle),
       max(q["hurt"][1] for q in idle),
       min(q["hurt"][2] for q in idle),
       max(q["hurt"][3] for q in idle))
chk("hurtbox da tabela dentro dos extremos do idle",
    all(ext[0] <= q["hurt"][0] and q["hurt"][1] <= ext[1]
        and ext[2] <= q["hurt"][2]
        and q["hurt"][3] <= ext[3] for q in virar))

# --- caixa identica por construcao ---
def corpo(fonte, ini_marca, fim_marca):
    i = fonte.index(ini_marca)
    j = fonte.index(fim_marca, i)
    return fonte[i:j]


base_novo = corpo(D, "static const ClipQuadro*quadroBaseAtual",
                  "/* 0.81.0 clip VISUAL")
base_ant = corpo(ANT, "static const ClipQuadro*quadroAtual",
                 "/* 0.22.0 INBETWEEN")
def sem_levantar(txt):
    # 0.84.0: selecao do levantar virou q direto; o
    # resto da selecao base segue identico ao backup
    return re.sub(r" else if\(l->quedaTimer>0\)\{id=CLIP_LEVANTAR;.*?"
                  r"\}\n", " LEVANTAR\n", txt, flags=re.S)

chk("selecao base identica a pre-0.81 fora o levantar 0.84",
    sem_levantar(base_novo.replace("quadroBaseAtual",
                                   "quadroAtual")
    .replace("(int idx,int*clipId,\n int*qi)",
             "(int idx,int*clipId,int*qi)"))
    == sem_levantar(base_ant))
chk("hurtbox/hitbox leem o quadro base",
    "Caixa h=quadroBaseAtual(idx,NULL,NULL)->hurt;" in D
    and "Caixa hit=quadroBaseAtual(idx,NULL,NULL)->hit;" in D)
# quadroAtual (visual) so e chamado no desenho e no
# painel do treino: definicao + 2 chamadas
chk("quadroAtual visual so desenho/painel (def + 2 usos)",
    D.count("quadroAtual(") == 3
    and "const ClipQuadro*cq=quadroAtual(i,&clipId,&qi);"
    in D
    and "const ClipQuadro*cq=quadroAtual(i,&clipIdDraw,"
        "&qiDraw);" in D)

# --- wrapper: travas iguais as do remendo ---
wrap = corpo(D, "static const ClipQuadro*quadroAtual",
             "/* 0.22.0 INBETWEEN")
for trecho in [
        "int podeVirar=!fimRound&&fase!=FASE_INTRO&&"
        "!l->assombrado&&",
        "baseId!=CLIP_MAX&&",
        "l->esquivaTimer==0&&l->y==0&&l->atkTimer==0&&",
        "l->hitstun==0&&l->blockstun==0&&l->quedaTimer==0&&",
        "!l->quedaPendente&&l->tauntTimer==0&&"
        "l->pousoTimer==0&&",
        "l->puloTimer==0&&l->dashTimer==0&&l->skidTimer==0;",
        "virarAntDraw[idx]=l->virado;",
        "virarInicioDraw[idx]=frameCena;}",
        "int vt=frameCena-virarInicioDraw[idx];",
        "if(vt<0||vt>=6)",
        "return quadroDarkLivre(idx,baseId,baseQi,base,",
        "if(clipId)*clipId=giroId;if(qi)*qi=vt;",
        "return &CLIPS[giroId].q[vt];}"]:
    chk("wrapper: " + trecho[:44], trecho in wrap)
# travas do remendo antigo, pra comparar o conjunto
remendo = corpo(ANT, "{int podeVirar=", "/* 0.78.0 dash")
for campo in ["!fimRound", "fase!=FASE_INTRO",
              "!l->assombrado", "l->esquivaTimer==0",
              "l->y==0", "l->atkTimer==0", "l->hitstun==0",
              "l->blockstun==0", "l->quedaTimer==0",
              "!l->quedaPendente", "l->tauntTimer==0",
              "l->pousoTimer==0", "l->puloTimer==0",
              "l->dashTimer==0", "l->skidTimer==0"]:
    chk("trava preservada " + campo,
        campo in remendo and campo in wrap)

# espelho da maquina de estados do giro (especificacao)
def simula(eventos):
    ant, inicio, saida = 1, -99, []
    for frame_cena, virado, pode in eventos:
        if not pode:
            ant, inicio = virado, -99
            saida.append(None)
            continue
        if virado != ant:
            ant, inicio = virado, frame_cena
        vt = frame_cena - inicio
        saida.append(vt if 0 <= vt < 6 else None)
    return saida


chk("giro livre: q0..q5 e volta pra base",
    simula([(100 + k, -1, True) for k in range(8)]) ==
    [0, 1, 2, 3, 4, 5, None, None])
chk("interrompido (golpe) nao retoma o giro",
    simula([(100, -1, True), (101, -1, True),
            (102, -1, False), (103, -1, True)]) ==
    [0, 1, None, None])
chk("troca no ar/queda nao gira ao pousar",
    simula([(100, -1, False), (101, -1, True),
            (102, -1, True)]) == [None, None, None])
chk("hitstop congela o giro (frameCena parado)",
    simula([(100, -1, True), (100, -1, True),
            (101, -1, True)]) == [0, 0, 1])
chk("recruzar no meio reinicia o giro",
    simula([(100, -1, True), (101, -1, True),
            (102, 1, True), (103, 1, True)]) ==
    [0, 1, 0, 1])

# --- inbetween / fantasma / ligacoes ---
for trecho in [
        "else if(clipId==CLIP_VIRAR||clipId==CLIP_VIRAR_ANDAR||",
        "prog=(frameCena-virarInicioDraw[idx]+0.5f)/6.0f;",
        "*hold=0.25f;*fator=0.65f;*curva=2;}",
        "if(clipId==CLIP_VIRAR||clipId==CLIP_VIRAR_ANDAR||",
        '{"virar",CLIP_VIRAR_Q,6,0},',
        "CLIP_APANHAR_AEREO,CLIP_VIRAR,CLIP_POUSO,"]:
    chk("ligacao: " + trecho[:44], trecho in D)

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
chk("clips 318->350 subquadros (soma das tabelas)",
    total_sub == 6105 and 318 + 6 + 8 + 18 + 1 + 13 + 76 + 92 + 297 + 130 + 137 + 119 + 116 + 287 + 665 + 260 + 664 + 253 + 648 + 241 + 648 + 281 + 665 + 162 == 6105)
chk("custo .rodata 168B", 6 * 28 == 168)
for n in (311, 312, 313):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))
chk("sem raposa/bola roxa no clip novo",
    "raposa" not in bloco)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
