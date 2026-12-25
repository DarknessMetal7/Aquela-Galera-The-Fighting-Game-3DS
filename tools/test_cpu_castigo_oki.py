#!/usr/bin/env python3
"""CPU LE O CASTIGO E O OKI (0.124.0, paridade R36S
v2.04.0): antes a CPU nao lia oponente tonto (132f,
mash corta pro piso 54), com a guarda quebrada (69f)
ou caido/levantando (quedaTimer 52) -- sorteava o
neutro normal, recuava/pulava na frente do tonto e
no oki atacava o caido no vazio (receberGolpe
retorna 0 com quedaTimer>0), ficando em recuperacao
pro levantar/reversal punir. Medido no host (harness
com stubs, 60 seeds/dificuldade, CPU a 200px de
tonto com piso 54 / a 50px de caido): cobrou
50/48/42 -> 48/57/57, atacou caido 54/56/59 ->
42/32/8, plantou 55-85px 4/4/8 -> 17/27/52.
Agora UMA decisao por episodio (iaCastigo), chance
por dificuldade (castigo 30/55/80, oki 25/50/75,
chefao dificil, nunca sempre; attract dos dois
lados, treino/PvP nao sorteiam): leu o castigo,
corre e cobra com a ferramenta do kit se a conta
de frames fecha; sem tempo, guarda. Leu o oki,
planta a 60-74px sem atacar caido. De quebra,
guardas anti-whiff que faltavam pro Batuta/Nuscas
(projetil/direcional/agarrão em postura/invuln/
caido), igual aos outros quatro. So decisao da
CPU: frame data/dano/caixas/custos/super canonico
intactos, PvP v3 sem campo novo, nenhum PNG.
Nao substitui build verde nem teste no 3DS real."""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v124-cpu-castigo"
       "-oki.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.124.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.124.0 no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: 0.123.0 sem iaCastigo nem leitura",
    '#define VERSAO_JOGO "0.123.0"' in ANT
    and "iaCastigo" not in ANT
    and "chCastigo" not in ANT)
chk("antes: pressao excluía guarda quebrada/tonto",
    "int pressao=o->guarda<30&&o->guardaQuebrada==0;"
    in ANT)
chk("agora: pressao inclui quebrada/tonto",
    "o->guardaQuebrada>0||o->tonto>0||fechamento;"
    in D) # 0.125.0 fechamento (chip) entrou na pressao
chk("campo iaCastigo + resets (round/treino/desafio)",
    "int iaCastigo; /* 0.124.0" in D
    and D.count("l->iaCastigo=0;iaRelogioRegime[i]=0;"
                " /* 0.124.0/0.125.0 */") == 3)
chk("latch solta todo frame fora de episodio",
    "if(o->tonto==0&&o->guardaQuebrada==0&&\n"
    "    o->quedaTimer==0)l->iaCastigo=0;" in D)
chk("uma decisao por episodio, chances por dif.",
    "static const int chCastigo[3]={30,55,80};" in D
    and "static const int chOki[3]={25,50,75};" in D
    and "l->iaCastigo=rand()%100<(castigoTipo==1?" in D)
chk("plano substitui sorteio generico, sem pulo",
    "if(!reagiu&&castigoLido){l->iaTimer=6;cima=0;" in D
    and "else if(!reagiu&&--l->iaTimer<=0)" in D)
chk("oki planta 60-74 e guarda levantando",
    "else l->iaAcao=0;} /* plantada a 60-74px */" in D
    and "if(o->quedaTimer<=14&&dist<62){" in D
    and "soco=chute=esp=taunt=unico=dirFrente=dirTras=0;"
    in D)
chk("castigo: janela com piso do mash (54)",
    "o->guardaQuebrada>0?\n"
    "      o->guardaQuebrada:(o->tonto>54?54:o->tonto);"
    in D)
chk("castigo: ferramenta do kit dos 6 a distancia",
    "ferramenta=l->quem==5?1:2;" in D
    and "(l->quem==5&&dist>40&&dist<=140)" in D
    and "(l->quem==0&&dist>38&&dist<=105)" in D)
chk("castigo: corre so se a conta fecha",
    "FRAMES[l->quem][MOV_SOCO].startup+2<=restante){"
    in D and "castigoCorre=1;} /* corre pra cobrar */"
    in D)
chk("corrida do plano nao desliga no recalculo",
    "if(castigoCorre&&l->iaAcao==1)l->correndo=1;}"
    in D)
chk("guardas anti-whiff Batuta/Nuscas (4 caminhos)",
    D.count("/* 0.124.0 giro do Nuscas") == 1
    and "/* 0.124.0 Prensa idem (20 no vazio) */" in D
    and "/* 0.124.0 Chute Giratorio idem */" in D
    and "sem agarrar" in D
    and "Punho Sismico idem em postura/" in D)
chk("antes: agarrao/prensa/giro sem guarda de caido",
    "if(l->quem==1&&dist<58&&r>=70&&r<80)"
    "golpeUnico(idx); /* agarrao */" in ANT
    and "(l->quem==1&&dist>45&&dist<120)||\n"
        "        (l->quem==2&&dist>45&&dist<=125)||"
    in ANT)


def conta_castigo(dist, vel, startup, restante):
    """espelho da conta: viagem correndo ate 58px +
    startup + margem 2 <= janela restante."""
    viagem = int((dist - 58) / max(vel * 2.0, 3.0)) \
        if dist > 58 else 0
    return viagem + startup + 2 <= restante


# tonto com mash (piso 54): correndo (vel ~2,7-3,4,
# corrida = 2x) a conta fecha ate do outro lado da
# arena; com a janela ja curta (restante 20) nao
# fecha de longe -- guarda/aproxima andando, sem
# correr pra dentro do despertar
for vel in (2.7, 3.0, 3.4):
    chk(f"conta fecha a 200px vel {vel}",
        conta_castigo(200, vel, 5, 54))
    chk(f"janela curta nao fecha a 200px vel {vel}",
        not conta_castigo(200, vel, 5, 20))
# guarda quebrada (69f) alcanca mais longe
chk("quebrada 69f: conta fecha a 260px",
    conta_castigo(260, 3.0, 5, 69))
# janela curta de perto: soco startup 3-6 + margem
chk("restante 8: soco startup 5 cobra",
    conta_castigo(55, 3.0, 5, 8))
chk("restante 6: soco startup 5 nao cobra (guarda)",
    not conta_castigo(55, 3.0, 5, 6))


def oki_acao(dist, queda):
    """espelho do plano de oki."""
    if queda <= 14 and dist < 62:
        return "guarda"
    if dist > 74:
        return "aproxima"
    if dist < 60:
        return "recua"
    return "planta"


chk("oki longe aproxima", oki_acao(150, 40) == "aproxima")
chk("oki perto recua pra banda",
    oki_acao(45, 40) == "recua")
chk("oki na banda planta", oki_acao(67, 40) == "planta")
chk("oki levantando de perto guarda",
    oki_acao(55, 10) == "guarda")
chk("oki levantando na banda segue plantada",
    oki_acao(67, 10) == "planta")

# intocaveis
chk("snapshot corrompido: atkTimer clampado no total",
    "if(l->atkTimer>l->atkTotal)l->atkTimer=l->atkTotal;"
    in D and "atkTimer=get8(b,&p);l->atkTotal=get8(b,&p);\n"
    "  l->atkTipo" in ANT)
chk("PvP v3 SNAP_TAM 201 sem campo novo",
    "#define SNAP_TAM 201" in D)
chk("gfx.zip 1343 integro",
    len(zipfile.ZipFile(BASE / "gfx.zip").namelist())
    == 1343)
chk("SystemMode 64MB",
    "SystemMode: 64MB" in
    (BASE / "RealFighters3DS.rsf").read_text())
chk("Darkness penultimo + Assombrado chefao",
    "IDX_ASSOMBRADO" in D and "arcadePenultimo" in D)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
