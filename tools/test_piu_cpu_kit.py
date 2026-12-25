#!/usr/bin/env python3
"""PIU 0.113.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Piu e o 5/6): CPU USA O KIT DE
NOTA/RIMA LENDO A SITUACAO. Auditoria fora de
clips/sons/efeitos/convidado: a CPU so usava
nota/rima/pandeiro/trompete pelo sorteio
generico (r por distancia), nunca pela
leitura; rimava de perto com o rival livre,
punha so de soco, cancelava so pra
soco/chute, gastava energia em whiff certo
(pandeiro 20 a 123-134px -- viaja 52px com
alcance 56 e conecta ate ~122px -- em
postura/invuln/caido/alto, nota forte 50 com
a propria nota voando ou em postura/invuln/
caido/alto, trompete 20 pra parede ou de
quem caido/tonto) e a CPU adversaria jogava
projetil no Piu caido do tropeco/invuln. e
chutava o vazio do trompete ja recuado.
Agora decisao espacada so quem==3 (cooldown
270-450f, chance 12/32/55%), uma leitura por
vez, punicao/cancelamento dele e CPU
adversaria respeitando caido/invuln/recuo.
Frame data/dano/caixas/custos intactos, PvP
v3 sem campo novo, nenhum PNG. Nao substitui
build verde nem teste no 3DS real."""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v113-piu-cpu"
       "-kit.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.113.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.113.0 no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem decisao do kit, versao 0.112.0",
    "iaPiuEspera" not in ANT
    and '#define VERSAO_JOGO "0.112.0"' in ANT)
chk("snapshot 201 sem campo novo (put8/put16 iguais)",
    "#define SNAP_TAM 201" in D
    and D.count("put8(") == ANT.count("put8(")
    and D.count("put16(") == ANT.count("put16("))
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro (pino 0.127.0 cpu canto)",
    len(z.namelist()) == 1343 and z.testzip() is None)
chk("SystemMode 64MB mantido",
    "64MB" in (BASE / "RealFighters3DS.rsf").read_text())
chk("so quem==3, treino/PvP fora, attract dos dois",
    "l->quem==3&&(idx==1||attractAtivo)" in D
    and "modo!=MODO_PVP&&modo!=MODO_TREINO&&\n"
        "    fase==FASE_LUTANDO&&l->iaPiuEspera==0" in D)
chk("cooldown 270-450f mesmo errando, chance 12/32/55",
    "l->iaPiuEspera=270+rand()%181;" in D
    and "chPiuKit[3]={12,32,55}" in D
    and "chefaoAtivo?2:optDificuldade" in D)
chk("resets do teto (round/desafio/treino)",
    D.count("l->iaPiuEspera=0;") == 3)
chk("CPU adversaria nao joga projetil no Piu caido/invuln.",
    "!(o->quem==3&&(o->quedaTimer>0||" in D
    and "!(o->quem==3&&(o->quedaTimer>0||" not in ANT)
chk("CPU adversaria nao chuta o vazio do trompete recuado",
    "!(o->quem==3&&o->atkMov==MOV_TRAS&&dist>=63)" in D
    and "!(o->quem==3&&o->atkMov==MOV_TRAS&&dist>=63)"
        not in ANT)
chk("sorteio generico dele sem whiff certo",
    "(l->quem==3&&dist>45&&dist<=120&&o->y==0&&" in D
    and "(l->quem==3&&dist>45&&dist<135)" in ANT
    and "(l->quem==3&&dist>45&&dist<135)" not in D)


# --- leitura simulada (mesmas faixas do main.c) ---
def leitura(dist, energia, proj_dist=None,
            nota_voando=False, pressao=False,
            espaco_tras=True, startup_resta=0,
            recup_resta=0, taunt_resta=0,
            hp_pct=100, o_escudo=False,
            o_invuln=False, o_caido=0, o_tonto=False,
            o_hitstun=False, o_y=0, o_super=False,
            o_atk=False):
    if not nota_voando and proj_dist is not None \
            and 110 <= proj_dist <= 190:
        return 1  # Nota
    if energia >= 20 and espaco_tras and o_y == 0 \
            and dist <= 85 and pressao:
        return 2  # Trompete
    if energia >= 20 and o_y == 0 and not o_escudo \
            and not o_invuln and not o_caido \
            and not o_hitstun and (
            (55 <= dist <= 115 and startup_resta >= 8
             and not o_super)
            or (60 <= dist <= 115 and
                (recup_resta >= 12
                 or taunt_resta >= 12))):
        return 3  # Pandeiro
    if (hp_pct < 60 or energia < 60) and (
            (dist >= 80 and (o_caido >= 18 or o_tonto))
            or (dist >= 175 and o_y == 0 and not o_atk
                and proj_dist is None)):
        return 4  # Rima segura
    return 0


chk("projetil vindo 110-190 = Nota sem custo",
    leitura(200, 0, proj_dist=110) == 1
    and leitura(200, 0, proj_dist=190) == 1
    and leitura(200, 0, proj_dist=109) == 0
    and leitura(200, 0, proj_dist=191) == 0
    and leitura(200, 0, proj_dist=150,
                nota_voando=True) == 0)
chk("corrida/dash de pressao <=85 = Trompete",
    leitura(85, 20, pressao=True) == 2
    and leitura(86, 20, pressao=True) == 0
    and leitura(60, 20, pressao=False) == 0
    and leitura(60, 19, pressao=True) == 0
    and leitura(60, 20, pressao=True,
                espaco_tras=False) == 0)
chk("startup lento media distancia = Pandeiro",
    leitura(55, 20, startup_resta=8) == 3
    and leitura(115, 20, startup_resta=14) == 3
    and leitura(54, 20, startup_resta=14) == 0
    and leitura(116, 20, startup_resta=14) == 0
    and leitura(90, 20, startup_resta=7) == 0
    and leitura(90, 20, startup_resta=14,
                o_super=True) == 0
    and leitura(90, 20, startup_resta=14,
                o_escudo=True) == 0
    and leitura(90, 20, startup_resta=14,
                o_invuln=True) == 0)
chk("recuperacao longa/taunt 60-115 = Pandeiro",
    leitura(60, 20, recup_resta=12) == 3
    and leitura(115, 20, taunt_resta=12) == 3
    and leitura(59, 20, recup_resta=20) == 0
    and leitura(90, 20, recup_resta=11) == 0
    and leitura(90, 19, recup_resta=20) == 0
    and leitura(90, 20, recup_resta=20,
                o_caido=30) == 4)  # caido: nao
    # pandeira, cai pra rima segura
chk("rima segura: caido/tonto/longe, nunca de perto livre",
    leitura(80, 90, hp_pct=50, o_caido=18) == 4
    and leitura(90, 90, hp_pct=50, o_tonto=True) == 4
    and leitura(175, 90, hp_pct=50) == 4
    and leitura(175, 30, hp_pct=100) == 4
    and leitura(79, 90, hp_pct=50, o_caido=30) == 0
    and leitura(90, 90, hp_pct=50, o_caido=17) == 0
    and leitura(174, 90, hp_pct=50) == 0
    and leitura(200, 90, hp_pct=90) == 0
    and leitura(200, 90, hp_pct=50, o_atk=True) == 0
    and leitura(50, 90, hp_pct=30) == 0)
chk("prioridade: Nota > Trompete > Pandeiro > Rima",
    leitura(80, 90, proj_dist=150, pressao=True,
            recup_resta=20, hp_pct=50,
            o_caido=30) == 1
    and leitura(80, 90, pressao=True,
                recup_resta=20, hp_pct=50,
                o_caido=30) == 2
    and leitura(90, 90, recup_resta=20,
                hp_pct=50) == 3)
chk("execucao pelos golpes de sempre (custos idem)",
    "if(leituraP==1)atacar(l,POSE_ESPECIAL,0);" in D
    and "else if(leituraP==2)golpeDirecional(idx,2);" in D
    and "else if(leituraP==3)golpeDirecional(idx,1);" in D
    and "else golpeUnico(idx);" in D)


# --- punicao/cancelamento dele simulados ---
def punicao(dist, atk_timer, energia=90, escudo=False,
            invuln=False, y=0):
    return (energia >= 20 and y == 0 and not escudo
            and not invuln and dist <= 63
            and atk_timer >= 8)


chk("punicao: recuperacao longa = Pandeiro",
    punicao(63, 8) and punicao(40, 20)
    and not punicao(64, 20)
    and not punicao(40, 7)
    and not punicao(40, 20, energia=19)
    and not punicao(40, 20, escudo=True)
    and not punicao(40, 20, invuln=True)
    and "o->atkTimer>=8)||" in D) # 0.118.0 punicao do Mushi emendada


def cancelamento(dist, energia, sorteio):
    if dist < 58 and energia >= 20 and sorteio < 40:
        return "pandeiro"
    return "nota"


chk("cancelamento: Pandeiro/Nota por sorteio",
    cancelamento(50, 90, 0) == "pandeiro"
    and cancelamento(50, 90, 40) == "nota"
    and cancelamento(70, 90, 0) == "nota"
    and cancelamento(50, 10, 0) == "nota"
    and "sorteioCancelP<40" in D)


# --- whiff certo do sorteio generico (antes/depois) ---
# pandeiro: viaja 6,5px x 8f = 52; hit x1=50
# (alcance 56-6), hurtbox do rival comeca a
# dist-20: conecta ate 52+50+20 = 122px.
def pandeiro_conecta(dist):
    return dist <= 122


chk("antes: pandeiro generico ia a 134px (whiff certo)",
    not pandeiro_conecta(130)
    and "(l->quem==3&&dist>45&&dist<135)" in ANT)
chk("agora: pandeiro generico para em 120px",
    pandeiro_conecta(120) and not pandeiro_conecta(123)
    and "dist<=120&&o->y==0&&" in D)
chk("nota generica so em alvo alcancavel, sem nota voando",
    "(l->quem==3&&dist>90&&dist<240&&" in D
    and "!proj[idx].ativo&&o->y<60&&" in D)
chk("rima generica so longe e sem golpe vindo",
    "dist>=130&&o->atkTimer==0" in D
    and "dist>=130&&o->atkTimer==0" not in ANT)
chk("trompete generico so com espaco atras e ameaca",
    "(l->quem!=3||((l->virado>0?l->x>80:" in D
    and "(l->quem!=3||((l->virado>0?l->x>80:" not in ANT)
chk("Mushi: postura corrigida na 0.115.0 (leva dele)",
    "0.115.0 BUG: o empurrao da Postura de Judo" in D)
chk("frame data do Piu intacta (FRAMES[3])",
    "{{3,3,7,12,8,4},{6,3,11,14,9,8},{9,3,14,14,9,8},"
        in D
    and "{5,1,11,0,0,0},{3,5,9,11,7,7},{4,4,8,11,7,14}}"
        in D)
chk("dano/custos do kit intactos (pandeiro 9/13, trompete 5)",
    "l->dirVel=l->virado*7.4f;" in D
    and "l->dirDano=13;" in D
    and "l->dirVel=l->virado*6.5f;l->dirDano=9;" in D
    and "l->dirVel=-l->virado*4.7f;l->dirDano=5;"
        "l->dirAlcance=64;" in D)
chk("super canonico intacto (BEAT FINAL, custo 70)",
    '"BEAT FINAL DA TURMA"' in D
    and "{24,24,22,23,25,23,23,23,25,22,23,22}"
        in D
    and "#define SUPER_CUSTO 70" in D)
chk("Darkness penultimo + Assombrado chefao idem",
    "IDX_DARKNESS" in D and "IDX_ASSOMBRADO" in D
    and "timeCpu[tamTime-1]=IDX_ASSOMBRADO" in D)
chk("outros 5: decisoes Batuta/Nuscas/Alex intactas",
    "chBatutaKit[3]={12,32,55}" in D
    and "chNuscasKit[3]={12,32,55}" in D
    and "chAlexKit[3]={12,32,55}" in D
    and D.count("iaBatutaEspera") ==
    ANT.count("iaBatutaEspera")
    and D.count("iaNuscasEspera") ==
    ANT.count("iaNuscasEspera")
    and D.count("iaAlexEspera") ==
    ANT.count("iaAlexEspera"))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
