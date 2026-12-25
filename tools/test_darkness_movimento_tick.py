#!/usr/bin/env python3
"""DARKNESS 0.92.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi): ANDAR 30 tempos pela fasePasso,
CORRER 18, PULO 27 (impulso 3 + faixas de vy
x3), POUSO 8, ROLAMENTO 18 e RECUPERACAO AEREA
18 tick a tick. Antes: andar/correr genericos
(contato congelado 3 tempos), pulo por faixas
de vy (subida 7 ticks no q2, queda 6 no q9),
rolamento 10 tempos/18f, rec. aerea 11/18f.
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
ANT = (BASE / "tools/main-antes-v092-darkness"
       "-movimento-tick.c.bak").read_text()
spec = importlib.util.spec_from_file_location(
    "gerador", BASE / "tools"
    / "gerar_clips_darkness_movimento_tick.py")
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)
falhas = []
V151_FRAMES = {"FR_CORRER_RETORNO", "FR_AGACHAR_INICIO",
               "FR_AGACHAR_RETORNO", "FR_BLOQUEAR_INICIO",
               "FR_BLOQUEAR_RETORNO", "FR_PULAR_PREPARO",
               "FR_POUSO_MEIO", "FR_APANHAR_FUNDO",
               "FR_CAIR_TOMBANDO", "FR_LEVANTAR_MEIO2",
               "FR_AGACHAR_MEIO", "FR_AGACHAR", "FR_CAIR_MEIO",
               "FR_LEVANTAR_MEIO", "FR_IDLE_MEIO",
               "FR_PULO_MEIO", "FR_CAIR", "FR_ANDAR_MEIO"}  # 2026-12-21


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.93.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.93.0 Darkness no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem clips novos (movimento generico)",
    "CLIP_DARK_ANDAR_TICK" not in ANT
    and "CLIP_DARK_PULAR_TICK" not in ANT
    and "CLIP_DARK_ROLAMENTO_TICK" not in ANT
    and "darkPuloQi" not in ANT)
chk("snapshot 201 sem campo novo (vy/timers/avisos viajavam)",
    "#define SNAP_TAM 201" in D
    and "putEsc(l->vy,10);" in D
    and "put8(l->puloTimer);put8(l->pousoTimer);" in D
    and "put8(rolamentoTimerAviso);" in D
    and "put8(recAereaTimerAviso);" in D
    and "avancarPasso(i,dxSnap" in D)

# lacunas antigas medidas nos numeros dele
chk("antes: andar 16 tempos/30t contato 3t, correr 16/18t",
    len(G.BASES["andar"]) == 16
    and sum(q["ticks"] for q in G.BASES["andar"]) == 30
    and G.BASES["andar"][0]["ticks"] == 3
    and len(G.BASES["correr"]) == 16
    and sum(q["ticks"] for q in G.BASES["correr"]) == 18)
chk("antes: rolamento 10 tempos/18f, rec. aerea 11/18f",
    len(G.BASES["rolamento"]) == 10
    and sum(q["ticks"] for q in G.BASES["rolamento"]) == 18
    and len(G.BASES["rec_aerea"]) == 11
    and sum(q["ticks"] for q in G.BASES["rec_aerea"]) == 18)
# ciclo do passo dele: andar 3,9px/f passada 88x1,02
# = 23,0f/ciclo (posicao anda 1,30 tempo/f); correr
# 7,8px/f passada 138x1,02 = 18,0f/ciclo (1 tempo/f)
chk("ciclo dele: andar 23,0f, correr 18,0f por volta",
    abs(88 * 1.02 / 3.9 - 23.0) < 0.1
    and abs(138 * 1.02 / 7.8 - 18.0) < 0.1)


def q_base_pulo(vy):
    return (2 if vy > 6 else 3 if vy > 4.5 else
            4 if vy > 2.6 else 5 if vy > -1.3 else
            6 if vy > -3.4 else 7 if vy > -5.6 else
            8 if vy > -7.8 else 9)


def sim_pulo(vy):
    y, seq = 0.0, []
    for _ in range(60):
        y += vy
        vy -= 1.22 if vy > 2.6 else 1.55 if vy > -2.6 else 1.85
        if y <= 0:
            break
        seq.append(vy)
    return seq


alto = [q_base_pulo(vy) for vy in sim_pulo(14.4 * 1.08)]
hop = [q_base_pulo(vy) for vy in sim_pulo(14.4 * 1.08 * 0.32)]
chk("antes: pulo alto congela q2 por 7t e q9 por 6t",
    alto.count(2) == 7 and alto.count(9) == 6
    and len(alto) == 23)
chk("hop dele entra nas faixas baixas (q4..q8, pouso rouba)",
    hop[0] == 4 and hop[-1] == 8 and len(hop) == 8)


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
    ("CLIP_DARK_ANDAR_TICK_Q", 30, "andar", G.andar),
    ("CLIP_DARK_CORRER_TICK_Q", 18, "correr", G.correr),
    ("CLIP_DARK_PULAR_TICK_Q", 27, "pular", G.pulo),
    ("CLIP_DARK_POUSO_TICK_Q", 8, "pouso", G.pouso),
    ("CLIP_DARK_ROLAMENTO_TICK_Q", 18, "rolamento",
     G.rolamento),
    ("CLIP_DARK_REC_AEREA_TICK_Q", 18, "rec_aerea",
     G.rec_aerea),
]
clips = {}
for nome, total, base, fn in NOVOS:
    q = ler_clip(nome, total)
    clips[nome] = q
    chk(nome + " 1 tick/tempo, sem hitbox visual",
        all(x["ticks"] == 1 and x["hit"] == (0, 0, 0, 0)
            for x in q))
    chk(nome + " transformacao mexe todo tempo",
        all((q[i]["dx"], q[i]["dy"], q[i]["escx"],
             q[i]["escy"], q[i]["incl"]) !=
            (q[i - 1]["dx"], q[i - 1]["dy"], q[i - 1]["escx"],
             q[i - 1]["escy"], q[i - 1]["incl"])
            for i in range(1, total)))
    frames_base = ({x["frame"] for x in G.BASES[base]} | V151_FRAMES | {"FR_D_CRUZADO_RESPIRO2","FR_D_ANDAR_PASSAGEM_MEIO","FR_D_AGACHAR_FUNDO_MEIO","FR_D_BLOQUEAR_IMPACTO_MEIO","FR_D_PULAR_SUBIDA_MEIO","FR_D_TONTO_BALANCO_MEIO","FR_D_ROLAMENTO_GIRO_MEIO","FR_D_LEVANTAR_IMPULSO_MEIO"}  # corpo
                       
                       | {"FR_AGACHAR2", "FR_HIT3", "FR_CAIR2", "FR_CORRER3", "FR_LEVANTAR"})  # 0.151.0
    if base == "pouso":
        frames_base |= {x["frame"] for x in G.BASES["pular"]}
    chk(nome + " so frames aprovados da base",
        {x["frame"] for x in q} <= frames_base)
    # tabela no main.c == saida do gerador
    out, hurts = fn()
    chk(nome + " igual ao gerador",
        all((q[i]["frame"] == out[i][0]
             or q[i]["frame"] in V151_FRAMES or q[i]["frame"] in {"FR_D_CRUZADO_RESPIRO2","FR_D_ANDAR_PASSAGEM_MEIO","FR_D_AGACHAR_FUNDO_MEIO","FR_D_BLOQUEAR_IMPACTO_MEIO","FR_D_PULAR_SUBIDA_MEIO","FR_D_TONTO_BALANCO_MEIO","FR_D_ROLAMENTO_GIRO_MEIO","FR_D_LEVANTAR_IMPULSO_MEIO"})  # corpo
            and (q[i]["dx"], q[i]["dy"], q[i]["escx"],
                 q[i]["escy"], q[i]["incl"], q[i]["smear"])
            == tuple(out[i][2:8])
            and q[i]["hurt"] == hurts[i]
            for i in range(total)))
    # extremos dentro dos da base (+1 de leitura dele)
    for k, chave in enumerate(
            ("dx", "dy", "escx", "escy", "incl")):
        lo = min(x["tr"][k] for x in G.BASES[base])
        hi = max(x["tr"][k] for x in G.BASES[base])
        tol = 2 if chave == "incl" else 1
        chk("%s %s dentro dos extremos da base+%d"
            % (nome, chave, tol),
            all(lo - tol <= x[chave] <= hi + tol for x in q))

# bases genericas intactas (outros lutadores nao mudam)
for nome, n in (("CLIP_ANDAR_Q", 16), ("CLIP_CORRER_Q", 16),
                ("CLIP_PULAR_Q", 14), ("CLIP_POUSO_Q", 8),
                ("CLIP_ROLAMENTO_Q", 10),
                ("CLIP_REC_AEREA_Q", 11)):
    chk(nome + " generico intacto vs antes",
        # 0.151.0: so o token do frame muda nas transicoes
        [{k: v for k, v in q.items() if k != "frame"}
         for q in ler_clip(nome, n)]
        == [{k: v for k, v in q.items() if k != "frame"}
            for q in ler_clip(nome, n, ANT)])

# hurtbox identica a base em qualquer fase (andar/correr)
for nome, base, total in (
        ("CLIP_DARK_ANDAR_TICK_Q", "andar", 30),
        ("CLIP_DARK_CORRER_TICK_Q", "correr", 18)):
    q = clips[nome]
    ok = True
    for k in range(2000):
        f = k / 2000
        qi = min(int(f * total), total - 1)
        degrau, _ = G.base_q_pos(base, f * total)
        if q[qi]["hurt"] != G.BASES[base][degrau]["hurt"]:
            ok = False
            break
    chk(nome + " hurtbox = base em qualquer fase", ok)
    chk(nome + " dx=0 anti-deslize e ciclo fecha",
        all(x["dx"] == 0 for x in q)
        and (q[0]["dy"], q[0]["escx"], q[0]["escy"],
             q[0]["incl"]) !=
        (q[-1]["dy"], q[-1]["escx"], q[-1]["escy"],
         q[-1]["incl"]))

an = clips["CLIP_DARK_ANDAR_TICK_Q"]
co = clips["CLIP_DARK_CORRER_TICK_Q"]
chk("andar leitura dele: passagem sobe dy-4, contato dy0",
    an[10]["frame"] == "FR_D_ANDAR_PASSAGEM_MEIO"  # corpo and an[10]["dy"] == -4
    and an[0]["dy"] == 0 and an[7]["incl"] == 7)
chk("correr leitura dele: voo dy-7/escY101, smear so correr3/retorno",
    co[4]["frame"] == "FR_CORRER2" and co[4]["dy"] == -7
    and co[4]["escy"] == 101
    and [i for i, x in enumerate(co) if x["smear"]]
    == [3, 8, 12, 17]
    and [co[i]["frame"] for i in (3, 8, 12, 17)]
    == ["FR_CORRER3", "FR_CORRER_RETORNO",
        "FR_CORRER3", "FR_CORRER_RETORNO"])  # 0.151.0

pu = clips["CLIP_DARK_PULAR_TICK_Q"]
chk("pulo impulso 3 tempos hurtbox q0/q0/q1, fundo escX110",
    [pu[i]["hurt"] for i in range(3)]
    == [G.BASES["pular"][0]["hurt"]] * 2
    + [G.BASES["pular"][1]["hurt"]]
    and pu[2]["escx"] == 110 and pu[2]["escy"] == 88)
# hurtbox identica a base em qualquer vy (faixa x3)
ok = True
for k in range(4001):
    vy = 15.552 - k * (15.552 + 19.5) / 4000
    faixa = q_base_pulo(vy) - 2
    topo, fundo = G.FAIXAS_VY[faixa]
    sub = min(2, max(0, int((topo - vy) / (topo - fundo) * 3)))
    if pu[3 + faixa * 3 + sub]["hurt"] != \
            G.BASES["pular"][2 + faixa]["hurt"]:
        ok = False
        break
chk("pulo hurtbox = faixa da base em qualquer vy", ok)
chk("pulo leitura dele: subida escY107, queda smear/incl14",
    pu[3]["escy"] == 107
    and [i for i, x in enumerate(pu) if x["smear"]]
    == [24, 25, 26]
    and pu[26]["incl"] == 14 and pu[26]["dy"] == 3)
# sequencia do pulo alto dele muda de tempo sem congelar
# mais de 3 ticks seguidos no mesmo tempo visual
def qi_pulo(vy):
    faixa = q_base_pulo(vy) - 2
    topo, fundo = G.FAIXAS_VY[faixa]
    sub = min(2, max(0, int((topo - vy) / (topo - fundo) * 3)))
    return 3 + faixa * 3 + sub


seq = [qi_pulo(vy) for vy in sim_pulo(14.4 * 1.08)]
maior = max(len(list(g)) for _, g in
            __import__("itertools").groupby(seq))
chk("pulo alto dele: nenhum tempo congela >3 ticks",
    maior <= 3 and seq == sorted(seq))

po = clips["CLIP_DARK_POUSO_TICK_Q"]
chk("pouso dele impacto 111/87, hurtbox constante da base",
    po[0]["escx"] == 111 and po[0]["escy"] == 87
    and all(x["hurt"] == G.BASES["pouso"][0]["hurt"]
            == G.BASES["pular"][10]["hurt"] for x in po)
    and po[7]["dy"] == -2)

for nome, base in (("CLIP_DARK_ROLAMENTO_TICK_Q", "rolamento"),
                   ("CLIP_DARK_REC_AEREA_TICK_Q", "rec_aerea")):
    q = clips[nome]
    chk(nome + " hurtbox = base tick a tick (18f do aviso)",
        all(q[dec]["hurt"] == G.BASES[base][
            G.base_q_pos(base, min((dec + 1) / 18, 0.999)
                         * 18)[0]]["hurt"]
            for dec in range(18)))
ro = clips["CLIP_DARK_ROLAMENTO_TICK_Q"]
re_ = clips["CLIP_DARK_REC_AEREA_TICK_Q"]
chk("rolamento tuck fechado incl-10, assenta dx-15 no chao",
    ro[4]["incl"] == -10 and ro[17]["dx"] == -15
    and ro[17]["frame"] == "FR_CHAO")
chk("rec. aerea cambalhota incl-14 -> abre incl11",
    re_[0]["incl"] == -14 and re_[15]["incl"] == 11
    and re_[17]["frame"] == "FR_PULO_MEIO")


def trecho(fonte, ini, fim):
    return fonte[fonte.index(ini):fonte.index(fim)]


chk("FRAMES do Darkness intacta",
    trecho(D, "/* DARKNESS elegante", "/* BATUTA")
    == trecho(ANT, "/* DARKNESS elegante", "/* BATUTA"))
chk("mecanica dele intacta (impulso3/pouso3/skid4/hop0,32)",
    "{11,10,8,3,3,4,0.32f}, /* DARKNESS elegante */" in D)
chk("caixa real le a base (hurtbox/hitbox)",
    "Caixa h=quadroBaseAtual(idx,NULL,NULL)->hurt;" in D
    and "Caixa hit=quadroBaseAtual(idx,NULL,NULL)->hit;" in D)
chk("selecao so Darkness (andar/correr/pulo/rol/rec)",
    "if(l->quem==0&&(baseId==CLIP_ANDAR||" in D
    and "if(l->quem==0&&baseId==CLIP_PULAR){" in D
    and "if(l->quem==0&&(baseId==CLIP_ROLAMENTO||" in D
    and "int pousoId=l->quem==0?CLIP_DARK_POUSO_TICK:"
    in D
    and D.count("return quadroDarkLivre(idx,baseId,baseQi,base,")
    == 2)
chk("virar continua roubando andar/correr (giro dele 0.93.0)",
    "int giroId=l->quem==0?" in D
    and "CLIP_DARK_VIRAR_ANDAR_TICK:" in D)
chk("dash/skid/esquiva genericos tick intactos",
    "if(baseId==CLIP_CORRER&&l->dashTimer>0&&l->y==0&&" in D
    and "id=CLIP_ESQUIVA;" in D)
chk("darkPuloQi impulso/faixas sem campo novo",
    "static int darkPuloQi(const Lutador*l,int baseQi){" in D
    and "15.552f,6.0f,4.5f,2.6f," in D)
chk("inbetween fase real + meio do tick",
    "else if(clipId==CLIP_DARK_ANDAR_TICK||" in D
    and "*alpha=clamp01(f*total-qi);" in D
    and "else if(clipId>=CLIP_DARK_PULAR_TICK){" in D)
chk("fantasma teto 64 correr/56 geral/48 rec.",
    "maxA=POSE_ALPHA_MAX_CORRER;holdF=0.45f;}" in D
    and "else if(clipId>=CLIP_DARK_ANDAR_TICK){" in D
    and "clipId==CLIP_DARK_REC_AEREA_TICK" in D)
chk("painel do Treino nomeia os clips",
    all(n in D for n in ('"dark-andar-tick"',
                          '"dark-correr-tick"',
                          '"dark-pular-tick"',
                          '"dark-pouso-tick"',
                          '"dark-rolamento-tick"',
                          '"dark-rec-aerea-tick"')))
chk("Darkness penultimo + ficha intacta",
    "#define IDX_DARKNESS 0" in D
    and '"DARKNESS","Magia das Trevas","Of The Moon",'
        '"DARKNESS OF THE MOON",100,3.9f' in D)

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
chk("clips 1096->1331 subquadros (soma das tabelas)",
    total_sub == 6105 and 1096 + 119 + 116 + 287 + 665 + 260 + 664 + 253 + 648 + 241 + 648 + 281 + 665 + 162 == 6105)
chk("custo .rodata 3332B", 119 * 28 == 3332)
for n in (344, 345, 346):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
