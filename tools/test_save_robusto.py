#!/usr/bin/env python3
"""Teste focado 0.51.0 SAVE ROBUSTO: extrai as funcoes de
save do proprio source/main.c, compila num harness C no
host (caminhos sdmc: trocados por /tmp) e roda cenarios
reais de arquivo: roundtrip placar+opcoes, principal
corrompido cai pro .bak, RFPT1 antigo migra, parcial/
lixo/opcao fora de faixa rejeitados sem tocar na memoria,
attract nao grava dificuldade/cenario da demonstracao.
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
assert "0.51.0" in readme and "SAVE ROBUSTO" in readme
assert "SystemMode: 64MB" in rsf
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    assert len(z.namelist()) == 1343, len(z.namelist())
# escrita antiga truncando direto nao existe mais como
# caminho principal; opcoes salvam na mudanca
assert 'fopen("sdmc:/real-fighters-pontos.txt","w")' not in main
assert "salvo no SD" in main
assert main.count("salvarPontos();") >= 2  # recorde + opcoes

ini = main.index("/* 0.51.0 save robusto")
fim = main.index("static void registrarPontos(void)")
bloco = main[ini:fim]

HARNESS = r"""
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define N_PONTOS 8
#define N_SELECAO 7
static int placarQuem[N_PONTOS]={0,1,4,5,2,3,6,0};
static int placarPontos[N_PONTOS]={50000,42000,35000,28000,
 22000,16000,10000,5000};
static int optTempo=60,optDificuldade=1,optSom=1,optMusica=1;
static int optCenario=0,optHitbox=0;
static int attractAtivo=0,attractDifSalva=1,attractCenarioSalvo=1;
#define N_CTL 6
static int ctlBotao[N_CTL]={0,1,2,3,4,5};
static int optAnalogico=1;
static int slotAtivo=1; /* 0.148.0 slot do save */
BLOCO
static void padroes(void){
 int q[N_PONTOS]={0,1,4,5,2,3,6,0};
 int p[N_PONTOS]={50000,42000,35000,28000,22000,16000,10000,5000};
 memcpy(placarQuem,q,sizeof(q));memcpy(placarPontos,p,sizeof(p));
 optTempo=60;optDificuldade=1;optSom=1;optMusica=1;
 optCenario=0;optHitbox=0;attractAtivo=0;}
static void escreve(const char*caminho,const char*txt){
 FILE*f=fopen(caminho,"w");fputs(txt,f);fclose(f);}
#define CHECA(x) do{if(!(x)){printf("FALHOU linha %d: %s\n",\
 __LINE__,#x);return 1;}}while(0)
int main(void){
 /* 1 roundtrip: recorde + opcoes voltam iguais */
 placarQuem[0]=6;placarPontos[0]=123456;
 optTempo=0;optDificuldade=2;optSom=0;optMusica=0;
 optCenario=3;optHitbox=1;salvarPontos();
 padroes();carregarPontos();
 CHECA(placarQuem[0]==6&&placarPontos[0]==123456);
 CHECA(optTempo==0&&optDificuldade==2&&optSom==0);
 CHECA(optMusica==0&&optCenario==3&&optHitbox==1);
 /* 2 segunda gravacao gira o anterior pro .bak;
  * principal corrompido (1 byte) cai pro .bak */
 placarPontos[0]=999999;optTempo=30;salvarPontos();
 FILE*f=fopen(SAVE_ARQ,"r+");fseek(f,10,SEEK_SET);
 fputc('1',f);fclose(f); /* era '9': checksum nao fecha */
 padroes();carregarPontos();
 CHECA(placarPontos[0]==123456&&optTempo==0);
 /* 3 RFPT1 antigo migra (placar sim, opcoes padrao) */
 remove(SAVE_BAK);
 escreve(SAVE_ARQ,"RFPT1\n2 777\n0 500\n1 400\n3 300\n"
  "4 200\n5 100\n6 50\n0 10\n");
 padroes();optSom=0;carregarPontos();
 CHECA(placarQuem[0]==2&&placarPontos[0]==777&&optSom==0);
 /* 4 parcial/corrompido nao toca na memoria */
 escreve(SAVE_ARQ,"RFPT2\n0 999999\n");
 padroes();carregarPontos();
 CHECA(placarPontos[0]==50000&&optTempo==60);
 escreve(SAVE_ARQ,"lixo qualquer\n");
 padroes();carregarPontos();CHECA(placarPontos[0]==50000);
 /* 5 opcao fora de faixa com checksum certo: rejeita */
 char buf[640];int n=snprintf(buf,sizeof(buf),"RFPT2\n");
 for(int i=0;i<N_PONTOS;i++)
  n+=snprintf(buf+n,sizeof(buf)-n,"%d %d\n",i%7,1000-i);
 n+=snprintf(buf+n,sizeof(buf)-n,"OPT 45 1 1 1 0 0\n");
 unsigned chk=saveChecksum(buf,n);
 n+=snprintf(buf+n,sizeof(buf)-n,"CHK %08x\n",chk);
 escreve(SAVE_ARQ,buf);
 padroes();carregarPontos();
 CHECA(optTempo==60&&placarPontos[0]==50000);
 /* 6 lixo depois do CHK: rejeita */
 buf[n-1]=0;strcat(buf,"EXTRA\n");escreve(SAVE_ARQ,buf);
 padroes();carregarPontos();CHECA(placarPontos[0]==50000);
 /* 7 attract nao grava dif/cenario da demonstracao */
 padroes();optDificuldade=2;optCenario=2;
 attractDifSalva=0;attractCenarioSalvo=3;
 attractAtivo=1;salvarPontos();attractAtivo=0;
 padroes();carregarPontos();
 CHECA(optDificuldade==0&&optCenario==3);
 /* 8 sem arquivo nenhum: padroes, sem crash */
 remove(SAVE_ARQ);remove(SAVE_BAK);remove(SAVE_TMP);
 padroes();carregarPontos();CHECA(placarPontos[0]==50000);
 printf("harness save: 8 cenarios OK\n");
 return 0;}
"""

with tempfile.TemporaryDirectory() as td:
    bloco_tmp = (bloco
                 .replace("sdmc:/real-fighters-pontos.txt",
                          f"{td}/pontos.txt")
                 .replace("sdmc:/real-fighters-pontos.tmp",
                          f"{td}/pontos.tmp")
                 .replace("sdmc:/real-fighters-pontos.bak",
                          f"{td}/pontos.bak")
                 .replace("sdmc:/%s-%d.%s", f"{td}/%s-%d.%s")
                 .replace("sdmc:/%s.%s", f"{td}/%s.%s")
                 .replace('"real-fighters-pontos"', '"pontos"'))
    fonte = Path(td) / "harness.c"
    fonte.write_text(HARNESS.replace("BLOCO", bloco_tmp))
    exe = Path(td) / "harness"
    subprocess.run(["gcc", "-std=gnu11", "-Wall", "-Wextra",
                    "-o", str(exe), str(fonte)],
                   check=True, capture_output=True, text=True)
    r = subprocess.run([str(exe)], capture_output=True,
                       text=True)
    print(r.stdout.strip())
    assert r.returncode == 0, r.stderr

print("test_save_robusto: OK (0.51.0, RFPT2+CHK+.bak+atomico,")
print(" opcoes persistidas, gfx.zip 340, SystemMode 64MB)")
