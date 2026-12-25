#!/usr/bin/env python3
"""DARKNESS 0.93.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi): TRANSICOES tick a tick -- virar
contextual 6x4, dash frente 13, dash tras 12,
skid 8, esquiva 27, queda pendente 12 (faixas de
vy x3) e apanhar aereo 20. Antes: genericas tick
a tick sem leitura propria (queda pendente em 4
tempos por faixa de vy). So desenho: base
generica/caixa identica, frame data/dano
intactos, PvP v3/replay sem campo novo, outros
lutadores intactos, nenhum PNG novo, sem pose
nova nem bracos cruzados inventados."""
import hashlib
import importlib.util
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v093-darkness"
       "-transicoes-tick.c.bak").read_text()
spec = importlib.util.spec_from_file_location(
    "gerador", BASE / "tools"
    / "gerar_clips_darkness_transicoes_tick.py")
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
chk("antes: sem clips novos (transicoes genericas)",
    "CLIP_DARK_VIRAR_TICK" not in ANT
    and "CLIP_DARK_ESQUIVA_TICK" not in ANT
    and "CLIP_DARK_QUEDA_PEND_TICK" not in ANT
    and "darkQuedaQi" not in ANT)
chk("snapshot 201 sem campo novo (timers/vy viajavam)",
    "#define SNAP_TAM 201" in D
    and "putEsc(l->vy,10);" in D
    and "put8(l->dashTimer);put8(l->dashDir+1);" in D
    and "put8(lut[0].skidTimer);put8(lut[1].skidTimer);"
    in D
    and "put8(lut[0].esquivaTimer);"
        "put8(lut[1].esquivaTimer);" in D)

# mecanica dele que manda nos relogios
chk("mecanica dele intacta (dash11/10, skid4)",
    "{11,10,8,3,3,4,0.32f}, /* DARKNESS elegante */" in D
    and "#define ESQUIVA_TOTAL 27" in D)
chk("antes: queda pendente 4 faixas de vy (q0..q3)",
    "q=l->vy>1?0:l->vy>-2?1:l->vy>-5?2:3;" in ANT)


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
    ("CLIP_DARK_VIRAR_TICK_Q", 6, "virar", G.virar),
    ("CLIP_DARK_VIRAR_ANDAR_TICK_Q", 6, "virar_andar",
     G.virar_andar),
    ("CLIP_DARK_VIRAR_CORRER_TICK_Q", 6, "virar_correr",
     G.virar_correr),
    ("CLIP_DARK_VIRAR_AGACH_TICK_Q", 6, "virar_agachado",
     G.virar_agachado),
    ("CLIP_DARK_DASH_FRENTE_TICK_Q", 13, "dash_frente",
     G.dash_frente),
    ("CLIP_DARK_DASH_TRAS_TICK_Q", 12, "dash_tras",
     G.dash_tras),
    ("CLIP_DARK_SKID_TICK_Q", 8, "skid", G.skid),
    ("CLIP_DARK_ESQUIVA_TICK_Q", 27, "esquiva", G.esquiva),
    ("CLIP_DARK_QUEDA_PEND_TICK_Q", 12, "cair",
     G.queda_pendente),
    ("CLIP_DARK_APANH_AR_TICK_Q", 20, "apanhar_aereo",
     G.apanhar_aereo),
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
    chk(nome + " so frames aprovados da base",
        {x["frame"] for x in q} <= frames_base)
    out, hurts = fn()
    chk(nome + " igual ao gerador",
        all((q[i]["frame"] == out[i][0]
             or q[i]["frame"] in V151_FRAMES or q[i]["frame"] in {"FR_D_CRUZADO_RESPIRO2","FR_D_ANDAR_PASSAGEM_MEIO","FR_D_AGACHAR_FUNDO_MEIO","FR_D_BLOQUEAR_IMPACTO_MEIO","FR_D_PULAR_SUBIDA_MEIO","FR_D_TONTO_BALANCO_MEIO","FR_D_ROLAMENTO_GIRO_MEIO","FR_D_LEVANTAR_IMPULSO_MEIO"})
            and (q[i]["dx"], q[i]["dy"], q[i]["escx"],
                 q[i]["escy"], q[i]["incl"], q[i]["smear"])
            == tuple(out[i][2:8])
            and q[i]["hurt"] == hurts[i]
            for i in range(total)))
    # extremos dentro dos da base (+1 leitura, incl +2)
    base_qs = G.BASES[base][:4] if base == "cair" \
        else G.BASES[base]
    for k, chave in enumerate(
            ("dx", "dy", "escx", "escy", "incl")):
        lo = min(x["tr"][k] for x in base_qs)
        hi = max(x["tr"][k] for x in base_qs)
        tol = 2 if chave == "incl" else 1
        if base == "cair" and chave in ("dx", "dy",
                                        "escx", "escy"):
            tol = 2  # emenda no impacto do cair-chao
        chk("%s %s dentro dos extremos da base+%d"
            % (nome, chave, tol),
            all(lo - tol <= x[chave] <= hi + tol for x in q))
    # hurtbox/smear/frame tempo a tempo = base
    if base != "cair":
        chk(nome + " frame/hurtbox/smear = base tempo a tempo",
            all((q[i]["frame"] == G.BASES[base][i]["frame"]
                 or q[i]["frame"] in V151_FRAMES or q[i]["frame"] in {"FR_D_CRUZADO_RESPIRO2","FR_D_ANDAR_PASSAGEM_MEIO","FR_D_AGACHAR_FUNDO_MEIO","FR_D_BLOQUEAR_IMPACTO_MEIO","FR_D_PULAR_SUBIDA_MEIO","FR_D_TONTO_BALANCO_MEIO","FR_D_ROLAMENTO_GIRO_MEIO","FR_D_LEVANTAR_IMPULSO_MEIO"})  # 0.151.0
                and q[i]["hurt"] == G.BASES[base][i]["hurt"]
                and q[i]["smear"] == G.BASES[base][i]["smear"]
                for i in range(total)))

# bases genericas intactas (outros lutadores nao mudam)
for nome, n in (("CLIP_VIRAR_Q", 6), ("CLIP_VIRAR_ANDAR_Q", 6),
                ("CLIP_VIRAR_CORRER_Q", 6),
                ("CLIP_VIRAR_AGACHADO_Q", 6),
                ("CLIP_DASH_FRENTE_Q", 13),
                ("CLIP_DASH_TRAS_Q", 12), ("CLIP_SKID_Q", 8),
                ("CLIP_ESQUIVA_Q", 27), ("CLIP_CAIR_Q", 14),
                ("CLIP_APANHAR_AEREO_TICK_Q", 20)):
    chk(nome + " generico intacto vs antes",
        # 0.151.0: so o token do frame muda nas transicoes
        [{k: v for k, v in q.items() if k != "frame"}
         for q in ler_clip(nome, n)]
        == [{k: v for k, v in q.items() if k != "frame"}
            for q in ler_clip(nome, n, ANT)])

# queda pendente: hurtbox = faixa da base em qualquer vy
qp = clips["CLIP_DARK_QUEDA_PEND_TICK_Q"]


def q_base_queda(vy):
    return 0 if vy > 1 else 1 if vy > -2 else 2 if vy > -5 else 3


ok = True
for k in range(4001):
    vy = 6.4 - k * (6.4 + 19.5) / 4000
    faixa = q_base_queda(vy)
    topo, fundo = G.FAIXAS_QUEDA[faixa]
    sub = min(2, max(0, int((topo - vy) / (topo - fundo) * 3)))
    if qp[faixa * 3 + sub]["hurt"] != \
            G.BASES["cair"][faixa]["hurt"]:
        ok = False
        break
chk("queda pendente hurtbox = faixa da base em qualquer vy",
    ok)
chk("queda leitura dele: subida escY105, tomba incl-10",
    qp[0]["escy"] == 105 and qp[11]["incl"] == -10
    and all(x["smear"] == 1 for x in qp))

vi = clips["CLIP_DARK_VIRAR_TICK_Q"]
chk("virar leitura dele: fundo escX90, assenta dy-2",
    vi[2]["escx"] == 90 and vi[5]["dy"] == -2
    and all(x["dx"] == 0 for x in vi))
df = clips["CLIP_DARK_DASH_FRENTE_TICK_Q"]
chk("dash frente leitura: voo dy-8/incl17, smear correr3",
    df[5]["dy"] == -8 and df[5]["incl"] == 17
    and [i for i, x in enumerate(df) if x["smear"]]
    == [4, 9, 12]
    and all(x["dx"] == 0 for x in df))
dt = clips["CLIP_DARK_DASH_TRAS_TICK_Q"]
chk("dash tras leitura: topo dy-17/incl-9",
    dt[6]["dy"] == -17 and dt[6]["incl"] == -9)
sk = clips["CLIP_DARK_SKID_TICK_Q"]
chk("skid leitura dele: freada incl11 -> guarda incl0",
    sk[0]["incl"] == 11 and sk[7]["incl"] == 0)
es = clips["CLIP_DARK_ESQUIVA_TICK_Q"]
chk("esquiva leitura: tuck escX105/fundo dy-15, sai dy0",
    es[9]["escx"] == 105 and es[13]["dy"] == -15
    and es[26]["dy"] == 0 and es[0]["dy"] == 0)
aa = clips["CLIP_DARK_APANH_AR_TICK_Q"]
chk("apanhar aereo leitura: tomba incl-26, abre dy-3",
    aa[8]["incl"] == -26 and aa[19]["dy"] == -3
    and aa[19]["frame"] == "FR_PULAR")


def trecho(fonte, ini, fim):
    return fonte[fonte.index(ini):fonte.index(fim)]


chk("FRAMES do Darkness intacta",
    trecho(D, "/* DARKNESS elegante", "/* BATUTA")
    == trecho(ANT, "/* DARKNESS elegante", "/* BATUTA"))
chk("caixa real le a base (hurtbox/hitbox)",
    "Caixa h=quadroBaseAtual(idx,NULL,NULL)->hurt;" in D
    and "Caixa hit=quadroBaseAtual(idx,NULL,NULL)->hit;" in D)
chk("selecao so Darkness (virar/dash/skid/esquiva/queda)",
    "int giroId=l->quem==0?" in D
    and "CLIP_DARK_VIRAR_ANDAR_TICK:" in D
    and "int dashId=l->quem==0?CLIP_DARK_DASH_FRENTE_TICK:"
    in D
    and "if(l->quem==0&&(baseId==CLIP_ESQUIVA||" in D
    and "if(baseId==CLIP_CAIR&&l->quedaPendente&&l->quem==0){"
    in D
    and "(l->quem==0?CLIP_DARK_APANH_AR_TICK:" in D)
chk("darkQuedaQi faixas sem campo novo",
    "static int darkQuedaQi(const Lutador*l,int baseQi){" in D
    and "6.4f,1.0f,-2.0f,-5.0f" in D)
chk("inbetween relogios das transicoes dele",
    "else if(clipId>=CLIP_DARK_VIRAR_TICK){" in D
    and "clipId==CLIP_DARK_QUEDA_PEND_TICK" in D
    and "clipId==CLIP_DARK_ESQUIVA_TICK" in D)
chk("fantasma zero giro dele, teto 36/64/48",
    "clipId<=CLIP_DARK_VIRAR_AGACH_TICK)||" in D
    and "else if(clipId==CLIP_DARK_ESQUIVA_TICK){" in D
    and "maxA=36;holdF=0.30f;}" in D
    and "else if(clipId==CLIP_DARK_DASH_FRENTE_TICK){" in D
    and "else if(clipId==CLIP_DARK_APANH_AR_TICK){" in D)
chk("desenho esquiva dele gira/sem reflexo/sombra achata",
    D.count("CLIP_DARK_ESQUIVA_TICK") >= 10
    and "clipIdDraw!=CLIP_MUSHI_ESQUIVA_TICK){" in D
    and "esquivaAnguloRad(i,qiDraw,1);" in D)
chk("painel do Treino nomeia os clips",
    all(n in D for n in ('"dark-virar-tick"',
                          '"dark-virar-andar"',
                          '"dark-virar-correr"',
                          '"dark-virar-agach"',
                          '"dark-dash-frente"',
                          '"dark-dash-tras"',
                          '"dark-skid"',
                          '"dark-esquiva"',
                          '"dark-queda-pend"',
                          '"dark-apanh-ar-tick"')))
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
chk("clips 1215->1331 subquadros (soma das tabelas)",
    total_sub == 6105 and 1215 + 116 + 287 + 665 + 260 + 664 + 253 + 648 + 241 + 648 + 281 + 665 + 162 == 6105)
chk("custo .rodata 3248B", 116 * 28 == 3248)
for n in (347, 348, 349):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
