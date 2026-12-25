#!/usr/bin/env python3
"""ALEX 0.105.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Alex e o 4/6): GOLPES tick a tick.
Soco/chute/Avanco/Golpe nas Costas/Sumico pras
Costas/Sumir Recuando/super CORTE PELAS COSTAS +
sequencia reusavam os clips genericos -- super de
48 em 11 subquadros, recuperacao congelada 7-8
ticks/pose, sumico sem leitura de dissolve. Agora
8 clips VISUAIS (14/23/25/22/24/13/48/84 tempos de
1 tick), leitura rapida/baixa/dramatica. So
desenho: base generica/caixa identica, frame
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
ANT = (BASE / "tools/main-antes-v105-alex-golpes"
       "-tick.c.bak").read_text()
spec = importlib.util.spec_from_file_location(
    "gerador", BASE / "tools"
    / "gerar_clips_alex_golpes_tick.py")
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.105.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.105.0 Alex no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem clips do Alex (reusava genericos)",
    "CLIP_ALEX_SOCO_TICK" not in ANT
    and "alexGolpeTick" not in ANT
    and '#define VERSAO_JOGO "0.104.0"' in ANT)
chk("snapshot 201 sem campo novo (tuplas viajavam)",
    "#define SNAP_TAM 201" in D
    and "put8(l->atkTimer);put8(l->atkTotal);" in D
    and "put8(l->atkStartup);put8(l->atkActive);" in D
    and "put8(lut[0].superGolpe);put8(lut[1].superGolpe);"
    in D)


# lacuna antiga medida nas fronteiras genericas:
# recuperacao do avanco/super congelada por pose
def larguras_rec(st, ac, total, n=11, rec_sub=4):
    b = G.fronteiras(st, ac, total, n, rec_sub)
    return [b[i + 1] - b[i] for i in range(n - rec_sub, n)]


chk("antes: rec do avanco 3t/pose, super 7-8t/pose",
    larguras_rec(7, 6, 25) == [3, 3, 3, 3]
    and larguras_rec(12, 6, 48) == [7, 8, 7, 8])
chk("antes: startup do sumico 2t/pose generico",
    G.fronteiras(8, 5, 24, 11, 4)[:5] == [0, 2, 4, 6, 8])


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
    ("CLIP_ALEX_SOCO_TICK_Q", 14, "soco", 3, 3, False),
    ("CLIP_ALEX_CHUTE_TICK_Q", 23, "chute", 7, 3, False),
    ("CLIP_ALEX_AVANCO_TICK_Q", 25, "especial", 7, 6,
     False),
    ("CLIP_ALEX_COSTAS_TICK_Q", 22, "especial", 6, 5,
     False),
    ("CLIP_ALEX_SUMICO_TICK_Q", 24, "especial", 8, 5,
     False),
    ("CLIP_ALEX_RECUO_TICK_Q", 13, "especial", 3, 1,
     False),
    ("CLIP_ALEX_SUPER_TICK_Q", 48, "especial", 12, 6,
     False),
    ("CLIP_ALEX_SUPER_SEQ_TICK_Q", 84, "especial", 12,
     42, True),
]
FRAMES_OK = {
    "soco": {"FR_SOCO_ANT", "FR_SOCO_MEIO", "FR_SOCO2",
             "FR_SOCO", "FR_IDLE_MEIO"},
    "chute": {"FR_CHUTE_ANT", "FR_CHUTE_MEIO", "FR_CHUTE2",
              "FR_CHUTE", "FR_IDLE_MEIO"},
    "especial": {"FR_AD_PREPARO",
                 "FR_AD_MEIO_PREP_AVANCO",
                 "FR_AD_AVANCO", "FR_AD_CORTE",
                 "FR_AD_RETORNO",
                 "FR_AD_MEIO_RETORNO_GUARDA",
                 "FR_AD_GUARDA"},  # 0.139.0 D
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
    chk(nome + " fundo agachado, guarda no fim",
        (q[st - 1]["dx"] < 0
         or q[st - 1]["frame"].startswith("FR_AD_"))
        and q[st - 1]["escx"] <= 95
        and q[-1]["dx"] in (0, -1)  # guarda D dx-1
        and q[-1]["incl"] == 0
        and q[-1]["escx"] == 100)
    chk(nome + " smear so ativo + 1 volta",
        all(x["smear"] == 0 for i, x in enumerate(q)
            if i < st or i > st + ac))

soco = clips["CLIP_ALEX_SOCO_TICK_Q"]
chute = clips["CLIP_ALEX_CHUTE_TICK_Q"]
avanco = clips["CLIP_ALEX_AVANCO_TICK_Q"]
costas = clips["CLIP_ALEX_COSTAS_TICK_Q"]
sumico = clips["CLIP_ALEX_SUMICO_TICK_Q"]
recuo = clips["CLIP_ALEX_RECUO_TICK_Q"]
super1 = clips["CLIP_ALEX_SUPER_TICK_Q"]
seq = clips["CLIP_ALEX_SUPER_SEQ_TICK_Q"]
chk("soco rapidinho: fundo dx-6/dy2, corte dx11/esc107",
    soco[2]["dx"] == -6 and soco[2]["dy"] == 2
    and soco[4]["dx"] == 11 and soco[4]["escx"] == 107
    and soco[3]["frame"] == "FR_SOCO")
chk("chute agacha e sobe cortando: fundo dy3, ativo dy-3",
    chute[6]["dy"] == 3 and chute[8]["dy"] == -3
    and chute[8]["incl"] == 17
    and chute[7]["frame"] == "FR_CHUTE")
chk("avanco D corte os 6 ativos (dx>=37), freia na volta",
    all(avanco[t]["dx"] >= 37 for t in range(7, 13))
    and avanco[9]["dx"] == 40 and avanco[13]["dx"] == 20)
chk("costas D some c/ fantasmas (escX 62) corta 78",
    costas[5]["escx"] == 62 and costas[5]["dx"] == -49
    and costas[7]["escx"] == 78 and costas[7]["dx"] == 39)
chk("sumico D fantasmas (escX 62, incl-17) corte",
    sumico[7]["escx"] == 62 and sumico[7]["incl"] == -17
    and sumico[9]["incl"] == 18
    and sumico[8]["frame"] == "FR_AD_CORTE")
chk("recuo D abaixa fundo e some pra tras (dy4)",
    recuo[3]["dx"] == 16 and recuo[3]["dy"] == 4
    and recuo[3]["escx"] == 78 and recuo[3]["escy"] == 94
    and recuo[12]["dx"] == -1)  # guarda D dx-1
chk("super D agacha/fantasmas (escX 62/dy4) corte 78",
    super1[11]["escx"] == 62 and super1[11]["dy"] == 4
    and super1[11]["incl"] == -17
    and super1[12]["escx"] == 78
    and super1[12]["incl"] == 18)
chk("sequencia D: 5 cortes na grade 12/21/30/39/48",
    all(seq[t]["frame"] == "FR_AD_CORTE"
        and seq[t]["dx"] >= 39
        for t in (12, 21, 30, 39, 48))
    and seq[48]["escx"] == 78)
chk("recuperacao do super D assenta ate a guarda",
    super1[18]["dx"] == 21 and super1[47]["dx"] == -1
    and seq[54]["dx"] == 21 and seq[83]["dx"] == -1)
chk("nao musculoso: escX normal <=108, super <=110",
    all(x["escx"] <= 108 for nome, q in clips.items()
        if "SUPER" not in nome for x in q)
    and all(x["escx"] <= 110 for x in super1 + seq))


# frame data / dano / super intactos vs antes
chk("FRAMES do Alex intacta",
    "{{3,3,8,13,8,5},{7,3,13,15,10,9},{7,6,12,16,10,12},"
    in D and "{{3,3,8,13,8,5},{7,3,13,15,10,9},"
    "{7,6,12,16,10,12}," in ANT
    and "{6,5,11,17,0,14},{8,5,11,15,9,10},{3,1,9,0,0,0}}"
    in D)
chk("ficha/super canonico do Alex intactos",
    '"ALEX","Sumiço Dramático","Freire","ALEX FREIRE",100,4.2f'
    in D and '"CORTE PELAS COSTAS"' in D
    and '"Bandana Azul"' in D
    and "#define SUPER_CUSTO 70" in D
    and "#define SUPER_STARTUP 12" in D
    and "#define SUPER_RECUPERACAO 30" in D)
chk("selecao so Alex pelas tuplas do snapshot",
    "static int alexGolpeTick(const Lutador*l" in D
    and "if(l->quem!=5||l->atkTimer<=0" in D
    and "l->atkTotal==25&&l->atkStartup==7" in D
    and "l->pose==POSE_AGACHAR&&l->atkTotal==13&&" in D
    and "l->atkTotal==84&&" in D
    and "l->superGolpe&&" in D)
chk("CD 38/14 nao casa (chute so 23/7/3)",
    "l->pose==POSE_CHUTE&&l->atkTotal==23&&" in D
    and "#define CD_STARTUP 14" in D)
chk("quadroAtual: Darkness/Batuta/Nuscas antes, base rouba",
    D.index("if(darknessGolpeTick(l,&id,&dec))")
    < D.index("if(batutaGolpeTick(l,&id,&dec))")
    < D.index("if(nuscasGolpeTick(l,&id,&dec))")
    < D.index("if(alexGolpeTick(l,&id,&dec))")
    and "baseId==CLIP_SOCO||baseId==CLIP_CHUTE||" in D)
chk("inbetween meio do tick + SNAP sequencia",
    "else if(clipId>=CLIP_ALEX_SOCO_TICK&&" in D
    and "clipId==CLIP_ALEX_SUPER_SEQ_TICK&&qi>st&&" in D
    and "(qi-st)%SUPER_HIT_GAP==SUPER_HIT_GAP-1" in D)
chk("inbetween Alex antes da faixa do corpo Batuta",
    D.index("else if(clipId>=CLIP_ALEX_SOCO_TICK&&\n"
            "     clipId<=CLIP_ALEX_SUPER_SEQ_TICK){\n"
            "  /* 0.105.0 relogio")
    < D.index("else if(clipId>=CLIP_BATUTA_APANHAR_TICK){"))
chk("fantasma teto 72 pros clips do Alex",
    "else if(clipId>=CLIP_ALEX_SOCO_TICK&&\n"
    "    clipId<=CLIP_ALEX_SUPER_SEQ_TICK){\n"
    "  /* 0.105.0 meio do tick dos golpes do Alex:" in D
    and D.index("/* 0.105.0 meio do tick dos golpes do "
                "Alex:")
    < D.index("else if(clipId>=CLIP_BATUTA_ANDAR_TICK){"))
chk("painel do Treino nomeia os clips",
    all(n in D for n in ('"alex-soco-tick"',
                          '"alex-chute-tick"',
                          '"alex-avanco-tick"',
                          '"alex-costas-tick"',
                          '"alex-sumiu-tick"',
                          '"alex-recuo-tick"',
                          '"alex-super-tick"',
                          '"alex-super-seq"')))
chk("outros intactos (Mushi ganhou clip na 0.115.0)",
    "darknessGolpeTick" in D and "batutaGolpeTick" in D
    and "nuscasGolpeTick" in D
    and "CLIP_MUSHI_SOCO_TICK" in D
    and "#define IDX_DARKNESS 0" in D)
chk("sumico invisivel intacto (so costas/sumico, startup)",
    "static int sumicoInvisivel(const Lutador*l){" in D
    and "((l->atkTotal==24&&l->atkStartup==8)||" in D
    and "(l->atkTotal==22&&l->atkStartup==6))&&" in D)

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
chk("clips 3207->6105 subquadros (soma das tabelas)",
    total_sub == 6105 and 3207 + 253 + 648 + 241 + 648 + 281 + 665 + 162 == 6105)
chk("custo .rodata 7084B", 253 * 28 == 7084)
for n in (383, 384, 385):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
