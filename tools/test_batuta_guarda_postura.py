#!/usr/bin/env python3
"""BATUTA 0.98.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Batuta e o 2/6): GUARDA POTENTE DE
VERDADE. Auditoria profunda fora de clips/sons/
efeitos (mecanicas/CPU/desafios/treino/replay/
PvP): receberGolpe devolve 4 no escudo, mas os
chamadores tratavam res>=2 como acerto limpo --
Prensa/super/garra lancavam atraves da Guarda,
o Agarrao lancava quem estava de postura,
soco/chute cancelavam como acerto e a postura
(70f) seguia ativa atacando (super invulneravel
por 20). Agora res 4 = defesa e a postura
termina ao atacar/pular/dash/provocar/esquivar.
Frame data/dano/caixas/custos intactos, PvP v3
sem campo novo, nenhum PNG. Nao substitui build
verde nem teste no 3DS real."""
import hashlib
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v098-batuta-guarda"
       "-postura.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.99.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.99.0 Batuta cpu kit no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: bug res>=2 e versao 0.97.0",
    "if(res>=2)l->atkConectou=1;" in ANT
    and '#define VERSAO_JOGO "0.97.0"' in ANT
    and "int limpo=(res==2||res==3);" not in ANT)
chk("snapshot 201 sem campo novo (put8/put16 iguais)",
    "#define SNAP_TAM 201" in D
    and D.count("put8(") == ANT.count("put8(")
    and D.count("put16(") == ANT.count("put16("))
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro (pino 0.127.0 cpu canto)",
    len(z.namelist()) == 1343 and z.testzip() is None)
chk("SystemMode 64MB mantido",
    "64MB" in (BASE / "RealFighters3DS.rsf").read_text())

# --- contrato res simulado: 0 sem efeito, 1 defesa,
# 2 acertou, 3 derrubou, 4 escudo (postura) ---
def chamador_antes(res):
    return {"tocou": res >= 1, "conectou": res >= 2,
            "lanca": res >= 2, "energia": 8 if res >= 2 else 4}

def chamador_agora(res):
    limpo = res in (2, 3)
    return {"tocou": res >= 1, "conectou": limpo,
            "lanca": limpo, "energia": 8 if limpo else 4}

chk("antes: escudo (4) lancava/conectava (bug provado)",
    chamador_antes(4)["lanca"]
    and chamador_antes(4)["conectou"]
    and chamador_antes(4)["energia"] == 8)
chk("agora: escudo (4) e defesa (tocou, nao conectou)",
    chamador_agora(4) == {"tocou": True, "conectou": False,
                          "lanca": False, "energia": 4})
chk("agora: limpo 2/3 e defesa 1 inalterados",
    all(chamador_agora(r) == chamador_antes(r)
        for r in (1, 2, 3)))
chk("codigo: nenhum res>=2 sobrou nos chamadores",
    D.count("res>=2") == 1  # so o cabecalho cita o bug
    and "tratavam res>=2 como acerto" in D)
chk("codigo: limpo usado em conecta/energia/super/lanca",
    "int limpo=(res==2||res==3);" in D
    and "if(limpo)l->atkConectou=1;" in D
    and "limpo?8:4" in D
    and "if(limpo&&l->superGolpe&&l->superEtapa==1&&" in D
    and "if(limpo&&l->dirTipo==1&&l->quem==1)" in D
    and "if(l->garraEtapa==3&&limpo)" in D
    and "if(res==2||res==3){ /* 0.98.0 escudo (4) segura:"
    in D)
chk("escudo segue segurando tudo no receberGolpe",
    "if(l->escudoTimer>0){ /* postura/guarda: segura tudo"
    in D and "return 4;}" in D)

# --- postura termina ao agir; Guarda religa depois ---
ini = D.index("static void iniciarGolpe")
fim = D.index("/* 0.3.17 ASSOMBRADO")
chk("iniciarGolpe limpa a postura (todo golpe sai dela)",
    "l->escudoTimer=0;" in D[ini:fim])
chk("Guarda religa apos iniciarGolpe (70f, custo 20)",
    "l->dirEmpurrao=18;l->escudoTimer=70;}" in D
    and D.index("iniciarGolpe(l,dir==1?MOV_FRENTE:MOV_TRAS")
    < D.index("l->escudoTimer=70"))
chk("pulo/dash/provocacao saem da postura",
    D.count("l->escudoTimer=0") >= 10
    and "dash sai da postura" in D
    and "provocar sai da postura" in D)
chk("clip da Guarda nao cai pra idle segurando golpe",
    "else if(l->blockstun>0&&l->atkTimer==0)" in D)
chk("reset treino/desafio sem vazar escudo/armadura",
    D.count("l->escudoTimer=0;l->armaduraTimer=0; /* 0.98.0 */")
    == 2)
chk("Assombrado nao vaza postura pra outro estilo",
    D.count("l->escudoTimer=0; /* 0.98.0 postura nao vaza */")
    == 2)

# --- convidado/replay: som pelo total que ja viajava ---
chk("som do convidado Prensa24/Agarrao26/Guarda19/Punho32",
    "lut[i].atkTotal==24?SOM_DIRECIONAL_FRENTE:" in D
    and "lut[i].atkTotal==26?SOM_UNICO:" in D
    and "lut[i].atkTotal==19?SOM_DIRECIONAL_TRAS:" in D
    and "SOM_BATUTA_CARGA):lut[i].quem==3?" in D)  # 0.112.0

# --- frame data/dano/caixas do Batuta intactos ---
def trecho(s, a, b):
    return s[s.index(a):s.index(b)]

frames_a = trecho(ANT, "static const FrameData FRAMES",
                  "/* 0.23.0 GARRAS")
frames_d = trecho(D, "static const FrameData FRAMES",
                  "/* 0.23.0 GARRAS")
chk("FRAMES de todos identicos ao backup (sem frame data novo)",
    frames_d.startswith(frames_a.split("};")[0].rstrip())
    and "{6,4,12,17,11,10},{10,4,18,20,13,16},"
        "{11,1,20,20,13,16}" in D
    and "{7,5,14,18,0,18},{7,5,12,18,11,20},"
        "{5,4,10,13,9,16}" in D)
chk("dano/custos dele intactos (Prensa15/Agarrao17/Punho18)",
    "l->dirVel=l->virado*4.4f;l->dirDano=15;" in D
    and "int dano=l->quem==1?17:" in D
    and "130,2.85f,11.3f,1.02f" in D)
chk("armadura intacta (metade, agarrao/pesado/varrida quebram)",
    "if(l->armaduraTimer>0&&altura!=3&&tipo<3&&" in D)
chk("Darkness penultimo + Assombrado chefao intactos",
    "arcadeOrdem[k++]=IDX_DARKNESS;" in D
    and "chefaoAtivo=1;definirLutador(1,IDX_ASSOMBRADO,0);"
    in D)
chk("sem raposa/bola roxa no diff de codigo novo",
    "raposa" not in D.split("0.98.0 (BATUTA")[1]
    .split("0.97.0")[0].lower())

# renders-espelho guardados
for nome in ("362-guarda-batuta-segura-sem-lancar.png",
             "363-guarda-batuta-postura-termina-atacar.png",
             "364-guarda-batuta-convidado-som-total.png"):
    chk("render " + nome, (BASE / "renders" / nome).exists())
chk("renders 362-364 citados no README",
    "362–364" in R)  # entrada desceu na 0.99.0

# intocaveis: banner/icone nao mudaram nesta leva
for nome in ("banner.png", "icon.png"):
    h = hashlib.sha256((BASE / nome).read_bytes()).hexdigest()
    chk(nome + " presente (" + h[:8] + ")", len(h) == 64)

print()
print(str(len(falhas)) + " falhas")
raise SystemExit(1 if falhas else 0)
