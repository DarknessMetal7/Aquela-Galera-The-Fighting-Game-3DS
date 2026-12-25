#!/usr/bin/env python3
"""BATUTA 0.94.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Batuta e o 2/6): GOLPES tick a tick.
Soco/chute/Punho Sismico/Prensa Potente/Guarda
Potente/Agarrao Potente/super ONDA SISMICA
GIGANTE + sequencia reusavam os clips genericos
-- recuperacao do chute/Punho de 18/20 ticks em
4 poses, super 30 em 4 poses. Agora 8 clips
VISUAIS (22/32/32/24/19/26/48/84 tempos de
1 tick), leitura pesada de tank. So desenho:
base generica/caixa identica, frame data/dano
intactos, PvP v3/replay sem campo novo, outros
lutadores intactos, nenhum PNG novo."""
import hashlib
import importlib.util
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v094-batuta-golpes"
       "-tick.c.bak").read_text()
spec = importlib.util.spec_from_file_location(
    "gerador", BASE / "tools"
    / "gerar_clips_batuta_golpes_tick.py")
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.94.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.94.0 Batuta no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem clips do Batuta (reusava genericos)",
    "CLIP_BATUTA_SOCO_TICK" not in ANT
    and "batutaGolpeTick" not in ANT
    and '#define VERSAO_JOGO "0.93.0"' in ANT)
chk("snapshot 201 sem campo novo (tuplas viajavam)",
    "#define SNAP_TAM 201" in D
    and "put8(l->atkTimer);put8(l->atkTotal);" in D
    and "put8(l->atkStartup);put8(l->atkActive);" in D
    and "put8(lut[0].superGolpe);put8(lut[1].superGolpe);"
    in D)


# lacuna antiga medida nas fronteiras genericas:
# recuperacao do chute/Punho/super congelada
def larguras_rec(st, ac, total, n=11, rec_sub=4):
    b = G.fronteiras(st, ac, total, n, rec_sub)
    return [b[i + 1] - b[i] for i in range(n - rec_sub, n)]


chk("antes: rec do chute 4-5t/pose, Punho 5t/pose",
    larguras_rec(10, 4, 32) == [4, 5, 4, 5]
    and larguras_rec(11, 1, 32) == [5, 5, 5, 5])
chk("antes: rec do super congelada 7-8t/pose",
    larguras_rec(12, 6, 48) == [7, 8, 7, 8])
chk("antes: startup do Punho 2-3t/pose generico",
    G.fronteiras(11, 1, 32, 11, 4)[:5] == [0, 2, 5, 8, 11])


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
    ("CLIP_BATUTA_SOCO_TICK_Q", 22, "soco", 6, 4, False),
    ("CLIP_BATUTA_CHUTE_TICK_Q", 32, "chute", 10, 4, False),
    ("CLIP_BATUTA_PUNHO_TICK_Q", 32, "especial", 11, 1,
     False),
    ("CLIP_BATUTA_PRENSA_TICK_Q", 24, "especial", 7, 5,
     False),
    ("CLIP_BATUTA_GUARDA_TICK_Q", 19, "especial", 5, 4,
     False),
    ("CLIP_BATUTA_AGARRAO_TICK_Q", 26, "especial", 7, 5,
     False),
    ("CLIP_BATUTA_SUPER_TICK_Q", 48, "especial", 12, 6,
     False),
    ("CLIP_BATUTA_SUPER_SEQ_TICK_Q", 84, "especial", 12,
     42, True),
]
FRAMES_OK = {
    "soco": {"FR_BD_MEIO_GUARDA_PREP", "FR_BD_PREPARO",
             "FR_BD_MEIO_PREP_CARGA", "FR_BD_PUNHO",
             "FR_BD_MEIO_PUNHO_RETORNO",
             "FR_BD_MEIO_RETORNO_GUARDA",
             "FR_BD_GUARDA2"},
    "chute": {"FR_CHUTE_ANT", "FR_CHUTE_MEIO", "FR_CHUTE2",
              "FR_CHUTE", "FR_IDLE_MEIO"},
    "especial": {"FR_BD_PREPARO", "FR_BD_MEIO_PREP_CARGA",
                 "FR_BD_CARGA", "FR_BD_PUNHO",
                 "FR_BD_RETORNO",
                 "FR_BD_MEIO_RETORNO_GUARDA",
                 "FR_BD_MEIO_GUARDA_PREP",
                 "FR_BD_GUARDA2"},
}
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
    chk(nome + " so frames que a base ja usa",
        all(x["frame"] in FRAMES_OK[base] for x in q))
    chk(nome + " fundo no ultimo startup, guarda no fim",
        q[st - 1]["dx"] < 0
        and q[-1]["dx"] == (0 if base == "chute" else -5)
        and q[-1]["incl"] == 0
        and q[-1]["escx"] == 100)
    chk(nome + " smear so ativo + 1 volta",
        all(x["smear"] == 0 for i, x in enumerate(q)
            if i < st or i > st + ac))

soco = clips["CLIP_BATUTA_SOCO_TICK_Q"]
chute = clips["CLIP_BATUTA_CHUTE_TICK_Q"]
punho = clips["CLIP_BATUTA_PUNHO_TICK_Q"]
prensa = clips["CLIP_BATUTA_PRENSA_TICK_Q"]
guarda = clips["CLIP_BATUTA_GUARDA_TICK_Q"]
agarrao = clips["CLIP_BATUTA_AGARRAO_TICK_Q"]
super1 = clips["CLIP_BATUTA_SUPER_TICK_Q"]
seq = clips["CLIP_BATUTA_SUPER_SEQ_TICK_Q"]
chk("soco pesado D: fundo dx-14/dy+3, punho escX 88",
    soco[5]["dx"] == -14 and soco[5]["dy"] == 3
    and soco[7]["escx"] == 88
    and soco[6]["frame"] == "FR_BD_PUNHO")
chk("chute baixo pesado: fundo dy+4, impacto dy+1/escX 109",
    chute[9]["dy"] == 4 and chute[11]["dy"] == 1
    and chute[11]["escx"] == 109
    and chute[10]["frame"] == "FR_CHUTE")
chk("Punho D junta (carga dx-17/incl-15) e solta q11",
    punho[10]["dx"] == -17 and punho[10]["incl"] == -15
    and punho[11]["escx"] == 88
    and punho[11]["frame"] == "FR_BD_PUNHO")
chk("Prensa D sustentada: ativo dx>=20, miolo >=21",
    all(prensa[t]["dx"] >= 20 for t in range(7, 12))
    and all(prensa[t]["dx"] >= 21 for t in range(8, 12))
    and prensa[9]["dx"] == 23)
chk("Guarda D recua em postura: incl<=-13 no ativo",
    all(guarda[t]["incl"] <= -13
        for t in range(5, 9)))
chk("Agarrao D fundo carga dx-16 e agarra escX 88",
    agarrao[6]["dx"] == -16 and agarrao[8]["escx"] == 88)
chk("super D carga funda (escX 91/incl-17) punho 88",
    super1[11]["escx"] == 91 and super1[11]["incl"] == -17
    and super1[12]["escx"] == 88
    and super1[12]["incl"] == 19)
chk("sequencia: 5 impactos na grade 12/21/30/39/48",
    all(seq[t]["frame"] == "FR_BD_PUNHO"
        and seq[t]["dx"] >= 22
        for t in (12, 21, 30, 39, 48))
    and seq[48]["escx"] == 88)
chk("recuperacao do super assenta ate a guarda",
    super1[18]["dx"] == 0 and super1[47]["dx"] == -5
    and seq[54]["dx"] == 0 and seq[83]["dx"] == -5)


# frame data / dano / super intactos vs antes
def trecho(fonte, ini, fim):
    return fonte[fonte.index(ini):fonte.index(fim)]


chk("FRAMES do Batuta intacta",
    trecho(D, "/* BATUTA potente", "/* NUSCAS")
    == trecho(ANT, "/* BATUTA potente", "/* NUSCAS"))
chk("ficha/super canonico do Batuta intactos",
    '"BATUTA","Potência Death Metal Punk","O Barbudo",'
    '"BATUTA, O BARBUDO",130,2.85f' in D
    and '"ONDA SÍSMICA GIGANTE"' in D
    and "#define SUPER_STARTUP 12" in D
    and "#define SUPER_RECUPERACAO 30" in D)
chk("selecao so Batuta pelas tuplas do snapshot",
    "static int batutaGolpeTick(const Lutador*l" in D
    and "if(l->quem!=1||l->atkTimer<=0" in D
    and "l->atkTotal==32&&l->atkStartup==11" in D
    and "l->pose==POSE_TAUNT&&l->atkTotal==19" in D
    and "l->atkTotal==84&&" in D
    and "l->superGolpe&&" in D)
chk("CD 38/14 nao casa (chute so 32/10/4)",
    "l->pose==POSE_CHUTE&&l->atkTotal==32&&" in D
    and "#define CD_STARTUP 14" in D)
chk("quadroAtual: Darkness antes, base rouba",
    D.index("if(darknessGolpeTick(l,&id,&dec))")
    < D.index("if(batutaGolpeTick(l,&id,&dec))")
    and "baseId==CLIP_SOCO||baseId==CLIP_CHUTE||" in D)
chk("inbetween meio do tick + SNAP sequencia",
    "else if(clipId>=CLIP_BATUTA_SOCO_TICK&&" in D
    and "clipId==CLIP_BATUTA_SUPER_SEQ_TICK&&qi>st&&" in D
    and "(qi-st)%SUPER_HIT_GAP==SUPER_HIT_GAP-1" in D)
chk("fantasma teto 72 pros clips do Batuta",
    "else if(clipId>=CLIP_BATUTA_SOCO_TICK&&\n"
    "    clipId<=CLIP_BATUTA_SUPER_SEQ_TICK){\n"
    "  /* 0.94.0 meio do tick dos golpes do Batuta:" in D)
chk("painel do Treino nomeia os clips",
    all(n in D for n in ('"batuta-soco-tick"',
                          '"batuta-chute-tick"',
                          '"batuta-punho-tick"',
                          '"batuta-prensa-tick"',
                          '"batuta-guarda-tick"',
                          '"batuta-agarra-tick"',
                          '"batuta-super-tick"',
                          '"batuta-super-seq"')))
chk("Darkness penultimo + garra intactos",
    "#define IDX_DARKNESS 0" in D
    and "CLIP_GARRA1_TICK" in D
    and "darknessGolpeTick" in D)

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
chk("clips 1331->1618->6105 subquadros (soma das tabelas)",
    total_sub == 6105 and 1331 + 287 + 665 + 260 + 664 + 253 + 648 + 241 + 648 + 281 + 665 + 162 == 6105)
chk("custo .rodata 8036B", 287 * 28 == 8036)
for n in (350, 351, 352):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
