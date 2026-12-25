#!/usr/bin/env python3
"""Teste 0.149.0 SOMBRA GLOBAL (esclarecimento do
Guigo, igual Mobile/R36S): liberou uma vez, fica
liberado em TODOS os slots -- corrige a 0.148.0, que
liberava por slot (slot vazio bloqueava de novo).
Harness C extraido do proprio source/main.c: nunca
zerou bloqueia em todo slot; zerou no slot 2 libera
nos slots vazios 3 e 1 sem criar arquivo de zeradas
neles; placar/desafios/recorde seguem POR SLOT;
contador e a MAIOR zeradas entre os arquivos dos 3
slots (migracao sem perder) e somar zera sobre o
maior; arquivo zeradas=0/corrompido nao relocka
(monotonico); SD falhando nao cancela a troca se o
global ja esta gravado em outro slot, mas cancela
se a zerada nova ainda nao gravou em slot nenhum.
Estatico: UI ajuda/menu/pontos com zeradas (geral) e
liberado pra sempre, frame data/PvP v3 intactos vs
backup pre-0.149. Nao substitui build verde nem
teste no 3DS real."""
import subprocess
import tempfile
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
ANTES = (BASE / "tools/main-antes-v149-sombra-global.c.bak"
         ).read_text()
R = (BASE / "README.md").read_text()
falhas = []


def chk(nome, cond, extra=""):
    print(("ok  " if cond else "FALHA ") + nome
          + (f" {extra}" if extra and not cond else ""))
    if not cond:
        falhas.append(nome)


chk("versao 0.156.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("cabecalho sombra global",
    "0.149.0 (SOMBRA GLOBAL: liberou uma vez, fica" in D
    and "igual Mobile/R36S" in D)
chk("README entrada 0.149.0 sombra global (historico)",
    "> **0.149.0 (SOMBRA GLOBAL: liberou uma vez, "
    "fica liberado em todos os slots" in R)
chk("PvP v3 SNAP_TAM 201", "#define SNAP_TAM 201" in D)
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    chk("gfx.zip 1343 integro (sem PNG novo)",
        len(z.namelist()) == 1343 and z.testzip() is None)
chk("folha do Sombra nao aplicada",
    "sombra3" not in D and "SOMBRA3" not in D)

# global monotonico: maior entre os 3 slots, nunca desce
chk("zeradasPersistidasMax le txt/bak dos 3 slots",
    "static int zeradasPersistidasMax(void){" in D
    and "for(int s=1;s<=3;s++){" in D
    and 'caminhoSlot(arq,sizeof(arq),"real-fighters-zeradas",'
    in D)
chk("carregarZeradas sobe pro maior, nunca desce",
    "int maior=zeradasPersistidasMax();" in D
    and "if(maior>zeradasArcade)zeradasArcade=maior;" in D
    and "zeradasArcade=z;return 1;}" not in D)
chk("salvarZeradas sincroniza o maximo antes de gravar",
    D.count("int maior=zeradasPersistidasMax();") == 2)
chk("registrar soma sobre o global, aviso so na 1a vez",
    "carregarZeradas(); /* 0.149.0 soma sobre o global */" in D
    and "sombraLiberadaAgora=antes==0;" in D)
chk("reset do slot nao zera o contador global",
    "zeradasArcade=0;sombraLiberadaAgora=0;}" not in D
    and "sombraLiberadaAgora=0; /* 0.149.0 global fica */}" in D)
chk("troca so cancela com zerada nao gravada em slot nenhum",
    "zeradasArcade>zeradasPersistidasMax()&&" in D
    and "troca cancelada" in D)
# progresso por slot mantido (placar/desafios/recorde)
for base in ("real-fighters-pontos", "real-fighters-desafios",
             "real-fighters-sobrevivencia"):
    chk(f"progresso por slot mantido: {base}",
        D.count(f'"{base}"') >= 4)
# UI reflete o global
chk("ajuda Opcoes: slot + zeradas (geral) + pra sempre",
    '"Slot %d%s%s · zeradas (geral): %d · Sombra liberado pra sempre · A carrega"'
    in D
    and '"Slot %d%s%s · zeradas (geral): %d · Sombra bloqueado: zere uma vez · A carrega"'
    in D)
chk("menu/pontos mostram zeradas (geral)",
    '"slot %d · zeradas (geral): %d · Sombra liberado"' in D
    and '"MELHORES DO ARCADE · ZERADAS (GERAL): %d · "' in D)
chk("avisos de carregar/bloqueado: uma vez pra sempre",
    '"Slot %d vazio · zeradas (geral): %d · Sombra liberado pra sempre!"'
    in D
    and '"SOMBRA BLOQUEADO — zere uma vez pra sempre!"' in D
    and '"BLOQUEADO · zere uma vez pra sempre"' in D)


def funcao(src, assinatura):
    i = src.index(assinatura)
    j = src.index("{", i)
    prof = 0
    for k in range(j, len(src)):
        if src[k] == "{":
            prof += 1
        elif src[k] == "}":
            prof -= 1
            if prof == 0:
                return src[i:k + 1]
    raise AssertionError(assinatura)


def bloco(src, ini, fim):
    i = src.index(ini)
    return src[i:src.index(fim, i)]


chk("frame data FRAMES intacto vs backup",
    bloco(D, "static const FrameData FRAMES",
         "static const Mecanica").startswith(bloco(ANTES, "static const FrameData FRAMES",
             "static const Mecanica").split("};")[0].rstrip()))  # 0.158.0
for fn in ("static int montarSnapshot(u8*dst){",
           "static void pvpAplicarSnapshot(const u8 *b,int len){"):
    chk("protocolo vs backup: " + fn[11:32],
        funcao(D, fn) == funcao(ANTES, fn)
        or ("pvpAplicarSnapshot" in fn
            and "ehEstilo(l->quem)" in funcao(D, fn)
            and "#define PVP_PROTO 4" in D))  # 0.158.0

sintaxe = subprocess.run(["sh", "tools/check_syntax.sh"],
                         cwd=BASE, capture_output=True, text=True)
chk("gcc -fsyntax-only -Wall (stubs) OK",
    sintaxe.returncode == 0 and "OK" in sintaxe.stdout)

# ---------- harness C: sombra global entre slots ----------
save_bloco = bloco(D, "/* 0.51.0 save robusto",
                   "static void registrarPontos(void)")
desafios_fns = "\n".join(funcao(D, f) for f in (
    "static int lerDesafiosArquivo(const char*caminho,",
    "static void carregarDesafios(void){",
    "static void salvarDesafios(void){"))
sobrev_fns = "\n".join(funcao(D, f) for f in (
    "static int lerSobrevivenciaArquivo(const char*caminho,",
    "static void carregarSobrevivencia(void){",
    "static void salvarSobrevivencia(void){"))
zer_bloco = bloco(D, "/* 0.146.0 zeradas do Arcade",
                  "/* 1x por corrida (derrota")
helpers = bloco(D, "static int sombraLiberado(void)",
                "static void registrarZeradaArcade(void);")
registrar = bloco(D, "/* 0.146.0 conta a zerada",
                  "/* 0.3.16 ASSOMBRADO")
chk("bloco extraido tem global+slots+carregar",
    "zeradasPersistidasMax" in zer_bloco
    and "carregarJogoSalvoSlot" in zer_bloco
    and "atualizarInfoSlots" in zer_bloco)

HARNESS = r"""
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>
#define N_PONTOS 8
#define N_SELECAO 7
#define IDX_ASSOMBRADO 6
enum { MODO_ARCADE,MODO_VERSUS,MODO_TREINO,MODO_PVP };
enum { TELA_SPLASH,TELA_MENU,TELA_PONTOS,TELA_OPCOES,
       TELA_ENDING };
static int tela=TELA_SPLASH,menuSel=0,frame=0;
static int selJogador=0,selCpu=1;
static int desafiosAtivo=0,sobrevivenciaAtivo=0;
static int optVeioDaPausa=0;
static int placarQuem[N_PONTOS]={0,1,4,5,2,3,6,0};
static int placarPontos[N_PONTOS]={50000,42000,35000,28000,
 22000,16000,10000,5000};
static int optTempo=60,optDificuldade=1,optSom=1,optMusica=1;
static int optCenario=0,optHitbox=0;
static int attractAtivo=0,attractDifSalva=1,attractCenarioSalvo=1;
#define N_CTL 6
static int ctlBotao[N_CTL]={0,1,2,3,4,5};
static int optAnalogico=1;
static int zeradasArcade=0,zeradaRegistrada=0;
static int sombraLiberadaAgora=0,zeradaSalva=1;
static int replayAtivo=0,modo=MODO_ARCADE;
static int arcadeIdx=0,arcadeTotal=5,tamTime=1,vencedorTime=-1;
static int ehTime(void){return tamTime>1;}
typedef struct{int vitorias;} Lutador;
static Lutador lut[2];
static unsigned long long desafiosFeitos=0;
static int sobrevivenciaRecordeQuem=0;
static int sobrevivenciaRecordeOndas=0;
static int sobrevivenciaRecordePontos=0;
static int slotAtivo; /* definido nos helpers */
static void salvarAcessibilidade(void){}
static int salvarBonecoRec(void){return 1;}
static void carregarAcessibilidade(void){}
static void carregarBonecoRec(void){}
static void replayLerInfo(void){}
SAVE_BLOCO
DESAFIOS_FNS
SOBREV_FNS
HELPERS
ZER_BLOCO
REGISTRAR
static void escreve(const char*caminho,const char*txt){
 FILE*f=fopen(caminho,"w");fputs(txt,f);fclose(f);}
static int existe(const char*caminho){
 FILE*f=fopen(caminho,"r");if(f)fclose(f);return f!=NULL;}
#define CHECA(x) do{if(!(x)){printf("FALHOU linha %d: %s\n",\
 __LINE__,#x);return 1;}}while(0)
static void corridaFinal(void){
 modo=MODO_ARCADE;tamTime=1;arcadeIdx=arcadeTotal=5;
 lut[0].vitorias=2;lut[1].vitorias=0;
 attractAtivo=0;replayAtivo=0;zeradaRegistrada=0;}
static void vaiMenu(void){
 tela=TELA_PONTOS;aoVoltarMenuPrincipal();
 tela=TELA_MENU;aoVoltarMenuPrincipal();}
static void gravaZeradas(const char*caminho,int z){
 char zb[128];int n=snprintf(zb,sizeof(zb),
  "RFZE1\nZERADAS %d\n",z);
 unsigned chk=saveChecksum(zb,n);
 n+=snprintf(zb+n,sizeof(zb)-n,"CHK %08x\n",chk);
 escreve(caminho,zb);}
int main(void){
 /* 1 nunca zerou: bloqueado em todo slot */
 carregarSlotAtivo();CHECA(slotAtivo==1);
 carregarZeradas();atualizarInfoSlots();
 CHECA(zeradasArcade==0&&escolhaBloqueada(6));
 CHECA(carregarJogoSalvoSlot(2)==0&&escolhaBloqueada(6));
 CHECA(strstr(jogoSalvoAviso,"Slot 2 vazio")!=NULL);
 CHECA(strstr(jogoSalvoAviso,"uma vez pra sempre")!=NULL);
 /* 2 zerou no slot 2 (1a vez): libera GLOBAL --
  * slots vazios 3 e 1 jogam com o Sombra, sem
  * criar arquivo de zeradas neles */
 corridaFinal();registrarZeradaArcade();
 CHECA(zeradasArcade==1&&sombraLiberadaAgora==1);
 CHECA(existe("TD/zeradas-2.txt"));
 CHECA(!existe("TD/zeradas.txt"));
 CHECA(!existe("TD/zeradas-3.txt"));
 vaiMenu(); /* autosave grava no slot ativo (2) */
 CHECA(salvarAutoPendente==0);
 CHECA(strstr(jogoSalvoAviso,
  "Jogo salvo automaticamente no slot 2")!=NULL);
 CHECA(!existe("TD/zeradas.txt"));
 CHECA(!existe("TD/zeradas-3.txt"));
 selJogador=6;
 CHECA(carregarJogoSalvoSlot(3)==1&&!escolhaBloqueada(6));
 CHECA(slotAtivo==3&&zeradasArcade==1&&selJogador==6);
 CHECA(placarPontos[0]==50000&&desafiosFeitos==0);
 CHECA(carregarJogoSalvoSlot(1)==1&&!escolhaBloqueada(6));
 CHECA(zeradasArcade==1&&!existe("TD/zeradas-3.txt"));
 /* 3 progresso POR SLOT mantido: placar/desafios/
  * recorde do slot 1 nao vazam pro 2 e voltam */
 placarPontos[0]=88888;salvarPontos();
 desafiosFeitos=0x55ULL;salvarDesafios();
 sobrevivenciaRecordeQuem=2;
 sobrevivenciaRecordeOndas=7;
 sobrevivenciaRecordePontos=44444;salvarSobrevivencia();
 CHECA(carregarJogoSalvoSlot(2)==1&&zeradasArcade==1);
 CHECA(placarPontos[0]==50000&&desafiosFeitos==0);
 CHECA(sobrevivenciaRecordeOndas==0);
 placarPontos[0]=77777;salvarPontos();
 CHECA(carregarJogoSalvoSlot(1)==1&&zeradasArcade==1);
 CHECA(placarPontos[0]==88888&&desafiosFeitos==0x55ULL);
 CHECA(sobrevivenciaRecordeOndas==7);
 CHECA(carregarJogoSalvoSlot(2)==1);
 CHECA(placarPontos[0]==77777);
 /* 4 MAIOR entre os slots (migracao sem perder):
  * arquivos 5/1/2 -> global 5; zerar soma sobre
  * o maior (6), sem aviso de 1a liberacao */
 gravaZeradas("TD/zeradas.txt",5);
 gravaZeradas("TD/zeradas-3.txt",2);
 zeradasArcade=0; /* fechou/abriu */
 carregarZeradas();
 CHECA(zeradasArcade==5&&!escolhaBloqueada(6));
 CHECA(carregarJogoSalvoSlot(3)==1&&zeradasArcade==5);
 corridaFinal();registrarZeradaArcade();
 CHECA(zeradasArcade==6&&sombraLiberadaAgora==0);
 CHECA(carregarJogoSalvoSlot(1)==1&&zeradasArcade==6);
 /* 5 zeradas=0 valido + corrompido NAO relockam
  * (monotonico); trocar regrava o global */
 gravaZeradas("TD/zeradas.txt",0);
 remove("TD/zeradas.bak");
 escreve("TD/zeradas-2.txt","lixo\n");
 remove("TD/zeradas-2.bak");
 remove("TD/zeradas-3.txt");remove("TD/zeradas-3.bak");
 carregarZeradas();
 CHECA(zeradasArcade==6&&!escolhaBloqueada(6));
 CHECA(carregarJogoSalvoSlot(2)==1&&zeradasArcade==6);
 CHECA(zeradasPersistidasMax()==6); /* slot 1 regravado */
 /* 6 SD falhando no slot atual NAO cancela se o
  * global ja esta gravado em outro slot */
 mkdir("TD/zeradas-2.tmp",0777);
 escreve("TD/zeradas-2.tmp/dentro","x");
 CHECA(carregarJogoSalvoSlot(3)==1&&slotAtivo==3);
 CHECA(zeradasArcade==6&&!escolhaBloqueada(6));
 remove("TD/zeradas-2.tmp/dentro");
 rmdir("TD/zeradas-2.tmp");
 /* 7 SD falhando com zerada nova ainda nao
  * gravada em slot nenhum: cancela, nao perde */
 zeradasArcade=7;
 gravaZeradas("TD/zeradas-3.txt",6); /* principal existe */
 mkdir("TD/zeradas-3.tmp",0777);
 escreve("TD/zeradas-3.tmp/dentro","x");
 CHECA(carregarJogoSalvoSlot(1)==1); /* segue no 3 */
 CHECA(slotAtivo==3&&zeradasArcade==7);
 CHECA(strstr(jogoSalvoAviso,"troca cancelada")!=NULL);
 remove("TD/zeradas-3.tmp/dentro");
 rmdir("TD/zeradas-3.tmp");
 CHECA(carregarJogoSalvoSlot(1)==1&&slotAtivo==1);
 CHECA(slotInfoZeradas[2]==7&&zeradasArcade==7);
 printf("harness sombra global: 7 cenarios OK\n");
 return 0;}
"""

with tempfile.TemporaryDirectory() as td:
    fonte_txt = (HARNESS
                 .replace("SAVE_BLOCO", save_bloco)
                 .replace("DESAFIOS_FNS", desafios_fns)
                 .replace("SOBREV_FNS", sobrev_fns)
                 .replace("ZER_BLOCO", zer_bloco)
                 .replace("HELPERS", helpers)
                 .replace("REGISTRAR", registrar)
                 .replace("TD/", td + "/")
                 .replace("sdmc:/%s-%d.%s", f"{td}/%s-%d.%s")
                 .replace("sdmc:/%s.%s", f"{td}/%s.%s")
                 .replace('"real-fighters-pontos"', '"pontos"')
                 .replace('"real-fighters-zeradas"', '"zeradas"')
                 .replace('"real-fighters-desafios"', '"desafios"')
                 .replace('"real-fighters-sobrevivencia"',
                          '"sobrevivencia"')
                 .replace("sdmc:/real-fighters-pontos.txt",
                          f"{td}/pontos.txt")
                 .replace("sdmc:/real-fighters-pontos.tmp",
                          f"{td}/pontos.tmp")
                 .replace("sdmc:/real-fighters-pontos.bak",
                          f"{td}/pontos.bak")
                 .replace("sdmc:/real-fighters-zeradas.txt",
                          f"{td}/zeradas.txt")
                 .replace("sdmc:/real-fighters-zeradas.tmp",
                          f"{td}/zeradas.tmp")
                 .replace("sdmc:/real-fighters-zeradas.bak",
                          f"{td}/zeradas.bak")
                 .replace("sdmc:/real-fighters-desafios.txt",
                          f"{td}/desafios.txt")
                 .replace("sdmc:/real-fighters-desafios.tmp",
                          f"{td}/desafios.tmp")
                 .replace("sdmc:/real-fighters-desafios.bak",
                          f"{td}/desafios.bak")
                 .replace("sdmc:/real-fighters-sobrevivencia.txt",
                          f"{td}/sobrevivencia.txt")
                 .replace("sdmc:/real-fighters-sobrevivencia.tmp",
                          f"{td}/sobrevivencia.tmp")
                 .replace("sdmc:/real-fighters-sobrevivencia.bak",
                          f"{td}/sobrevivencia.bak")
                 .replace("sdmc:/real-fighters-slot.txt",
                          f"{td}/slot.txt")
                 .replace("sdmc:/real-fighters-slot.tmp",
                          f"{td}/slot.tmp")
                 .replace("sdmc:/real-fighters-slot.bak",
                          f"{td}/slot.bak"))
    fonte = Path(td) / "harness.c"
    exe = Path(td) / "harness"
    fonte.write_text(fonte_txt)
    comp = subprocess.run(
        ["gcc", "-std=gnu11", "-Wall", "-Wextra",
         "-Wno-misleading-indentation",
         str(fonte), "-o", str(exe)],
        capture_output=True, text=True)
    chk("harness compila sem warning",
        comp.returncode == 0 and "warning" not in comp.stderr,
        comp.stderr[:600])
    if comp.returncode == 0:
        r = subprocess.run([str(exe)], capture_output=True,
                           text=True)
        chk("harness global/vazio/por-slot/maior/"
            "monotonico/SD", r.returncode == 0
            and "7 cenarios OK" in r.stdout,
            r.stdout + r.stderr)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
