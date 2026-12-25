#!/usr/bin/env python3
"""Teste 0.76.0 BIBLIOTECA DE REPLAYS (paridade Mobile
0.83.0): harness C extraido da fonte com arquivos de
verdade em pasta temporaria (migracao do arquivo antigo
de quadro 202, 12 espacos, poda da mais antiga nao
fixada, fixada sobrevive, 12 fixadas = entrada extra
que migra quando libera, corrompido fora da lista),
teto de MB provado, asserts na fonte e intocaveis.
Os caminhos sdmc:/ viram a pasta temporaria no harness
(a logica extraida e a da fonte, so o prefixo muda)."""
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
src = (BASE / "source/main.c").read_text()
readme = (BASE / "README.md").read_text()
rsf = (BASE / "RealFighters3DS.rsf").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


def extrai(inicio, fim):
    i = src.index(inicio)
    return src[i:src.index(fim, i)]


def define_int(nome):
    m = re.search(rf"#define {nome} (\d+)", src)
    assert m, nome
    return int(m.group(1))


# ---- teto provado antes de qualquer PNG/arquivo novo ----
espacos = define_int("REPLAY_ESPACOS")
por_pagina = define_int("REPLAY_POR_PAGINA")
max_q = define_int("REPLAY_MAX_QUADROS")
cab = define_int("REPLAY_CAB_TAM")
quadro = define_int("SNAP_TAM") + 6
teto = espacos * (cab + max_q * quadro)
chk("12 espacos, 6 por pagina", espacos == 12 and por_pagina == 6)
chk(f"teto biblioteca {teto}B < 64MB do Mobile",
    teto == 44712768 and teto < 64 * 1024 * 1024)
chk("teto primitivas biblioteca",
    define_int("REPLAY_PRIM_BIB_TETO") == 220)

# ---- harness C: logica real extraida da fonte ----
fmt = extrai("static unsigned replayFnv",
             "static int replayAlocarCap")
alocar = extrai("static int replayAlocarCap",
                "/* 0.76.0 caminho do espaco")
bib = extrai("/* 0.76.0 caminho do espaco",
             "static int replaySalvarArquivo(void){")
ler_cab = extrai("static int replayLerCabecalhoArquivo"
                 "(const char*caminho,\n u8*hdr,long*tamanho){",
                 "/* 0.76.0 carga completa")
carga = extrai("/* 0.76.0 carga completa",
                "static void replayAplicarQuadro")

with tempfile.TemporaryDirectory() as td:
    td = Path(td)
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
#define REPLAY_ESPACOS 12
#define REPLAY_POR_PAGINA 6
#define REPLAY_ARQ "TD/real-fighters-replay.bin"
#define REPLAY_TMP "TD/real-fighters-replay.tmp"
#define REPLAY_BAK "TD/real-fighters-replay.bak"
typedef struct { char caminho[48]; int espaco;
 unsigned seq; int fixada; unsigned data;
 int modo,tam,cenario,etapa,totalEtapa,quadros;
 int lider[2],truncado,quadroTam; long tamanho; }
 ReplayEntrada;
static ReplayEntrada replayLista[REPLAY_ESPACOS+1];
static int replayListaN=0,replayListaSel=0;
static char replayAviso[64]="";static int replayAvisoTimer=0;
static u8*replayBuf=NULL;static int replayCap=0;
static int replayTotal=0,replayQuadroTamAtual=REPLAY_QUADRO_TAM;
static int replayCabModo=0,replayCabTempo=60;
static int replayCabEtapa=0,replayCabTotalEtapa=5;
static int replayTruncadoAtual=0;
static int replayInfoOk=0,replayInfoModo=0;
static int replayInfoTam=1,replayInfoQuadros=0;
static int replayInfoLider[2]={0,1};
static int replayInfoTruncado=0;
static int replayLerCabecalhoArquivo(const char*caminho,
 u8*hdr,long*tamanho);
""".replace("TD", str(td)) + fmt + alocar + \
        bib.replace("sdmc:/real-fighters-replay-%02d.bin",
                    f"{td}/real-fighters-replay-%02d.bin") + \
        ler_cab + carga + r"""
static int falhas=0;
#define CONFERE(cond) do{ if(!(cond)){ \
  printf("FALHOU linha %d: %s\n",__LINE__,#cond); \
  falhas++; } }while(0)
static int existe(const char*p){FILE*f=fopen(p,"rb");
 if(f)fclose(f);return f!=NULL;}
/* grava uma luta do jeito do jogo: destino+seq da
 * biblioteca, cabecalho aditivo, escrita atomica */
static int gravarLuta(int lider0,int lider1,int nQuadros){
 static u8 quadros[64*REPLAY_QUADRO_TAM];
 for(int i=0;i<nQuadros*REPLAY_QUADRO_TAM;i++)
  quadros[i]=(u8)(i*7+lider0);
 char destino[64];unsigned seq=1;
 replayEscolherDestino(destino,sizeof(destino),&seq);
 u8 hdr[REPLAY_CAB_TAM];
 replayMontarCabecalho(hdr,MODO_ARCADE,1,4,60,1,2,5,
  lider0,lider1,0,nQuadros,seq,0,1766000000u);
 replayPor32(hdr+24,replayChecksum(hdr,quadros,nQuadros,
  REPLAY_QUADRO_TAM));
 return replayEscreverAtomico(destino,hdr,quadros,
  nQuadros,REPLAY_QUADRO_TAM);}
int main(void){
 /* 1) arquivo antigo (quadro 202, sem campos novos)
  * migra sozinho pro espaco livre, nada se perde */
 {static u8 quadros[3*REPLAY_QUADRO_TAM_ANTIGO];
  for(int i=0;i<(int)sizeof(quadros);i++)quadros[i]=(u8)i;
  u8 hdr[REPLAY_CAB_TAM];
  replayMontarCabecalho(hdr,MODO_VERSUS,1,1,60,1,0,5,
   0,5,0,3,0,0,0);
  hdr[20]=REPLAY_QUADRO_TAM_ANTIGO&0xFF;
  hdr[21]=REPLAY_QUADRO_TAM_ANTIGO>>8;
  replayPor32(hdr+24,replayChecksum(hdr,quadros,3,
   REPLAY_QUADRO_TAM_ANTIGO));
  CONFERE(replayEscreverAtomico(REPLAY_ARQ,hdr,quadros,3,
   REPLAY_QUADRO_TAM_ANTIGO));
  CONFERE(replayVarrerBiblioteca(1)==1);
  CONFERE(!existe(REPLAY_ARQ)); /* migrou (rename) */
  CONFERE(replayLista[0].espaco==0&&replayLista[0].seq==0);
  CONFERE(replayLista[0].quadroTam==
   REPLAY_QUADRO_TAM_ANTIGO);
  CONFERE(replayCarregarEntrada(&replayLista[0]));
  CONFERE(replayTotal==3);}
 /* 2) enche os 12: ordem da mais nova pra mais antiga */
 for(int i=0;i<11;i++)CONFERE(gravarLuta(i%7,(i+1)%7,10+i));
 CONFERE(replayVarrerBiblioteca(0)==12);
 for(int i=1;i<12;i++)
  CONFERE(replayLista[i-1].seq>replayLista[i].seq);
 CONFERE(replayLista[11].seq==0); /* antigo por ultimo */
 /* 3) 13a luta: sai a mais antiga (o migrado seq 0) */
 CONFERE(gravarLuta(0,6,20));
 CONFERE(replayVarrerBiblioteca(0)==12);
 for(int i=0;i<12;i++)CONFERE(replayLista[i].seq>0);
 /* 4) fixa a mais antiga: poda pula ela e pega a
  * seguinte; checksum continua valido apos fixar */
 ReplayEntrada antiga=replayLista[11];
 CONFERE(replayAlternarFixada(&antiga));
 CONFERE(replayLista[replayListaSel].fixada==1);
 unsigned seqFixada=antiga.seq;
 CONFERE(gravarLuta(1,2,21));
 CONFERE(replayVarrerBiblioteca(0)==12);
 int achouFixada=0,achouSeguinte=0;
 for(int i=0;i<12;i++){
  if(replayLista[i].seq==seqFixada)achouFixada=1;
  if(replayLista[i].seq==seqFixada+1)achouSeguinte=1;}
 CONFERE(achouFixada&&!achouSeguinte);
 /* 5) fixa todas: luta nova vira entrada extra no
  * arquivo antigo, nenhuma fixada e apagada */
 for(int i=0;i<replayListaN;i++)
  if(!replayLista[i].fixada){
   ReplayEntrada e=replayLista[i];
   CONFERE(replayAlternarFixada(&e));}
 CONFERE(gravarLuta(3,4,22));
 CONFERE(replayVarrerBiblioteca(0)==13);
 CONFERE(replayLista[0].espaco==-1); /* extra, mais nova */
 /* 6) liberou um espaco: a extra migra pra dentro */
 remove(replayLista[12].caminho);
 CONFERE(replayVarrerBiblioteca(1)==12);
 CONFERE(!existe(REPLAY_ARQ));
 for(int i=0;i<12;i++)CONFERE(replayLista[i].espaco>=0);
 /* 7) corrompido: checksum pega, sai da lista c/ aviso */
 {ReplayEntrada e=replayLista[0];
  FILE*f=fopen(e.caminho,"r+b");
  CONFERE(f!=NULL);
  fseek(f,REPLAY_CAB_TAM+10,SEEK_SET);
  int c=fgetc(f);fseek(f,REPLAY_CAB_TAM+10,SEEK_SET);
  fputc(c^0xFF,f);fclose(f);
  CONFERE(!replayCarregarEntrada(&e));
  replayDescartarCorrompido(e.caminho);
  CONFERE(replayListaN==11&&replayAvisoTimer>0);
  CONFERE(!existe(e.caminho));}
 /* 8) cabecalho invalido (fixada=2) nem entra na lista */
 {static u8 quadros[2*REPLAY_QUADRO_TAM];
  memset(quadros,3,sizeof(quadros));
  u8 hdr[REPLAY_CAB_TAM];
  replayMontarCabecalho(hdr,MODO_ARCADE,1,1,60,1,0,5,
   0,1,0,2,99,0,0);
  hdr[32]=2;
  replayPor32(hdr+24,replayChecksum(hdr,quadros,2,
   REPLAY_QUADRO_TAM));
  char destino[64];
  replayCaminhoEspaco(destino,sizeof(destino),0);
  /* espaco 0 pode estar ocupado: usa um livre qualquer */
  for(int esp=0;esp<12;esp++){int livre=1;
   for(int i=0;i<replayListaN;i++)
    if(replayLista[i].espaco==esp)livre=0;
   if(livre){replayCaminhoEspaco(destino,sizeof(destino),
     esp);break;}}
  CONFERE(replayEscreverAtomico(destino,hdr,quadros,2,
   REPLAY_QUADRO_TAM));
  CONFERE(replayVarrerBiblioteca(0)==11);
  remove(destino);}
 if(falhas){printf("%d falhas\n",falhas);return 1;}
 printf("harness biblioteca: OK\n");return 0;}
"""
    c = td / "h.c"
    exe = td / "h"
    c.write_text(harness)
    subprocess.run(["gcc", "-std=gnu11", "-Wall", "-Wextra",
                    "-o", str(exe), str(c)], check=True)
    saida = subprocess.run([str(exe)], check=True,
                           capture_output=True, text=True)
    print(saida.stdout.strip())
    chk("harness biblioteca (migracao/poda/fixada/corrompido)",
        "OK" in saida.stdout)

# paginacao espelho da fonte (6 por pagina)
def pagina(sel):
    return sel // por_pagina


chk("paginacao 13 entradas = 3 paginas",
    pagina(0) == 0 and pagina(6) == 1 and pagina(12) == 2)

# ---- asserts na fonte ----
for trecho in [
    '#define VERSAO_JOGO "0.162.0"',
    '"TREINO","DESAFIOS","REPLAYS","PONTUAÇÕES","OPÇÕES",',
    "TELA_REPLAYS }; /* 0.76.0 biblioteca",
    "else if(menuSel==5){ /* 0.76.0 BIBLIOTECA DE REPLAYS */",
    "replayConfirmandoApagar=0;tela=TELA_REPLAYS;",
    "else if(tela==TELA_REPLAYS)atualizarBiblioteca(down);",
    "else if(tela==TELA_REPLAYS)desenharBibliotecaTopo();",
    "static void atualizarBiblioteca(u32 down){",
    "static void desenharBibliotecaTopo(void){",
    "replayVeioDaBiblioteca=1;",
    "replayVarrerBiblioteca(0);tela=TELA_REPLAYS;}",
    "APAGAR ESTE REPLAY? A confirma · B cancela",
    "X fixa/desfixa (fixo nunca sai sozinho)",
    '"Biblioteca: A assistir - X fixa - Y apaga"',
    "Opostas: vale a última · Terror é o palco do chefão",
    "replayPor32(hdr+28,seq);",
    "hdr[32]=(u8)(fixada?1:0);",
    "replayPor32(hdr+36,data);",
    "if(hdr[32]>1)return 0; /* 0.76.0 fixada aditiva */",
    '"sdmc:/real-fighters-replay-%02d.bin",espaco+1);}',
    "static int replayEscreverAtomico(const char*destino,",
    "static int replayVarrerBiblioteca(int migrar){",
    "static void replayEscolherDestino(char*dst,int tam,",
    "static int replayAlternarFixada(const ReplayEntrada*e){",
    "static void replayDescartarCorrompido(const char*caminho){",
    "Replay corrompido foi removido da lista",
    # quem grava / quem nao grava segue igual
    "if(modo==MODO_TREINO)return;",
    "if(modo==MODO_PVP&&!pvpHost)return;",
    # intocaveis
    "#define SNAP_TAM 201",
    "#define PVP_PROTO 4",
]:
    chk(f"fonte: {trecho[:56]}", trecho in src)

chk("README 0.76.0 biblioteca",
    "0.76.0 (BIBLIOTECA DE REPLAYS" in readme)
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    chk("gfx.zip 1343 integro",
        len(z.namelist()) == 1343 and z.testzip() is None)
chk("SystemMode 64MB", "SystemMode: 64MB" in rsf)
for n in (296, 297, 298):
    chk(f"render {n} existe",
        bool(list((BASE / "renders").glob(f"{n}-*.png"))))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
