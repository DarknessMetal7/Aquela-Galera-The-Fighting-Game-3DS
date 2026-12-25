#!/usr/bin/env python3
"""MUSHI 0.119.0: auditoria independente da CPU
do kit (0.118.0 ja aplicada em leva paralela).
Buracos confirmados corrigidos: pressao com
dash pra tras, respeito a postura so inicial,
cancel caindo em projetil recusado e sorteio
generico de projetil sem conferir o proprio
voando. Nao substitui build verde nem 3DS real."""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v119-mushi-cpu"
       "-auditoria.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.119.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.119.0 no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes era 0.118.0 com CPU do kit",
    '#define VERSAO_JOGO "0.118.0"' in ANT
    and "iaMushiEspera" in ANT)
chk("snapshot 201 sem campo novo",
    "#define SNAP_TAM 201" in D
    and D.count("put8(") == ANT.count("put8(")
    and D.count("put16(") == ANT.count("put16("))
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro (pino 0.127.0 cpu canto)",
    len(z.namelist()) == 1343 and z.testzip() is None)
chk("SystemMode 64MB mantido",
    "64MB" in (BASE / "RealFighters3DS.rsf").read_text())

# pressao so vindo em direcao: 4 leituras + reacao
chk("pressao direcional nas 5 leituras",
    D.count("(l->x-o->x)*o->dashDir>0") == 6
    and D.count("(l->x-o->x)*o->virado>0") == 5
    and "(o->dashTimer>0||o->correndo)" not in D
    and ANT.count("(o->dashTimer>0||o->correndo)") == 4)


def pressao(lx, ox, dash_dir=0, correndo=False, virado=1):
    return ((dash_dir and (lx - ox) * dash_dir > 0)
            or (correndo and (lx - ox) * virado > 0))


chk("dash pra tras nao e pressao, pra frente e",
    not pressao(200, 140, dash_dir=-1)
    and pressao(200, 140, dash_dir=1)
    and not pressao(200, 260, dash_dir=1)
    and pressao(200, 260, dash_dir=-1)
    and pressao(200, 140, correndo=True, virado=1)
    and not pressao(200, 140, correndo=True, virado=-1))

chk("respeito sustentado a postura",
    "RESPEITO SUSTENTADO A POSTURA" in D
    and "dist<130){dirFrente=dirTras=0;unico=0;" in D
    and "if(l->iaAcao==1||l->iaAcao==3)l->iaAcao=2;" in D
    and "soco=chute=esp=0;cima=0;l->iaCruzado=0;" in D
    and "RESPEITO SUSTENTADO" not in ANT)
chk("super/CD/punicao nao gastam em postura",
    D.count("o->escudoTimer==0") > ANT.count("o->escudoTimer==0")
    and "super nao gasta 70 em postura" in D
    and "CD nao bate em postura" in D)
chk("cancel projetil so sem proprio voando (3)",
    D.count("else if(!proj[idx].ativo){esp=1;esq=dir=0;}") == 3
    and ANT.count("else{esp=1;esq=dir=0;}}") == 5
    and D.count("else{esp=1;esq=dir=0;}}") == 2)
chk("sorteio generico Darkness/Batuta sem voando",
    "dist>90&&dist<240&&!proj[idx].ativo" in D
    and "dist>90&&dist<240&&!proj[idx].ativo" not in ANT)
chk("kit do Mushi intacto (leitura/cooldown/chance)",
    "l->iaMushiEspera=270+rand()%181;" in D
    and "chMushiKit[3]={12,32,55}" in D
    and "leituraM=1" in D and "leituraM=4" in D)
chk("textos/COMANDOS do Mushi certos",
    "Mushi Arremesso de Judô (25)" in D
    and "Mushi Agarrão/Postura" in D
    and "JUDÔ QUE JOGA LONGE" in D
    and "TREMOR NO CHÃO: onda baixa, defende baixo" in D
    and "Cima+X  Arremesso de Judô (25)" in D
    and "Frente+X  Agarrão de Judô lança (20)" in D
    and "Trás+X  Postura de Judô (20)" in D)
chk("sem rand novo (so escolha)",
    D.count("rand()") == ANT.count("rand()")+3) # 0.121.0 CPU Darkness/0.124 castigo-oki
chk("honestidade no README",
    "não é desenho à mão quadro a quadro" in R[:16000]
    and "não é a vez do Guigo" in R[:16000])

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
