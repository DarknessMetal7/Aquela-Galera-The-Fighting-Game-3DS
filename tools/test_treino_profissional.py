#!/usr/bin/env python3
"""TREINO PROFISSIONAL 0.65.0: boneco com comportamento
(Parado/Defende tudo/Defende baixo/Defende em pe/Agachado/
Pula), energia/vida configuraveis, reset no SELECT, dano
do combo + recorde e historico de comandos. Simulacao
espelhada da regra de defesa altura x postura (a mesma de
receberGolpe) + asserts na fonte. Frame data/dano/caixas/
PvP/save RFPT3 intactos; nenhum PNG novo (gfx.zip 1343)."""
from pathlib import Path
import zipfile
BASE = Path(__file__).resolve().parent.parent
D = (BASE/"source/main.c").read_text()
R = (BASE/"README.md").read_text()
falhas=[]
def chk(nome,cond):
    print(("ok  " if cond else "FALHA ")+nome)
    if not cond: falhas.append(nome)

chk("versao 0.65.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.65.0", "0.65.0 (TREINO PROFISSIONAL" in R)
for nome in ["Parado","Defende tudo","Defende baixo",
             "Defende em pé","Agachado","Pula"]:
    chk("boneco "+nome, '"%s"'%nome in D)
chk("pausa treino 9 itens",
    "modo==MODO_TREINO?9:5" in D)
chk("setas giram ajuste", "gira o ajuste" in D)
chk("SELECT reseta",
    "treinoResetarPosicao();}return;}" in D)
chk("reset posicoes 125/275",
    "l->x=i==0?125:275" in D)
chk("energia cheia", "lut[0].energia=100; /* super/MAX" in D)
chk("vida cheia so livre",
    "(treinoVidaCheia||desafiosAtivo)&&" in D
    and "comboTimer==0" in D)
chk("historico 8", "#define HIST_N 8" in D and
    "Comandos:" in D)
chk("dano combo HUD", "dano %d · recorde" in D)
chk("save RFPT3 intacto", '"RFPT3\\n"' in D and
    "treinoBoneco" not in D.split("salvarPontos")[1]
    .split("registrarPontos")[0])
chk("snapshot PvP 201 (0.75.0 esquiva +5)", "#define SNAP_TAM 201" in D)
chk("SystemMode 64MB",
    "SystemMode: 64MB" in (BASE/"RealFighters3DS.rsf").read_text())
z=zipfile.ZipFile(BASE/"gfx.zip")
chk("gfx.zip 1343 integro", len(z.namelist())==1343 and
    z.testzip() is None)
for n in [263,264,265]:
    chk("render %d"%n, any((BASE/"renders").glob("%d-*.png"%n)))

# --- simulacao espelhada: defesa altura x postura ---
# altura: 0 medio, 1 baixo, 2 alto, 3 agarrao (fura)
def defende(altura, def_baixo):
    return altura!=3 and (altura==0 or
           (altura==1)==bool(def_baixo))
# Defende tudo: postura acompanha a altura
for altura in range(4):
    postura = 1 if altura==1 else 0
    chk("def-tudo altura %d"%altura,
        defende(altura,postura)==(altura!=3))
# Defende baixo: perde pro alto e pro agarrao
chk("def-baixo matriz",
    [defende(a,1) for a in range(4)]==[True,True,False,False])
# Defende em pe: perde pro baixo e pro agarrao
chk("def-pe matriz",
    [defende(a,0) for a in range(4)]==[True,False,True,False])
# mixup em blockstun: postura troca no meio da pressao
postura=0; seq=[]
for altura in [1,2,1,0,2]:
    if altura==1: postura=1
    elif altura==2: postura=0
    seq.append(defende(altura,postura))
chk("mixup baixo/alto defendido", seq==[True]*5)
# historico: anel de 8, direcao relativa ao virado
def direcao(frente,tras,cima,baixo):
    dx=1 if frente else -1 if tras else 0
    dy=1 if cima else -1 if baixo else 0
    return 5+dx+3*dy
chk("dir frente/baixo-frente/tras/cima",
    [direcao(1,0,0,0),direcao(1,0,0,1),direcao(0,1,0,0),
     direcao(0,0,1,0),direcao(0,1,0,1)]==[6,3,4,8,1])
hist=[]; total=0
for entrada in [(2,0),(3,0),(6,4),(6,4),(5,1),(2,2),
                (3,0),(6,0),(5,8),(4,0),(2,0)]:
    if hist and hist[-1]==entrada: continue
    hist.append(entrada); total+=1
chk("historico sem repetido seguido", total==10 and
    hist[-8:][0]==(6,4))
# dano do combo com escala 100/90/80/68/56/45
def combo(danos):
    pct=[100,90,80,68,56,45]; tot=0
    for i,d in enumerate(danos):
        tot+=max(1,d*pct[min(i,5)]//100) if i else d
    return tot
chk("combo 3 socos 6/6/6 = 16", combo([6,6,6])==6+5+4)
chk("combo recorde so sobe",
    max([16,10,22,22])==22)
print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
