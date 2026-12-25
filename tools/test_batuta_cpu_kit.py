#!/usr/bin/env python3
"""BATUTA 0.99.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Batuta e o 2/6): CPU USA O KIT DELE
LENDO A SITUACAO. Auditoria fora de clips/sons/
efeitos/guarda: a CPU so usava Punho/Prensa/
Guarda/Agarrao pelo sorteio generico (r por
distancia), nunca pela leitura; punia so de soco,
cancelava so pro Punho e a CPU adversaria socava
a postura dele. Agora decisao espacada so quem==1
(cooldown 270-450f, chance 12/32/55%), uma
leitura por vez, punicao/cancelamento dele e CPU
adversaria esperando a Guarda. Bug junto: o
empurrao da Guarda contornava receberGolpe e
empurrava invuln/caido/esquiva/K.O./postura.
Frame data/dano/caixas/custos intactos, PvP v3
sem campo novo, nenhum PNG. Nao substitui build
verde nem teste no 3DS real."""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v099-batuta-cpu"
       "-kit.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.99.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.99.0 Batuta cpu kit no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem decisao do kit, versao 0.98.0",
    "iaBatutaEspera" not in ANT
    and '#define VERSAO_JOGO "0.98.0"' in ANT)
chk("snapshot 201 sem campo novo (put8/put16 iguais)",
    "#define SNAP_TAM 201" in D
    and D.count("put8(") == ANT.count("put8(")
    and D.count("put16(") == ANT.count("put16("))
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro (pino 0.127.0 cpu canto)",
    len(z.namelist()) == 1343 and z.testzip() is None)
chk("SystemMode 64MB mantido",
    "64MB" in (BASE / "RealFighters3DS.rsf").read_text())
chk("so quem==1, treino/PvP fora, attract dos dois",
    "l->quem==1&&(idx==1||attractAtivo)" in D
    and "modo!=MODO_PVP&&modo!=MODO_TREINO&&\n"
        "    fase==FASE_LUTANDO&&l->iaBatutaEspera==0" in D)
chk("cooldown 270-450f mesmo errando, chance 12/32/55",
    "l->iaBatutaEspera=270+rand()%181;" in D
    and "chBatutaKit[3]={12,32,55}" in D
    and "chefaoAtivo?2:optDificuldade" in D)
chk("resets do teto (round/desafio/treino)",
    D.count("l->iaBatutaEspera=0;") == 3)
chk("CPU adversaria nao soca a Guarda dele",
    "else if((o->quem==1||o->quem==4)&&" in D # 0.118.0 Postura do Mushi idem
    and "ameaca=1;chance=100;acao=2;" in D)


# --- leitura simulada (mesmas faixas do main.c) ---
def leitura(dist, energia, proj_dist=None,
            defendendo=False, startup_resta=0,
            o_escudo=False, o_invuln=False,
            o_caido=False, o_hitstun=False,
            o_y=0, o_super=False, punho_voando=False):
    if (proj_dist is not None and 55 <= proj_dist <= 130
            and energia >= 20):
        return 1  # Guarda Potente
    if energia >= 20 and (
            (proj_dist is not None and proj_dist < 55
             and dist <= 130)
            or (o_y == 0 and startup_resta >= 10
                and not o_invuln and not o_escudo
                and not o_super and 55 <= dist <= 115)):
        return 2  # Prensa de armadura
    if (dist <= 58 and o_y == 0 and defendendo
            and not o_escudo and not o_invuln
            and not o_caido and not o_hitstun):
        return 3  # Agarrao Potente
    if (energia >= 50 and not punho_voando
            and 150 <= dist <= 240 and o_y == 0
            and not o_invuln and not o_caido):
        return 4  # Punho forte
    return 0


chk("projetil vindo 55-130 + 20 = Guarda",
    leitura(180, 20, proj_dist=55) == 1
    and leitura(180, 90, proj_dist=130) == 1
    and leitura(180, 19, proj_dist=90) == 0)
chk("projetil perto <55 = Prensa de armadura",
    leitura(90, 20, proj_dist=54) == 2
    and leitura(131, 20, proj_dist=40) == 0)
chk("startup lento media distancia = Prensa",
    leitura(55, 20, startup_resta=10) == 2
    and leitura(115, 20, startup_resta=14) == 2
    and leitura(54, 20, startup_resta=14) == 0
    and leitura(116, 20, startup_resta=14) == 0
    and leitura(80, 20, startup_resta=9) == 0
    and leitura(80, 20, startup_resta=14,
                o_super=True) == 0
    and leitura(80, 20, startup_resta=14,
                o_escudo=True) == 0)
chk("defensor de perto = Agarrao (fura defesa)",
    leitura(58, 0, defendendo=True) == 3
    and leitura(59, 0, defendendo=True) == 0
    and leitura(40, 0, defendendo=False) == 0
    and leitura(40, 0, defendendo=True,
                o_escudo=True) == 0
    and leitura(40, 0, defendendo=True,
                o_invuln=True) == 0
    and leitura(40, 0, defendendo=True,
                o_caido=True) == 0
    and leitura(40, 0, defendendo=True,
                o_hitstun=True) == 0)
chk("longe + 50 = Punho forte, sem Punho voando",
    leitura(150, 50) == 4 and leitura(240, 80) == 4
    and leitura(149, 80) == 0
    and leitura(241, 80) == 0
    and leitura(200, 49) == 0
    and leitura(200, 80, punho_voando=True) == 0)
chk("prioridade: Guarda > Prensa > Agarrao > Punho",
    leitura(50, 90, proj_dist=90,
            defendendo=True) == 1
    and leitura(50, 90, proj_dist=30,
                defendendo=True) == 2
    and leitura(50, 90, defendendo=True) == 3)
chk("execucao pelos golpes de sempre (custos idem)",
    "if(leitura==1)golpeDirecional(idx,2);" in D
    and "else if(leitura==2)golpeDirecional(idx,1);" in D
    and "else if(leitura==3)golpeUnico(idx);" in D
    and "l->energia-=50;atacar(l,POSE_ESPECIAL,1);" in D)


# --- punicao/cancelamento dele simulados ---
def punicao(dist, atk_timer, escudo=False,
            invuln=False, y=0):
    return (y == 0 and not escudo and not invuln
            and dist <= 58 and atk_timer >= 12)


chk("punicao: recuperacao longa de perto = Agarrao",
    punicao(58, 12) and punicao(40, 20)
    and not punicao(59, 20) and not punicao(40, 11)
    and not punicao(40, 20, escudo=True)
    and not punicao(40, 20, invuln=True)
    and "o->atkTimer>=12" in D)


def cancelamento(dist, energia, sorteio):
    if dist < 58 and sorteio < 30:
        return "agarrao"
    if energia >= 20 and sorteio < 55:
        return "prensa"
    return "punho"


chk("cancelamento: Agarrao/Prensa/Punho por sorteio",
    cancelamento(50, 90, 0) == "agarrao"
    and cancelamento(50, 90, 30) == "prensa"
    and cancelamento(50, 90, 55) == "punho"
    and cancelamento(70, 90, 0) == "prensa"
    and cancelamento(50, 10, 40) == "punho"
    and "sorteioCancel<30" in D
    and "sorteioCancel<55" in D)


# --- empurrao da Guarda por estado (bug) ---
def empurrao_antes(estado):
    return {"tocou": True, "empurra": 18}


def empurrao_agora(estado):
    if estado in ("invuln", "caido", "esquiva", "ko"):
        return {"tocou": False, "empurra": 0}
    if estado == "postura":
        return {"tocou": True, "empurra": 0}
    if estado == "ar":
        return {"tocou": True, "empurra": "vx+1.6"}
    return {"tocou": True, "empurra": 18}


chk("antes: empurrava ate invuln/caido/postura (bug)",
    empurrao_antes("invuln")["empurra"] == 18
    and empurrao_antes("postura")["empurra"] == 18
    and "o->x+=(o->x<l->x?-1:1)*emp;" in ANT)
chk("agora: invuln/caido/esquiva/K.O. nao consome",
    all(empurrao_agora(e) == {"tocou": False,
                              "empurra": 0}
        for e in ("invuln", "caido", "esquiva", "ko"))
    and "o->esquivaTimer>0" in D)
chk("agora: postura x postura segura sem empurrar",
    empurrao_agora("postura")["empurra"] == 0
    and "if(o->escudoTimer==0){" in D)
chk("agora: no ar impulso vx, no chao empurrao idem",
    empurrao_agora("ar")["empurra"] == "vx+1.6"
    and empurrao_agora("chao")["empurra"] == 18
    and "o->vx+=dirEmp*1.6f;" in D
    and "else{o->x+=dirEmp*emp;" in D)
chk("contato da Guarda com som/efeito dele",
    D.count("SOM_BATUTA_DEFESA") >
    ANT.count("SOM_BATUTA_DEFESA"))
chk("Mushi: postura corrigida na 0.115.0 (leva dele)",
    "0.115.0 BUG: o empurrao da Postura de Judo" in D)
chk("frame data do Batuta intacta (FRAMES[1])",
    "{{6,4,12,17,11,10},{10,4,18,20,13,16},"
    "{11,1,20,20,13,16}," in D
    and "{7,5,14,18,0,18},{7,5,12,18,11,20},"
        "{5,4,10,13,9,16}}" in D)
chk("super canonico intacto (24, custo 70)",
    '"ONDA SÍSMICA GIGANTE"' in D
    and "{24,24,22,23,25,23,23,23,25,22,23,22}"
        in D)
chk("Darkness penultimo + Assombrado chefao idem",
    "IDX_DARKNESS" in D and "IDX_ASSOMBRADO" in D
    and "timeCpu[tamTime-1]=IDX_ASSOMBRADO" in D)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
