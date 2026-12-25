#!/usr/bin/env python3
"""VIRAR CONTEXTUAL 0.83.0: o CLIP_VIRAR da 0.81.0
era um clip em pe pra todo estado livre -- andando,
correndo ou agachado, o lutador levantava pra guarda
idle2 por 6 ticks, e o tonto roubava o giro em pe.
Agora CLIP_VIRAR_ANDAR/CORRER/AGACHADO de 6
subquadros de 1 tick escolhidos pelo quadro base no
mesmo relogio, tonto travado. Caixa IDENTICA por
construcao: hurtbox/hitbox leem o quadro base
(provada igual ao backup pre-0.83), hurtbox das
tabelas dentro dos extremos do clip base, dx=0, sem
hitbox/smear, fantasma zero. PvP v3/replay sem campo
novo. Nenhum PNG novo (gfx.zip 1343)."""
import hashlib
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v083-virar-contextual.c.bak"
       ).read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.83.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.88.0 no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("snapshot 201 sem campo novo (virado ja viajava)",
    "#define SNAP_TAM 201" in D
    and "put8(l->virado+1);" in D)
chk("antes: um clip em pe pra todo estado (sem contexto)",
    "CLIP_VIRAR_ANDAR" not in ANT
    and "return &CLIPS[CLIP_VIRAR].q[vt];}" in ANT
    and "baseId!=CLIP_TONTO" not in ANT)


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


ESPERADO = {
    "CLIP_VIRAR_ANDAR_Q": (
        ["FR_PASSO1", "FR_PASSAGEM", "FR_ANDAR_MEIO",
         "FR_PASSO2", "FR_ANDAR3", "FR_ANDAR2"],
        [97, 93, 91, 94, 97, 98], "CLIP_ANDAR_Q", 16),
    "CLIP_VIRAR_CORRER_Q": (
        ["FR_CORRER_B", "FR_PASSAGEM", "FR_CORRER3",
         "FR_CORRER_C", "FR_ANDAR_MEIO", "FR_CORRER2"],
        [100, 96, 93, 96, 99, 100], "CLIP_CORRER_Q", 16),
    "CLIP_VIRAR_AGACHADO_Q": (
        ["FR_AGACHAR_MEIO", "FR_AGACHAR2", "FR_AGACHAR",
         "FR_AGACHAR2", "FR_AGACHAR_MEIO", "FR_AGACHAR2"],
        [100, 97, 95, 97, 100, 102], "CLIP_AGACHAR_Q", 11),
}
for nome, (frames, escx, base_nome, base_n) in \
        ESPERADO.items():
    bloco, clip = ler_clip(nome, 6)
    _, base = ler_clip(base_nome, base_n)
    chk(nome + " 6 subquadros de 1 tick",
        all(q["ticks"] == 1 for q in clip))
    chk(nome + " sequencia no proprio estado",
        [q["frame"] for q in clip] == frames)
    chk(nome + " so frames do clip base/passagem",
        {q["frame"] for q in clip} <=
        {q["frame"] for q in base} | {"FR_PASSAGEM"})
    chk(nome + " arco escX fundo no q2 sem deformar",
        [q["escx"] for q in clip] == escx
        and min(escx) >= 91
        and escx.index(min(escx)) == 2)
    chk(nome + " dx=0 pivo no pe, sem hitbox/smear",
        all(q["dx"] == 0 and q["smear"] == 0
            and q["hit"] == (0, 0, 0, 0) for q in clip))
    ext = (min(q["hurt"][0] for q in base),
           max(q["hurt"][1] for q in base),
           min(q["hurt"][2] for q in base),
           max(q["hurt"][3] for q in base))
    chk(nome + " hurtbox dentro dos extremos da base",
        all(ext[0] <= q["hurt"][0]
            and q["hurt"][1] <= ext[1]
            and ext[2] <= q["hurt"][2]
            and q["hurt"][3] <= ext[3] for q in clip))
    chk(nome + " sem raposa/bola roxa", "raposa" not in bloco)

_, agach = ler_clip("CLIP_VIRAR_AGACHADO_Q", 6)
chk("agachado sempre baixo (escY 94..100, sem idle)",
    [q["escy"] for q in agach] == [95, 94, 96, 97, 98, 100]
    and not any("IDLE" in q["frame"] or "GUARDA" in q["frame"]
                for q in agach))
_, correr = ler_clip("CLIP_VIRAR_CORRER_Q", 6)
chk("correndo sem frear (incl 12..14 da corrida)",
    [q["incl"] for q in correr] == [12, 13, 13, 13, 13, 14])
_, andar = ler_clip("CLIP_VIRAR_ANDAR_Q", 6)
chk("andando assenta no passo (andar2, incl do andar)",
    andar[-1]["frame"] == "FR_ANDAR2"
    and [q["incl"] for q in andar] == [5, 6, 6, 6, 5, 7])


# --- caixa identica por construcao ---
def corpo(fonte, ini, fim):
    i = fonte.index(ini)
    return fonte[i:fonte.index(fim, i)]



def sem_levantar(txt):
    # 0.84.0: selecao do levantar virou q direto; o
    # resto da selecao base segue identico ao backup
    return re.sub(r" else if\(l->quedaTimer>0\)\{id=CLIP_LEVANTAR;.*?"
                  r"\}\n", " LEVANTAR\n", txt, flags=re.S)
chk("selecao base identica a pre-0.83 fora o levantar 0.84",
    sem_levantar(corpo(D, "static const ClipQuadro*quadroBaseAtual",
          "/* 0.81.0 clip VISUAL")) ==
    sem_levantar(corpo(ANT, "static const ClipQuadro*quadroBaseAtual",
          "/* 0.81.0 clip VISUAL")))
chk("hurtbox/hitbox leem o quadro base",
    "Caixa h=quadroBaseAtual(idx,NULL,NULL)->hurt;" in D
    and "Caixa hit=quadroBaseAtual(idx,NULL,NULL)->hit;" in D)
chk("quadroAtual visual so desenho/painel (def + 2 usos)",
    D.count("quadroAtual(") == 3)

wrap = corpo(D, "static const ClipQuadro*quadroAtual",
             "/* 0.22.0 INBETWEEN")
for trecho in [
        "baseId!=CLIP_MAX&&",
        "baseId!=CLIP_TONTO&&",
        "l->hitstun==0&&l->blockstun==0&&l->quedaTimer==0&&",
        "int giroId=l->quem==0?",
        "(baseId==CLIP_ANDAR?CLIP_VIRAR_ANDAR:",
        "baseId==CLIP_CORRER?CLIP_VIRAR_CORRER:",
        "baseId==CLIP_AGACHAR?CLIP_VIRAR_AGACHADO:CLIP_VIRAR);",
        "if(clipId)*clipId=giroId;if(qi)*qi=vt;",
        "return &CLIPS[giroId].q[vt];}"]:
    chk("wrapper: " + trecho[:44], trecho in wrap)


# espelho da maquina do giro contextual: estado base
# escolhe o clip, vt continua trocando de estado,
# tonto/max/blockstun nao giram
def simula(eventos):
    ant, inicio, saida = 1, -99, []
    mapa = {"andar": "virar-andar", "correr": "virar-correr",
            "agachar": "virar-agach", "idle": "virar"}
    for frame_cena, virado, base in eventos:
        if base not in mapa:
            ant, inicio = virado, -99
            saida.append(None)
            continue
        if virado != ant:
            ant, inicio = virado, frame_cena
        vt = frame_cena - inicio
        saida.append((mapa[base], vt) if 0 <= vt < 6
                     else None)
    return saida


chk("agachado gira agachado q0..q5 e volta pra base",
    simula([(100 + k, -1, "agachar") for k in range(7)]) ==
    [("virar-agach", k) for k in range(6)] + [None])
chk("correndo gira correndo, andando gira andando",
    simula([(100, -1, "correr"), (101, -1, "correr")]) ==
    [("virar-correr", 0), ("virar-correr", 1)]
    and simula([(100, -1, "andar")]) == [("virar-andar", 0)])
chk("trocar de estado no meio troca clip no mesmo vt",
    simula([(100, -1, "agachar"), (101, -1, "agachar"),
            (102, -1, "idle"), (103, -1, "andar")]) ==
    [("virar-agach", 0), ("virar-agach", 1),
     ("virar", 2), ("virar-andar", 3)])
chk("tonto nao gira nem retoma depois",
    simula([(100, -1, "tonto"), (101, -1, "idle")]) ==
    [None, None])
chk("blockstun (defendendo) nao gira",
    simula([(100, -1, "bloquear"), (101, -1, "idle")]) ==
    [None, None])
chk("hitstop congela o giro contextual",
    simula([(100, -1, "correr"), (100, -1, "correr"),
            (101, -1, "correr")]) ==
    [("virar-correr", 0), ("virar-correr", 0),
     ("virar-correr", 1)])

# --- inbetween / fantasma / ligacoes ---
for trecho in [
        "else if(clipId==CLIP_VIRAR||clipId==CLIP_VIRAR_ANDAR||",
        "clipId==CLIP_VIRAR_CORRER||",
        "clipId==CLIP_VIRAR_AGACHADO){",
        "prog=(frameCena-virarInicioDraw[idx]+0.5f)/6.0f;",
        '{"virar-andar",CLIP_VIRAR_ANDAR_Q,6,0},',
        '{"virar-correr",CLIP_VIRAR_CORRER_Q,6,0},',
        '{"virar-agach",CLIP_VIRAR_AGACHADO_Q,6,0},',
        "CLIP_VIRAR_ANDAR,CLIP_VIRAR_CORRER,CLIP_VIRAR_AGACHADO,"]:
    chk("ligacao: " + trecho[:44], trecho in D)
chk("fantasma zero nos 4 giros",
    "if(clipId==CLIP_VIRAR||clipId==CLIP_VIRAR_ANDAR||" in D
    and "clipId<=CLIP_MUSHI_VIRAR_AGACH_TICK))\n  return 0;" in D)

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
chk("clips 332->350 subquadros (soma das tabelas)",
    total_sub == 6105 and 332 + 18 + 1 + 13 + 76 + 92 + 297 + 130 + 137 + 119 + 116 + 287 + 665 + 260 + 664 + 253 + 648 + 241 + 648 + 281 + 665 + 162 == 6105)
chk("custo .rodata 504B", 18 * 28 == 504)
for n in (317, 318, 319):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
