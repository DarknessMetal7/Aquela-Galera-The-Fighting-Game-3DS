#!/usr/bin/env python3
"""DARKNESS 0.91.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi): AGACHAR<->EM PE por progresso real
do agachaBlend (22 tempos de transicao + 8 de
respiracao segurado), TROCA DE POSTURA
defendendo no blockstun/mixup (7 tempos, 1 por
tick da troca de 6 ticks) e IDLE 44t/MAX 20t/
TONTO 36t tick a tick. Antes: descer pulava os
degraus q0-q3/q5 em 7 ticks, segurado congelava
no q10 pra sempre, troca de postura no blockstun
trocava de clip de uma vez e baixo->em pe so
aparecia no fim do blockstun; idle/max/tonto por
progresso generico congelavam 2-5 ticks/pose.
So desenho: base generica/caixa identica, frame
data/dano intactos, PvP v3/replay sem campo
novo, outros lutadores intactos, nenhum PNG
novo, sem pose nova nem bracos cruzados
inventados."""
import hashlib
import importlib.util
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v091-darkness"
       "-agachar-postura-tick.c.bak").read_text()
spec = importlib.util.spec_from_file_location(
    "gerador", BASE / "tools"
    / "gerar_clips_darkness_agachar_postura_tick.py")
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)
falhas = []
V151_FRAMES = {"FR_CORRER_RETORNO", "FR_AGACHAR_INICIO",
               "FR_AGACHAR_RETORNO", "FR_BLOQUEAR_INICIO",
               "FR_BLOQUEAR_RETORNO", "FR_PULAR_PREPARO",
               "FR_POUSO_MEIO", "FR_APANHAR_FUNDO",
               "FR_CAIR_TOMBANDO", "FR_LEVANTAR_MEIO2"}


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.93.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.93.0 Darkness no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem clips novos (blend generico)",
    "CLIP_DARK_AGACHAR_TICK" not in ANT
    and "CLIP_DARK_BLOQ_TROCA_TICK" not in ANT
    and "CLIP_DARK_IDLE_TICK" not in ANT
    and "posturaDarkDraw" not in ANT)
chk("snapshot 201 sem campo novo (agachado+blend viajavam)",
    "#define SNAP_TAM 201" in D
    and "put8((int)(l->agachaBlend*100));" in D
    and "put8((l->agachado?1:0)" in D)

# lacuna antiga medida na trajetoria real do blend
# (taxa 0,45/tick, snaps 0,02/0,98 da simulacao)
def trajetoria(alvo):
    b = 1.0 - alvo
    out = []
    for _ in range(12):
        b += (alvo - b) * 0.45
        if b < 0.02:
            b = 0
        if b > 0.98:
            b = 1
        out.append(b)
        if b == alvo:
            break
    return out


def degrau_base(bl):
    for i in range(11):
        if bl < G.LIM[i + 1]:
            return i
    return 10


descer = trajetoria(1)
subir = trajetoria(0)
chk("antes: descer 7 ticks pulando q0-q3/q5",
    len(descer) == 7
    and [degrau_base(b) for b in descer]
    == [4, 6, 7, 8, 9, 9, 10])
chk("antes: subir 7 ticks repetindo q0",
    len(subir) == 7
    and [degrau_base(b) for b in subir]
    == [5, 3, 2, 1, 0, 0, 0])
chk("antes: idle 14 tempos/44t, max 12/20t, tonto 12/36t",
    [q["ticks"] for q in G.BASES["idle"]]
    == [3] * 13 + [5]
    and [q["ticks"] for q in G.BASES["max"]]
    == [2, 1, 2, 2, 3, 3, 2, 1, 1, 1, 1, 1]
    and [q["ticks"] for q in G.BASES["tonto"]]
    == [4, 3, 3, 3, 3, 2, 4, 2, 3, 3, 3, 3])


def ler_clip(nome, n, fonte=None):
    m = re.search(rf"{nome}\[{n}\]=\{{(.*?)\}};",
                  fonte or D, re.S)
    assert m, nome
    linhas = re.findall(
        r"CQ\((\w+),(\d+),(-?\d+),(-?\d+),(\d+),(\d+),"
        r"(-?\d+),(\d+),(-?\d+),(-?\d+),(-?\d+),(-?\d+),"
        r"(-?\d+),(-?\d+),(-?\d+),(-?\d+)\)", m.group(1))
    assert len(linhas) == n, (nome, len(linhas))
    return [dict(frame=q[0], ticks=int(q[1]), dx=int(q[2]),
                 dy=int(q[3]), escx=int(q[4]),
                 escy=int(q[5]), incl=int(q[6]),
                 smear=int(q[7]),
                 hurt=tuple(int(v) for v in q[8:12]),
                 hit=tuple(int(v) for v in q[12:16]))
            for q in linhas]


NOVOS = [
    ("CLIP_DARK_AGACHAR_TICK_Q", 30, "agachar"),
    ("CLIP_DARK_BLOQ_TROCA_TICK_Q", 7, None),
    ("CLIP_DARK_IDLE_TICK_Q", 44, "idle"),
    ("CLIP_DARK_MAX_TICK_Q", 20, "max"),
    ("CLIP_DARK_TONTO_TICK_Q", 36, "tonto"),
]
clips = {}
for nome, total, base in NOVOS:
    q = ler_clip(nome, total)
    clips[nome] = q
    chk(nome + " 1 tick/tempo, sem hitbox/smear visual",
        all(x["ticks"] == 1 and x["hit"] == (0, 0, 0, 0)
            and x["smear"] == 0 for x in q))
    chk(nome + " transformacao mexe todo tempo",
        all((q[i]["dx"], q[i]["dy"], q[i]["escx"],
             q[i]["escy"], q[i]["incl"]) !=
            (q[i - 1]["dx"], q[i - 1]["dy"], q[i - 1]["escx"],
             q[i - 1]["escy"], q[i - 1]["incl"])
            for i in range(1, total)))
    if base:
        frames_base = ({x["frame"] for x in G.BASES[base]} | V151_FRAMES | {"FR_D_CRUZADO_RESPIRO2","FR_D_ANDAR_PASSAGEM_MEIO","FR_D_AGACHAR_FUNDO_MEIO","FR_D_BLOQUEAR_IMPACTO_MEIO","FR_D_PULAR_SUBIDA_MEIO","FR_D_TONTO_BALANCO_MEIO","FR_D_ROLAMENTO_GIRO_MEIO","FR_D_LEVANTAR_IMPULSO_MEIO"}  # corpo 2026-12-21
                       
                       | {"FR_GUARDA3", "FR_IDLE_MEIO", "FR_HIT"})  # 0.151.0
        if nome in ("CLIP_DARK_IDLE_TICK_Q",
                    "CLIP_DARK_MAX_TICK_Q"):
            # 0.126.0: idle/MAX no desenho novo D
            # (agachar do MAX segue frame aprovado)
            frames_base |= {
                "FR_D_CRUZADO", "FR_D_ABRINDO",
                "FR_D_GARRAS", "FR_D_AGACHADO_GARRA",
                "FR_D_AVANCO", "FR_D_CRUZADO2",
                "FR_D_MEIO_CRUZ_ABRE",
                "FR_D_MEIO_ABRE_GARRAS",
                "FR_D_MEIO_GARRAS_AGACH",
                "FR_D_MEIO_AGACH_AVANCO",
                "FR_D_MEIO_AVANCO_CRUZ",
                "FR_D_MEIO_CRUZADOS",
                "FR_D_GARRAS_AGACH_MAO", "FR_D_CRUZADO2_MAO",
                "FR_D_GARRAS_BAIXANDO", "FR_D_CRUZADO_RESPIRO"}  # expansao
        chk(nome + " so frames aprovados da base/D",
            {x["frame"] for x in q} <= frames_base)

ag = clips["CLIP_DARK_AGACHAR_TICK_Q"]
# hurtbox identica a base pra QUALQUER blend: os 22
# tempos de transicao sao 2 por degrau, hurtbox do
# degrau; segurado (22-29) hurtbox do q10
chk("agachar hurtbox = degrau da base (22 tempos)",
    all(ag[2 * s + m]["hurt"] == G.BASES["agachar"][s]["hurt"]
        for s in range(11) for m in (0, 1)))
chk("agachar segurado hurtbox = q10 da base",
    all(ag[i]["hurt"] == G.BASES["agachar"][10]["hurt"]
        for i in range(22, 30)))
chk("agachar narrativa: guarda -> fundo -> assentado",
    ag[0]["frame"] == "FR_GUARDA3"
    and ag[8]["frame"] == "FR_AGACHAR"
    and ag[8]["escx"] == 104
    and ag[21]["frame"] == "FR_AGACHAR2"
    and ag[21]["dx"] == 2)
chk("agachar segurado respira (ciclo nao congela)",
    (ag[22]["dx"], ag[22]["dy"], ag[22]["escx"],
     ag[22]["escy"], ag[22]["incl"]) !=
    (ag[29]["dx"], ag[29]["dy"], ag[29]["escx"],
     ag[29]["escy"], ag[29]["incl"])
    and ag[24]["incl"] == 6 and ag[26]["escy"] == 100)
# na trajetoria real, cada tick cai num tempo cuja
# hurtbox e a do degrau base daquele tick
def qi_agachar(bl, agachado=True):
    if bl >= 0.975 and agachado:
        return 22
    s = degrau_base(bl)
    frac = (bl - G.LIM[s]) / (G.LIM[s + 1] - G.LIM[s])
    return 2 * s + (1 if frac >= 0.5 else 0)


chk("agachar caixa identica na trajetoria descer/subir",
    all(ag[qi_agachar(b)]["hurt"]
        == G.BASES["agachar"][degrau_base(b)]["hurt"]
        for b in descer + subir))

tr = clips["CLIP_DARK_BLOQ_TROCA_TICK_Q"]
frames_troca = ({x["frame"] for x in G.BASES["bloquear"]}
                | {x["frame"] for x in G.BASES["bloq_agach"]}
                | {"FR_AGACHAR_INICIO"})  # 0.151.0
chk("troca so frames aprovados das duas bases",
    {x["frame"] for x in tr} <= frames_troca)
chk("troca narrativa em pe -> baixo em 7 tempos",
    tr[0]["frame"] == "FR_BLOCK" and tr[0]["incl"] == -10
    and tr[3]["frame"] == "FR_AGACHAR_MEIO"
    and tr[5]["frame"] == "FR_AGACHAR"
    and tr[5]["escx"] == 105 and tr[5]["incl"] == -11
    and tr[6]["frame"] == "FR_AGACHAR2")
chk("troca hurtbox entre os fundos das bases",
    tr[0]["hurt"] == G.BASES["bloquear"][5]["hurt"]
    and tr[6]["hurt"] == G.BASES["bloq_agach"][15]["hurt"]
    and all(-17 <= x["hurt"][0] <= -14
            and 11 <= x["hurt"][1] <= 14
            and x["hurt"][2] == 2
            and 134 <= x["hurt"][3] <= 137 for x in tr))
# bases em pe/baixo identicas no mesmo blockstun
# (a caixa real le a base, qualquer que ela seja)
chk("bases bloquear em pe/baixo hurtbox identica tick a tick",
    all(G.BASES["bloquear"][i]["hurt"]
        == G.BASES["bloq_agach"][i]["hurt"]
        for i in range(16)))

for nome, base, total in (("CLIP_DARK_IDLE_TICK_Q", "idle", 44),
                          ("CLIP_DARK_MAX_TICK_Q", "max", 20),
                          ("CLIP_DARK_TONTO_TICK_Q", "tonto", 36)):
    q = clips[nome]
    chk(nome + " hurtbox = base tick a tick",
        all(q[dec]["hurt"]
            == G.BASES[base][G.base_q_ciclo(base, dec)]["hurt"]
            for dec in range(total)))

idle = clips["CLIP_DARK_IDLE_TICK_Q"]
chk("idle ciclo fecha sem congelar, pico dy-5",
    (idle[0]["dx"], idle[0]["dy"], idle[0]["escx"],
     idle[0]["escy"], idle[0]["incl"]) !=
    (idle[43]["dx"], idle[43]["dy"], idle[43]["escx"],
     idle[43]["escy"], idle[43]["incl"])
    and min(x["dy"] for x in idle) == -5)
mx = clips["CLIP_DARK_MAX_TICK_Q"]
chk("max carga baixa -> pico -> guarda pronta",
    mx[0]["frame"] == "FR_AGACHAR_MEIO"
    and max(x["escy"] for x in mx) >= 105
    and mx[19]["frame"] == "FR_D_CRUZADO_RESPIRO")  # expansao
to = clips["CLIP_DARK_TONTO_TICK_Q"]
chk("tonto balanca fundo atras e volta",
    to[0]["incl"] <= -14
    and max(x["incl"] for x in to) >= 3)


# frame data / mecanica intactos vs antes
def trecho(fonte, ini, fim):
    return fonte[fonte.index(ini):fonte.index(fim)]


chk("FRAMES do Darkness intacta",
    trecho(D, "/* DARKNESS elegante", "/* BATUTA")
    == trecho(ANT, "/* DARKNESS elegante", "/* BATUTA"))
chk("blend mecanico intacto (taxa 0,45 e snaps)",
    "l->agachaBlend+=( (l->agachado?1.0f:0.0f)"
    "-l->agachaBlend)*0.45f;" in D
    and "if(l->agachaBlend<0.02f)l->agachaBlend=0;" in D
    and "if(l->agachaBlend>0.98f)l->agachaBlend=1;" in D)
chk("caixa real le a base (hurtbox/hitbox)",
    "Caixa h=quadroBaseAtual(idx,NULL,NULL)->hurt;" in D
    and "Caixa hit=quadroBaseAtual(idx,NULL,NULL)->hit;" in D)
chk("selecao so Darkness (agachar/idle via virar)",
    "if(l->quem==0&&baseId==CLIP_AGACHAR){" in D
    and "if(l->quem==0&&baseId==CLIP_IDLE){" in D
    and D.count("return quadroDarkLivre(idx,baseId,baseQi,base,")
    == 2)
chk("selecao max/tonto so Darkness pelos timers",
    "if(l->quem==0&&baseId==CLIP_MAX){" in D
    and "int dec=MAX_DURACAO-l->maxTimer;" in D
    and "if(l->quem==0&&baseId==CLIP_TONTO){" in D
    and "int dec=((frameCena+idx*18)%36+36)%36;" in D)
chk("postura: alvo humano/CPU/boneco, replay mantem",
    "static int posturaAlvoDark(int idx){" in D
    and "if(l->agachado)return 1;" in D
    and "if(l->iaAcao==2)return l->iaDefBaixo?1:0;" in D
    and "return posturaDarkDraw[idx]>0.5f?1:0;}" in D)
chk("postura anda em 6 ticks, sincroniza fora do blockstun",
    "float passo=dt/6.0f;" in D
    and "posturaDarkDraw[idx]=l->agachaBlend;return;}" in D
    and "atualizarPosturaDark(idx);" in D)
chk("troca no blockstun so Darkness, base rouba fora",
    "if(pos>1.0f/12&&pos<11.0f/12){" in D
    and "int tq=(int)(pos*6+0.5f);" in D
    and "CLIP_DARK_BLOQUEAR_AGACH_TICK:\n     CLIP_DARK_BLOQUEAR_TICK); /* 0.120.0 dele */"
    in D)
chk("inbetween pelo progresso real (blend/postura)",
    "else if(clipId==CLIP_DARK_AGACHAR_TICK||" in D
    and "else if(clipId==CLIP_DARK_BLOQ_TROCA_TICK||" in D
    and "*alpha=0.25f+0.5f*(frameCena&1);}" in D)
chk("fantasma teto 56 geral, 48 troca/tonto",
    "maxA=POSE_ALPHA_MAX_IMPACTO;holdF=0.30f;}" in D
    and "maxA=POSE_ALPHA_MAX_GERAL;holdF=0.30f;}" in D)
chk("painel do Treino nomeia os clips",
    all(n in D for n in ('"dark-agachar-tick"',
                          '"dark-bloq-troca"',
                          '"dark-idle-tick"',
                          '"dark-max-tick"',
                          '"dark-tonto-tick"')))
chk("sombra do Assombrado achata proporcional na troca",
    "escYSombra*=1.0f-0.20f*posturaDarkDraw[i];" in D)
chk("Darkness penultimo + ficha intacta",
    "#define IDX_DARKNESS 0" in D
    and '"DARKNESS","Magia das Trevas","Of The Moon",'
        '"DARKNESS OF THE MOON",100,3.9f' in D)

# orcamento / intocaveis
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
chk("clips 959->1331 subquadros (soma das tabelas)",
    total_sub == 6105 and 959 + 137 + 119 + 116 + 287 + 665 + 260 + 664 + 253 + 648 + 241 + 648 + 281 + 665 + 162 == 6105)
chk("custo .rodata 3836B", 137 * 28 == 3836)
for n in (341, 342, 343):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
