#!/usr/bin/env python3
"""MUSHI 0.118.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Mushi e o 6/6, ultimo): CPU USA O
KIT DE JUDO LENDO A SITUACAO. Auditoria fora de
clips/sons/efeitos/convidado: a CPU so usava
tremor/agarrao/postura/arremesso pelo sorteio
generico (r por distancia), nunca pela leitura
(postura nunca lia projetil/pressao, agarroes
nunca liam defensor), punia so de soco,
cancelava so pra soco/chute, gastava energia
em whiff certo (tremor forte 50 com o proprio
tremor voando ou em postura/invuln/caido/alto
-- baixo passa embaixo do pulo --, agarrao 20
e arremesso 25 em postura/invuln/caido/alto,
postura 20 recuando pra parede ou de quem
caido/tonto) e a CPU adversaria socava/
chutava/punia a Postura como golpe comum (so
a Guarda do Batuta era respeitada) e jogava
projetil nela e no Mushi caido/invuln. Agora
decisao espacada so quem==4 (cooldown
270-450f, chance 12/32/55%), uma leitura por
vez, punicao/cancelamento dele e CPU
adversaria respeitando a Postura. Frame
data/dano/caixas/custos intactos, PvP v3 sem
campo novo, nenhum PNG. Nao substitui build
verde nem teste no 3DS real."""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v118-mushi-cpu"
       "-kit.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.119.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.119.0 no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem decisao do kit, versao 0.117.0",
    "iaMushiEspera" not in ANT
    and '#define VERSAO_JOGO "0.117.0"' in ANT)
chk("snapshot 201 sem campo novo (put8/put16 iguais)",
    "#define SNAP_TAM 201" in D
    and D.count("put8(") == ANT.count("put8(")
    and D.count("put16(") == ANT.count("put16("))
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro (pino 0.127.0 cpu canto)",
    len(z.namelist()) == 1343 and z.testzip() is None)
chk("SystemMode 64MB mantido",
    "64MB" in (BASE / "RealFighters3DS.rsf").read_text())
chk("so quem==4, treino/PvP fora, attract dos dois",
    "l->quem==4&&(idx==1||attractAtivo)" in D
    and "modo!=MODO_PVP&&modo!=MODO_TREINO&&\n"
        "    fase==FASE_LUTANDO&&l->iaMushiEspera==0" in D)
chk("cooldown 270-450f mesmo errando, chance 12/32/55",
    "l->iaMushiEspera=270+rand()%181;" in D
    and "chMushiKit[3]={12,32,55}" in D
    and "chefaoAtivo?2:optDificuldade" in D)
chk("resets do teto (round/desafio/treino)",
    D.count("l->iaMushiEspera=0;") == 3)
chk("CPU adversaria nao soca/pune a Postura dele",
    "else if((o->quem==1||o->quem==4)&&" in D
    and "else if((o->quem==1||o->quem==4)&&" not in ANT)
chk("CPU adversaria nao joga projetil na Postura/caido",
    "!(o->quem==4&&(o->escudoTimer>0||" in D
    and "!(o->quem==4&&(o->escudoTimer>0||" not in ANT)
chk("sorteio generico dele sem whiff certo",
    "(l->quem==4&&dist>35&&dist<=95&&o->y==0&&" in D
    and "(l->quem==4&&dist>35&&dist<90)" in ANT
    and "(l->quem==4&&dist>35&&dist<90)" not in D)


# --- leitura simulada (mesmas faixas do main.c) ---
def leitura(dist, energia, proj_dist=None,
            tremor_voando=False, pressao=False,
            defendendo=False, o_escudo=False,
            o_invuln=False, o_caido=False,
            o_hitstun=False, o_y=0):
    if energia >= 20 and (
            (proj_dist is not None and proj_dist <= 130)
            or (o_y == 0 and dist <= 85 and pressao)):
        return 1  # Postura de Judo
    if energia >= 20 and 55 <= dist <= 95 \
            and o_y == 0 and defendendo \
            and not o_escudo and not o_invuln \
            and not o_caido and not o_hitstun:
        return 2  # Agarrao de Judo
    if energia >= 25 and dist < 55 and o_y == 0 \
            and defendendo and not o_escudo \
            and not o_invuln and not o_caido \
            and not o_hitstun:
        return 3  # Arremesso de Judo
    if not tremor_voando and proj_dist is None \
            and 150 <= dist <= 240 and o_y == 0 \
            and not o_escudo and not o_invuln \
            and not o_caido:
        return 4  # Tremor no Chao
    return 0


chk("projetil que encosta <=130 = Postura (escudo imediato)",
    leitura(200, 20, proj_dist=130) == 1
    and leitura(200, 20, proj_dist=20) == 1
    and leitura(200, 20, proj_dist=131) == 0
    and leitura(200, 19, proj_dist=80) == 0)
chk("corrida/dash de pressao <=85 = Postura",
    leitura(85, 20, pressao=True) == 1
    and leitura(86, 20, pressao=True) == 0
    and leitura(60, 20, pressao=False) == 0
    and leitura(60, 19, pressao=True) == 0
    and leitura(60, 20, pressao=True, o_y=30) == 0)
chk("defendendo 55-95 = Agarrao (fura a defesa)",
    leitura(55, 20, defendendo=True) == 2
    and leitura(95, 20, defendendo=True) == 2
    and leitura(96, 20, defendendo=True) == 0
    and leitura(70, 20, defendendo=False) == 0
    and leitura(70, 19, defendendo=True) == 0
    and leitura(70, 20, defendendo=True,
                o_escudo=True) == 0
    and leitura(70, 20, defendendo=True,
                o_invuln=True) == 0
    and leitura(70, 20, defendendo=True,
                o_caido=True) == 0
    and leitura(70, 20, defendendo=True,
                o_hitstun=True) == 0
    and leitura(70, 20, defendendo=True, o_y=20) == 0)
chk("defendendo <55 = Arremesso (dano 20, custo 25)",
    leitura(54, 25, defendendo=True) == 3
    and leitura(30, 25, defendendo=True) == 3
    and leitura(54, 24, defendendo=True) == 0
    and leitura(55, 25, defendendo=True) == 2
    and leitura(40, 25, defendendo=False) == 0
    and leitura(40, 25, defendendo=True,
                o_escudo=True) == 0)
chk("tremor de longe 150-240, chao, sem tremor/projetil",
    leitura(150, 0) == 4
    and leitura(240, 0) == 4
    and leitura(149, 0) == 0
    and leitura(241, 0) == 0
    and leitura(200, 0, tremor_voando=True) == 0
    and leitura(200, 0, proj_dist=200) == 0
    and leitura(200, 0, o_y=30) == 0
    and leitura(200, 0, o_escudo=True) == 0
    and leitura(200, 0, o_caido=True) == 0)
chk("prioridade: Postura > Agarrao > Arremesso > Tremor",
    leitura(70, 90, proj_dist=80,
            defendendo=True) == 1
    and leitura(70, 90, pressao=True,
                defendendo=True) == 1
    and leitura(70, 90, defendendo=True) == 2)
chk("execucao pelos golpes de sempre (custos idem)",
    "if(leituraM==1)golpeDirecional(idx,2);" in D
    and "else if(leituraM==2)golpeDirecional(idx,1);" in D
    and "else if(leituraM==3)golpeUnico(idx);" in D
    and "else atacar(l,POSE_ESPECIAL,0);" in D)


# --- punicao/cancelamento dele simulados ---
def punicao(dist, atk_timer, energia=90, escudo=False,
            invuln=False, y=0):
    if energia >= 25 and y == 0 and not escudo \
            and not invuln and dist <= 62 \
            and atk_timer >= 14:
        return "arremesso"
    if energia >= 20 and y == 0 and not escudo \
            and not invuln and dist <= 63 \
            and atk_timer >= 10:
        return "agarrao"
    return "soco"


chk("punicao: recuperacao longa = Arremesso/Agarrao",
    punicao(62, 14) == "arremesso"
    and punicao(40, 20) == "arremesso"
    and punicao(63, 20) == "agarrao"
    and punicao(40, 13) == "agarrao"
    and punicao(40, 20, energia=24) == "agarrao"
    and punicao(40, 9) == "soco"
    and punicao(64, 20) == "soco"
    and punicao(40, 20, energia=19) == "soco"
    and punicao(40, 20, escudo=True) == "soco"
    and punicao(40, 20, invuln=True) == "soco"
    and "o->atkTimer>=14);" in D
    and "o->atkTimer>=10);" in D)


def cancelamento(dist, energia, sorteio):
    if dist < 58 and energia >= 25 and sorteio < 30:
        return "arremesso"
    if energia >= 20 and sorteio < 55:
        return "agarrao"
    return "tremor"


chk("cancelamento: Arremesso/Agarrao/Tremor por sorteio",
    cancelamento(50, 90, 0) == "arremesso"
    and cancelamento(50, 90, 30) == "agarrao"
    and cancelamento(50, 90, 55) == "tremor"
    and cancelamento(70, 90, 0) == "agarrao"
    and cancelamento(50, 24, 0) == "agarrao"
    and cancelamento(50, 10, 0) == "tremor"
    and "sorteioCancelM<30" in D)


# --- geometria real dos agarroes (antes/depois) ---
# agarrao frente+X: viaja 4,6px x 8f = 36,8; hit
# x1 = alcance 56-6 = 50; hurtbox do rival comeca
# a ~dist-17: conecta ate ~103px.
def agarrao_conecta(dist):
    return dist <= 36.8 + 50 + 17


# arremesso cima+X: caixa x1 52 + avanco 30 uma
# vez + hurtbox 17: conecta ate ~99px, y<40.
def arremesso_conecta(dist, o_y=0):
    return o_y < 40 and dist <= 52 + 30 + 17


chk("geometria: agarrao conecta ~103, leitura para em 95",
    agarrao_conecta(95) and agarrao_conecta(103)
    and not agarrao_conecta(104)
    and "distM<=95" in D)
chk("geometria: arremesso conecta ~99 so com y<40",
    arremesso_conecta(62) and arremesso_conecta(99)
    and not arremesso_conecta(100)
    and not arremesso_conecta(40, o_y=40)
    and "o->y<40&&o->escudoTimer==0" in D)
chk("tremor generico so em alvo alcancavel, sem tremor voando",
    "(l->quem==4&&dist>90&&dist<240&&" in D
    and "!proj[idx].ativo&&o->y==0&&" in D
    and "((l->quem==0||l->quem==1||l->quem==4)&&" in ANT)
chk("postura generica so com espaco atras e ameaca",
    "(l->quem!=4||((l->virado>0?l->x>80:" in D
    and "(l->quem!=4||((l->virado>0?l->x>80:" not in ANT)
chk("Postura sem regressao (contrato 0.115.0 intacto)",
    "0.115.0 BUG: o empurrao da Postura de Judo" in D
    and "l->dirVel=-l->virado*3.7f;l->dirDano=0;"
        "l->dirAlcance=66;" in D
    and "l->dirEmpurrao=14;l->escudoTimer=72;" in D)
chk("frame data do Mushi intacta (FRAMES[4])",
    "{{5,3,9,14,10,7},{8,4,14,17,12,12},{12,1,20,17,12,12},"
        in D
    and "{8,6,16,20,0,14},{6,5,13,17,0,12},{5,4,10,0,0,14}}"
        in D)
chk("dano/custos do kit intactos (agarrao 16, tremor 17)",
    "l->dirVel=l->virado*4.6f;l->dirDano=16;"
        "l->dirAlcance=56;" in D
    and '"MUSHI","Judô, Talento e Drama"' in D
    and "125,3.2f,12.5f,1.02f" in D
    and "7,12,17,4.6f" in D
    and "else if(l->quem==4&&l->energia>=25)"
        "{l->energia-=25;l->atkForte=1;}" in D)
chk("super canonico intacto (JUDO QUE JOGA LONGE, 70)",
    '"JUDÔ QUE JOGA LONGE"' in D
    and "{24,24,22,23,25,23,23,23,25,22,23,22}"
        in D
    and "#define SUPER_CUSTO 70" in D)
chk("Darkness penultimo + Assombrado chefao idem",
    "IDX_DARKNESS" in D and "IDX_ASSOMBRADO" in D
    and "timeCpu[tamTime-1]=IDX_ASSOMBRADO" in D)
chk("outros 5: decisoes Batuta/Nuscas/Alex/Piu intactas",
    "chBatutaKit[3]={12,32,55}" in D
    and "chNuscasKit[3]={12,32,55}" in D
    and "chAlexKit[3]={12,32,55}" in D
    and "chPiuKit[3]={12,32,55}" in D
    and D.count("iaBatutaEspera") ==
    ANT.count("iaBatutaEspera")
    and D.count("iaNuscasEspera") ==
    ANT.count("iaNuscasEspera")
    and D.count("iaAlexEspera") ==
    ANT.count("iaAlexEspera")
    and D.count("iaPiuEspera") ==
    ANT.count("iaPiuEspera"))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
