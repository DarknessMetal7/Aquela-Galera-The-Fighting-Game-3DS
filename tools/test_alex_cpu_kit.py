#!/usr/bin/env python3
"""ALEX 0.108.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Alex e o 4/6): CPU USA O KIT DE
SUMICO LENDO A SITUACAO. Auditoria fora de
clips/sons/efeitos: a CPU so usava avanco/
costas/sumico/recuo pelo sorteio generico
(r por distancia), nunca pela leitura; punia
so de soco, cancelava so pra soco/chute,
gastava energia em whiff certo (avanco forte
50 a 152-239px -- ele viaja ~81px com alcance
60 e conecta ate ~151px --, sumico 20 em
postura/invuln/caido/alto, recuo 20 pra
parede ou com o rival caido/tonto) e a CPU
adversaria punia o Sumir Recuando invuln.,
jogava projetil (ate o forte de 50) no sumico
invuln. e defendia o golpe pelas costas de
qualquer lado sem trocar a guarda. Agora
decisao espacada so quem==5 (cooldown
270-450f, chance 12/32/55%), uma leitura por
vez, punicao/cancelamento dele e CPU
adversaria respeitando sumico/recuo e
trocando a guarda nas costas. Frame data/
dano/caixas/custos intactos, PvP v3 sem campo
novo, nenhum PNG. Nao substitui build verde
nem teste no 3DS real."""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v108-alex-cpu"
       "-kit.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.109.0 (pino atualizado)", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.109.0 no topo (pino atualizado)",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem decisao do kit, versao 0.107.0",
    "iaAlexEspera" not in ANT
    and '#define VERSAO_JOGO "0.107.0"' in ANT)
chk("snapshot 201 sem campo novo (put8/put16 iguais)",
    "#define SNAP_TAM 201" in D
    and D.count("put8(") == ANT.count("put8(")
    and D.count("put16(") == ANT.count("put16("))
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro (pino 0.127.0 cpu canto)",
    len(z.namelist()) == 1343 and z.testzip() is None)
chk("SystemMode 64MB mantido",
    "64MB" in (BASE / "RealFighters3DS.rsf").read_text())
chk("so quem==5, treino/PvP fora, attract dos dois",
    "l->quem==5&&(idx==1||attractAtivo)" in D
    and "modo!=MODO_PVP&&modo!=MODO_TREINO&&\n"
        "    fase==FASE_LUTANDO&&l->iaAlexEspera==0" in D)
chk("cooldown 270-450f mesmo errando, chance 12/32/55",
    "l->iaAlexEspera=270+rand()%181;" in D
    and "chAlexKit[3]={12,32,55}" in D
    and "chefaoAtivo?2:optDificuldade" in D)
chk("resets do teto (round/desafio/treino)",
    D.count("l->iaAlexEspera=0;") == 3)
chk("CPU adversaria nao pune o Sumir Recuando invuln.",
    "!(o->quem==5&&o->atkMov==MOV_TRAS)" in D
    and "!(o->quem==5&&o->atkMov==MOV_TRAS)" not in ANT)
chk("CPU adversaria nao joga projetil no sumico invuln.",
    "!(o->quem==5&&o->invuln>0&&o->atkTimer>0&&" in D
    and "(o->dirTipo==4||o->atkMov==MOV_TRAS))" in D)
chk("CPU adversaria troca a guarda nas costas dele",
    "int costasAlex=o->quem==5&&o->dirTipo==4&&" in D  # 0.109.0 atras de verdade
    and "if(def&&(cruzado||costasAlex)&&modo!=MODO_TREINO)"
        in D
    and "costasAlex" not in ANT)
chk("sorteio generico dele sem whiff certo",
    "(l->quem==5&&dist>90&&dist<=150&&o->y<108&&" in D
    and "(l->quem==5&&dist>90&&dist<240)" in ANT
    and "(l->quem==5&&dist>90&&dist<240)" not in D)


# --- leitura simulada (mesmas faixas do main.c) ---
def leitura(dist, energia, proj_dist=None,
            defendendo=False, startup_resta=0,
            pressao=False, espaco_tras=True,
            o_escudo=False, o_invuln=False,
            o_caido=False, o_hitstun=False, o_y=0,
            o_super=False, recup_resta=0, taunt_resta=0):
    if energia >= 20 and espaco_tras and (
            (proj_dist is not None and proj_dist < 55)
            or (o_y == 0 and dist <= 85 and pressao)):
        return 1  # Sumir Recuando
    if energia >= 20 and (
            (proj_dist is not None
             and 55 <= proj_dist <= 130 and dist <= 180)
            or (o_y == 0 and startup_resta >= 10
                and not o_invuln and not o_escudo
                and not o_super and 70 <= dist <= 160)):
        return 2  # Sumico pras Costas
    if (40 <= dist <= 140 and o_y == 0 and defendendo
            and not o_escudo and not o_invuln
            and not o_caido and not o_hitstun):
        return 3  # Golpe nas Costas (sem custo)
    if (75 <= dist <= 145 and o_y == 0
            and not o_escudo and not o_invuln
            and not o_caido and not o_hitstun
            and (recup_resta >= 14 or taunt_resta >= 12)):
        return 4  # Socao Rapido (avanco, sem custo)
    return 0


chk("projetil colado <55 + espaco = Sumir Recuando",
    leitura(120, 20, proj_dist=54) == 1
    and leitura(120, 20, proj_dist=10) == 1
    and leitura(120, 19, proj_dist=10) == 0
    and leitura(120, 90, proj_dist=10,
                espaco_tras=False) == 0)
chk("corrida/dash de pressao <=85 = Sumir Recuando",
    leitura(85, 20, pressao=True) == 1
    and leitura(86, 20, pressao=True) == 0
    and leitura(60, 20, pressao=False) == 0
    and leitura(60, 20, pressao=True,
                espaco_tras=False) == 0)
chk("projetil vindo 55-130 = Sumico pras Costas",
    leitura(180, 20, proj_dist=55) == 2
    and leitura(100, 20, proj_dist=130) == 2
    and leitura(181, 20, proj_dist=90) == 0
    and leitura(100, 20, proj_dist=131) == 0
    and leitura(100, 19, proj_dist=90) == 0)
chk("startup lento media distancia = Sumico",
    leitura(70, 20, startup_resta=10) == 2
    and leitura(160, 20, startup_resta=14) == 2
    and leitura(69, 20, startup_resta=14) == 0
    and leitura(161, 20, startup_resta=14) == 0
    and leitura(100, 20, startup_resta=9) == 0
    and leitura(100, 20, startup_resta=14,
                o_super=True) == 0
    and leitura(100, 20, startup_resta=14,
                o_escudo=True) == 0)
chk("defendendo 40-140 = Golpe nas Costas sem custo",
    leitura(40, 0, defendendo=True) == 3
    and leitura(140, 0, defendendo=True) == 3
    and leitura(39, 0, defendendo=True) == 0
    and leitura(141, 0, defendendo=True) == 0
    and leitura(80, 0, defendendo=False) == 0
    and leitura(80, 0, defendendo=True,
                o_escudo=True) == 0
    and leitura(80, 0, defendendo=True,
                o_invuln=True) == 0
    and leitura(80, 0, defendendo=True,
                o_caido=True) == 0
    and leitura(80, 0, defendendo=True,
                o_hitstun=True) == 0)
chk("recuperacao longa/taunt 75-145 = Socao Rapido",
    leitura(75, 0, recup_resta=14) == 4
    and leitura(145, 0, recup_resta=20) == 4
    and leitura(74, 0, recup_resta=20) == 0
    and leitura(146, 0, recup_resta=20) == 0
    and leitura(100, 0, recup_resta=13) == 0
    and leitura(100, 0, taunt_resta=12) == 4
    and leitura(100, 0, taunt_resta=11) == 0
    and leitura(100, 0, recup_resta=20,
                o_escudo=True) == 0)
chk("prioridade: Recuo > Sumico > Costas > Avanco",
    leitura(80, 90, proj_dist=30, defendendo=True,
            recup_resta=20) == 1
    and leitura(80, 90, proj_dist=90, defendendo=True,
                recup_resta=20) == 2
    and leitura(80, 90, defendendo=True,
                recup_resta=20) == 3)
chk("execucao pelos golpes de sempre (custos idem)",
    "if(leituraA==1)golpeDirecional(idx,2);" in D
    and "else if(leituraA==2)golpeDirecional(idx,1);" in D
    and "else if(leituraA==3)golpeUnico(idx);" in D
    and "else atacar(l,POSE_ESPECIAL,0);" in D)


# --- punicao/cancelamento dele simulados ---
def punicao(dist, atk_timer, escudo=False,
            invuln=False, y=0):
    return (y == 0 and not escudo and not invuln
            and dist <= 63 and atk_timer >= 10)


chk("punicao: recuperacao longa = Golpe nas Costas",
    punicao(63, 10) and punicao(40, 20)
    and not punicao(64, 20)
    and not punicao(40, 9)
    and not punicao(40, 20, escudo=True)
    and not punicao(40, 20, invuln=True)
    and "o->atkTimer>=10" in D)


def cancelamento(dist, energia, sorteio):
    if dist < 58 and sorteio < 30:
        return "costas"
    if energia >= 20 and sorteio < 55:
        return "sumico"
    return "avanco"


chk("cancelamento: Costas/Sumico/Avanco por sorteio",
    cancelamento(50, 90, 0) == "costas"
    and cancelamento(50, 90, 30) == "sumico"
    and cancelamento(50, 90, 55) == "avanco"
    and cancelamento(70, 90, 0) == "sumico"
    and cancelamento(50, 10, 30) == "avanco"
    and "sorteioCancelA<30" in D
    and "sorteioCancelA<55" in D)


# --- whiff certo do sorteio generico (antes/depois) ---
# avanco: viaja 6,2px x 13f = 80,6; hit x1=54
# (alcance 60-6), hurtbox do rival comeca a
# dist-17: conecta ate 80,6+54+17 = 151,6px.
def avanco_conecta(dist):
    return dist <= 151


chk("antes: avanco generico ia a 239px (whiff certo)",
    not avanco_conecta(200)
    and "(l->quem==5&&dist>90&&dist<240)" in ANT)
chk("agora: avanco generico para em 150px",
    avanco_conecta(150) and not avanco_conecta(152)
    and "dist<=150&&o->y<108" in D)
chk("unico generico so em alvo alcancavel",
    "o->quedaTimer==0&&!o->quedaPendente)\n"
    "     golpeUnico(idx); /* golpe nas costas" in D)
chk("sumico generico so em alvo alcancavel",
    "(l->quem==5&&dist>60&&dist<185&&o->y<108&&" in D)
chk("recuo generico so com espaco atras e ameaca",
    "(l->quem!=5||((l->virado>0?l->x>80:" in D
    and "!o->quedaPendente&&o->tonto==0)))dirTras=1;" in D)
chk("Mushi: postura corrigida na 0.115.0 (leva dele)",
    "0.115.0 BUG: o empurrao da Postura de Judo" in D)
chk("frame data do Alex intacta (FRAMES[5])",
    "{{3,3,8,13,8,5},{7,3,13,15,10,9},"
    "{7,6,12,16,10,12}," in D
    and "{6,5,11,17,0,14},{8,5,11,15,9,10},"
        "{3,1,9,0,0,0}}" in D)
chk("dano/custos do kit intactos (costas 12, sumico 10)",
    "l->dirVel=0;l->dirDano=12;l->dirAlcance=58;" in D
    and "l->dirMov=0;l->dirVel=0;l->dirDano=10;"
        "l->dirAlcance=58;" in D
    and "l->dirVel=-l->virado*6.2f;l->dirDano=0;"
        "l->dirAlcance=0;" in D)
chk("super canonico intacto (23, custo 70)",
    '"CORTE PELAS COSTAS"' in D
    and "{24,24,22,23,25,23,23,23,25,22,23,22}"
        in D
    and "#define SUPER_CUSTO 70" in D)
chk("Darkness penultimo + Assombrado chefao idem",
    "IDX_DARKNESS" in D and "IDX_ASSOMBRADO" in D
    and "timeCpu[tamTime-1]=IDX_ASSOMBRADO" in D)
chk("outros 5: decisoes do Batuta/Nuscas intactas",
    "chBatutaKit[3]={12,32,55}" in D
    and "chNuscasKit[3]={12,32,55}" in D
    and D.count("iaBatutaEspera") ==
    ANT.count("iaBatutaEspera")
    and D.count("iaNuscasEspera") ==
    ANT.count("iaNuscasEspera"))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
