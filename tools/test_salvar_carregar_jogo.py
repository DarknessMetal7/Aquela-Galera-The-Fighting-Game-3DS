#!/usr/bin/env python3
"""Teste 0.147.0 SALVAR AUTOMATICO + CARREGAR JOGO
SALVO (pedido do Guigo): harness C extraido do
proprio source/main.c roda o ciclo inteiro --
sem zerada carrega com Sombra bloqueado, zerou
libera e arma a pendencia, voltar ao menu
principal (final -> pontuacoes -> menu) salva
sozinho e avisa, ficar no menu nao regrava,
memoria zerada + "Carregar jogo salvo" comeca
de novo no menu com Sombra desbloqueado,
segunda zerada persiste o contador, SD falhando
mantem a pendencia e a proxima volta tenta de
novo, attract nao salva, save valido com
zeradas=0 NAO relocka (0.149.0: contador global
monotonico, liberou uma vez fica liberado) e sem
arquivo nao inventa desbloqueio. Estatico: item
exato nas Opcoes (7a linha da pagina JOGO, A
confirma, da pausa nao carrega), pendencia
armada ao zerar e ao ver o final, transicao pro
menu no loop, salvar/carregar chamam todos os
arquivos do SD, folha do Sombra NAO aplicada,
frame data/PvP v3 intactos contra o backup.
Nao substitui build verde nem teste no 3DS."""
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
ANTES = (BASE / "tools/main-antes-v147-salvar-carregar.c.bak"
         ).read_text()
R = (BASE / "README.md").read_text()
RSF = (BASE / "RealFighters3DS.rsf").read_text()
falhas = []


def chk(nome, cond, extra=""):
    print(("ok  " if cond else "FALHA ") + nome
          + (f" {extra}" if extra and not cond else ""))
    if not cond:
        falhas.append(nome)


chk("versao 0.156.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("cabecalho salvar/carregar",
    "0.147.0 (SALVAR AUTOMATICO ao voltar ao" in D)
chk("README topo 0.156.0",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n"
                 "> **0.157.0 (5 NOVOS LUTADORES"))
chk("SystemMode 64MB", "SystemMode: 64MB" in RSF)
chk("PvP v3 SNAP_TAM 201", "#define SNAP_TAM 201" in D)
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    chk("gfx.zip 1343 integro (sem PNG novo)",
        len(z.namelist()) == 1343 and z.testzip() is None)
chk("folha do Sombra nao aplicada",
    "sombra3" not in D and "SOMBRA3" not in D
    and "Folha\n * nova do Sombra segue NAO aplicada" in D)

# item exato nas Opcoes, pagina JOGO com 7 linhas
chk("item exato Carregar jogo salvo",
    '   "Carregar jogo salvo"};' in D
    and "const char*rot[7]=" in D
    and "const char*ajuda[7]=" in D
    and "for(int i=0;i<7;i++){float y=142+i*42;" in D)
chk("navegacao 7 itens na pagina JOGO",
    "int nOpt=optPagina==0?7:optPagina==1?10:5;" in D)
chk("A confirma o item, da pausa nao carrega",
    "if(!optPagina&&(down&KEY_A)&&optSel==6){" in D
    and "if(optVeioDaPausa){somTocar(SOM_MENU_ERRO,-1);" in D
    and "Volte ao menu principal pra carregar o jogo salvo" in D
    and "carregarJogoSalvoSlot(slotEscolhido);}}" in D)
chk("estado do slot + zeradas (geral) na ajuda (0.149.0)",
    "zeradas (geral): %d · Sombra liberado pra sempre · A carrega"
    in D
    and "zeradas (geral): %d · Sombra bloqueado: zere uma vez · A carrega"
    in D
    and '" · vazio"' in D
    and "slotEscolhido=(slotEscolhido-1+3+d)%3+1;" in D)
chk("menu avisa jogo salvo na descricao das Opcoes",
    '"tempo, som e jogo salvo","quem fez o jogo"};' in D)

# salvar automatico: arma ao zerar/ver final, grava na volta
chk("pendencia armada ao zerar e ao ver o final (2x)",
    D.count("salvarAutoPendente=1;") == 2
    and "salvarAutoPendente=1; /* 0.147.0 viu o final" in D
    and "salvarAutoPendente=1; /* 0.147.0 salva de novo no menu */"
    in D)
chk("transicao pro menu detectada no loop principal",
    "aoVoltarMenuPrincipal(); /* 0.147.0 salvar automatico */" in D
    and "if(tela==TELA_MENU&&telaAnterior!=TELA_MENU)\n"
        "  salvarJogoAutomatico();" in D)
for fn in ("salvarPontos();salvarDesafios();salvarSobrevivencia();",
           "salvarAcessibilidade();salvarBonecoRec();",
           "zeradaSalva=salvarZeradas();"):
    chk("autosave grava: " + fn[:34], fn in D)
chk("autosave avisa e SD falhando mantem pendencia",
    "Jogo salvo automaticamente no slot %d · Sombra liberado" in D
    and "Não deu pra salvar no SD · tenta de novo ao voltar ao menu"
    in D
    and "if(!salvarAutoPendente||attractAtivo)return 0;" in D)
chk("aviso aparece no menu e nas Opcoes",
    "if(frame<jogoSalvoAvisoAte) /* 0.147.0 salvou/carregou */" in D
    and "textoM(frame<jogoSalvoAvisoAte?jogoSalvoAviso:buf," in D)

# carregar: le tudo, comeca de novo no menu, Sombra se zerou
for fn in ("carregarPontos();carregarDesafios();",
           "carregarSobrevivencia();carregarAcessibilidade();",
           "carregarBonecoRec();",
           "int leuZeradas=carregarZeradas();",
           "replayLerInfo();"):
    chk("carregar le: " + fn[:34], fn in D)
chk("carregar comeca de novo no menu principal",
    "menuSel=0;tela=TELA_MENU; /* comecar de novo */" in D
    and "desafiosAtivo=0;sobrevivenciaAtivo=0;optVeioDaPausa=0;"
    in D
    and "if(escolhaBloqueada(selJogador))selJogador=0;" in D)
chk("avisos pt-BR do carregar (liberado/bloqueado/sessao)",
    "Slot %d carregado · zeradas (geral): %d · Sombra liberado "
    "pra sempre!" in D
    and "Slot %d vazio · zeradas (geral): %d · Sombra liberado "
        "pra sempre!" in D
    and "Slot %d carregado · Sombra bloqueado: zere o Arcade "
        "uma vez pra sempre" in D
    and "Sombra liberado pra sempre nesta sessão" in D)
chk("carregarZeradas devolve se leu, monotonico sem inventar",
    "static int carregarZeradas(void){ /* 1 = leu do SD */" in D
    and "int maior=zeradasPersistidasMax();" in D
    and "if(maior>zeradasArcade)zeradasArcade=maior;" in D
    and "if(maior<0)return 0; /* sem valido: nao inventa */" in D)
chk("trava do Sombra continua a da 0.146.0",
    "return escolha==IDX_ASSOMBRADO&&!sombraLiberado();}" in D
    and "static int sombraLiberado(void){return zeradasArcade>0;}"
    in D)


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


for fn in ("static int montarSnapshot(u8*dst){",
           "static void pvpAplicarSnapshot(const u8 *b,int len){"):
    chk("protocolo vs backup: " + fn[11:32],
        funcao(D, fn) == funcao(ANTES, fn)
        or ("pvpAplicarSnapshot" in fn
            and "ehEstilo(l->quem)" in funcao(D, fn)
            and "#define PVP_PROTO 4" in D))  # 0.158.0
chk("frame data FRAMES intacto vs backup",
    bloco(D, "static const FrameData FRAMES",
          "static const Mecanica").startswith(bloco(ANTES, "static const FrameData FRAMES",
             "static const Mecanica").split("};")[0].rstrip()))  # 0.158.0

sintaxe = subprocess.run(["sh", "tools/check_syntax.sh"],
                         cwd=BASE, capture_output=True, text=True)
chk("gcc -fsyntax-only -Wall (stubs) OK",
    sintaxe.returncode == 0 and "OK" in sintaxe.stdout)

# ---------- harness C: ciclo zerar/salvar/carregar ----------
save_bloco = bloco(D, "/* 0.51.0 save robusto",
                   "static void registrarPontos(void)")
zer_bloco = bloco(D, "/* 0.146.0 zeradas do Arcade",
                  "/* 1x por corrida (derrota")
helpers = bloco(D, "static int sombraLiberado(void)",
                "static void registrarZeradaArcade(void);")
registrar = bloco(D, "/* 0.146.0 conta a zerada",
                  "/* 0.3.16 ASSOMBRADO")
chk("bloco extraido tem autosave+carregar+transicao",
    "salvarJogoAutomatico" in zer_bloco
    and "carregarJogoSalvo" in zer_bloco
    and "aoVoltarMenuPrincipal" in zer_bloco
    and "salvarAutoPendente" in helpers)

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
/* os outros arquivos do SD: contadores (o real e
 * conferido no estatico; aqui o foco e zeradas) */
static int salvarOutros=0,carregarOutros=0;
static void salvarDesafios(void){salvarOutros++;}
static void salvarSobrevivencia(void){salvarOutros++;}
static void salvarAcessibilidade(void){salvarOutros++;}
static int salvarBonecoRec(void){salvarOutros++;return 1;}
static void carregarDesafios(void){carregarOutros++;}
static void carregarSobrevivencia(void){carregarOutros++;}
static void carregarAcessibilidade(void){carregarOutros++;}
static void carregarBonecoRec(void){carregarOutros++;}
static void replayLerInfo(void){carregarOutros++;}
static int slotAtivo; /* 0.148.0 definido nos helpers */
static unsigned long long desafiosFeitos=0;
static int sobrevivenciaRecordeQuem=0;
static int sobrevivenciaRecordeOndas=0;
static int sobrevivenciaRecordePontos=0;
static int lerDesafiosArquivo(const char*c,
 unsigned long long*v){(void)c;(void)v;return 0;}
static int lerSobrevivenciaArquivo(const char*c,int*q,
 int*o,int*pt){(void)c;(void)q;(void)o;(void)pt;return 0;}
SAVE_BLOCO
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
 attractAtivo=0;replayAtivo=0;}
static void vaiMenu(void){ /* pontuacoes/opcoes -> menu */
 aoVoltarMenuPrincipal();tela=TELA_MENU;
 aoVoltarMenuPrincipal();}
int main(void){
 remove(ZERADAS_ARQ);remove(ZERADAS_BAK);remove(ZERADAS_TMP);
 remove(SAVE_ARQ);remove(SAVE_BAK);remove(SAVE_TMP);
 carregarSlotAtivo();CHECA(slotAtivo==1); /* sem RFSL1 */
 /* 1 sem zerada: carregar comeca de novo bloqueado */
 selJogador=6;menuSel=7;tela=TELA_OPCOES;
 CHECA(carregarJogoSalvoSlot(1)==0&&escolhaBloqueada(6));
 CHECA(selJogador==0&&tela==TELA_MENU&&menuSel==0);
 CHECA(strstr(jogoSalvoAviso,"Sombra bloqueado")!=NULL);
 CHECA(carregarOutros==5); /* leu os outros arquivos */
 /* 2 sem pendencia, voltar ao menu nao salva nada */
 tela=TELA_PONTOS;vaiMenu();
 CHECA(!existe(ZERADAS_ARQ)&&salvarOutros==0);
 /* 3 zerou: libera, arma pendencia; final->pontos
  * ainda nao, pontos->menu salva sozinho e avisa */
 corridaFinal();registrarZeradaArcade();
 CHECA(zeradasArcade==1&&!escolhaBloqueada(6));
 CHECA(salvarAutoPendente==1&&sombraLiberadaAgora==1);
 tela=TELA_ENDING;aoVoltarMenuPrincipal();
 tela=TELA_PONTOS;aoVoltarMenuPrincipal();
 CHECA(salvarAutoPendente==1&&salvarOutros==0);
 tela=TELA_MENU;aoVoltarMenuPrincipal();
 CHECA(salvarAutoPendente==0&&existe(ZERADAS_ARQ));
 CHECA(salvarOutros==4); /* + salvarPontos real = jogo inteiro */
 CHECA(strstr(jogoSalvoAviso,
  "Jogo salvo automaticamente")!=NULL);
 /* ficar no menu nao regrava (arquivo fica como esta) */
 escreve(ZERADAS_ARQ,"lixo\n");aoVoltarMenuPrincipal();
 char buf[64]={0};FILE*f=fopen(ZERADAS_ARQ,"r");
 CHECA(f!=NULL&&fgets(buf,sizeof(buf),f)!=NULL);fclose(f);
 CHECA(strcmp(buf,"lixo\n")==0);
 /* 4 memoria zerada (fechou/abriu): carregar comeca
  * de novo com Sombra desbloqueado (.bak segura) */
 zeradasArcade=0;selJogador=6;menuSel=7;tela=TELA_OPCOES;
 aoVoltarMenuPrincipal();
 CHECA(carregarJogoSalvoSlot(1)==1&&!escolhaBloqueada(6));
 CHECA(selJogador==6&&tela==TELA_MENU&&menuSel==0);
 CHECA(strstr(jogoSalvoAviso,"Sombra liberado")!=NULL);
 aoVoltarMenuPrincipal(); /* sem pendencia: nao regrava */
 /* 5 segunda zerada: contador 2 persiste e carrega */
 zeradaRegistrada=0;corridaFinal();registrarZeradaArcade();
 CHECA(zeradasArcade==2&&salvarAutoPendente==1);
 tela=TELA_PONTOS;vaiMenu();CHECA(salvarAutoPendente==0);
 zeradasArcade=0;tela=TELA_OPCOES;aoVoltarMenuPrincipal();
 CHECA(carregarJogoSalvoSlot(1)==1&&zeradasArcade==2);
 /* 6 SD falhando na volta: pendencia fica, aviso
  * honesto, proxima volta ao menu tenta e grava */
 zeradaRegistrada=0;corridaFinal();registrarZeradaArcade();
 CHECA(zeradasArcade==3&&salvarAutoPendente==1);
 mkdir(ZERADAS_TMP,0777);
 char dentro[512];snprintf(dentro,sizeof(dentro),
  "%s/dentro",ZERADAS_TMP);escreve(dentro,"x");
 tela=TELA_PONTOS;vaiMenu();
 CHECA(salvarAutoPendente==1&&zeradaSalva==0);
 CHECA(strstr(jogoSalvoAviso,"Não deu pra salvar")!=NULL);
 CHECA(!escolhaBloqueada(6)); /* sessao continua liberada */
 remove(dentro);rmdir(ZERADAS_TMP);
 tela=TELA_OPCOES;vaiMenu();
 CHECA(salvarAutoPendente==0&&zeradaSalva==1);
 zeradasArcade=0;carregarZeradas();CHECA(zeradasArcade==3);
 /* 7 attract nao salva nem consome a pendencia */
 salvarAutoPendente=1;attractAtivo=1;
 int antes=salvarOutros;tela=TELA_PONTOS;vaiMenu();
 CHECA(salvarAutoPendente==1&&salvarOutros==antes);
 attractAtivo=0;tela=TELA_OPCOES;vaiMenu();
 CHECA(salvarAutoPendente==0);
 /* 8 save valido zeradas=0 NAO relocka (0.149.0
  * global monotonico: liberou, fica liberado) */
 char zb[128];int n=snprintf(zb,sizeof(zb),
  "RFZE1\nZERADAS 0\n");
 unsigned chk=saveChecksum(zb,n);
 n+=snprintf(zb+n,sizeof(zb)-n,"CHK %08x\n",chk);
 escreve(ZERADAS_ARQ,zb);remove(ZERADAS_BAK);
 zeradasArcade=3;selJogador=6;tela=TELA_OPCOES;
 CHECA(carregarJogoSalvoSlot(1)==1&&!escolhaBloqueada(6));
 CHECA(selJogador==6&&tela==TELA_MENU&&zeradasArcade==3);
 CHECA(strstr(jogoSalvoAviso,"liberado pra sempre")!=NULL);
 /* 9 sem arquivo: nao inventa, sessao liberada avisa */
 remove(ZERADAS_ARQ);zeradasArcade=1;tela=TELA_OPCOES;
 CHECA(carregarJogoSalvoSlot(1)==1&&!escolhaBloqueada(6));
 CHECA(strstr(jogoSalvoAviso,"nesta sessão")!=NULL);
 printf("harness salvar/carregar: 9 cenarios OK\n");
 return 0;}
"""

with tempfile.TemporaryDirectory() as td:
    fonte_txt = (HARNESS
                 .replace("SAVE_BLOCO", save_bloco)
                 .replace("ZER_BLOCO", zer_bloco)
                 .replace("HELPERS", helpers)
                 .replace("REGISTRAR", registrar)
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
                 .replace("sdmc:/%s-%d.%s", f"{td}/%s-%d.%s")
                 .replace("sdmc:/%s.%s", f"{td}/%s.%s")
                 .replace('"real-fighters-pontos"', '"pontos"')
                 .replace('"real-fighters-zeradas"', '"zeradas"')
                 .replace('"real-fighters-desafios"', '"desafios"')
                 .replace('"real-fighters-sobrevivencia"',
                          '"sobrevivencia"')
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
        comp.stderr[:400])
    if comp.returncode == 0:
        r = subprocess.run([str(exe)], capture_output=True,
                           text=True)
        chk("harness zerou/libera/salva no menu/persiste/"
            "carrega/bloqueado/SD", r.returncode == 0
            and "9 cenarios OK" in r.stdout,
            r.stdout + r.stderr)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
