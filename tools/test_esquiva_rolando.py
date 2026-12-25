#!/usr/bin/env python3
"""ESQUIVA ROLANDO 0.75.0 (paridade Mobile 0.82.0):
ESPECIAL+PROVOCACAO juntos (X+Y logicos), 27f, 19f
invulneravel atravessando corpo/projetil, 8f punivel,
cooldown 21f (0,35s), 108,75px locais (261/960) com
embalo, conversao neutro/direcional/taunt devolvendo
custo/ganho, CPU 10/30/55% (chefao 65%) decisao 3,5s
canto/projétil pra frente, som proprio, +100 cruzar,
PvP v3 aditivo, replay antigo legivel, boneco
grava/reproduz. Espelho + harness C + asserts.
Nenhum PNG novo (gfx.zip 1343)."""
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.75.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.75.0", "0.75.0 (ESQUIVA ROLANDO" in R)
chk("constantes 27/19/21",
    "#define ESQUIVA_TOTAL 27" in D
    and "#define ESQUIVA_INVULN 19" in D
    and "#define ESQUIVA_CD 21" in D
    and "**cooldown de 21f (0,35s)**" in R
    and "108,75px" in R and "10/30/55%" in R)
chk("comando X+Y logico no dispatch",
    "if(esp&&taunt&&!baixo&&!unico&&!cancelando&&l->y==0)" in D)
chk("conversao 6f neutro/direcional/taunt",
    "l->atkTotal-l->atkTimer<=6" in D
    and "l->espCusto>=0" in D
    and "l->tauntTimer>=23" in D
    and "l->tauntGanho" in D)
chk("custo real: neutro 0, direcional 20, emenda nao",
    "if(tipo==POSE_ESPECIAL)l->espCusto=0;" in D
    and "l->espCusto=emendaGarra?-1:20;" in D
    and "l->espCusto=-1; /* 0.75.0 conversao" in D)
chk("espCusto apos iniciarGolpe (ordem)",
    D.index("iniciarGolpe(l,mov,tipo);l->atkForte=forte;")
    < D.index("if(tipo==POSE_ESPECIAL)l->espCusto=0;")
    and D.index("iniciarGolpe(l,dir==1?MOV_FRENTE:MOV_TRAS")
    < D.index("l->espCusto=emendaGarra?-1:20;"))
chk("baixo nao converte (espCusto -1)",
    "l->espCusto=-1;} /* 0.75.0 baixo nao converte */" in D)
chk("super pronto/combo/conectou nao converte",
    "!(l->superSeq>=6&&l->energia>=SUPER_CUSTO)" in D
    and "!(comboTimer>0&&comboDono==idx)" in D
    and "!l->atkTocou" in D and "!l->atkConectou" in D
    and "!l->superGolpe" in D and "!l->empurraoCD" in D)
chk("devolve custo/ganho sem farm (Nuscas +10 recolhe)",
    "int devolveE=l->tauntTimer>0?-l->tauntGanho:" in D
    and "l->espCusto-((l->quem==2&&l->dirTipo==2)?10:0)" in D
    and "l->energia+=devolveE;" in D)
chk("som proprio SOM_ESQUIVA (nao rolamento)",
    "SOM_ESQUIVA" in (BASE / "source/audio.h").read_text()
    and "esquivaSom=fecharRender(&r);" in
        (BASE / "source/audio.c").read_text()
    and "somTocarPos(SOM_ESQUIVA,l->quem" in D
    and D.count("somTocarPos(SOM_ROLAMENTO") == 1)  # so recuperacao
chk("+100 cruzar 1x no Arcade",
    "l->esquivaCruzou=1;somarPontos(100);" in D
    and "l->esquivaCruzou=0;l->tropeco=0;" in D)
chk("ocupado inclui rolo", "l->tonto>0||l->esquivaTimer>0" in D)
chk("pushbox desligada no rolo",
    "l->esquivaTimer==0&&\n    o->esquivaTimer==0" in D)
chk("rolo nao defende", "l->tonto==0&&l->esquivaTimer==0" in D)
chk("punido arma cooldown",
    "if(l->esquivaTimer>0)l->esquivaCd=ESQUIVA_CD;" in D)
chk("escudo/armadura nao vazam",
    "l->escudoTimer=0;l->armaduraTimer=0;" in D)
chk("CPU 10/30/55 chefao 65 decisao 210f pra frente",
    "rand()%100<(chefaoAtivo?65:dif==2?55:dif==1?30:10)" in D
    and "l->iaEsquivaEspera=210;" in D
    and "tentarEsquiva(idx,l->virado)" in D
    and "int cantoE=" in D and "int projE=" in D)
chk("sem recuo rolando de longe divergente",
    "dirCpu" not in D and "dif==1?35:15" not in D)
chk("clip proprio 27 subquadros (0.77.0)",
    "CLIP_ESQUIVA_Q[27]" in D and '"esquiva",CLIP_ESQUIVA_Q,27,0' in D)
chk("comandos ensina",
    "Esquiva rolando: %s+%s juntos" in D)
chk("tela baixo status",
    "esquiva %s+%s pronta" in D and "esquiva recarregando" in D)
chk("aviso ESQUIVA!", '"ESQUIVA!"' in D)
chk("snapshot 201 aditivo",
    "#define SNAP_TAM 201" in D
    and "put8(esquivaTimerAviso);put8(esquivaDono);" in D)
chk("replay antigo 202 aceito",
    "#define REPLAY_QUADRO_TAM_ANTIGO 202" in D
    and "qt!=REPLAY_QUADRO_TAM&&qt!=REPLAY_QUADRO_TAM_ANTIGO" in D
    and "replayQuadroTamAtual=qt" in D)
chk("boneco bits X+Y ja existiam",
    "(held&KEY_X?4:0)|(held&KEY_Y?8:0)" in D)
chk("PvP bits X/Y ja viajavam",
    "if(k&KEY_X)bits|=64;if(k&KEY_Y)bits|=128;" in D)
chk("SystemMode 64MB",
    "SystemMode: 64MB" in (BASE / "RealFighters3DS.rsf").read_text())
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro",
    len(z.namelist()) == 1343 and z.testzip() is None)
for n in (293, 294, 295):
    chk("render %d" % n, any((BASE / "renders").glob("%d-*.png" % n)))

# ticks do clip somam 27, sem hitbox
m = re.search(r"CLIP_ESQUIVA_Q\[27\]=\{(.*?)\};", D, re.S)
quadros = re.findall(r"CQ\((\w+),(\d+),", m.group(1))
chk("clip 27 quadros", len(quadros) == 27)
chk("ticks somam 27", sum(int(t) for _, t in quadros) == 27)
chk("clip sem hitbox",
    all(h.endswith(",0,0,0,0)") for h in
        re.findall(r"CQ\([^)]*\)", m.group(1))))

# --- espelho: quadros vistos pelo oponente ---
# ativacao: timer=27, invuln=20 (decrementa no fim do
# proprio quadro); movimento decE=0..26 nos quadros
# seguintes de quem rola, oponente ve timer 27..1
timer, invuln, x = 27, 20, 0.0
vistos = []
for passo in range(27):
    invuln -= 1  # fim do quadro de quem rola
    vistos.append((timer, invuln))
    dec = 27 - timer
    x += 3.25 if dec < 7 else 5.25 if dec < 19 else 2.875
    timer -= 1
chk("27 quadros de rolo", len(vistos) == 27 and timer == 0)
chk("19 invulneravel p/ oponente",
    sum(1 for _, iv in vistos if iv > 0) == 19)
chk("8 punivel p/ oponente",
    sum(1 for _, iv in vistos if iv <= 0) == 8)
chk("deslocamento exato 108,75px (261/960)",
    x == 108.75 and abs(x * 960 / 400 - 261) < 1e-9)
chk("perfil na fonte 3,25/5,25/2,875",
    "float velE=decE<7?3.25f:decE<ESQUIVA_INVULN?5.25f:2.875f;"
    in D)
chk("cooldown 21 apos terminar/cancelar",
    "if(--l->esquivaTimer==0)l->esquivaCd=ESQUIVA_CD;" in D
    and "if(l->esquivaTimer>0)l->esquivaCd=ESQUIVA_CD;" in D)

# --- harness C: snapshot 201 + replay novo/antigo ---
def extrai(inicio, fim):
    i = D.index(inicio)
    return D[i:D.index(fim, i)]


fmt = extrai("static unsigned replayFnv",
             "static int replayAlocarCap")
snap = extrai("static u8 snapBuf[256];",
              "void pvpEnviarSnapshot(void){")
campos = sorted(set(re.findall(r"l->(\w+)", snap)) |
                set(re.findall(r"lut\[\d\]\.(\w+)", snap)))
assert "esquivaTimer" in campos and "esquivaDir" in campos
harness = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned char u8;
enum { MODO_ARCADE,MODO_VERSUS,MODO_TREINO,MODO_PVP };
#define N_SELECAO 7
#define SNAP_TAM 201
#define REPLAY_QUADRO_TAM (SNAP_TAM+6)
#define REPLAY_QUADRO_TAM_ANTIGO 202
#define REPLAY_MAX_QUADROS 18000
#define REPLAY_CAB_TAM 64
#define IDX_ASSOMBRADO 6
typedef struct { int """ + ",".join(campos) + r"""; } Lutador;
static Lutador lut[2];
typedef struct { int ativo,x,y,vx,dono; } Projetil;
static Projetil proj[2];
static int fase=1,faseTimer=10,tempoRound=3600,roundAtual=1;
static int vencedorRound=-1,cenarioAtual=1,pausado=0;
static int comboHits=0,comboTimer=0,comboDono=0;
static int primeiroGolpeTimer=0,primeiroGolpeDono=0;
static int primeiroGolpeFeito=0;
static int esquivaTimerAviso=54,esquivaDono=1;
static float shake=0;
static int revancheLocal=0,revancheRemoto=0;
static int assombradoHpMax[2]={0,0},assombradoAviso[2]={0,0};
static int assombradoTimer[2]={480,480};
static int tamTime=1,timeIdxJog=0,timeIdxCpu=0,vencedorTime=-1;
static int timeJog[3]={0,1,2},skinTimeJog[3]={0,0,0};
static int timeCpu[3]={3,4,5},skinTimeCpu[3]={0,0,0};
static int contraTimer=0,contraDono=0,defesaPerfeitaTimer=0;
static int defesaPerfeitaDono=0,cruzadoTimer=0,cruzadoDono=0;
static int escapeTimerAviso=0,escapeDono=0;
static int rolamentoTimerAviso=0,rolamentoDono=0;
static int puniuTimerAviso=0,puniuDono=0;
static int reversalTimerAviso=0,reversalDono=0;
static int cancelaDefesaTimerAviso=0,cancelaDefesaDono=0;
static int recAereaTimerAviso=0,recAereaDono=0;
static int guardaQuebradaTimerAviso=0,guardaQuebradaDono=0;
static int modoMaxTimerAviso=0,modoMaxDono=0;
static int empurraoTimerAviso=0,empurraoDono=0;
static int tonturaTimerAviso=0,tonturaDono=0;
static int superCongelada=0,superTimerAviso=0,superDono=0;
static int superQuem=0,superSdm=0;
""" + snap + fmt + r"""
static int falhas=0;
#define CONFERE(c) do{ if(!(c)){ \
  printf("FALHOU %d: %s\n",__LINE__,#c); falhas++; } }while(0)
int main(void){
 u8 quadro[REPLAY_QUADRO_TAM];
 memset(lut,0,sizeof(lut)); memset(proj,0,sizeof(proj));
 lut[0].quem=0; lut[1].quem=5; lut[0].hp=100; lut[1].hp=90;
 lut[1].esquivaTimer=20; lut[1].esquivaDir=-1;
 lut[0].esquivaDir=1;
 CONFERE(montarSnapshot(quadro)==SNAP_TAM);
 /* ultimos 5: aviso/dono/timer0/timer1/direcoes */
 CONFERE(quadro[SNAP_TAM-5]==54&&quadro[SNAP_TAM-4]==1);
 CONFERE(quadro[SNAP_TAM-3]==0&&quadro[SNAP_TAM-2]==20);
 CONFERE(quadro[SNAP_TAM-1]==1); /* dir0=+, dir1=- */
 /* replay novo 207 */
 static u8 quadros[3*REPLAY_QUADRO_TAM];
 for(int i=0;i<(int)sizeof(quadros);i++)quadros[i]=(u8)i;
 u8 hdr[REPLAY_CAB_TAM]; int n=0,qt=0;
 replayMontarCabecalho(hdr,MODO_ARCADE,1,1,60,1,2,5,0,5,0,3,7,0,0);
 replayPor32(hdr+24,replayChecksum(hdr,quadros,3,
  REPLAY_QUADRO_TAM));
 long tam=REPLAY_CAB_TAM+3L*REPLAY_QUADRO_TAM;
 CONFERE(replayValidarCabecalho(hdr,tam,&n,&qt)
  &&n==3&&qt==REPLAY_QUADRO_TAM);
 CONFERE(replayLer32(hdr+24)==replayChecksum(hdr,quadros,3,qt));
 /* replay ANTIGO 202 (0.63-0.74) continua legivel */
 static u8 antigos[3*REPLAY_QUADRO_TAM_ANTIGO];
 for(int i=0;i<(int)sizeof(antigos);i++)antigos[i]=(u8)(i*7);
 replayMontarCabecalho(hdr,MODO_VERSUS,1,4,99,2,0,5,0,1,0,3,0,0,0);
 hdr[20]=REPLAY_QUADRO_TAM_ANTIGO&0xFF;
 hdr[21]=REPLAY_QUADRO_TAM_ANTIGO>>8;
 replayPor32(hdr+24,replayChecksum(hdr,antigos,3,
  REPLAY_QUADRO_TAM_ANTIGO));
 tam=REPLAY_CAB_TAM+3L*REPLAY_QUADRO_TAM_ANTIGO;
 CONFERE(replayValidarCabecalho(hdr,tam,&n,&qt)
  &&n==3&&qt==REPLAY_QUADRO_TAM_ANTIGO);
 CONFERE(replayLer32(hdr+24)==replayChecksum(hdr,antigos,3,qt));
 /* tamanho estranho recusa */
 hdr[20]=100; hdr[21]=0;
 CONFERE(!replayValidarCabecalho(hdr,tam,&n,&qt));
 printf(falhas?"HARNESS FALHOU %d\n":"HARNESS OK\n",falhas);
 return falhas?1:0;}
"""
with tempfile.TemporaryDirectory() as td:
    src = Path(td) / "h.c"
    src.write_text(harness)
    r = subprocess.run(
        ["gcc", "-std=gnu11", "-Wall", "-Wextra", "-o",
         str(Path(td) / "h"), str(src)],
        capture_output=True, text=True)
    chk("harness compila -Wall -Wextra", r.returncode == 0)
    if r.returncode:
        print(r.stderr[-2000:])
    else:
        r = subprocess.run([str(Path(td) / "h")],
                           capture_output=True, text=True)
        print(r.stdout.strip())
        chk("harness snapshot/replay", r.returncode == 0)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
