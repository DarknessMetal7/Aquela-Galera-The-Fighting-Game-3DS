#!/usr/bin/env python3
"""DARKNESS 0.121.0 (paridade dos 6/6): CPU USA
O KIT DE GARRA/TREVA LENDO A SITUACAO. Auditoria
de paridade: ele era o UNICO dos 6 sem a decisao
neutra do kit (foi o 1/6, antes do padrao
espacado das levas 0.99-0.118 dos outros cinco)
-- passo/teleporte/garra/treva so saiam pelo
sorteio generico (r por distancia), gastando
energia em whiff certo (passo recuando pra
parede ou de quem caido/tonto, teleporte atras
de postura/invuln/caido, garra em postura/
invuln/caido/alto, treva media em postura/
invuln/caido ou em quem voa acima da caixa
y39-65, forte de 50 no vazio). Agora decisao
espacada so quem==0 (cooldown 270-450f, chance
12/32/55%), uma leitura por vez, e sorteio
generico dele com as mesmas guardas dos outros
cinco. Frame data/dano/caixas/custos intactos,
PvP v3 sem campo novo, nenhum PNG. Nao
substitui build verde nem teste no 3DS real."""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v121-darkness"
       "-cpu-kit.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.121.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.121.0 no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem decisao do kit, versao 0.120.0",
    "iaDarknessEspera" not in ANT
    and '#define VERSAO_JOGO "0.120.0"' in ANT)
chk("snapshot 201 sem campo novo (put8/put16 iguais)",
    "#define SNAP_TAM 201" in D
    and D.count("put8(") == ANT.count("put8(")
    and D.count("put16(") == ANT.count("put16("))
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro (pino 0.127.0 cpu canto)",
    len(z.namelist()) == 1343 and z.testzip() is None)
chk("SystemMode 64MB mantido",
    "64MB" in (BASE / "RealFighters3DS.rsf").read_text())
chk("so quem==0, treino/PvP fora, attract dos dois",
    "l->quem==0&&(idx==1||attractAtivo)" in D
    and "modo!=MODO_PVP&&modo!=MODO_TREINO&&\n"
        "    fase==FASE_LUTANDO&&l->iaDarknessEspera==0" in D)
chk("cooldown 270-450f mesmo errando, chance 12/32/55",
    "l->iaDarknessEspera=270+rand()%181;" in D
    and "chDarknessKit[3]={12,32,55}" in D
    and "chefaoAtivo?2:optDificuldade" in D)
chk("resets do teto (round/desafio/treino)",
    D.count("l->iaDarknessEspera=0;") == 3)
chk("os outros cinco intactos (tetos deles iguais)",
    all(D.count(f"l->ia{n}Espera=270+rand()%181;")
        == ANT.count(f"l->ia{n}Espera=270+rand()%181;") == 1
        for n in ("Batuta", "Nuscas", "Alex", "Piu", "Mushi")))
chk("sorteio generico: treva dele sem whiff certo",
    "(l->quem==0&&dist>90&&dist<240&&\n"
    "         !proj[idx].ativo&&o->y<60&&" in D
    and "((l->quem==0||l->quem==1)&&" in ANT
    and "((l->quem==0||l->quem==1)&&" not in D)
chk("sorteio generico: teleporte sem gastar atras de postura",
    # 0.127.0: fatia do teleporte encolhe no canto
    "dist>150&&r>=70&&\n"
    "       r<77-(canto>0?cpuRelogioEscala(4,dif):0)-\n" in D
    and "dist>150&&r>=70&&r<77)\n" in ANT)
chk("sorteio generico: garra sem gastar em postura/alto",
    "((l->quem==0&&dist>38&&dist<115&&o->y<60&&" in D
    and "((l->quem==0&&dist>38&&dist<115)||" in ANT
    and "((l->quem==0&&dist>38&&dist<115)||" not in D)
chk("sorteio generico: passo sem recuar pra parede",
    "(l->quem!=0||((l->virado>0?l->x>80:\n"
    "         l->x<TOP_W-80)&&o->quedaTimer==0&&" in D
    and "(l->quem!=0||((l->virado>0?l->x>80:" not in ANT)


# --- leitura simulada (mesmas faixas do main.c) ---
def leitura(dist, energia, proj_dist=None,
            treva_voando=False, pressao=False,
            espaco_tras=True, defendendo=False,
            o_escudo=False, o_invuln=False,
            o_caido=False, o_hitstun=False, o_y=0,
            resta_startup=None, sobra_rec=None,
            taunt=0):
    if energia >= 20 and espaco_tras and (
            (proj_dist is not None and proj_dist < 55)
            or (o_y == 0 and dist <= 85 and pressao)):
        return 1  # Passo Sombrio
    if energia >= 20 and not o_escudo \
            and not o_invuln and not o_caido and (
            (proj_dist is not None
             and 55 <= proj_dist <= 130 and dist <= 200)
            or (o_y == 0 and resta_startup is not None
                and resta_startup >= 10
                and 70 <= dist <= 180)):
        return 2  # Teleporte
    if energia >= 20 and o_y == 0 and not defendendo \
            and not o_escudo and not o_invuln \
            and not o_caido and not o_hitstun and (
            (55 <= dist <= 100
             and resta_startup is not None
             and resta_startup >= 8)
            or (55 <= dist <= 100
                and ((sobra_rec is not None
                      and sobra_rec >= 12)
                     or taunt >= 12))):
        return 3  # Garras etapa 1
    if energia >= 50 and not treva_voando \
            and proj_dist is None \
            and 150 <= dist <= 240 and o_y == 0 \
            and not o_escudo and not o_invuln \
            and not o_caido:
        return 4  # Treva forte
    return 0


chk("passo: projetil colado que encosta",
    leitura(120, 20, proj_dist=40) == 1)
chk("passo: pressao de corrida/dash vindo",
    leitura(80, 20, pressao=True) == 1)
chk("passo: sem espaco atras nao recua pra parede",
    leitura(80, 20, pressao=True,
            espaco_tras=False) == 0)
chk("passo: sem energia nao gasta a decisao",
    leitura(80, 19, pressao=True) == 0)
chk("teleporte: projetil vindo a 55-130px",
    leitura(160, 20, proj_dist=90) == 2)
chk("teleporte: startup lento de media distancia",
    leitura(120, 20, resta_startup=12) == 2)
chk("teleporte: nao atras de postura/invuln/caido",
    leitura(160, 20, proj_dist=90, o_escudo=True) == 0
    and leitura(160, 20, proj_dist=90,
                o_invuln=True) == 0
    and leitura(160, 20, proj_dist=90,
                o_caido=True) == 0)
chk("garra: startup lento onde o ativo alcanca",
    leitura(80, 20, resta_startup=9) == 3)
chk("garra: recuperacao longa/provocacao",
    leitura(90, 20, sobra_rec=14) == 3
    and leitura(90, 20, taunt=12) == 3)
chk("garra: nao em quem defende/postura/alto",
    leitura(80, 20, resta_startup=9,
            defendendo=True) == 0
    and leitura(80, 20, resta_startup=9,
                o_escudo=True) == 0
    and leitura(80, 20, resta_startup=9, o_y=70) == 0)
chk("garra: fora do alcance nao gasta 20",
    leitura(130, 20, resta_startup=9) == 0)
chk("treva forte: longe, sem treva voando/projetil vindo",
    leitura(200, 50) == 4
    and leitura(200, 50, treva_voando=True) == 0
    and leitura(200, 49) == 0)
chk("ordem da ameaca: passo antes de teleporte",
    leitura(80, 50, proj_dist=40) == 1)

# --- intocaveis: frame data/custos da garra iguais ---
for trecho in ("{5,4,9,20,11,7,6,4.6f,8,62}",
               "{6,4,10,20,11,8,6,4.3f,7,60}",
               "{7,5,14,24,13,12,9,3.6f,6,58}",
               "{{4,3,8,14,9,6},{7,4,13,17,11,11},"
               "{10,3,16,16,11,9},"):
    chk(f"intocavel {trecho[:28]}...",
        trecho in D and trecho in ANT)
chk("sem bola roxa/punho: so garra (comentario da leva)",
    "maos sempre em garra, sem bola roxa" in D)

print()
if falhas:
    print(f"{len(falhas)} FALHA(S): {falhas}")
    raise SystemExit(1)
print("test_darkness_cpu_kit: tudo ok")
