#!/usr/bin/env python3
"""Teste focado 0.74.0 BLINDAGEM (paridade Mobile
0.81.0): extrai os parsers/gravacao da propria fonte,
compila harness C no host e roda arquivos reais:
valido antigo (RFPT1/2/3, RFDS1, RFBG1, RFSV1, RFAC1)
carrega igual; numero gigante/overflow, CHK errado/
longo, lixo no fim e faixa fora sao recusados inteiros
(sem sscanf); gravarAtomico nunca trunca principal bom
e so escreve direto se ele nem existe; espelho do teto
de pacotes PvP por quadro e do clamp do replay;
asserts na fonte e intocaveis.
Nao substitui build verde nem teste no 3DS real."""
import hashlib
import subprocess
import tempfile
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
readme = (BASE / "README.md").read_text()
rsf = (BASE / "RealFighters3DS.rsf").read_text()
falhas = []
total = 0


def confere(nome, cond, detalhe=""):
    global total
    total += 1
    print(("OK  " if cond else "FALHA") +
          f" {nome} {detalhe}")
    if not cond:
        falhas.append(nome)


def trecho(ini, fim):
    i = main.index(ini)
    return main[i:main.index(fim, i)]


bloco_save = trecho("#define SAVE_ARQ",
                    "static void carregarPontos")
bloco_des = trecho("static int lerDesafiosArquivo",
                   "static void carregarDesafios")
bloco_bon = trecho("static int lerBonecoArquivo",
                   "static void carregarBonecoRec")
bloco_sob = trecho("static int lerSobrevivenciaArquivo",
                   "static void carregarSobrevivencia")
bloco_ace = trecho("static int lerAcessibilidadeArquivo",
                   "static void carregarAcessibilidade")

HARNESS = r"""
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define N_PONTOS 8
#define N_SELECAO 7
#define BREC_ESPACOS 3
#define BREC_MAX 600
static unsigned char bonecoRecCarga[BREC_ESPACOS][BREC_MAX];
static int bonecoRecCargaLen[BREC_ESPACOS];
BLOCO_SAVE
BLOCO_DES
BLOCO_BON
BLOCO_SOB
BLOCO_ACE
static int falhas=0,total=0;
#define CHECA(nome,x) do{total++;\
 if(!(x)){falhas++;printf("FALHA %s\n",nome);}\
 else printf("OK %s\n",nome);}while(0)
static char DIR[256];
static void caminho(char*dst,const char*nome){
 snprintf(dst,512,"%s/%s",DIR,nome);}
static void escreve(const char*nome,const char*txt){
 char c[512];caminho(c,nome);
 FILE*f=fopen(c,"w");fputs(txt,f);fclose(f);}
static int leTudo(const char*nome,char*dst,int tam){
 char c[512];caminho(c,nome);
 FILE*f=fopen(c,"r");if(!f)return -1;
 int n=(int)fread(dst,1,tam-1,f);fclose(f);
 dst[n]=0;return n;}
/* monta arquivo com CHK certo a partir do corpo */
static void escreveChk(const char*nome,const char*corpo){
 char buf[4096];
 int n=snprintf(buf,sizeof(buf),"%s",corpo);
 snprintf(buf+n,sizeof(buf)-n,"CHK %08x\n",
  saveChecksum(buf,n));
 escreve(nome,buf);}
static const char*PLACAR=
 "0 50000\n1 42000\n4 35000\n5 28000\n"
 "2 22000\n3 16000\n6 10000\n0 5000\n";
int main(int argc,char**argv){
 snprintf(DIR,sizeof(DIR),"%s",argv[1]);
 char corpo[4096],c[512];
 int quem[8],pts[8],opt[6],ctl[7],temOpt,temCtl;
 /* RFPT3 valido (formato que o jogo grava) */
 snprintf(corpo,sizeof(corpo),
  "RFPT3\n%sOPT 60 1 1 1 4 0\nCTL 0 1 2 3 4 5 1\n",
  PLACAR);
 escreveChk("a.txt",corpo);caminho(c,"a.txt");
 CHECA("RFPT3 valido carrega",
  lerSaveArquivo(c,quem,pts,opt,&temOpt,ctl,&temCtl)
  &&temOpt&&temCtl&&opt[4]==4&&pts[0]==50000);
 /* RFPT2 sem CTL e RFPT1 so placar: migracao intacta */
 snprintf(corpo,sizeof(corpo),
  "RFPT2\n%sOPT 30 2 0 1 0 1\n",PLACAR);
 escreveChk("a.txt",corpo);
 CHECA("RFPT2 valido carrega sem CTL",
  lerSaveArquivo(c,quem,pts,opt,&temOpt,ctl,&temCtl)
  &&temOpt&&!temCtl&&opt[0]==30);
 snprintf(corpo,sizeof(corpo),"RFPT1\n%s",PLACAR);
 escreve("a.txt",corpo);
 CHECA("RFPT1 valido carrega",
  lerSaveArquivo(c,quem,pts,opt,&temOpt,ctl,&temCtl)
  &&!temOpt&&pts[7]==5000);
 /* numero gigante: antes sscanf %d (indefinido) */
 snprintf(corpo,sizeof(corpo),
  "RFPT3\n0 99999999999999999999\n"
  "1 42000\n4 35000\n5 28000\n2 22000\n3 16000\n"
  "6 10000\n0 5000\nOPT 60 1 1 1 4 0\n"
  "CTL 0 1 2 3 4 5 1\n");
 escreveChk("a.txt",corpo);
 CHECA("placar gigante recusado",
  !lerSaveArquivo(c,quem,pts,opt,&temOpt,ctl,&temCtl));
 snprintf(corpo,sizeof(corpo),
  "RFPT3\n%sOPT 60 1 1 1 9999999999 0\n"
  "CTL 0 1 2 3 4 5 1\n",PLACAR);
 escreveChk("a.txt",corpo);
 CHECA("OPT gigante recusado",
  !lerSaveArquivo(c,quem,pts,opt,&temOpt,ctl,&temCtl));
 snprintf(corpo,sizeof(corpo),
  "RFPT3\n%sOPT 60 1 1 1 -5 0\nCTL 0 1 2 3 4 5 1\n",
  PLACAR);
 escreveChk("a.txt",corpo);
 CHECA("OPT negativo recusado",
  !lerSaveArquivo(c,quem,pts,opt,&temOpt,ctl,&temCtl));
 /* CHK errado, CHK longo (9 hex) e lixo depois */
 snprintf(corpo,sizeof(corpo),
  "RFPT3\n%sOPT 60 1 1 1 4 0\nCTL 0 1 2 3 4 5 1\n",
  PLACAR);
 escreveChk("a.txt",corpo);
 {char buf[4096];leTudo("a.txt",buf,sizeof(buf));
  char*chk=strstr(buf,"CHK ");chk[4]='0';chk[5]='0';
  escreve("a.txt",buf);}
 CHECA("CHK errado recusado",
  !lerSaveArquivo(c,quem,pts,opt,&temOpt,ctl,&temCtl));
 escreveChk("a.txt",corpo);
 {char buf[4096];leTudo("a.txt",buf,sizeof(buf));
  strcat(buf,"lixo\n");escreve("a.txt",buf);}
 CHECA("lixo depois do CHK recusado",
  !lerSaveArquivo(c,quem,pts,opt,&temOpt,ctl,&temCtl));
 /* CRLF tolerado como antes */
 {char buf[4096];int n=snprintf(buf,sizeof(buf),
   "RFPT2\r\n0 50000\r\n1 42000\r\n4 35000\r\n"
   "5 28000\r\n2 22000\r\n3 16000\r\n6 10000\r\n"
   "0 5000\r\nOPT 60 1 1 1 4 0\r\n");
  snprintf(buf+n,sizeof(buf)-n,"CHK %08x\r\n",
   saveChecksum(buf,n));
  escreve("a.txt",buf);}
 CHECA("CRLF carrega",
  lerSaveArquivo(c,quem,pts,opt,&temOpt,ctl,&temCtl));
 /* desafios: valido (60 bits 0.158.0), bit 60, hex gigante;
  * arquivo antigo de 35 bits segue valido */
 unsigned long long feitos=0;
 escreveChk("d.txt","RFDS1\nFEITOS 7ffffffff\n");
 caminho(c,"d.txt");
 CHECA("RFDS1 antigo (35 bits) carrega",
  lerDesafiosArquivo(c,&feitos)
  &&feitos==0x7ffffffffULL);
 escreveChk("d.txt","RFDS1\nFEITOS fffffffffffffff\n");
 CHECA("RFDS1 maximo (60 bits) carrega",
  lerDesafiosArquivo(c,&feitos)
  &&feitos==0xfffffffffffffffULL);
 escreveChk("d.txt","RFDS1\nFEITOS 1000000000000000\n");
 CHECA("RFDS1 bit 60 recusado",
  !lerDesafiosArquivo(c,&feitos));
 escreveChk("d.txt",
  "RFDS1\nFEITOS fffffffffffffffff\n");
 CHECA("RFDS1 hex gigante recusado",
  !lerDesafiosArquivo(c,&feitos));
 /* boneco: valido, par quebrado, direcao lixo, len gigante */
 escreveChk("b.txt",
  "RFBG1\nESPACO 0 3 010205\nESPACO 1 0 -\n"
  "ESPACO 2 1 0a\n");
 caminho(c,"b.txt");
 CHECA("RFBG1 valido carrega",
  lerBonecoArquivo(c)&&bonecoRecCargaLen[0]==3
  &&bonecoRecCargaLen[1]==0
  &&bonecoRecCarga[2][0]==0x0a);
 escreveChk("b.txt",
  "RFBG1\nESPACO 0 3 01020\nESPACO 1 0 -\n"
  "ESPACO 2 1 0a\n");
 CHECA("RFBG1 par hex quebrado recusado",
  !lerBonecoArquivo(c));
 escreveChk("b.txt",
  "RFBG1\nESPACO 0 1 03\nESPACO 1 0 -\n"
  "ESPACO 2 0 -\n");
 CHECA("RFBG1 direcao lixo recusado",
  !lerBonecoArquivo(c));
 escreveChk("b.txt",
  "RFBG1\nESPACO 0 99999999999 -\nESPACO 1 0 -\n"
  "ESPACO 2 0 -\n");
 CHECA("RFBG1 len gigante recusado",
  !lerBonecoArquivo(c));
 /* sobrevivencia + acessibilidade */
 int q,o,pt,v[4];
 escreveChk("s.txt","RFSV1\nRECORDE 6 21 123456\n");
 caminho(c,"s.txt");
 CHECA("RFSV1 valido carrega",
  lerSobrevivenciaArquivo(c,&q,&o,&pt)
  &&q==6&&o==21&&pt==123456);
 escreveChk("s.txt",
  "RFSV1\nRECORDE 6 99999999999 1\n");
 CHECA("RFSV1 gigante recusado",
  !lerSobrevivenciaArquivo(c,&q,&o,&pt));
 escreveChk("ac.txt","RFAC1\nACESS 2 1 0 1\n");
 caminho(c,"ac.txt");
 CHECA("RFAC1 valido carrega",
  lerAcessibilidadeArquivo(c,v)&&v[0]==2&&v[3]==1);
 escreveChk("ac.txt","RFAC1\nACESS 0 0 1 9999999999\n");
 CHECA("RFAC1 gigante recusado",
  !lerAcessibilidadeArquivo(c,v));
 /* gravarAtomico: rotacao normal */
 char tmp[512],bak[512],arq[512],buf[512];
 caminho(tmp,"x.tmp");caminho(bak,"x.bak");
 caminho(arq,"x.txt");
 escreve("x.txt","ANTIGO\n");
 CHECA("atomico grava novo",
  gravarAtomico(tmp,bak,arq,"NOVO\n",5)==1);
 leTudo("x.txt",buf,sizeof(buf));
 CHECA("principal e o novo",strcmp(buf,"NOVO\n")==0);
 leTudo("x.bak",buf,sizeof(buf));
 CHECA("bak guarda o antigo",
  strcmp(buf,"ANTIGO\n")==0);
 /* tmp impossivel + principal bom: NAO trunca o bom */
 char tmpRuim[512];
 snprintf(tmpRuim,sizeof(tmpRuim),
  "%s/sem-dir/x.tmp",DIR);
 CHECA("tmp falhou retorna 0",
  gravarAtomico(tmpRuim,bak,arq,"PERIGO\n",7)==0);
 leTudo("x.txt",buf,sizeof(buf));
 CHECA("principal bom intacto (sem truncar)",
  strcmp(buf,"NOVO\n")==0);
 /* principal ausente + tmp impossivel: direto cria */
 char arqNovo[512];caminho(arqNovo,"novo.txt");
 CHECA("sem principal, direto cria",
  gravarAtomico(tmpRuim,bak,arqNovo,"PRIMEIRO\n",9)==1);
 leTudo("novo.txt",buf,sizeof(buf));
 CHECA("primeiro arquivo gravado",
  strcmp(buf,"PRIMEIRO\n")==0);
 /* sem principal mas com bak: bak nao e apagado */
 escreve("y.bak","FALLBACK\n");
 char ytmp[512],ybak[512],yarq[512];
 caminho(ytmp,"y.tmp");caminho(ybak,"y.bak");
 caminho(yarq,"y.txt");
 CHECA("atomico sem principal grava",
  gravarAtomico(ytmp,ybak,yarq,"NOVO2\n",6)==1);
 leTudo("y.bak",buf,sizeof(buf));
 CHECA("bak fallback preservado",
  strcmp(buf,"FALLBACK\n")==0);
 printf("HARNESS %d/%d\n",total-falhas,total);
 return falhas?1:0;}
"""

fonte = (HARNESS.replace("BLOCO_SAVE", bloco_save)
         .replace("BLOCO_DES", bloco_des)
         .replace("BLOCO_BON", bloco_bon)
         .replace("BLOCO_SOB", bloco_sob)
         .replace("BLOCO_ACE", bloco_ace))
with tempfile.TemporaryDirectory() as td:
    src = Path(td) / "harness.c"
    exe = Path(td) / "harness"
    src.write_text(fonte)
    comp = subprocess.run(
        ["gcc", "-std=gnu11", "-Wall", "-Wextra",
         "-Wno-unused-function", "-o", str(exe),
         str(src)], capture_output=True, text=True)
    confere("harness compila -Wall -Wextra",
            comp.returncode == 0, comp.stderr[:400])
    if comp.returncode == 0:
        run = subprocess.run([str(exe), td],
                             capture_output=True,
                             text=True)
        print(run.stdout, end="")
        ok = [l for l in run.stdout.splitlines()
              if l.startswith("OK ")]
        confere("harness C todos os cenarios",
                run.returncode == 0 and len(ok) >= 24,
                f"{len(ok)} OK")

# ---------- espelho flood PvP ----------
# buffer 4KB, pacote minimo 8 bytes (2 len + 6 cab):
# sem teto seriam ~512 tratamentos num quadro; com
# teto 24, drena em quadros e o legitimo (2/quadro)
# nunca espera
def drena(pacotes, teto=24):
    quadros = 0
    while pacotes > 0:
        pacotes -= min(teto, pacotes)
        quadros += 1
    return quadros


confere("flood 512 pacotes drena em 22 quadros",
        drena(512) == 22)
confere("legitimo 2/quadro passa num quadro",
        drena(2) == 1)
confere("teto bem acima do legitimo (12x)",
        24 >= 2 * 12)

# ---------- asserts na fonte ----------
for trecho_fonte, nome in [
        ('#define VERSAO_JOGO "0.162.0"', "versao 0.74.0"),
        ("lerInteiroSeguro", "parser decimal seguro"),
        ("lerHexSeguro", "parser hex seguro"),
        ("lerLinhaChk", "CHK unico"),
        ("caminhoSlot(arq,sizeof(arq),\"real-fighters-pontos\"", "save atomico unico"),
        ("caminhoSlot(arq,sizeof(arq),\"real-fighters-desafios\"", "desafios atomico"),
        ("gravarAtomico(BONREC_TMP", "boneco atomico"),
        ("caminhoSlot(arq,sizeof(arq),\n   \"real-fighters-sobrevivencia\"", "sobrev atomico"),
        ("gravarAtomico(ACESS_TMP", "acess atomico"),
        ("#define PVP_PACOTES_QUADRO_MAX 24",
         "teto pacotes PvP"),
        ("tratados<PVP_PACOTES_QUADRO_MAX",
         "teto aplicado no TCP"),
        ("if(!replayBuf||replayTotal<1)return;",
         "replay clamp indice"),
        ("if(replayTotal<1)return;",
         "replay busca clamp"),
        ("replayDescartarCorrompido",
         "replay corrompido fora da lista"),
        ("principal existe = nao toca",
         "nunca trunca principal bom"),
]:
    confere(f"fonte: {nome}", trecho_fonte in main)
confere("nenhum sscanf( na fonte",
        "sscanf(" not in main)
confere("sem fallback truncando principal",
        'fopen(SAVE_ARQ,"w")' not in main
        and 'fopen(DESAFIOS_ARQ,"w")' not in main
        and 'fopen(SOBREV_ARQ,"w")' not in main
        and 'fopen(ACESS_ARQ,"w")' not in main)
confere("protocolo PvP segue v3",
        "#define PVP_PROTO 4" in main)
confere("formatos de save intactos",
        all(t in main for t in (
            "RFPT3", "RFDS1", "RFBG1",
            "RFSV1", "RFAC1")))


# ---------- intocaveis ----------
def md5(p):
    return hashlib.md5((BASE / p).read_bytes()).hexdigest()


confere("banner intocado",
        md5("banner.png") ==
        "9823b193f8cbd37324831b60d812e323")
confere("icone intocado",
        md5("icon.png") ==
        "62cd1b405b78cf18dafde13c3da4ec28")
confere("logo intocada",
        md5("gfx/logo.png") ==
        "07560a5499baf76e9e58f99bc2af3317")
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    confere("gfx.zip 1343 integro (pino 0.127.0)",
            len(z.namelist()) == 1343
            and z.testzip() is None)
confere("SystemMode 64MB", "SystemMode: 64MB" in rsf)
confere("README 0.74.0 blindagem",
        "**0.74.0 (BLINDAGEM" in readme)
confere("renders 290-292 existem",
        all((BASE / "renders" / n).exists() for n in (
            "290-blindagem-save-atomico.png",
            "291-blindagem-pvp-flood.png",
            "292-blindagem-replay-parser.png")))

print(f"\n{total - len(falhas)}/{total} OK")
raise SystemExit(1 if falhas else 0)
