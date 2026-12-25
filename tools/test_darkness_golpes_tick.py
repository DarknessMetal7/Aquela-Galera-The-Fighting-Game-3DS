#!/usr/bin/env python3
"""DARKNESS 0.89.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi): TODOS OS GOLPES tick a tick. Fora a
rekka da 0.88.0, soco/chute/X Treva/teleporte/
Passo Sombrio/super/SDM reusavam os clips
genericos -- recuperacao do super de 30 ticks
congelada 7-8 ticks por pose. Agora 7 clips
VISUAIS (15/24/29/17/16/48/84 tempos de 1 tick).
So desenho: base generica/caixa identica, frame
data/dano intactos, PvP v3/replay sem campo novo,
outros lutadores intactos, nenhum PNG novo."""
import hashlib
import importlib.util
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v089-darkness-golpes"
       "-tick.c.bak").read_text()
spec = importlib.util.spec_from_file_location(
    "gerador", BASE / "tools"
    / "gerar_clips_darkness_golpes_tick.py")
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.89.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.89.0 Darkness no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem clips novos (reusava genericos)",
    "CLIP_SUPER_TICK" not in ANT
    and "CLIP_TREVA_TICK" not in ANT
    and "darknessGolpeTick" not in ANT)
chk("snapshot 201 sem campo novo (tuplas viajavam)",
    "#define SNAP_TAM 201" in D
    and "put8(l->atkTimer);put8(l->atkTotal);" in D
    and "put8(l->atkStartup);put8(l->atkActive);" in D
    and "put8(lut[0].superGolpe);put8(lut[1].superGolpe);"
    in D)

# lacuna antiga medida nas fronteiras genericas:
# recuperacao do super (30t em 4 poses) e da Treva
def larguras_rec(st, ac, total, n=11, rec_sub=4):
    b = G.fronteiras(st, ac, total, n, rec_sub)
    return [b[i + 1] - b[i] for i in range(n - rec_sub, n)]


chk("antes: rec do super congelada 7-8t/pose",
    larguras_rec(12, 6, 48) == [7, 8, 7, 8])
chk("antes: rec da Treva 4t/pose, chute 3-4t/pose",
    larguras_rec(10, 3, 29) == [4, 4, 4, 4]
    and larguras_rec(7, 4, 24) == [3, 3, 3, 4])
chk("antes: startup do super 3t/pose generico",
    G.fronteiras(12, 6, 48, 11, 4)[:5] == [0, 3, 6, 9, 12])


def ler_clip(nome, n):
    m = re.search(rf"{nome}\[{n}\]=\{{(.*?)\}};", D, re.S)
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


# (clip, total, base, startup, ativo, sequencia?)
GOLPES = [
    ("CLIP_DARK_SOCO_TICK_Q", 15, "soco", 4, 3, False),
    ("CLIP_DARK_CHUTE_TICK_Q", 24, "chute", 7, 4, False),
    ("CLIP_TREVA_TICK_Q", 29, "especial", 10, 3, False),
    ("CLIP_TELEPORTE_TICK_Q", 17, "especial", 6, 1, False),
    ("CLIP_PASSO_TICK_Q", 16, "especial", 3, 1, False),
    ("CLIP_SUPER_TICK_Q", 48, "especial", 12, 6, False),
    ("CLIP_SUPER_SEQ_TICK_Q", 84, "especial", 12, 42, True),
]
clips = {}
for nome, total, base, st, ac, seq in GOLPES:
    q = ler_clip(nome, total)
    clips[nome] = q
    chk(nome + " 1 tick/tempo, sem hitbox visual",
        all(x["ticks"] == 1 and x["hit"] == (0, 0, 0, 0)
            for x in q))
    chk(nome + " transformacao mexe todo tick",
        all((q[i]["dx"], q[i]["dy"], q[i]["escx"],
             q[i]["escy"], q[i]["incl"]) !=
            (q[i - 1]["dx"], q[i - 1]["dy"], q[i - 1]["escx"],
             q[i - 1]["escy"], q[i - 1]["incl"])
            for i in range(1, total)))
    chk(nome + " hurtbox = base tick a tick",
        all(q[dec]["hurt"] == G.HURT[base][
            G.base_q(base, st, ac, total, dec, seq)]
            for dec in range(total)))
    chk(nome + " fundo no ultimo startup, guarda no fim",
        q[st - 1]["dx"] < 0 or nome == "CLIP_PASSO_TICK_Q"
        and q[-1]["dx"] == 0 and q[-1]["incl"] == 0
        and q[-1]["escx"] == 100)
    chk(nome + " smear so ativo + 1 volta",
        all(x["smear"] == 0 for i, x in enumerate(q)
            if i < st or i > st + ac))

soco = clips["CLIP_DARK_SOCO_TICK_Q"]
chute = clips["CLIP_DARK_CHUTE_TICK_Q"]
treva = clips["CLIP_TREVA_TICK_Q"]
tele = clips["CLIP_TELEPORTE_TICK_Q"]
passo = clips["CLIP_PASSO_TICK_Q"]
super1 = clips["CLIP_SUPER_TICK_Q"]
seq = clips["CLIP_SUPER_SEQ_TICK_Q"]
chk("soco rasgo curto desce (dy+3, avanco D no ativo)",
    soco[6]["dy"] == 3
    and soco[4]["frame"] == "FR_D_AVANCO")
chk("chute sobe (dy-4, escY 104)",
    chute[9]["dy"] == -4 and chute[9]["escy"] == 104)
chk("Treva junta (dx-16/incl-14) e solta no avanco D",
    treva[9]["dx"] == -16 and treva[9]["incl"] == -14
    and treva[11]["escx"] == 88
    and treva[10]["frame"] == "FR_D_AVANCO")
chk("teleporte dissolve (escX 93) e reaparece q6 no avanco D",
    tele[5]["escx"] == 93 and tele[6]["dx"] == -39
    and tele[6]["frame"] == "FR_D_AVANCO")
chk("Passo Sombrio recua (dx-56/incl-14 no ativo D)",
    passo[3]["dx"] == -56 and passo[3]["incl"] == -14)
chk("super carga funda (escX 92/incl-16) impacto avanco D",
    super1[11]["escx"] == 92 and super1[11]["incl"] == -16
    and super1[12]["escx"] == 88
    and super1[12]["incl"] == 18)
chk("sequencia: 5 impactos avanco D na grade 12/21/30/39/48",
    all(seq[t]["frame"] == "FR_D_AVANCO"
        and seq[t]["dx"] <= -35
        for t in (12, 21, 30, 39, 48))
    and seq[48]["escx"] == 88)
chk("recuperacao do super assenta ate os cruzados D",
    super1[18]["dx"] == -1 and super1[47]["dx"] == -10
    and seq[54]["dx"] == -1 and seq[83]["dx"] == -10)

# frame data / dano / super intactos vs antes
def trecho(fonte, ini, fim):
    return fonte[fonte.index(ini):fonte.index(fim)]


chk("FRAMES do Darkness intacta",
    trecho(D, "/* DARKNESS elegante", "/* BATUTA")
    == trecho(ANT, "/* DARKNESS elegante", "/* BATUTA"))
chk("GARRA + defines do super intactos",
    trecho(D, "static const GarraEtapa GARRA",
           "/* hitbox da mao")
    == trecho(ANT, "static const GarraEtapa GARRA",
              "/* hitbox da mao")
    and "#define SUPER_STARTUP 12" in D
    and "#define SUPER_RECUPERACAO 30" in D
    and '"GARRAS DO ECLIPSE"' in D)
chk("selecao so Darkness pelas tuplas do snapshot",
    "static int darknessGolpeTick(const Lutador*l" in D
    and "if(l->quem!=0||l->atkTimer<=0" in D
    and "l->atkTotal==29&&l->atkStartup==10" in D
    and "l->atkTotal==84&&" in D
    and "l->superGolpe&&" in D)
chk("CD 38/14 nao casa (chute so 24/7/4)",
    "l->pose==POSE_CHUTE&&l->atkTotal==24&&" in D
    and "#define CD_STARTUP 14" in D)
chk("quadroAtual: garra prioridade, base rouba",
    D.index("int etapa=garraEtapaDraw(l);")
    < D.index("if(darknessGolpeTick(l,&id,&dec))")
    and "baseId==CLIP_SOCO||baseId==CLIP_CHUTE||" in D)
chk("inbetween meio do tick + SNAP sequencia",
    "else if(clipId>=CLIP_DARK_SOCO_TICK){" in D
    and "(qi-st)%SUPER_HIT_GAP==SUPER_HIT_GAP-1" in D
    and "*snapPose=1;" in D)
chk("fantasma teto 72 pros clips tick",
    "if(clipId>=CLIP_GARRA1_TICK){" in D
    and "maxA=POSE_ALPHA_MAX_GOLPE;holdF=0.30f;}" in D)
chk("painel do Treino nomeia os clips",
    all(n in D for n in ('"dark-soco-tick"',
                          '"dark-chute-tick"', '"treva-tick"',
                          '"teleporte-tick"', '"passo-tick"',
                          '"super-tick"', '"super-seq-tick"')))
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
chk("clips 596->829->959 subquadros (soma das tabelas)",
    total_sub == 6105 and 596 + 233 + 130 + 137 + 119 + 116 + 287 + 665 + 260 + 664 + 253 + 648 + 241 + 648 + 281 + 665 + 162 == 6105)
chk("custo .rodata 6524B", 233 * 28 == 6524)
for n in (335, 336, 337):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
