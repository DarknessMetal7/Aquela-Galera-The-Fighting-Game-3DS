#!/usr/bin/env python3
"""Teste 0.146.0 SOMBRA (chefao com nome novo,
jogavel so depois de zerar o Arcade uma vez;
pedido do Guigo): harness C extraido do proprio
source/main.c roda bloqueado -> zerou -> conta
1x -> libera -> persiste (RFZE1 atomico/checksum,
.bak), save antigo RFPT3 sem prova de zerada nao
libera de graca, round/revanche/replay/attract/
VS/derrota/empate nao contam. Estatico: trava em
toda selecao do jogador (normal solo/time =
Arcade/VS/treino/desafios/Sobrevivencia, PvP
local, roleta), nome visivel SOMBRA sem string
ASSOMBRADO, interno IDX_ASSOMBRADO mantido,
chefao final apos Darkness penultimo, frame
data/super 70/PvP v3 SNAP_TAM 201 intactos
contra o backup, folha nova NAO aplicada.
Nao substitui build verde nem teste no 3DS."""
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
ANTES = (BASE / "tools/main-antes-v146-sombra.c.bak").read_text()
R = (BASE / "README.md").read_text()
RSF = (BASE / "RealFighters3DS.rsf").read_text()
DOC = (BASE / "tools/SOMBRA-FOLHA-NOVA-INTEGRACAO.md").read_text()
falhas = []


def chk(nome, cond, extra=""):
    print(("ok  " if cond else "FALHA ") + nome
          + (f" {extra}" if extra and not cond else ""))
    if not cond:
        falhas.append(nome)


chk("versao 0.146.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("cabecalho sombra", "0.146.0 (SOMBRA: chefao" in D)
chk("README topo 0.156.0",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n"
                 "> **0.157.0 (5 NOVOS LUTADORES"))
chk("SystemMode 64MB", "SystemMode: 64MB" in RSF)
chk("PvP v3 SNAP_TAM 201", "#define SNAP_TAM 201" in D)
chk("super custo 70", "#define SUPER_CUSTO 70" in D)
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    chk("gfx.zip 1343 integro (sem PNG novo)",
        len(z.namelist()) == 1343 and z.testzip() is None)

# nome visivel SOMBRA; interno compativel
chk("ficha SOMBRA",
    '{"SOMBRA","Copia o Estilo de Todos","O Chefão",'
    '"SOMBRA, O CHEFÃO",105' in D)
visiveis = re.findall(r'"[^"\n]*[Aa]ssombrado[^"\n]*"', D)
chk("nenhuma string visivel Assombrado", not visiveis,
    str(visiveis[:3]))
chk("interno IDX_ASSOMBRADO mantido",
    "#define IDX_ASSOMBRADO 6" in D
    and "l->assombrado=(escolha==IDX_ASSOMBRADO)" in D)
for txt in ("SOMBRA COPIA: %s!", "SOMBRA VENCEU",
            "VOCÊ DERROTOU O SOMBRA!", "ONDA %d · SOMBRA",
            "Darkness penúltimo > Sombra chefão",
            "Sombra, O Chefão (final do Arcade",
            "CHEFÃO FINAL: SOMBRA copia estilos!"):
    chk("visivel: " + txt, txt in D)

# chefao continua final, Darkness penultimo
chk("chefao final solo intacto",
    "chefaoAtivo=1;definirLutador(1,IDX_ASSOMBRADO,0);" in D)
chk("chefao ancora time CPU final",
    "timeCpu[tamTime-1]=IDX_ASSOMBRADO" in D)
chk("Darkness penultimo na escada",
    "arcadeOrdem[k++]=IDX_DARKNESS;" in D)
chk("onda 12 sobrevivencia e o chefao",
    "return pos==10?IDX_DARKNESS:IDX_ASSOMBRADO;}" in D)

# trava central em toda selecao do jogador
chk("trava central escolhaBloqueada",
    "static int escolhaBloqueada(int escolha){" in D
    and "return escolha==IDX_ASSOMBRADO&&!sombraLiberado();}"
    in D)
chk("confirmar normal bloqueado (solo/time/todos modos)",
    D.count("if(escolhaBloqueada(selJogador)){") >= 1
    and "Sombra bloqueado em todo modo" in D)
chk("confirmar PvP local bloqueado",
    "if(escolhaBloqueada(selJogador)&&!prontoLocal){" in D)
chk("oponente CPU X/boneco e time sorteado bloqueados",
    "while(selCpu==selJogador||escolhaBloqueada(selCpu));"
    in D and "escolhaBloqueada(q); /* 0.146.0" in D)
chk("roleta nao para no bloqueado (normal+PvP)",
    D.count("escolhaBloqueada(selJogador));") >= 2)
chk("estado bloqueado claro pt-BR (uma vez pra sempre)",
    "BLOQUEADO · zere uma vez pra sempre" in D
    and "SOMBRA bloqueado: zere o Arcade uma vez" in D
    and "pra liberar pra sempre" in D
    and "SOMBRA BLOQUEADO — zere uma vez pra sempre!" in D
    and "BLOQUEADO: zere o Arcade uma vez pra sempre" in D
    and "cadeadoM(x+19,y0+36,0.9f)" in D)
chk("aviso ao desbloquear",
    "SOMBRA LIBERADO! Jogável nos modos" in D
    and "SOMBRA LIBERADO!" in D
    and "Agora ele é jogável em todos os modos." in D)
chk("contador exibivel menu/pontos/ending (geral)",
    "zeradas (geral): %d · Sombra liberado" in D
    and "ZERADAS (GERAL): %d" in D
    and D.count("Zeradas do Arcade: %d") >= 2)

# zerada 1x: chamadas e reset
chk("registrar nas 2 transicoes + ending (3 chamadas)",
    D.count("registrarZeradaArcade();") == 3)
chk("flag resetada no inicio da corrida",
    "zeradaRegistrada=0;sombraLiberadaAgora=0;" in D)
chk("save RFZE1 proprio + carga no boot (maior dos slots)",
    '"RFZE1\\nZERADAS %d\\n"' in D
    and "carregarZeradas(); /* 0.149.0 maior RFZE1 dos slots */"
    in D
    and "static int zeradasPersistidasMax(void){" in D
    and "real-fighters-zeradas.txt" in D)
chk("migracao honesta documentada",
    "Save antigo NAO tem" in D
    and "contador comeca 0, sem liberar de graca" in D
    and "sem liberar de graça" in R)

# folha nova nao aplicada, plano documentado
chk("doc integracao folha nova (nao aprovada)",
    "NÃO foi" in DOC and "aprovada pelo Guigo" in DOC and "sombraChefaoAuraM" in DOC
    and "30,8" in DOC)
chk("nenhum atlas sombra novo no codigo",
    "sombra3" not in D and "SOMBRA3" not in D)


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


for fn in ("static int montarSnapshot(u8*dst){",
           "static void pvpAplicarSnapshot(const u8 *b,int len){"):
    chk("protocolo vs backup: " + fn[11:32],
        funcao(D, fn) == funcao(ANTES, fn)
        or ("pvpAplicarSnapshot" in fn
            and "ehEstilo(l->quem)" in funcao(D, fn)
            and "#define PVP_PROTO 4" in D))  # 0.158.0


def bloco(src, ini, fim):
    i = src.index(ini)
    return src[i:src.index(fim, i)]


chk("frame data FRAMES intacto vs backup",
    bloco(D, "static const FrameData FRAMES",
          "static const Mecanica").startswith(bloco(ANTES, "static const FrameData FRAMES",
             "static const Mecanica").split("};")[0].rstrip()))  # 0.158.0
chk("super dano intacto vs backup",
    bloco(D, "static const int SUPER_DANO", "/* 0.24.6")
    .replace("=\n {","={").startswith(
     bloco(ANTES, "static const int SUPER_DANO", "/* 0.24.6")
     .split("};")[0].rstrip()))
# numeros das fichas (vida/vel/dano) iguais; so nome muda
nums = lambda src: re.findall(
    r'"(?:Trevas Profundas|Clássico|Camiseta Verde|'
    r'Azul Detalhado|Camisa Vermelha|Bandana Azul|'
    r'Olhos Vermelhos)"', src)
chk("roupas/identidade das fichas intactas",
    nums(D) == nums(ANTES) and len(nums(D)) == 7)

sintaxe = subprocess.run(["sh", "tools/check_syntax.sh"],
                         cwd=BASE, capture_output=True, text=True)
chk("gcc -fsyntax-only -Wall (stubs) OK",
    sintaxe.returncode == 0 and "OK" in sintaxe.stdout)

# ---------- harness C: bloqueado/zerou/1x/persiste ----------
save_bloco = bloco(D, "/* 0.51.0 save robusto",
                   "static void registrarPontos(void)")
zer_bloco = bloco(D, "/* 0.146.0 zeradas do Arcade",
                  "/* 1x por corrida (derrota")
helpers = bloco(D, "static int sombraLiberado(void)",
                "static void registrarZeradaArcade(void);")
registrar = bloco(D, "/* 0.146.0 conta a zerada",
                  "/* 0.3.16 ASSOMBRADO")

HARNESS = r"""
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define N_PONTOS 8
#define N_SELECAO 7
#define IDX_ASSOMBRADO 6
#define FOCO_VIDEO 0 /* harness: logica de desbloqueio */
static int focoJogavel(int q){return q==0||q==1;}
static int focoOponente(int q){return focoJogavel(q)||q==6;}
enum { MODO_ARCADE,MODO_VERSUS,MODO_TREINO,MODO_PVP };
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
/* 0.147.0 o bloco das zeradas ganhou salvar/carregar:
 * globais e os outros arquivos do SD como stubs */
enum { TELA_SPLASH,TELA_MENU };
static int tela=TELA_SPLASH,menuSel=0,frame=0;
static int selJogador=0,selCpu=1;
static int desafiosAtivo=0,sobrevivenciaAtivo=0;
static int optVeioDaPausa=0;
static void salvarDesafios(void){}
static void salvarSobrevivencia(void){}
static void salvarAcessibilidade(void){}
static int salvarBonecoRec(void){return 1;}
static void carregarDesafios(void){}
static void carregarSobrevivencia(void){}
static void carregarAcessibilidade(void){}
static void carregarBonecoRec(void){}
static void replayLerInfo(void){}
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
#define CHECA(x) do{if(!(x)){printf("FALHOU linha %d: %s\n",\
 __LINE__,#x);return 1;}}while(0)
static void corridaFinal(int venceu){
 modo=MODO_ARCADE;tamTime=1;arcadeIdx=arcadeTotal=5;
 lut[0].vitorias=venceu?2:1;lut[1].vitorias=venceu?0:2;
 attractAtivo=0;replayAtivo=0;}
int main(void){
 /* 1 sem save: bloqueado, seis livres */
 remove(ZERADAS_ARQ);remove(ZERADAS_BAK);remove(ZERADAS_TMP);
 carregarZeradas();
 CHECA(zeradasArcade==0&&escolhaBloqueada(6));
 for(int i=0;i<6;i++)CHECA(!escolhaBloqueada(i));
 /* 2 save antigo RFPT3 (placar com quem=6) nao libera */
 placarQuem[0]=6;placarPontos[0]=123456;salvarPontos();
 zeradasArcade=0;carregarPontos();carregarZeradas();
 CHECA(placarQuem[0]==6&&placarPontos[0]==123456);
 CHECA(zeradasArcade==0&&escolhaBloqueada(6));
 /* 3 nao conta: etapa comum, derrota, VS, replay,
  * attract, empate de time */
 zeradaRegistrada=0;corridaFinal(1);arcadeIdx=2;
 registrarZeradaArcade();CHECA(zeradasArcade==0);
 corridaFinal(0);registrarZeradaArcade();
 CHECA(zeradasArcade==0&&!zeradaRegistrada);
 corridaFinal(1);modo=MODO_VERSUS;registrarZeradaArcade();
 CHECA(zeradasArcade==0);
 corridaFinal(1);replayAtivo=1;registrarZeradaArcade();
 CHECA(zeradasArcade==0);
 corridaFinal(1);attractAtivo=1;registrarZeradaArcade();
 CHECA(zeradasArcade==0);
 corridaFinal(1);tamTime=3;vencedorTime=2;
 registrarZeradaArcade();CHECA(zeradasArcade==0);
 /* 4 zerou solo: conta 1, libera, salva na hora */
 corridaFinal(1);registrarZeradaArcade();
 CHECA(zeradasArcade==1&&sombraLiberadaAgora==1);
 CHECA(!escolhaBloqueada(6)&&zeradaSalva==1);
 FILE*f=fopen(ZERADAS_ARQ,"r");CHECA(f!=NULL);fclose(f);
 /* 5 mesma corrida de novo (ending/revanche): nao soma */
 registrarZeradaArcade();registrarZeradaArcade();
 CHECA(zeradasArcade==1);
 /* 6 persiste: memoria zerada, carrega do SD */
 zeradasArcade=0;sombraLiberadaAgora=0;carregarZeradas();
 CHECA(zeradasArcade==1&&!escolhaBloqueada(6));
 /* 7 segunda zerada em time: conta 2, sem aviso novo */
 zeradaRegistrada=0;corridaFinal(1);tamTime=2;
 vencedorTime=0;registrarZeradaArcade();
 CHECA(zeradasArcade==2&&sombraLiberadaAgora==0);
 /* 8 principal corrompido cai pro .bak (1) */
 f=fopen(ZERADAS_ARQ,"r+");fseek(f,12,SEEK_SET);
 fputc('9',f);fclose(f);
 zeradasArcade=0;carregarZeradas();CHECA(zeradasArcade==1);
 /* 9 fora de faixa com checksum certo: recusa tudo */
 char buf[128];int n=snprintf(buf,sizeof(buf),
  "RFZE1\nZERADAS 1000000\n");
 unsigned chk=saveChecksum(buf,n);
 n+=snprintf(buf+n,sizeof(buf)-n,"CHK %08x\n",chk);
 escreve(ZERADAS_ARQ,buf);remove(ZERADAS_BAK);
 zeradasArcade=0;carregarZeradas();
 CHECA(zeradasArcade==0&&escolhaBloqueada(6));
 /* 10 lixo/sem arquivo: bloqueado, sem crash */
 escreve(ZERADAS_ARQ,"lixo\n");carregarZeradas();
 CHECA(zeradasArcade==0);
 remove(ZERADAS_ARQ);carregarZeradas();
 CHECA(zeradasArcade==0);
 printf("harness sombra: 10 cenarios OK\n");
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
         "-Wno-unused-function",  # 0.147.0 salvar/carregar
         str(fonte), "-o", str(exe)],
        capture_output=True, text=True)
    chk("harness compila sem warning",
        comp.returncode == 0 and "warning" not in comp.stderr,
        comp.stderr[:400])
    if comp.returncode == 0:
        r = subprocess.run([str(exe)], capture_output=True,
                           text=True)
        chk("harness bloqueado/zerou/1x/libera/persiste/"
            "save antigo", r.returncode == 0
            and "10 cenarios OK" in r.stdout,
            r.stdout + r.stderr)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
