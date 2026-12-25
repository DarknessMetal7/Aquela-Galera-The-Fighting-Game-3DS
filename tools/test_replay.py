#!/usr/bin/env python3
"""Teste focado 0.63.0 REPLAY DA ULTIMA LUTA: harness C
extraido da fonte (cabecalho/checksum/validacao +
montarSnapshot real medindo 193 bytes), teto de
memoria, gravacao/playback/menu na fonte, gfx.zip e
README. Corrompido tem que ser recusado sem crash."""
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
src = (BASE / "source/main.c").read_text()
readme = (BASE / "README.md").read_text()
rsf = (BASE / "RealFighters3DS.rsf").read_text()


def extrai(inicio, fim):
    i = src.index(inicio)
    j = src.index(fim, i)
    return src[i:j]


# ---- constantes e teto provado ----
def define_int(nome):
    m = re.search(rf"#define {nome} (\d+)", src)
    assert m, nome
    return int(m.group(1))


snap_tam = define_int("SNAP_TAM")
max_quadros = define_int("REPLAY_MAX_QUADROS")
cab_tam = define_int("REPLAY_CAB_TAM")
quadro_tam = snap_tam + 6
assert snap_tam == 201, snap_tam  # 0.64 +3, 0.75 esquiva +5
assert max_quadros == 18000  # 5 min a 60fps
assert cab_tam == 64
teto = max_quadros * quadro_tam
assert teto == 3726000 and teto < 3_800_000, teto
assert "#define REPLAY_QUADRO_TAM (SNAP_TAM+6)" in src
assert define_int("REPLAY_PRIM_TETO") == 64
print(f"teto replay: {max_quadros} quadros x {quadro_tam}B "
      f"= {teto} bytes (malloc com fallback)")

# ---- harness C: formato real extraido da fonte ----
fmt = extrai("static unsigned replayFnv",
             "static int replayAlocarCap")
snap = extrai("static u8 snapBuf[256];",
              "void pvpEnviarSnapshot(void){")
# montarSnapshot le estes globais; stubs com os mesmos nomes
campos_lut = sorted(set(re.findall(r"l->(\w+)", snap)) |
                    set(re.findall(r"lut\[\d\]\.(\w+)", snap)))
assert "quem" in campos_lut and "superGolpe" in campos_lut
struct_lut = "typedef struct { int " + ",".join(campos_lut) + \
    "; } Lutador;\nstatic Lutador lut[2];\n"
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
""" + struct_lut + r"""
typedef struct { int ativo,x,y,vx,dono; } Projetil;
static Projetil proj[2];
static int fase=1,faseTimer=10,tempoRound=3600,roundAtual=1;
static int vencedorRound=-1,cenarioAtual=1,pausado=0;
static int comboHits=0,comboTimer=0,comboDono=0;
static int primeiroGolpeTimer=0,primeiroGolpeDono=0;
static int primeiroGolpeFeito=0; /* 0.64.0 */
static int esquivaTimerAviso=0,esquivaDono=0; /* 0.75.0 */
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
#define CONFERE(cond) do{ if(!(cond)){ \
  printf("FALHOU linha %d: %s\n",__LINE__,#cond); \
  falhas++; } }while(0)
int main(void){
 /* snapshot real mede SNAP_TAM */
 u8 quadro[REPLAY_QUADRO_TAM];
 memset(lut,0,sizeof(lut)); memset(proj,0,sizeof(proj));
 lut[0].quem=0; lut[1].quem=5; lut[0].hp=100; lut[1].hp=90;
 CONFERE(montarSnapshot(quadro)==SNAP_TAM);
 /* cabecalho valido + checksum */
 static u8 quadros[3*REPLAY_QUADRO_TAM];
 for(int i=0;i<(int)sizeof(quadros);i++)quadros[i]=(u8)i;
 u8 hdr[REPLAY_CAB_TAM];
 replayMontarCabecalho(hdr,MODO_ARCADE,1,1,60,1,2,5,
  0,5,0,3,7,1,1766000000u);
 replayPor32(hdr+24,replayChecksum(hdr,quadros,3,REPLAY_QUADRO_TAM));
 int n=0,qt=0; long tam=REPLAY_CAB_TAM+3L*REPLAY_QUADRO_TAM;
 CONFERE(replayValidarCabecalho(hdr,tam,&n,&qt)&&n==3);
 CONFERE(replayLer32(hdr+24)==
  replayChecksum(hdr,quadros,3,REPLAY_QUADRO_TAM));
 /* corrompidos: todos recusados */
 u8 mau[REPLAY_CAB_TAM];
 memcpy(mau,hdr,sizeof(mau)); mau[0]='X';
 CONFERE(!replayValidarCabecalho(mau,tam,&n,&qt));
 memcpy(mau,hdr,sizeof(mau)); mau[4]=3; /* versao futura */
 CONFERE(!replayValidarCabecalho(mau,tam,&n,&qt));
 memcpy(mau,hdr,sizeof(mau)); mau[5]=MODO_TREINO;
 CONFERE(!replayValidarCabecalho(mau,tam,&n,&qt));
 memcpy(mau,hdr,sizeof(mau)); mau[6]=4; /* formato */
 CONFERE(!replayValidarCabecalho(mau,tam,&n,&qt));
 memcpy(mau,hdr,sizeof(mau)); mau[7]=9; /* cenario */
 CONFERE(!replayValidarCabecalho(mau,tam,&n,&qt));
 memcpy(mau,hdr,sizeof(mau)); mau[8]=45; /* tempo */
 CONFERE(!replayValidarCabecalho(mau,tam,&n,&qt));
 memcpy(mau,hdr,sizeof(mau)); mau[12]=12; /* lider fora */
 CONFERE(!replayValidarCabecalho(mau,tam,&n,&qt));
 memcpy(mau,hdr,sizeof(mau)); mau[20]=1; /* quadro tam */
 CONFERE(!replayValidarCabecalho(mau,tam,&n,&qt));
 memcpy(mau,hdr,sizeof(mau));
 replayPor32(mau+16,0); /* zero quadros */
 CONFERE(!replayValidarCabecalho(mau,tam,&n,&qt));
 replayPor32(mau+16,REPLAY_MAX_QUADROS+1);
 CONFERE(!replayValidarCabecalho(mau,
  REPLAY_CAB_TAM+(long)(REPLAY_MAX_QUADROS+1)*
  REPLAY_QUADRO_TAM,&n,&qt));
 CONFERE(!replayValidarCabecalho(hdr,tam-1,&n,&qt));
 CONFERE(!replayValidarCabecalho(hdr,tam+1,&n,&qt));
 /* checksum pega quadro adulterado */
 quadros[100]^=0xFF;
 CONFERE(replayLer32(hdr+24)!=
  replayChecksum(hdr,quadros,3,REPLAY_QUADRO_TAM));
 quadros[100]^=0xFF;
 /* teto exato valida */
 replayMontarCabecalho(hdr,MODO_PVP,3,2,99,2,0,3,
  6,0,1,REPLAY_MAX_QUADROS,9,0,0);
 CONFERE(replayValidarCabecalho(hdr,
  REPLAY_CAB_TAM+(long)REPLAY_MAX_QUADROS*
  REPLAY_QUADRO_TAM,&n,&qt)&&n==REPLAY_MAX_QUADROS);
 if(falhas){printf("%d falhas\n",falhas);return 1;}
 printf("harness replay: OK\n"); return 0;}
"""
with tempfile.TemporaryDirectory() as td:
    c = Path(td) / "h.c"
    exe = Path(td) / "h"
    c.write_text(harness)
    subprocess.run(["gcc", "-std=gnu11", "-Wall", "-Wextra",
                    "-o", str(exe), str(c)], check=True)
    saida = subprocess.run([str(exe)], check=True,
                           capture_output=True, text=True)
    print(saida.stdout.strip())

# ---- fonte: gravacao, arquivo, playback, menu ----
for trecho in [
    '#define VERSAO_JOGO "0.162.0"',
    '#define REPLAY_ARQ "sdmc:/real-fighters-replay.bin"',
    '#define REPLAY_TMP "sdmc:/real-fighters-replay.tmp"',
    '#define REPLAY_BAK "sdmc:/real-fighters-replay.bak"',
    # snapshot extraido, PvP intacto
    "static int montarSnapshot(u8*dst){",
    "int n=montarSnapshot(snapBuf);",
    "pvpEnviar(PKT_SNAPSHOT,snapBuf,n);",
    "if(montarSnapshot(dst)!=SNAP_TAM){",
    # quem grava / quem nao grava
    "if(replayAtivo||attractAtivo||pausado||",
    "if(modo==MODO_TREINO)return;",
    "if(modo==MODO_PVP&&!pvpHost)return;",
    "replaySemMemoria=1;return;",
    "else replayTruncado=1; /* teto: corta e marca */",
    "if(fase==FASE_FIM_LUTA){\n  replaySalvarArquivo();",
    "replayGravarPasso(); /* 0.63.0 host grava a luta */",
    "replayGravarPasso();} /* 0.63.0 grava Arcade/VS CPU */",
    # atomico + fallback .bak + checksum na carga
    "remove(REPLAY_BAK);",
    "int tinhaBak=temArq&&rename(destino,REPLAY_BAK)==0;",
    "if(tinhaBak)rename(REPLAY_BAK,destino);",
    "replayVarrerBiblioteca(1);",
    "replayDescartarCorrompido(escolhida.caminho);",
    "replayLerInfo(); /* 0.76.0 biblioteca no SD",
    # menu 9 itens (0.71.0 sobrevivencia)
    'const char*itens[9]={"ARCADE","VS","SOBREVIVÊNCIA",',
    "menuSel=(menuSel+8)%9",
    "menuSel=(menuSel+1)%9",
    '"jogue uma luta primeiro"',
    "replayConfirmandoApagar=0;tela=TELA_REPLAYS;",
    # playback: pausa/busca/velocidade/sair restaurando
    "else if(replayAtivo)atualizarReplay(down);",
    "if(down&KEY_LEFT)replayBuscar(-300); /* -5s */",
    "if(down&KEY_RIGHT)replayBuscar(300); /* +5s */",
    "replayVelIdx==0", "passos=2; /* 2x */",
    '"FIM DO REPLAY%s · A rever · B volta"',
    '"REPLAY PAUSADO"',
    "modo=replayModoSalvo;optTempo=replayTempoSalvo;",
    "pausado=0;mostrandoComandos=0;",
    "int somAntes=optSom;optSom=0;audioTick();",
    "if(!attractAtivo&&!replayAtivo){ /* botoes do fim */",
    '"REPLAY - START pausa - setas 5s - L/R vel. - B volta"',
]:
    assert trecho in src, trecho

# busca com clamp (espelho da formula da fonte)
def buscar(idx, delta, total):
    return max(0, min(total - 1, idx + delta))


assert buscar(100, -300, 5400) == 0
assert buscar(5300, 300, 5400) == 5399
assert buscar(1000, 300, 5400) == 1300

# ---- invariantes do projeto ----
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    assert len(z.namelist()) == 1343
    assert z.testzip() is None
assert "SystemMode: 64MB" in rsf
assert "0.63.0" in readme and "REPLAY" in readme
for n in (254, 255, 256):
    assert list((BASE / "renders").glob(f"{n}-*.png")), n
print("versao 0.63.0, gfx.zip 1343 integro, SystemMode 64MB")
print("test_replay: OK")
