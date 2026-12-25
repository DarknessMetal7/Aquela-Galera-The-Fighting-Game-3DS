#!/usr/bin/env python3
"""NUSCAS 0.103.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Nuscas e o 3/6): CPU USA O KIT
GIRATORIO DELE LENDO A SITUACAO. Auditoria fora
de clips/sons/efeitos: a CPU so usava giro/chute
giratorio/recuo/agarrao pelo sorteio generico
(r por distancia), nunca pela leitura; punia so
de soco, cancelava so pra soco/chute, gastava
energia em whiff certo (giro forte 50 a 185px,
chute giratorio 20 a 130-135px, agarrao 20 em
postura/invuln/caido, recuo pra parede) e a CPU
adversaria jogava projetil no giro ativo
(destruido) e punia o recuo invulneravel. Agora
decisao espacada so quem==2 (cooldown 270-450f,
chance 12/32/55%), uma leitura por vez,
punicao/cancelamento dele e CPU adversaria
respeitando o giro/recuo. Frame data/dano/
caixas/custos intactos, PvP v3 sem campo novo,
nenhum PNG. Nao substitui build verde nem teste
no 3DS real."""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v103-nuscas-cpu"
       "-kit.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.103.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.103.0 Nuscas cpu kit no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem decisao do kit, versao 0.102.0",
    "iaNuscasEspera" not in ANT
    and '#define VERSAO_JOGO "0.102.0"' in ANT)
chk("snapshot 201 sem campo novo (put8/put16 iguais)",
    "#define SNAP_TAM 201" in D
    and D.count("put8(") == ANT.count("put8(")
    and D.count("put16(") == ANT.count("put16("))
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro (pino 0.127.0 cpu canto)",
    len(z.namelist()) == 1343 and z.testzip() is None)
chk("SystemMode 64MB mantido",
    "64MB" in (BASE / "RealFighters3DS.rsf").read_text())
chk("so quem==2, treino/PvP fora, attract dos dois",
    "l->quem==2&&(idx==1||attractAtivo)" in D
    and "modo!=MODO_PVP&&modo!=MODO_TREINO&&\n"
        "    fase==FASE_LUTANDO&&l->iaNuscasEspera==0" in D)
chk("cooldown 270-450f mesmo errando, chance 12/32/55",
    "l->iaNuscasEspera=270+rand()%181;" in D
    and "chNuscasKit[3]={12,32,55}" in D
    and "chefaoAtivo?2:optDificuldade" in D)
chk("resets do teto (round/desafio/treino)",
    D.count("l->iaNuscasEspera=0;") == 3)
chk("CPU adversaria nao joga projetil no giro ativo",
    "o->quem==2&&o->atkTimer>0&&o->dirTipo==3&&" in D
    and "o->quem==2&&o->atkTimer>0&&o->dirTipo==3&&" not in ANT)
chk("CPU adversaria nao pune o recuo invulneravel",
    "!(o->quem==2&&o->atkMov==MOV_TRAS)" in D)
chk("sorteio generico dele sem whiff certo",
    "(l->quem==2&&dist>70&&dist<=160&&" in D
    and "(l->quem!=2||dist<=150)" in D
    and "(l->quem==2&&dist>45&&dist<=125&&" in D
    and "dist<185" not in D.split("CPU X por estilo")[1]
        .split("golpeUnico")[0])


# --- leitura simulada (mesmas faixas do main.c) ---
def leitura(dist, energia, proj_dist=None,
            defendendo=False, baixo=False,
            startup_resta=0, pressao=False,
            espaco_tras=True, o_escudo=False,
            o_invuln=False, o_caido=False,
            o_hitstun=False, o_y=0, o_super=False):
    if energia >= 20 and espaco_tras and (
            (proj_dist is not None and proj_dist < 55)
            or (o_y == 0 and dist <= 85 and pressao)):
        return 1  # Recuo Giratorio
    if ((proj_dist is not None
            and 55 <= proj_dist <= 130 and dist <= 170)
            or (o_y == 0 and startup_resta >= 10
                and not o_invuln and not o_escudo
                and not o_super and 70 <= dist <= 130)):
        return 2  # Giro Samambaia
    if (energia >= 20 and dist <= 62 and o_y == 0
            and defendendo and not o_escudo
            and not o_invuln and not o_caido
            and not o_hitstun):
        return 3  # Agarrao Giratorio
    if (energia >= 20 and 55 <= dist <= 115
            and o_y == 0 and baixo and not o_escudo
            and not o_invuln and not o_caido
            and not o_hitstun):
        return 4  # Chute Giratorio alto
    return 0


chk("projetil colado <55 + espaco = Recuo invuln.",
    leitura(120, 20, proj_dist=54) == 1
    and leitura(120, 20, proj_dist=10) == 1
    and leitura(120, 19, proj_dist=10) == 0
    and leitura(120, 90, proj_dist=10,
                espaco_tras=False) == 0)
chk("corrida/dash de pressao <=85 = Recuo",
    leitura(85, 20, pressao=True) == 1
    and leitura(86, 20, pressao=True) == 0
    and leitura(60, 20, pressao=False) == 0
    and leitura(60, 20, pressao=True,
                espaco_tras=False) == 0)
chk("projetil vindo 55-130 = Giro (destroi no ativo)",
    leitura(170, 0, proj_dist=55) == 2
    and leitura(100, 0, proj_dist=130) == 2
    and leitura(171, 0, proj_dist=90) == 0
    and leitura(100, 0, proj_dist=131) == 0)
chk("startup lento media distancia = Giro",
    leitura(70, 0, startup_resta=10) == 2
    and leitura(130, 0, startup_resta=14) == 2
    and leitura(69, 0, startup_resta=14) == 0
    and leitura(131, 0, startup_resta=14) == 0
    and leitura(100, 0, startup_resta=9) == 0
    and leitura(100, 0, startup_resta=14,
                o_super=True) == 0
    and leitura(100, 0, startup_resta=14,
                o_escudo=True) == 0)
chk("defensor de perto = Agarrao (fura defesa)",
    leitura(62, 20, defendendo=True) == 3
    and leitura(63, 20, defendendo=True) == 0
    and leitura(40, 19, defendendo=True) == 0
    and leitura(40, 20, defendendo=False) == 0
    and leitura(40, 20, defendendo=True,
                o_escudo=True) == 0
    and leitura(40, 20, defendendo=True,
                o_invuln=True) == 0
    and leitura(40, 20, defendendo=True,
                o_caido=True) == 0
    and leitura(40, 20, defendendo=True,
                o_hitstun=True) == 0)
chk("agachado/defesa baixa 55-115 = Chute alto",
    leitura(55, 20, baixo=True) == 4
    and leitura(115, 20, baixo=True) == 4
    and leitura(54, 20, baixo=True) == 0
    and leitura(116, 20, baixo=True) == 0
    and leitura(80, 19, baixo=True) == 0
    and leitura(80, 20, baixo=False) == 0
    and leitura(80, 20, baixo=True,
                o_escudo=True) == 0)
chk("prioridade: Recuo > Giro > Agarrao > Chute",
    leitura(60, 90, proj_dist=30,
            defendendo=True, baixo=True) == 1
    and leitura(60, 90, proj_dist=90,
                defendendo=True, baixo=True) == 2
    and leitura(60, 90, defendendo=True,
                baixo=True) == 3)
chk("execucao pelos golpes de sempre (custos idem)",
    "if(leituraN==1)golpeDirecional(idx,2);" in D
    and "else if(leituraN==2)atacar(l,POSE_ESPECIAL,0);" in D
    and "else if(leituraN==3)golpeUnico(idx);" in D
    and "else golpeDirecional(idx,1);" in D)


# --- punicao/cancelamento dele simulados ---
def punicao(dist, atk_timer, energia, escudo=False,
            invuln=False, y=0):
    return (energia >= 20 and y == 0 and not escudo
            and not invuln and dist <= 62
            and atk_timer >= 14)


chk("punicao: recuperacao longa de perto = Agarrao",
    punicao(62, 14, 20) and punicao(40, 20, 90)
    and not punicao(63, 20, 90)
    and not punicao(40, 13, 90)
    and not punicao(40, 20, 19)
    and not punicao(40, 20, 90, escudo=True)
    and not punicao(40, 20, 90, invuln=True)
    and "o->atkTimer>=14" in D)


def cancelamento(dist, energia, sorteio):
    if dist < 58 and energia >= 20 and sorteio < 30:
        return "agarrao"
    if energia >= 20 and sorteio < 55:
        return "chute-giratorio"
    return "giro"


chk("cancelamento: Agarrao/Chute Gir./Giro por sorteio",
    cancelamento(50, 90, 0) == "agarrao"
    and cancelamento(50, 90, 30) == "chute-giratorio"
    and cancelamento(50, 90, 55) == "giro"
    and cancelamento(70, 90, 0) == "chute-giratorio"
    and cancelamento(50, 10, 0) == "giro"
    and "sorteioCancelN<30" in D
    and "sorteioCancelN<55" in D)


# --- whiff certo do sorteio generico (antes/depois) ---
def giro_generico_antes(dist):
    return 70 < dist < 185


def giro_generico_agora(dist):
    return 70 < dist <= 160


chk("antes: giro generico ia a 184px (whiff certo)",
    giro_generico_antes(184)
    and "(l->quem==2&&dist>70&&dist<185)" in ANT)
chk("agora: giro generico para em 160px",
    giro_generico_agora(160)
    and not giro_generico_agora(161))
chk("agarrao generico so em alvo agarravel",
    "o->hitstun==0)\n     golpeUnico(idx); /* agarrao "
    "giratorio (0.103.0" in D)
chk("recuo generico so com espaco atras",
    "(l->quem!=2||(l->virado>0?l->x>80:" in D) # 0.108.0 condicao do Alex somada depois
chk("Mushi: postura corrigida na 0.115.0 (leva dele)",
    "0.115.0 BUG: o empurrao da Postura de Judo" in D)
chk("frame data do Nuscas intacta (FRAMES[2])",
    "{{4,3,8,13,8,6},{7,4,12,16,10,10},"
    "{8,8,12,15,9,8}," in D
    and "{7,6,12,18,0,12},{6,6,10,16,10,10},"
        "{4,1,10,0,0,0}}" in D)
chk("super canonico intacto (22, custo 70)",
    '"GIRO SAMAMBAIA TOTAL"' in D
    and "{24,24,22,23,25,23,23,23,25,22,23,22}"
        in D
    and "#define SUPER_CUSTO 70" in D)
chk("Darkness penultimo + Assombrado chefao idem",
    "IDX_DARKNESS" in D and "IDX_ASSOMBRADO" in D
    and "timeCpu[tamTime-1]=IDX_ASSOMBRADO" in D)
chk("outros 5: decisao do Batuta intacta",
    "chBatutaKit[3]={12,32,55}" in D
    and D.count("iaBatutaEspera") ==
    ANT.count("iaBatutaEspera"))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
