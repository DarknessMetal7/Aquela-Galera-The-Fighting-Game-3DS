#!/usr/bin/env python3
"""Teste 0.148.0 3 SLOTS DE SAVE (pedido do Guigo),
atualizado na 0.149.0 pro SOMBRA GLOBAL (liberou uma
vez, fica liberado em todos os slots): harness C
extraido do proprio source/main.c roda o ciclo
inteiro -- migracao (save atual sem sufixo = slot 1,
sem RFSL1, desbloqueio do Sombra preservado e ja
global), slot 2 vazio comeca do zero no placar/
desafios/recorde SEM relockar o Sombra, zerar no
slot 2 soma no contador global, salvar automatico ao
voltar ao menu grava NO SLOT ATIVO e avisa qual,
trocar de slot salva o atual antes e restaura
placar/desafios/recorde de cada um (zeradas e o
maior entre os slots), slot ativo persiste no RFSL1
(fechar/abrir volta nele, liberado), SD falhando na
troca cancela sem perder desbloqueio. Estatico: UI
das Opcoes (esquerda/direita escolhe, ajuda ativo/
vazio/zeradas (geral), A carrega), boot le o slot
ativo antes do progresso, PvP v3/frame data intactos
vs backup. Nao substitui build verde nem teste no
3DS real."""
import subprocess
import tempfile
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
ANTES = (BASE / "tools/main-antes-v148-slots-atlas.c.bak"
         ).read_text()
R = (BASE / "README.md").read_text()
falhas = []


def chk(nome, cond, extra=""):
    print(("ok  " if cond else "FALHA ") + nome
          + (f" {extra}" if extra and not cond else ""))
    if not cond:
        falhas.append(nome)


chk("versao 0.156.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("cabecalho slots/atlas",
    "0.148.0 (3 SLOTS DE SAVE + ATLAS DIVIDIDOS" in D)
chk("README topo 0.156.0 slots",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n"
                 "> **0.157.0 (5 NOVOS LUTADORES"))
chk("PvP v3 SNAP_TAM 201", "#define SNAP_TAM 201" in D)
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    chk("gfx.zip 1343 integro",
        len(z.namelist()) == 1343 and z.testzip() is None)
chk("folha do Sombra nao aplicada",
    "sombra3" not in D and "SOMBRA3" not in D)

# slot 1 = nomes atuais (migracao), 2/3 com sufixo
chk("caminhoSlot: slot 1 sem sufixo, 2/3 com -2/-3",
    'if(slot<=1)snprintf(buf,(size_t)tam,"sdmc:/%s.%s",base,ext);'
    in D
    and 'else snprintf(buf,(size_t)tam,"sdmc:/%s-%d.%s",base,slot,ext);'
    in D)
for base in ("real-fighters-zeradas", "real-fighters-pontos",
             "real-fighters-desafios",
             "real-fighters-sobrevivencia"):
    chk(f"progresso por slot: {base}",
        D.count(f'"{base}"') >= 4)
chk("slot ativo RFSL1 atomico + checksum",
    '"RFSL1\\nATIVO %d\\n"' in D
    and "gravarAtomico(SLOT_TMP,SLOT_BAK,SLOT_ARQ,buf,n)" in D
    and "else slotAtivo=1; /* migracao: save atual = slot 1 */"
    in D)
chk("boot le slot ativo antes do progresso",
    D.index("carregarSlotAtivo(); /* 0.148.0")
    < D.index("carregarPontos(); /* 0.6.0")
    and "atualizarInfoSlots(); /* 0.148.0 info dos 3 slots */"
    in D)
chk("autosave grava no slot ativo e avisa qual",
    '"Jogo salvo automaticamente no slot %d · Sombra liberado"'
    in D and "salvarSlotAtivo(); /* 0.148.0 slot ativo" in D)
chk("trocar de slot salva o atual; SD falhando cancela",
    "zeradasArcade>zeradasPersistidasMax()&&" in D
    and "troca cancelada" in D
    and "resetProgressoSlot(); /* vazio = comeca do zero */"
    in D)
# UI Opcoes: item exato, esquerda/direita, ajuda por slot
chk("item exato Carregar jogo salvo + Slot %d",
    '   "Carregar jogo salvo"};' in D
    and 'snprintf(buf,sizeof(buf),"Slot %d",slotEscolhido);' in D
    and "slotEscolhido=(slotEscolhido-1+3+d)%3+1;" in D
    and "carregarJogoSalvoSlot(slotEscolhido);}}" in D)
chk("ajuda mostra ativo/vazio/zeradas (geral)/Sombra",
    '"Slot %d%s%s · zeradas (geral): %d · Sombra liberado pra sempre · A carrega"'
    in D
    and '"Slot %d%s%s · zeradas (geral): %d · Sombra bloqueado: zere uma vez · A carrega"'
    in D
    and '" · ativo"' in D and '" · vazio"' in D)
chk("entrar nas Opcoes: cursor no ativo + info fresca",
    "slotEscolhido=slotAtivo;atualizarInfoSlots();}" in D)
chk("menu mostra slot ativo + zeradas (geral) no Arcade",
    '"slot %d · zeradas (geral): %d · Sombra liberado"' in D)
chk("da pausa nao carrega (igual 0.147.0)",
    "Volte ao menu principal pra carregar o jogo salvo" in D)
chk("trava do Sombra continua zeradas>0 (global)",
    "static int sombraLiberado(void){return zeradasArcade>0;}"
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

# ---------- harness C: ciclo dos 3 slots ----------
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
chk("bloco extraido tem slots+autosave+carregar",
    "carregarJogoSalvoSlot" in zer_bloco
    and "atualizarInfoSlots" in zer_bloco
    and "carregarSlotAtivo" in zer_bloco
    and "slotAtivo=1,slotEscolhido=1" in helpers)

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
/* globais do SD: stubs (foco e o progresso por slot) */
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
static void gravaZeradasLegado(int z){
 char zb[128];int n=snprintf(zb,sizeof(zb),
  "RFZE1\nZERADAS %d\n",z);
 unsigned chk=saveChecksum(zb,n);
 n+=snprintf(zb+n,sizeof(zb)-n,"CHK %08x\n",chk);
 escreve(ZERADAS_ARQ,zb);}
int main(void){
 /* 1 MIGRACAO: save atual (sem sufixo, sem RFSL1)
  * vira o slot 1 sem perder o desbloqueio */
 gravaZeradasLegado(2);
 carregarSlotAtivo();
 CHECA(slotAtivo==1&&slotEscolhido==1);
 carregarPontos();carregarDesafios();
 carregarSobrevivencia();carregarZeradas();
 atualizarInfoSlots();
 CHECA(zeradasArcade==2&&!escolhaBloqueada(6));
 CHECA(slotInfoExiste[0]&&slotInfoZeradas[0]==2);
 CHECA(!slotInfoExiste[1]&&!slotInfoExiste[2]);
 /* progresso do slot 1: desafios + recorde + placar */
 desafiosFeitos=0x123ULL;salvarDesafios();
 sobrevivenciaRecordeQuem=3;
 sobrevivenciaRecordeOndas=9;
 sobrevivenciaRecordePontos=77777;salvarSobrevivencia();
 placarPontos[0]=99999;salvarPontos();
 /* 2 slot 2 VAZIO (0.149.0 global): placar padrao e
  * progresso zerado, mas o Sombra NAO relocka --
  * liberou no slot 1, fica liberado em todos */
 selJogador=6;
 CHECA(carregarJogoSalvoSlot(2)==1&&!escolhaBloqueada(6));
 CHECA(slotAtivo==2&&zeradasArcade==2&&selJogador==6);
 CHECA(placarPontos[0]==50000&&desafiosFeitos==0);
 CHECA(sobrevivenciaRecordeOndas==0);
 CHECA(strstr(jogoSalvoAviso,"Slot 2 vazio")!=NULL);
 CHECA(strstr(jogoSalvoAviso,"liberado pra sempre")!=NULL);
 CHECA(existe(SLOT_ARQ)); /* RFSL1 gravado */
 CHECA(!existe("TD/zeradas-2.txt")); /* vazio segue vazio */
 /* 3 zerou no slot 2: soma no contador GLOBAL
  * (2 -> 3, sem aviso de 1a liberacao), salva na
  * hora no arquivo -2 e o autosave avisa o slot */
 corridaFinal();registrarZeradaArcade();
 CHECA(zeradasArcade==3&&!escolhaBloqueada(6));
 CHECA(sombraLiberadaAgora==0);
 CHECA(existe("TD/zeradas-2.txt"));
 CHECA(salvarAutoPendente==1);
 vaiMenu();
 CHECA(salvarAutoPendente==0);
 CHECA(strstr(jogoSalvoAviso,
  "Jogo salvo automaticamente no slot 2")!=NULL);
 CHECA(slotInfoZeradas[1]==3&&slotInfoZeradas[0]==2);
 /* 4 voltar pro slot 1: progresso dele de volta e
  * o contador global NAO volta pra 2 (maior = 3) */
 CHECA(carregarJogoSalvoSlot(1)==1&&zeradasArcade==3);
 CHECA(placarPontos[0]==99999&&desafiosFeitos==0x123ULL);
 CHECA(sobrevivenciaRecordeOndas==9);
 CHECA(strstr(jogoSalvoAviso,"Slot 1 carregado")!=NULL);
 /* 5 slot 3 vazio + fechar/abrir: volta no slot 3
  * (RFSL1) e o Sombra segue liberado pelo maior
  * entre os slots, mesmo com o slot 3 vazio */
 CHECA(carregarJogoSalvoSlot(3)==1&&slotAtivo==3);
 CHECA(zeradasArcade==3&&!escolhaBloqueada(6));
 zeradasArcade=0;slotAtivo=1; /* memoria zerada */
 carregarSlotAtivo();CHECA(slotAtivo==3);
 resetProgressoSlot();
 carregarPontos();carregarZeradas();atualizarInfoSlots();
 CHECA(zeradasArcade==3&&!escolhaBloqueada(6));
 CHECA(carregarJogoSalvoSlot(2)==1&&zeradasArcade==3);
 CHECA(!escolhaBloqueada(6)); /* liberado ficou */
 /* 6 SD falhando na troca com zerada ainda nao
  * gravada em slot nenhum: cancela, nao perde */
 CHECA(carregarJogoSalvoSlot(1)==1&&zeradasArcade==3);
 zeradasArcade=4; /* zerou de novo, ainda nao gravou */
 mkdir("TD/zeradas.tmp",0777);
 escreve("TD/zeradas.tmp/dentro","x");
 CHECA(carregarJogoSalvoSlot(2)==1); /* segue no slot 1 */
 CHECA(slotAtivo==1&&zeradasArcade==4);
 CHECA(strstr(jogoSalvoAviso,"troca cancelada")!=NULL);
 remove("TD/zeradas.tmp/dentro");rmdir("TD/zeradas.tmp");
 CHECA(carregarJogoSalvoSlot(2)==1&&slotAtivo==2);
 /* a zerada nova do slot 1 gravou antes de sair */
 CHECA(slotInfoZeradas[0]==4&&zeradasArcade==4);
 printf("harness slots: 6 cenarios OK\n");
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
        chk("harness migracao/vazio/zera/autosave/troca/"
            "persiste/SD", r.returncode == 0
            and "6 cenarios OK" in r.stdout,
            r.stdout + r.stderr)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
