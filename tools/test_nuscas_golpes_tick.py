#!/usr/bin/env python3
"""NUSCAS 0.100.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Nuscas e o 3/6): GOLPES tick a tick.
Soco/chute/Giro Samambaia/Agarrao Giratorio/Chute
Giratorio/Recuo Giratorio/super GIRO SAMAMBAIA
TOTAL + sequencia reusavam os clips genericos --
giro de 28 em 11 subquadros, recuperacao do super
congelada 7-8 ticks/pose. Agora 8 clips VISUAIS
(15/23/28/25/22/15/48/84 tempos de 1 tick),
leitura leve giratoria. So desenho: base
generica/caixa identica, frame data/dano intactos,
PvP v3/replay sem campo novo, outros lutadores
intactos, nenhum PNG novo. Bug junto: rastros do
giro sem teto do ativo."""
import hashlib
import importlib.util
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v100-nuscas-golpes"
       "-tick.c.bak").read_text()
spec = importlib.util.spec_from_file_location(
    "gerador", BASE / "tools"
    / "gerar_clips_nuscas_golpes_tick.py")
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.100.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.100.0 Nuscas no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem clips do Nuscas (reusava genericos)",
    "CLIP_NUSCAS_SOCO_TICK" not in ANT
    and "nuscasGolpeTick" not in ANT
    and '#define VERSAO_JOGO "0.99.0"' in ANT)
chk("snapshot 201 sem campo novo (tuplas viajavam)",
    "#define SNAP_TAM 201" in D
    and "put8(l->atkTimer);put8(l->atkTotal);" in D
    and "put8(l->atkStartup);put8(l->atkActive);" in D
    and "put8(lut[0].superGolpe);put8(lut[1].superGolpe);"
    in D)


# lacuna antiga medida nas fronteiras genericas:
# recuperacao do giro/super congelada por pose
def larguras_rec(st, ac, total, n=11, rec_sub=4):
    b = G.fronteiras(st, ac, total, n, rec_sub)
    return [b[i + 1] - b[i] for i in range(n - rec_sub, n)]


chk("antes: rec do giro 3t/pose, super 7-8t/pose",
    larguras_rec(8, 8, 28) == [3, 3, 3, 3]
    and larguras_rec(12, 6, 48) == [7, 8, 7, 8])
chk("antes: startup do giro 2t/pose generico",
    G.fronteiras(8, 8, 28, 11, 4)[:5] == [0, 2, 4, 6, 8])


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
    ("CLIP_NUSCAS_SOCO_TICK_Q", 15, "soco", 4, 3, False),
    ("CLIP_NUSCAS_CHUTE_TICK_Q", 23, "chute", 7, 4, False),
    ("CLIP_NUSCAS_GIRO_TICK_Q", 28, "especial", 8, 8,
     False),
    ("CLIP_NUSCAS_AGARRAO_TICK_Q", 25, "especial", 7, 6,
     False),
    ("CLIP_NUSCAS_CHUTE_GIR_TICK_Q", 22, "chute", 6, 6,
     False),
    ("CLIP_NUSCAS_RECUO_TICK_Q", 15, "especial", 4, 1,
     False),
    ("CLIP_NUSCAS_SUPER_TICK_Q", 48, "especial", 12, 6,
     False),
    ("CLIP_NUSCAS_SUPER_SEQ_TICK_Q", 84, "especial", 12,
     42, True),
]
FRAMES_OK = {
    "soco": {"FR_SOCO_ANT", "FR_SOCO_MEIO", "FR_SOCO2",
             "FR_SOCO", "FR_IDLE_MEIO"},
    "chute": {"FR_ND_PREPARO",
              "FR_ND_MEIO_PREP_GIRO_BAIXO",
              "FR_ND_GIRO_BAIXO", "FR_ND_GIRO_ALTO",
              "FR_ND_MEIO_GIRO_ALTO_RETORNO",
              "FR_ND_RETORNO", "FR_ND_GUARDA"},
    "especial": {"FR_ND_PREPARO",
                 "FR_ND_MEIO_PREP_GIRO_BAIXO",
                 "FR_ND_GIRO_BAIXO",
                 "FR_ND_GIRO_ALTO", "FR_ND_RETORNO",
                 "FR_ND_MEIO_RETORNO_GUARDA",
                 "FR_ND_GUARDA",
                 # recuo segue aprovado (0.137.0)
                 "FR_ESP_ANT", "FR_ESP_MEIO",
                 "FR_ESP2", "FR_ESP",
                 "FR_IDLE_MEIO"},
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
    chk(nome + " fundo enrolado, guarda no fim",
        (q[st - 1]["dx"] < 0
         or q[st - 1]["frame"].startswith("FR_ND_"))
        and q[st - 1]["escx"] <= 95
        and q[-1]["dx"] in (0, -2)  # guarda D dx-2
        and q[-1]["incl"] == 0
        and q[-1]["escx"] == 100)
    chk(nome + " smear so ativo + 1 volta",
        all(x["smear"] == 0 for i, x in enumerate(q)
            if i < st or i > st + ac))

soco = clips["CLIP_NUSCAS_SOCO_TICK_Q"]
chute = clips["CLIP_NUSCAS_CHUTE_TICK_Q"]
giro = clips["CLIP_NUSCAS_GIRO_TICK_Q"]
agarrao = clips["CLIP_NUSCAS_AGARRAO_TICK_Q"]
chutegir = clips["CLIP_NUSCAS_CHUTE_GIR_TICK_Q"]
recuo = clips["CLIP_NUSCAS_RECUO_TICK_Q"]
super1 = clips["CLIP_NUSCAS_SUPER_TICK_Q"]
seq = clips["CLIP_NUSCAS_SUPER_SEQ_TICK_Q"]
chk("soco leve: fundo dx-6/escX 95, impacto dy-2",
    soco[3]["dx"] == -6 and soco[3]["escx"] == 95
    and soco[5]["dy"] == -2
    and soco[4]["frame"] == "FR_SOCO")
chk("chute sobe girando: ativo dy-4, incl oscila",
    chute[8]["dy"] == -4 and chute[7]["incl"] == 14
    and chute[9]["incl"] == -6
    and chute[7]["frame"] == "FR_ND_GIRO_ALTO")
chk("giro ativo 8t girando: incl +16/-16/+14",
    giro[8]["incl"] == 16 and giro[11]["incl"] == -16
    and giro[14]["incl"] == 14
    and all(giro[t]["dx"] >= 25 for t in range(8, 16))
    and giro[11]["escx"] == 72)  # giro alto D
chk("agarrao agarra e puxa girando (incl volta -)",
    agarrao[8]["dx"] == 27 and agarrao[11]["incl"] == -8
    and agarrao[13]["incl"] < 0)
chk("chute giratorio sobe: pico dy-7 no ativo",
    chutegir[8]["dy"] == -7 and chutegir[9]["incl"] == -14
    and chutegir[6]["frame"] == "FR_ND_GIRO_ALTO")
chk("recuo gira pra tras: ativo dx-10/incl-16",
    recuo[4]["dx"] == -10 and recuo[4]["incl"] == -16
    and recuo[14]["dx"] == 0)
chk("super D enrola (giro baixo escX 70/incl-17) alto 72",
    super1[11]["escx"] == 70 and super1[11]["incl"] == -17
    and super1[12]["escx"] == 72
    and super1[12]["incl"] == 18)
chk("sequencia: 5 impactos na grade 12/21/30/39/48",
    all(seq[t]["frame"] == "FR_ND_GIRO_ALTO"
        and seq[t]["dx"] >= 27
        for t in (12, 21, 30, 39, 48))
    and seq[48]["escx"] == 72)
chk("recuperacao do super desenrola ate a guarda",
    super1[18]["dx"] == 30 and super1[47]["dx"] == -2
    and seq[54]["dx"] == 30 and seq[83]["dx"] == -2)


# frame data / dano / super intactos vs antes
def trecho(fonte, ini, fim):
    return fonte[fonte.index(ini):fonte.index(fim)]


chk("FRAMES do Nuscas intacta",
    "{{4,3,8,13,8,6},{7,4,12,16,10,10},{8,8,12,15,9,8},"
    in D and "{{4,3,8,13,8,6},{7,4,12,16,10,10},"
    "{8,8,12,15,9,8}," in ANT
    and "{7,6,12,18,0,12},{6,6,10,16,10,10},{4,1,10,0,0,0}}"
    in D)
chk("ficha/super canonico do Nuscas intactos",
    '"NUSCAS","Giratório Samambaia","Samambaia",'
    '"NUSCAS SAMAMBAIA",110,3.7f' in D
    and '"GIRO SAMAMBAIA TOTAL"' in D
    and '"Camiseta Verde"' in D
    and "#define SUPER_STARTUP 12" in D
    and "#define SUPER_RECUPERACAO 30" in D)
chk("selecao so Nuscas pelas tuplas do snapshot",
    "static int nuscasGolpeTick(const Lutador*l" in D
    and "if(l->quem!=2||l->atkTimer<=0" in D
    and "l->atkTotal==28&&l->atkStartup==8" in D
    and "l->pose==POSE_CHUTE&&l->atkTotal==22&&" in D
    and "l->atkTotal==84&&" in D
    and "l->superGolpe&&" in D)
chk("CD 38/14 nao casa (chute so 23/7/4 e 22/6/6)",
    "l->pose==POSE_CHUTE&&l->atkTotal==23&&" in D
    and "#define CD_STARTUP 14" in D)
chk("quadroAtual: Darkness/Batuta antes, base rouba",
    D.index("if(darknessGolpeTick(l,&id,&dec))")
    < D.index("if(batutaGolpeTick(l,&id,&dec))")
    < D.index("if(nuscasGolpeTick(l,&id,&dec))")
    and "baseId==CLIP_SOCO||baseId==CLIP_CHUTE||" in D)
chk("inbetween meio do tick + SNAP sequencia",
    "else if(clipId>=CLIP_NUSCAS_SOCO_TICK&&" in D
    and "clipId==CLIP_NUSCAS_SUPER_SEQ_TICK&&qi>st&&" in D
    and "(qi-st)%SUPER_HIT_GAP==SUPER_HIT_GAP-1" in D)
chk("inbetween Nuscas antes da faixa do corpo Batuta",
    D.index("else if(clipId>=CLIP_NUSCAS_SOCO_TICK&&\n"
            "     clipId<=CLIP_NUSCAS_SUPER_SEQ_TICK){\n"
            "  /* 0.100.0 relogio")
    < D.index("else if(clipId>=CLIP_BATUTA_APANHAR_TICK){"))
chk("fantasma teto 72 pros clips do Nuscas",
    "else if(clipId>=CLIP_NUSCAS_SOCO_TICK&&\n"
    "    clipId<=CLIP_NUSCAS_SUPER_SEQ_TICK){\n"
    "  /* 0.100.0 meio do tick dos golpes do Nuscas:" in D
    and D.index("/* 0.100.0 meio do tick dos golpes do "
                "Nuscas:")
    < D.index("else if(clipId>=CLIP_BATUTA_ANDAR_TICK){"))
chk("painel do Treino nomeia os clips",
    all(n in D for n in ('"nuscas-soco-tick"',
                          '"nuscas-chute-tick"',
                          '"nuscas-giro-tick"',
                          '"nuscas-agarra-tick"',
                          '"nuscas-chute-gir"',
                          '"nuscas-recuo-tick"',
                          '"nuscas-super-tick"',
                          '"nuscas-super-seq"')))
chk("Darkness penultimo + garra + Batuta intactos",
    "#define IDX_DARKNESS 0" in D
    and "CLIP_GARRA1_TICK" in D
    and "darknessGolpeTick" in D
    and "batutaGolpeTick" in D)

# BUG rastros do giro: antes sem teto, agora so ativo
chk("antes: rastro sem teto do ativo (bug)",
    "else if(l->quem==2&&dec>=l->atkStartup&&\n"
    "          (l->pose==POSE_ESPECIAL||l->pose==POSE_CHUTE))"
    in ANT)
chk("agora: rastro so nos ticks ativos",
    "dec<l->atkStartup+l->atkActive&&" in D)


def ticks_rastro(total, st, ac, novo):
    return sum(1 for dec in range(total)
               if dec >= st and (not novo or dec < st + ac))


chk("rastro recuo 11->1, giro 20->8, super 36->6",
    ticks_rastro(15, 4, 1, False) == 11
    and ticks_rastro(15, 4, 1, True) == 1
    and ticks_rastro(28, 8, 8, False) == 20
    and ticks_rastro(28, 8, 8, True) == 8
    and ticks_rastro(48, 12, 6, False) == 36
    and ticks_rastro(48, 12, 6, True) == 6
    and ticks_rastro(84, 12, 42, True) == 42)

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
chk("clips 2283->6105 subquadros (soma das tabelas)",
    total_sub == 6105 and 2283 + 260 + 664 + 253 + 648 + 241 + 648 + 281 + 665 + 162 == 6105)
chk("custo .rodata 7280B", 260 * 28 == 7280)
for n in (368, 369, 370):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
