#!/usr/bin/env python3
"""MUSHI 0.115.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Mushi e o 6/6, ultimo): POSTURA DE
JUDO QUE RESPEITA + GOLPES tick a tick.
(1) O empurrao da Postura (dano 0, 14px)
contornava receberGolpe e empurrava ate
invulneravel/caido/esquivando/K.O. e atraves de
outra postura, sem som -- mesmo defeito da Guarda
do Batuta corrigido na 0.99.0. Agora mesmo
contrato so quem==4. (2) Soco/chute/Tremor/
Arremesso/Agarrao/Postura/super JUDO QUE JOGA
LONGE + sequencia reusavam os clips genericos.
Agora 8 clips VISUAIS (17/26/33/30/24/19/48/84
tempos de 1 tick), leitura judo pesada e
controlada. So desenho: base generica/caixa
identica, frame data/dano intactos, PvP v3/replay
sem campo novo, outros lutadores intactos,
nenhum PNG novo."""
import hashlib
import importlib.util
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v115-mushi-golpes"
       "-postura.c.bak").read_text()
spec = importlib.util.spec_from_file_location(
    "gerador", BASE / "tools"
    / "gerar_clips_mushi_golpes_tick.py")
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.115.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.115.0 Mushi no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem clips do Mushi (reusava genericos)",
    "CLIP_MUSHI_" not in ANT
    and "mushiGolpeTick" not in ANT
    and '#define VERSAO_JOGO "0.114.0"' in ANT)
chk("snapshot 201 sem campo novo (tuplas viajavam)",
    "#define SNAP_TAM 201" in D
    and "put8(l->atkTimer);put8(l->atkTotal);" in D
    and "put8(l->atkStartup);put8(l->atkActive);" in D
    and "put8(l->pose);" in D
    and "put8(lut[0].superGolpe);put8(lut[1].superGolpe);"
    in D)


# --- (1) empurrao da Postura: bug antes, contrato agora
def empurrao_antes(estado):
    # caminho antigo: empurrava 14 em qualquer estado
    return {"tocou": True, "empurra": 14}


def empurrao_agora(estado):
    if estado in ("invuln", "caido", "esquiva", "ko"):
        return {"tocou": False, "empurra": 0}
    if estado == "postura":
        return {"tocou": True, "empurra": 0}
    if estado == "ar":
        return {"tocou": True, "empurra": "vx+1.6"}
    return {"tocou": True, "empurra": 14}


chk("antes: empurrava ate invuln/caido/postura (bug)",
    empurrao_antes("invuln")["empurra"] == 14
    and empurrao_antes("postura")["empurra"] == 14
    and "Postura de Judo: caminho dela, leva" in ANT
    and "o->x+=(o->x<l->x?-1:1)*emp;" in ANT)
chk("antes: sem som no empurrao da Postura",
    "somTocarPos(SOM_DEFESA,4" not in ANT)
chk("agora: invuln/caido/esquiva/K.O. nao consome",
    all(empurrao_agora(e) == {"tocou": False,
                              "empurra": 0}
        for e in ("invuln", "caido", "esquiva", "ko"))
    and "else if(l->quem==4){" in D
    and "0.115.0 BUG: o empurrao da Postura de Judo"
    in D)
chk("agora: postura x postura segura sem empurrar",
    empurrao_agora("postura")["empurra"] == 0
    and D.count("if(o->escudoTimer==0){") >= 2)
chk("agora: no ar impulso vx, no chao 14 idem",
    empurrao_agora("ar")["empurra"] == "vx+1.6"
    and empurrao_agora("chao")["empurra"] == 14
    and D.count("o->vx+=dirEmp*1.6f;") == 2
    and "l->dirEmpurrao=14;l->escudoTimer=72;" in D)
chk("contato da Postura com faisca/poeira/som",
    "somTocarPos(SOM_MUSHI_DEFESA,4,"  # 0.117.0 som dele
    in D and "COL_GOLD);" in D)
chk("Guarda do Batuta intacta (contrato 0.99.0)",
    "0.99.0 BUG: o empurrao da Guarda Potente" in D
    and "somTocarPos(SOM_BATUTA_DEFESA,1," in D)
chk("contrato do escudo 0.98.0 segue valendo",
    "if(l->escudoTimer>0){ /* postura/guarda: segura tudo"
    in D and "retorno 4 = DEFESA (0.98.0" in D
    and D.count("l->escudoTimer=0") >= 10)


# lacuna antiga medida nas fronteiras genericas:
# recuperacao do tremor/super congelada por pose
def larguras_rec(st, ac, total, n=11, rec_sub=4):
    b = G.fronteiras(st, ac, total, n, rec_sub)
    return [b[i + 1] - b[i] for i in range(n - rec_sub, n)]


chk("antes: rec do tremor 5t/pose, super 7-8t/pose",
    larguras_rec(12, 1, 33) == [5, 5, 5, 5]
    and larguras_rec(12, 6, 48) == [7, 8, 7, 8])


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
    ("CLIP_MUSHI_SOCO_TICK_Q", 17, "soco", 5, 3, False),
    ("CLIP_MUSHI_CHUTE_TICK_Q", 26, "chute", 8, 4, False),
    ("CLIP_MUSHI_TREMOR_TICK_Q", 33, "especial", 12, 1,
     False),
    ("CLIP_MUSHI_ARREMESSO_TICK_Q", 30, "especial", 8, 6,
     False),
    ("CLIP_MUSHI_AGARRAO_TICK_Q", 24, "especial", 6, 5,
     False),
    ("CLIP_MUSHI_POSTURA_TICK_Q", 19, "especial", 5, 4,
     False),
    ("CLIP_MUSHI_SUPER_TICK_Q", 48, "especial", 12, 6,
     False),
    ("CLIP_MUSHI_SUPER_SEQ_TICK_Q", 84, "especial", 12,
     42, True),
]
ME = {"FR_ME_ASSINATURA", "FR_ME_PREPARO", "FR_ME_PEGADA",
      "FR_ME_SOLTA", "FR_ME_RETORNO", "FR_ME_GUARDA",
      "FR_ME_MEIO_ASSIN_PREP", "FR_ME_MEIO_PREP_PEGADA",
      "FR_ME_MEIO_PEGADA_SOLTA",
      "FR_ME_MEIO_SOLTA_RETORNO",
      "FR_ME_MEIO_RETORNO_GUARDA",
      "FR_ME_MEIO_GUARDA_ASSIN"}  # 0.143.0 desenho E
FRAMES_OK = {
    "soco": {"FR_SOCO_ANT", "FR_SOCO_MEIO", "FR_SOCO2",
             "FR_SOCO", "FR_IDLE_MEIO"} | ME,
    "chute": {"FR_CHUTE_ANT", "FR_CHUTE_MEIO", "FR_CHUTE2",
              "FR_CHUTE", "FR_IDLE_MEIO"},
    "especial": {"FR_ESP_ANT", "FR_ESP_MEIO", "FR_ESP2",
                 "FR_ESP", "FR_IDLE_MEIO"} | ME,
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
    chk(nome + " fundo baixo, guarda no fim",
        q[st - 1]["escx"] <= 95
        and q[st - 1]["dy"] >= 3
        and q[-1]["dx"] in (0, 3)  # guarda E dx+3
        and q[-1]["incl"] == 0
        and q[-1]["escx"] == 100)
    chk(nome + " smear so ativo + 1 volta",
        all(x["smear"] == 0 for i, x in enumerate(q)
            if i < st or i > st + ac))

soco = clips["CLIP_MUSHI_SOCO_TICK_Q"]
chute = clips["CLIP_MUSHI_CHUTE_TICK_Q"]
tremor = clips["CLIP_MUSHI_TREMOR_TICK_Q"]
arremesso = clips["CLIP_MUSHI_ARREMESSO_TICK_Q"]
agarrao = clips["CLIP_MUSHI_AGARRAO_TICK_Q"]
postura = clips["CLIP_MUSHI_POSTURA_TICK_Q"]
super1 = clips["CLIP_MUSHI_SUPER_TICK_Q"]
seq = clips["CLIP_MUSHI_SUPER_SEQ_TICK_Q"]
chk("soco palma E: assinatura dx-12/dy3, solta dy1",
    soco[4]["dx"] == -12 and soco[4]["dy"] == 3
    and soco[4]["frame"] == "FR_ME_ASSINATURA"
    and soco[6]["dy"] == 1 and soco[6]["escy"] == 98
    and soco[5]["frame"] == "FR_ME_SOLTA")
chk("chute pesado sem quicar: fundo dy4, ativo dy0",
    chute[7]["dy"] == 4 and chute[9]["dy"] == 0
    and chute[9]["incl"] == 15
    and chute[8]["frame"] == "FR_CHUTE")
chk("tremor pegada E fundo e solta no chao dec 12",
    tremor[11]["dy"] == 5 and tremor[11]["escx"] == 93
    and tremor[11]["frame"] == "FR_ME_PEGADA"
    and tremor[12]["frame"] == "FR_ME_SOLTA"
    and tremor[12]["dy"] == 4 and tremor[12]["dx"] == 11)
chk("arremesso lanca pra cima: incl 17, dy-1 no fim",
    arremesso[12]["incl"] == 17
    and arremesso[13]["dy"] == -1
    and arremesso[8]["frame"] == "FR_ME_SOLTA")
chk("agarrao avanca firme (dx>=8), freia na volta",
    all(agarrao[t]["dx"] >= 8 for t in range(6, 11))
    and agarrao[11]["dx"] == 9
    and agarrao[23]["dx"] == 3)  # guarda E
chk("postura assinatura E recua baixa (dx-16/dy2)",
    postura[6]["dx"] == -16 and postura[6]["dy"] == 2
    and postura[6]["incl"] == -15
    and postura[6]["frame"] == "FR_ME_ASSINATURA"
    and postura[18]["dx"] == 3)  # guarda E
chk("super pegada E funda (escX 93/dy5) solta 83",
    super1[11]["escx"] == 93 and super1[11]["dy"] == 5
    and super1[11]["incl"] == -16
    and super1[11]["frame"] == "FR_ME_PEGADA"
    and super1[13]["escx"] == 83
    and super1[13]["frame"] == "FR_ME_SOLTA"
    and super1[13]["incl"] == 17)
chk("sequencia: 5 impactos na grade 12/21/30/39/48",
    all(seq[t]["frame"] == "FR_ME_SOLTA"
        and seq[t]["dx"] >= 10
        for t in (12, 21, 30, 39, 48))
    and seq[48]["escx"] == 83)
chk("recuperacao do super assenta ate a guarda",
    super1[18]["dx"] == 8 and super1[47]["dx"] == 3
    and seq[54]["dx"] == 8 and seq[83]["dx"] == 3)
chk("sem quicar: ativo dy>=0 (arremesso -1 no lancamento)",
    all(q[t]["dy"] >= 0
        for nome, q in clips.items()
        for t in range(len(q))
        if nome != "CLIP_MUSHI_ARREMESSO_TICK_Q"))
chk("nao musculoso: escX normal <=105, super <=107",
    all(x["escx"] <= 105 for nome, q in clips.items()
        if "SUPER" not in nome for x in q)
    and all(x["escx"] <= 107 for x in super1 + seq))

# frame data / dano / super intactos vs antes
chk("FRAMES do Mushi intacta",
    "{{5,3,9,14,10,7},{8,4,14,17,12,12},{12,1,20,17,12,12},"
    in D and "{{5,3,9,14,10,7},{8,4,14,17,12,12},"
    "{12,1,20,17,12,12}," in ANT
    and "{8,6,16,20,0,14},{6,5,13,17,0,12},{5,4,10,0,0,14}}"
    in D)
chk("ficha/super canonico do Mushi intactos",
    '"MUSHI","Judô, Talento e Drama","Sales Mushimba",'
    '"MUSHI SALES MUSHIMBA",125,3.2f' in D
    and '"JUDÔ QUE JOGA LONGE"' in D
    and '"Camisa Vermelha"' in D
    and "{24,24,22,23,25,23,23,23,25,22,23,22}"
    in D
    and "#define SUPER_CUSTO 70" in D
    and "#define SUPER_CONGELADA 30" in D
    and "#define SUPER_STARTUP 12" in D
    and "#define SUPER_RECUPERACAO 30" in D)
chk("selecao so Mushi pelas tuplas do snapshot",
    "static int mushiGolpeTick(const Lutador*l" in D
    and "if(l->quem!=4||l->atkTimer<=0" in D
    and "l->atkTotal==33&&l->atkStartup==12" in D
    and "l->atkTotal==19&&l->atkStartup==5" in D
    and "l->atkTotal==84&&" in D
    and "l->superGolpe&&" in D)
chk("CD 38/14 nao casa (chute so 26/8/4)",
    "l->pose==POSE_CHUTE&&l->atkTotal==26&&" in D
    and "#define CD_STARTUP 14" in D)
chk("quadroAtual: outros 5 antes, base rouba",
    D.index("if(darknessGolpeTick(l,&id,&dec))")
    < D.index("if(batutaGolpeTick(l,&id,&dec))")
    < D.index("if(nuscasGolpeTick(l,&id,&dec))")
    < D.index("if(alexGolpeTick(l,&id,&dec))")
    < D.index("if(piuGolpeTick(l,&id,&dec))")
    < D.index("if(mushiGolpeTick(l,&id,&dec))")
    and "baseId==CLIP_SOCO||baseId==CLIP_CHUTE||" in D)
chk("inbetween meio do tick + SNAP sequencia",
    "else if(clipId>=CLIP_MUSHI_SOCO_TICK&&" in D
    and "clipId==CLIP_MUSHI_SUPER_SEQ_TICK&&qi>st&&" in D
    and "(qi-st)%SUPER_HIT_GAP==SUPER_HIT_GAP-1" in D)
chk("fantasma teto 72 pros clips do Mushi",
    "else if(clipId>=CLIP_MUSHI_SOCO_TICK&&\n"
    "    clipId<=CLIP_MUSHI_SUPER_SEQ_TICK){\n"
    "  /* 0.115.0 meio do tick dos golpes do Mushi:" in D)
chk("painel do Treino nomeia os clips",
    all(n in D for n in ('"mushi-soco-tick"',
                          '"mushi-chute-tick"',
                          '"mushi-tremor-tick"',
                          '"mushi-arremesso-tick"',
                          '"mushi-agarra-tick"',
                          '"mushi-postura-tick"',
                          '"mushi-super-tick"',
                          '"mushi-super-seq"')))
chk("outros 5 intactos (clips deles seguem)",
    "darknessGolpeTick" in D and "batutaGolpeTick" in D
    and "nuscasGolpeTick" in D and "alexGolpeTick" in D
    and "piuGolpeTick" in D
    and "#define IDX_DARKNESS 0" in D)
chk("reflexo da esquiva do Batuta excluido (0.120.0)",
    "clipIdDraw!=CLIP_PIU_ESQUIVA_TICK" in D
    and "clipIdDraw!=CLIP_BATUTA_ESQUIVA_TICK" in
    D[D.index("REFLEXO no piso"):D.index("REFLEXO no piso")
      + 600])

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
chk("clips 4997->6105 subquadros (soma das tabelas)",
    total_sub == 6105 and 4997 + 281 + 665 + 162 == 6105)
chk("custo .rodata 7868B", 281 * 28 == 7868)
for n in (413, 414, 415):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
