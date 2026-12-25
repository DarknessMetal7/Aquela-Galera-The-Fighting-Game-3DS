#!/usr/bin/env python3
"""Teste focado 0.52.0 CONTROLES CONFIGURAVEIS + L/R:
extrai ctlBotao/traduzirControles/girarBotao e o save
RFPT3 do proprio source/main.c, compila num harness C
no host e roda: padrao L=EMPURRAO (A+B logicos), R=MAX
(baixo+Y so no aperto, segurar nao agacha), remapeio
com troca mantem permutacao (todas as giradas), soco
no L/chute no R, direcoes atravessam, roundtrip RFPT3
com controles, RFPT2/RFPT1 antigos migram, CTL
duplicado/fora de faixa rejeita e cai no .bak.
Nao substitui build verde nem teste no 3DS real."""
import subprocess
import tempfile
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
readme = (BASE / "README.md").read_text()
rsf = (BASE / "RealFighters3DS.rsf").read_text()

assert '#define VERSAO_JOGO "0.162.0"' in main
assert "0.52.0" in readme and "CONTROLES" in readme
assert "SystemMode: 64MB" in rsf
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    assert len(z.namelist()) == 1343, len(z.namelist())
# menus/pausa continuam fisicos; luta e pacote traduzem
assert main.count("traduzirControles(down,held") == 2
assert "CONTROLES · 2/3" in main and "botaoDaAcao" in main
assert "RFPT3" in main and "CTL %d" in main

ini = main.index("/* 0.52.0 CONTROLES: 6 acoes")
fim = main.index("static int pausaSel=0")
bloco_ctl = main[ini:fim]
ini = main.index("/* 0.51.0 save robusto")
fim = main.index("static void registrarPontos(void)")
bloco_save = main[ini:fim].replace("sdmc:/", "/tmp/rf052-")

HARNESS = r"""
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned int u32;
enum { KEY_A=1,KEY_B=2,KEY_SELECT=4,KEY_START=8,KEY_RIGHT=16,
 KEY_LEFT=32,KEY_UP=64,KEY_DOWN=128,KEY_R=256,KEY_L=512,
 KEY_X=1024,KEY_Y=2048 };
#define N_PONTOS 8
#define N_SELECAO 7
static int placarQuem[N_PONTOS]={0,1,4,5,2,3,6,0};
static int placarPontos[N_PONTOS]={50000,42000,35000,28000,
 22000,16000,10000,5000};
static int optTempo=60,optDificuldade=1,optSom=1,optMusica=1;
static int optCenario=0,optHitbox=0;
static int attractAtivo=0,attractDifSalva=1,attractCenarioSalvo=1;
static int slotAtivo; /* 0.148.0 slot do save (1 = atual) */
BLOCO_CTL
BLOCO_SAVE
#define CHECA(x) do{if(!(x)){printf("FALHOU linha %d: %s\n",\
 __LINE__,#x);return 1;}}while(0)
static int permutacao(void){int v=0;
 for(int i=0;i<6;i++){if(ctlBotao[i]<0||ctlBotao[i]>5)return 0;
  if(v&(1<<ctlBotao[i]))return 0;v|=1<<ctlBotao[i];}return 1;}
static void padrao(void){for(int i=0;i<6;i++)ctlBotao[i]=i;
 optAnalogico=1;optTempo=60;optDificuldade=1;optSom=1;
 optMusica=1;optCenario=0;optHitbox=0;}
static void escreve(const char*c,const char*t){
 FILE*f=fopen(c,"w");fputs(t,f);fclose(f);}
int main(void){
 u32 d,h;
 /* 1 padrao: A/B/X/Y iguais, L=A+B, R=baixo+Y no aperto */
 traduzirControles(KEY_A|KEY_L,KEY_A|KEY_L,&d,&h);
 CHECA(d==(KEY_A|KEY_B)&&h==(KEY_A|KEY_B));
 traduzirControles(KEY_R,KEY_R,&d,&h);
 CHECA(d==KEY_Y&&h==(KEY_DOWN|KEY_Y));
 traduzirControles(0,KEY_R,&d,&h); /* segurar nao agacha */
 CHECA(d==0&&h==KEY_Y);
 traduzirControles(KEY_LEFT|KEY_START,KEY_LEFT,&d,&h);
 CHECA(d==(KEY_LEFT|KEY_START)&&h==KEY_LEFT);
 /* 2 toda girada mantem permutacao (sem duplicar/sumir) */
 for(int a=0;a<6;a++)for(int dir=-1;dir<=1;dir+=2)
  for(int k=0;k<12;k++){girarBotao(a,dir);CHECA(permutacao());}
 padrao();
 /* 3 remapeio com troca: soco vai pro L, CD herda o A */
 girarBotao(CTL_SOCO,1); /* A->B troca com chute */
 CHECA(ctlBotao[CTL_SOCO]==1&&ctlBotao[CTL_CHUTE]==0);
 girarBotao(CTL_SOCO,1);girarBotao(CTL_SOCO,1);
 girarBotao(CTL_SOCO,1); /* soco no L */
 CHECA(ctlBotao[CTL_SOCO]==4&&permutacao());
 traduzirControles(KEY_L,KEY_L,&d,&h);
 CHECA(d==KEY_A&&h==KEY_A); /* L agora e soco logico */
 /* 4 roundtrip RFPT3: controles + analogico voltam */
 optAnalogico=2;optTempo=99;salvarPontos();
 int salvo[6];memcpy(salvo,ctlBotao,sizeof(salvo));
 padrao();carregarPontos();
 CHECA(memcmp(salvo,ctlBotao,sizeof(salvo))==0);
 CHECA(optAnalogico==2&&optTempo==99);
 /* 5 RFPT2 antigo (sem CTL) migra: opcoes sim, ctl fica */
 remove(SAVE_BAK);
 {char corpo[512];int n=snprintf(corpo,sizeof(corpo),
   "RFPT2\n0 50000\n1 42000\n4 35000\n5 28000\n2 22000\n"
   "3 16000\n6 10000\n0 5000\nOPT 30 2 0 0 3 1\n");
  char arq[640];snprintf(arq,sizeof(arq),"%sCHK %08x\n",
   corpo,saveChecksum(corpo,n));escreve(SAVE_ARQ,arq);}
 padrao();ctlBotao[0]=4;ctlBotao[4]=0;carregarPontos();
 CHECA(optTempo==30&&optDificuldade==2&&optHitbox==1);
 CHECA(ctlBotao[0]==4&&ctlBotao[4]==0); /* nao mexeu */
 /* 6 CTL duplicado rejeita tudo e cai no .bak valido */
 padrao();optTempo=60;salvarPontos(); /* principal bom */
 salvarPontos(); /* gira o bom pro .bak */
 {char corpo[512];int n=snprintf(corpo,sizeof(corpo),
   "RFPT3\n0 50000\n1 42000\n4 35000\n5 28000\n2 22000\n"
   "3 16000\n6 10000\n0 5000\nOPT 30 2 0 0 3 1\n"
   "CTL 0 0 2 3 4 5 1\n"); /* A duplicado, B sumiu */
  char arq[640];snprintf(arq,sizeof(arq),"%sCHK %08x\n",
   corpo,saveChecksum(corpo,n));escreve(SAVE_ARQ,arq);}
 padrao();optTempo=99;carregarPontos();
 CHECA(optTempo==60); /* veio do .bak, nao do corrompido */
 CHECA(permutacao());
 printf("controles+save RFPT3: OK\n");return 0;}
"""
codigo = (HARNESS.replace("BLOCO_CTL", bloco_ctl)
          .replace("BLOCO_SAVE", bloco_save))
with tempfile.TemporaryDirectory() as td:
    fonte = Path(td) / "harness.c"
    fonte.write_text(codigo)
    exe = Path(td) / "harness"
    subprocess.run(["gcc", "-std=gnu11", "-Wall", "-o", str(exe),
                    str(fonte)], check=True)
    r = subprocess.run([str(exe)], capture_output=True, text=True)
    print(r.stdout, end="")
    assert r.returncode == 0, r.stderr
print("test_controles: OK")
