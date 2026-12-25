#!/usr/bin/env python3
"""0.148.0: (1) 3 SLOTS de save (progresso por slot:
zeradas/Sombra RFZE1 + placar RFPT3 + desafios RFDS1 +
Sobrevivencia RFSV1; opcoes/controles/acessibilidade/
boneco/replays globais; slot 1 = arquivos atuais sem
sufixo = migracao sem perder desbloqueio; slot ativo
persistido em RFSL1 atomico; autosave no slot ativo;
Opcoes > Carregar jogo salvo escolhe slot com
esquerda/direita e A carrega) e (2) ATLAS DIVIDIDOS
(CI run 50574656904: tex3ds 'No atlas solution found'
no darkness.t3x -- atlas de ~800k px nao empacotava
em 1024x1024 no packer do tex3ds; darkness, darkness2,
nuscas, piu e mushi, todos >700k px, divididos em
metades logicas ~340-430k px com atlas novos
darkness4/darkness5/nuscas4/piu4/mushi4, mesmos PNGs,
textura estimada igual). Backup:
tools/main-antes-v148-slots-atlas.c.bak. Rodar uma vez.
Nao sobe nada pro GitHub."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"
D = MAIN.read_text()


def troca(velho, novo, vezes=1):
    global D
    assert D.count(velho) == vezes, (velho[:70], D.count(velho))
    D = D.replace(velho, novo)


# ---------- (2) dividir os .t3s grandes ----------
CORTES = {"darkness": ("darkness4", 16),
          "darkness2": ("darkness5", 15),
          "nuscas": ("nuscas4", 20),
          "piu": ("piu4", 21),
          "mushi": ("mushi4", 20)}
for nome, (novo, corte) in CORTES.items():
    linhas = (BASE / "gfx" / f"{nome}.t3s").read_text().splitlines()
    cab, pngs = linhas[0], [l for l in linhas[1:] if l.strip()]
    assert cab == "--atlas -f rgba5551 -z auto", cab
    assert not (BASE / "gfx" / f"{novo}.t3s").exists(), novo
    (BASE / "gfx" / f"{nome}.t3s").write_text(
        cab + "\n" + "\n".join(pngs[:corte]) + "\n")
    (BASE / "gfx" / f"{novo}.t3s").write_text(
        cab + "\n" + "\n".join(pngs[corte:]) + "\n")
    print(f"{nome}.t3s {len(pngs)} -> {corte} + "
          f"{novo}.t3s {len(pngs) - corte}")

# ---------- cabecalho + versao ----------
troca('/* 3DS 0.147.0 (SALVAR AUTOMATICO ao voltar ao',
"""/* 3DS 0.148.0 (3 SLOTS DE SAVE + ATLAS DIVIDIDOS,
 * pedido do Guigo + CI run 50574656904). SLOTS: o
 * progresso mora em 3 slots no SD -- zeradas/Sombra
 * RFZE1, placar RFPT3, desafios RFDS1 e recorde de
 * Sobrevivencia RFSV1 por slot, todos atomicos com
 * checksum como ja eram; opcoes/controles (dentro do
 * RFPT3 gravado), acessibilidade RFAC1, boneco RFBG1
 * e replays seguem globais. Slot 1 = arquivos atuais
 * SEM sufixo (real-fighters-zeradas.txt etc): o save
 * de hoje vira o slot 1 na migracao, sem perder o
 * desbloqueio do Sombra nem nada; slots 2/3 ganham
 * sufixo -2/-3 nos mesmos nomes. O slot ATIVO fica
 * gravado em arquivo proprio RFSL1 (atomico +
 * checksum); sem RFSL1 vale o slot 1. Zerou uma vez
 * num slot, o Sombra fica liberado NAQUELE slot pra
 * sempre (zeradas>=1 no arquivo dele); slot vazio
 * comeca bloqueado, sem apagar o desbloqueio dos
 * outros. Salvar automatico ao voltar ao menu depois
 * do final grava no slot ATIVO e avisa qual. Opcoes >
 * "Carregar jogo salvo": esquerda/direita escolhe o
 * slot (1/2/3), a ajuda mostra ativo/vazio/zeradas/
 * Sombra de cada um e A carrega o escolhido e volta
 * ao menu pra comecar de novo; trocar de slot salva
 * o progresso do slot atual antes (se a zerada nao
 * gravar no SD, a troca e cancelada com aviso, sem
 * perder desbloqueio). Da pausa nao carrega, igual a
 * 0.147.0. ATLAS: o CI falhou no tex3ds com "No atlas
 * solution found" no darkness.t3x -- o atlas tinha 30
 * frames e ~798k px (frames largos do corpo novo) e
 * o empacotador do tex3ds nao achou solucao em
 * 1024x1024, embora a area coubesse; darkness2
 * (~803k), mushi (~817k), piu (~779k) e nuscas
 * (~732k) estavam na mesma faixa de risco (batuta
 * ~666k e alex ~599k passaram no mesmo CI). Os 5
 * foram divididos em metades logicas de ~340-430k px
 * (darkness f00-f15 + darkness4 f16-f29; darkness2
 * f30-f44 + darkness5 f45-f58; nuscas f00-f19 +
 * nuscas4 f20-f29/f51-f55; piu f00-f20 + piu4
 * f21-f29/f51-f59; mushi f00-f19 + mushi4
 * f20-f29/f51-f59), mesmos PNGs sem tocar pixel,
 * imgLut traduz frame->atlas/indice com fallback
 * igual ao de antes; cada metade empacota com folga
 * (skyline ~550/1024) e a textura estimada segue
 * ~30,6/32MB (SystemMode 64MB, leve no Old 3DS).
 * gfx.zip 463 -> 468 (5 .t3s novos, nenhum PNG novo).
 * Frame data/dano/caixas/PvP v3 SNAP_TAM 201/replay/
 * gameplay intactos, pt-BR. Testes novos
 * tools/test_slots_save.py + tools/test_atlas_
 * dividido.py + suite completa. Sem devkitARM local
 * o .cia so sai no CI + teste no 3DS real -- ainda
 * nao e a vez do Guigo testar, sem upload). */
/* 3DS 0.147.0 (SALVAR AUTOMATICO ao voltar ao""")
troca('#define VERSAO_JOGO "0.147.0"',
      '#define VERSAO_JOGO "0.148.0"')

# ---------- includes + declaracoes dos atlas novos ----------
troca('#include "mushi3_t3x.h" /* 0.143.0 desenho E Mushi */',
"""#include "mushi3_t3x.h" /* 0.143.0 desenho E Mushi */
#include "darkness4_t3x.h" /* 0.148.0 metade do darkness */
#include "darkness5_t3x.h" /* 0.148.0 metade do darkness2 */
#include "nuscas4_t3x.h" /* 0.148.0 metade do nuscas */
#include "piu4_t3x.h" /* 0.148.0 metade do piu */
#include "mushi4_t3x.h" /* 0.148.0 metade do mushi */""")
troca('static C2D_SpriteSheet mushi3; /* 0.143.0 desenho E (f60-f71, so Mushi) */',
"""static C2D_SpriteSheet mushi3; /* 0.143.0 desenho E (f60-f71, so Mushi) */
/* 0.148.0 metades dos atlas grandes (tex3ds nao
 * empacotava ~800k px): sheets4[quem] = 2a metade do
 * sheet1 (Darkness/Nuscas/Piu/Mushi; Batuta/Alex nao
 * dividiram, NULL) e darkness5 = 2a metade do
 * darkness2; ver imgLut */
static C2D_SpriteSheet sheets4[N_SELECAO],darkness5;""")

# ---------- estado dos slots ----------
troca("""static int salvarAutoPendente=0;
static char jogoSalvoAviso[96]="";
static int jogoSalvoAvisoAte=0;""",
"""static int salvarAutoPendente=0;
static char jogoSalvoAviso[96]="";
static int jogoSalvoAvisoAte=0;
/* 0.148.0 3 slots de save: slotAtivo (1..3) e onde o
 * progresso (zeradas/placar/desafios/Sobrevivencia)
 * le/grava; slotEscolhido e o cursor das Opcoes;
 * info cacheada pra UI nao ler o SD a cada quadro
 * (zeradas -1 = sem arquivo valido; existe = algum
 * arquivo de progresso valido naquele slot) */
static int slotAtivo=1,slotEscolhido=1;
static int slotInfoZeradas[3]={-1,-1,-1};
static int slotInfoExiste[3]={0,0,0};""")

# ---------- caminho por slot (slot 1 = nome atual) ----------
troca("static int lerSaveArquivo(const char*caminho,int quem[N_PONTOS],",
"""/* 0.148.0 caminho do arquivo de progresso do slot:
 * slot 1 usa o nome de sempre (migracao: o save atual
 * E o slot 1, versao antiga le igual); slots 2/3 tem
 * sufixo -2/-3 antes da extensao. base sem extensao,
 * ex. "real-fighters-zeradas", ext "txt"/"tmp"/"bak" */
static void caminhoSlot(char*buf,int tam,const char*base,
 int slot,const char*ext){
 if(slot<=1)snprintf(buf,(size_t)tam,"sdmc:/%s.%s",base,ext);
 else snprintf(buf,(size_t)tam,"sdmc:/%s-%d.%s",base,slot,ext);}
static int lerSaveArquivo(const char*caminho,int quem[N_PONTOS],""")

# placar: ler/gravar no slot ativo
troca("""static void carregarPontos(void){ /* SD: falhou = padrao */
 int quem[N_PONTOS],pts[N_PONTOS],opt[6],temOpt=0;
 int ctl[7],temCtl=0;
 if(!lerSaveArquivo(SAVE_ARQ,quem,pts,opt,&temOpt,ctl,&temCtl)&&
    !lerSaveArquivo(SAVE_BAK,quem,pts,opt,&temOpt,ctl,&temCtl))
  return;""",
"""static void carregarPontos(void){ /* SD: falhou = padrao */
 int quem[N_PONTOS],pts[N_PONTOS],opt[6],temOpt=0;
 int ctl[7],temCtl=0;
 char arq[64],bak[64]; /* 0.148.0 placar do slot ativo */
 caminhoSlot(arq,sizeof(arq),"real-fighters-pontos",
  slotAtivo,"txt");
 caminhoSlot(bak,sizeof(bak),"real-fighters-pontos",
  slotAtivo,"bak");
 if(!lerSaveArquivo(arq,quem,pts,opt,&temOpt,ctl,&temCtl)&&
    !lerSaveArquivo(bak,quem,pts,opt,&temOpt,ctl,&temCtl))
  return;""")
troca(" gravarAtomico(SAVE_TMP,SAVE_BAK,SAVE_ARQ,buf,n);}",
"""{char arq[64],tmp[64],bak[64]; /* 0.148.0 slot ativo */
  caminhoSlot(arq,sizeof(arq),"real-fighters-pontos",
   slotAtivo,"txt");
  caminhoSlot(tmp,sizeof(tmp),"real-fighters-pontos",
   slotAtivo,"tmp");
  caminhoSlot(bak,sizeof(bak),"real-fighters-pontos",
   slotAtivo,"bak");
  gravarAtomico(tmp,bak,arq,buf,n);}}""")

# desafios: ler/gravar no slot ativo
troca("""static void carregarDesafios(void){
 unsigned long long v=0;
 if(lerDesafiosArquivo(DESAFIOS_ARQ,&v)||
    lerDesafiosArquivo(DESAFIOS_BAK,&v))
  desafiosFeitos=v;}""",
"""static void carregarDesafios(void){
 unsigned long long v=0;
 char arq[64],bak[64]; /* 0.148.0 desafios do slot */
 caminhoSlot(arq,sizeof(arq),"real-fighters-desafios",
  slotAtivo,"txt");
 caminhoSlot(bak,sizeof(bak),"real-fighters-desafios",
  slotAtivo,"bak");
 if(lerDesafiosArquivo(arq,&v)||
    lerDesafiosArquivo(bak,&v))
  desafiosFeitos=v;}""")
troca(""" gravarAtomico(DESAFIOS_TMP,DESAFIOS_BAK,DESAFIOS_ARQ,
  buf,n);}""",
"""{char arq[64],tmp[64],bak[64]; /* 0.148.0 slot ativo */
  caminhoSlot(arq,sizeof(arq),"real-fighters-desafios",
   slotAtivo,"txt");
  caminhoSlot(tmp,sizeof(tmp),"real-fighters-desafios",
   slotAtivo,"tmp");
  caminhoSlot(bak,sizeof(bak),"real-fighters-desafios",
   slotAtivo,"bak");
  gravarAtomico(tmp,bak,arq,buf,n);}}""")

# sobrevivencia: ler/gravar no slot ativo
troca("""static void carregarSobrevivencia(void){
 int q=0,o=0,pt=0;
 if(lerSobrevivenciaArquivo(SOBREV_ARQ,&q,&o,&pt)||
    lerSobrevivenciaArquivo(SOBREV_BAK,&q,&o,&pt)){""",
"""static void carregarSobrevivencia(void){
 int q=0,o=0,pt=0;
 char arq[64],bak[64]; /* 0.148.0 recorde do slot */
 caminhoSlot(arq,sizeof(arq),
  "real-fighters-sobrevivencia",slotAtivo,"txt");
 caminhoSlot(bak,sizeof(bak),
  "real-fighters-sobrevivencia",slotAtivo,"bak");
 if(lerSobrevivenciaArquivo(arq,&q,&o,&pt)||
    lerSobrevivenciaArquivo(bak,&q,&o,&pt)){""")
troca(" gravarAtomico(SOBREV_TMP,SOBREV_BAK,SOBREV_ARQ,buf,n);}",
"""{char arq[64],tmp[64],bak[64]; /* 0.148.0 slot ativo */
  caminhoSlot(arq,sizeof(arq),
   "real-fighters-sobrevivencia",slotAtivo,"txt");
  caminhoSlot(tmp,sizeof(tmp),
   "real-fighters-sobrevivencia",slotAtivo,"tmp");
  caminhoSlot(bak,sizeof(bak),
   "real-fighters-sobrevivencia",slotAtivo,"bak");
  gravarAtomico(tmp,bak,arq,buf,n);}}""")

# zeradas: ler/gravar no slot ativo
troca("""static int carregarZeradas(void){ /* 0.147.0: 1 = leu do SD */
 int z=0;
 if(lerZeradasArquivo(ZERADAS_ARQ,&z)||
    lerZeradasArquivo(ZERADAS_BAK,&z)){
  zeradasArcade=z;return 1;}
 return 0;} /* sem arquivo valido: nao inventa nem apaga */""",
"""static int carregarZeradas(void){ /* 0.147.0: 1 = leu do SD */
 int z=0;
 char arq[64],bak[64]; /* 0.148.0 zeradas do slot ativo */
 caminhoSlot(arq,sizeof(arq),"real-fighters-zeradas",
  slotAtivo,"txt");
 caminhoSlot(bak,sizeof(bak),"real-fighters-zeradas",
  slotAtivo,"bak");
 if(lerZeradasArquivo(arq,&z)||
    lerZeradasArquivo(bak,&z)){
  zeradasArcade=z;return 1;}
 return 0;} /* sem arquivo valido: nao inventa nem apaga */""")
troca(""" return gravarAtomico(ZERADAS_TMP,ZERADAS_BAK,
  ZERADAS_ARQ,buf,n);}""",
"""{char arq[64],tmp[64],bak[64]; /* 0.148.0 slot ativo */
  caminhoSlot(arq,sizeof(arq),"real-fighters-zeradas",
   slotAtivo,"txt");
  caminhoSlot(tmp,sizeof(tmp),"real-fighters-zeradas",
   slotAtivo,"tmp");
  caminhoSlot(bak,sizeof(bak),"real-fighters-zeradas",
   slotAtivo,"bak");
  return gravarAtomico(tmp,bak,arq,buf,n);}}""")

# ---------- slot ativo (RFSL1) + info + reset ----------
troca("""/* 0.147.0 JOGO SALVO = o conjunto dos arquivos do""",
"""/* 0.148.0 SLOT ATIVO em arquivo proprio (RFSL1 +
 * checksum, atomico .tmp->.bak->principal igual aos
 * outros): diz em qual dos 3 slots o progresso esta.
 * Sem arquivo valido vale o slot 1 -- e o save atual
 * (arquivos sem sufixo) ja E o slot 1, entao a
 * migracao nao copia nem apaga nada e o desbloqueio
 * do Sombra fica onde estava. */
#define SLOT_ARQ "sdmc:/real-fighters-slot.txt"
#define SLOT_TMP "sdmc:/real-fighters-slot.tmp"
#define SLOT_BAK "sdmc:/real-fighters-slot.bak"
static int lerSlotArquivo(const char*caminho,int*s){
 FILE*f=fopen(caminho,"r");if(!f)return 0;
 char tudo[256];int n=0;size_t lidos;
 while(n<(int)sizeof(tudo)-1&&
  (lidos=fread(tudo+n,1,sizeof(tudo)-1-n,f))>0)n+=(int)lidos;
 int erro=ferror(f);fclose(f);
 if(erro||n<=0||n>=(int)sizeof(tudo)-1)return 0;
 tudo[n]=0;
 const char*p=NULL;
 if(!lerMagic(&p,tudo,"RFSL1"))return 0;int v=-1;
 if(!esperaTexto(&p,"ATIVO"))return 0;
 if(!lerInteiroSeguro(&p,&v))return 0;
 if(v<1||v>3)return 0;
 if(*p=='\\r')p++;if(*p!='\\n')return 0;p++;
 if(!lerLinhaChk(&p,tudo))return 0;
 *s=v;return 1;}
static void carregarSlotAtivo(void){
 int s=1;
 if(lerSlotArquivo(SLOT_ARQ,&s)||
    lerSlotArquivo(SLOT_BAK,&s))slotAtivo=s;
 else slotAtivo=1; /* migracao: save atual = slot 1 */
 slotEscolhido=slotAtivo;}
static int salvarSlotAtivo(void){
 char buf[128];
 int n=fmtAnexar(buf,sizeof(buf),0,
  "RFSL1\\nATIVO %d\\n",slotAtivo);
 if(n<0)return 0;
 unsigned chk=saveChecksum(buf,n);
 n=fmtAnexar(buf,sizeof(buf),n,"CHK %08x\\n",chk);
 if(n<0)return 0;
 return gravarAtomico(SLOT_TMP,SLOT_BAK,SLOT_ARQ,buf,n);}
/* info dos 3 slots pra UI (cache: ler o SD so ao
 * abrir o jogo, entrar nas Opcoes e depois de
 * salvar/carregar/zerar -- nunca a cada quadro).
 * existe = algum arquivo de progresso valido;
 * zeradas = contador do RFZE1 ou -1 sem arquivo */
static void atualizarInfoSlots(void){
 for(int s=1;s<=3;s++){
  char arq[64],bak[64];int z=-1,existe=0;
  caminhoSlot(arq,sizeof(arq),"real-fighters-zeradas",
   s,"txt");
  caminhoSlot(bak,sizeof(bak),"real-fighters-zeradas",
   s,"bak");
  if(lerZeradasArquivo(arq,&z)||
     lerZeradasArquivo(bak,&z))existe=1;
  else z=-1;
  if(!existe){int quem[N_PONTOS],pts[N_PONTOS],opt[6];
   int temOpt=0,ctl[7],temCtl=0;
   caminhoSlot(arq,sizeof(arq),"real-fighters-pontos",
    s,"txt");
   caminhoSlot(bak,sizeof(bak),"real-fighters-pontos",
    s,"bak");
   if(lerSaveArquivo(arq,quem,pts,opt,&temOpt,ctl,
      &temCtl)||lerSaveArquivo(bak,quem,pts,opt,
      &temOpt,ctl,&temCtl))existe=1;}
  if(!existe){unsigned long long v=0;
   caminhoSlot(arq,sizeof(arq),"real-fighters-desafios",
    s,"txt");
   caminhoSlot(bak,sizeof(bak),"real-fighters-desafios",
    s,"bak");
   if(lerDesafiosArquivo(arq,&v)||
      lerDesafiosArquivo(bak,&v))existe=1;}
  if(!existe){int q=0,o=0,pt=0;
   caminhoSlot(arq,sizeof(arq),
    "real-fighters-sobrevivencia",s,"txt");
   caminhoSlot(bak,sizeof(bak),
    "real-fighters-sobrevivencia",s,"bak");
   if(lerSobrevivenciaArquivo(arq,&q,&o,&pt)||
      lerSobrevivenciaArquivo(bak,&q,&o,&pt))existe=1;}
  slotInfoZeradas[s-1]=z;slotInfoExiste[s-1]=existe;}}
/* progresso zerado pra entrar num slot vazio (ou
 * trocar de slot): placar/desafios/recorde/zeradas
 * voltam ao padrao ANTES de ler os arquivos do slot;
 * opcoes/controles/acessibilidade/boneco globais nao
 * sao tocados aqui */
static void resetProgressoSlot(void){
 static const int quemPadrao[N_PONTOS]={0,1,4,5,2,3,6,0};
 static const int ptsPadrao[N_PONTOS]={50000,42000,35000,
  28000,22000,16000,10000,5000};
 for(int i=0;i<N_PONTOS;i++){
  placarQuem[i]=quemPadrao[i];
  placarPontos[i]=ptsPadrao[i];}
 desafiosFeitos=0;
 sobrevivenciaRecordeQuem=0;
 sobrevivenciaRecordeOndas=0;
 sobrevivenciaRecordePontos=0;
 zeradasArcade=0;sombraLiberadaAgora=0;}
/* 0.147.0 JOGO SALVO = o conjunto dos arquivos do""")

# autosave: avisa o slot e persiste slot ativo + info
troca(""" zeradaSalva=salvarZeradas(); /* o desbloqueio decide */
 if(zeradaSalva){salvarAutoPendente=0;
  jogoSalvoAvisar(sombraLiberado()?
   "Jogo salvo automaticamente · Sombra liberado":
   "Jogo salvo automaticamente");
  return 1;}""",
""" zeradaSalva=salvarZeradas(); /* o desbloqueio decide */
 if(zeradaSalva){salvarAutoPendente=0;
  salvarSlotAtivo(); /* 0.148.0 slot ativo persistido */
  atualizarInfoSlots();
  {char buf[96]; /* 0.148.0 avisa em qual slot salvou */
   snprintf(buf,sizeof(buf),sombraLiberado()?
    "Jogo salvo automaticamente no slot %d · Sombra liberado":
    "Jogo salvo automaticamente no slot %d",slotAtivo);
   jogoSalvoAvisar(buf);}
  return 1;}""")

# carregar: escolhe o slot (troca salva o atual antes)
troca("""/* Opcoes > "Carregar jogo salvo": le o SD de volta
 * e comeca de novo no menu principal (ARCADE).
 * Zerou uma vez (zeradas>=1 no save) = Sombra
 * desbloqueado jogavel; nunca zerou = continua
 * bloqueado, com aviso claro. Devolve 1 se o
 * Sombra esta liberado depois de carregar. */
static int carregarJogoSalvo(void){
 carregarPontos();carregarDesafios();
 carregarSobrevivencia();carregarAcessibilidade();
 carregarBonecoRec();
 int leuZeradas=carregarZeradas();
 replayLerInfo(); /* biblioteca de replays acompanha */
 desafiosAtivo=0;sobrevivenciaAtivo=0;optVeioDaPausa=0;
 zeradaRegistrada=0;sombraLiberadaAgora=0;
 if(escolhaBloqueada(selJogador))selJogador=0;
 if(escolhaBloqueada(selCpu))selCpu=selJogador==0?1:0;
 menuSel=0;tela=TELA_MENU; /* comecar de novo */
 if(sombraLiberado()&&leuZeradas)
  jogoSalvoAvisar(
   "Jogo salvo carregado · Sombra liberado: comece de novo!");
 else if(sombraLiberado())
  jogoSalvoAvisar(
   "Sombra liberado nesta sessão · save não achado no SD");
 else jogoSalvoAvisar(
  "Jogo salvo carregado · Sombra bloqueado: zere o Arcade uma vez");
 return sombraLiberado();}""",
"""/* Opcoes > "Carregar jogo salvo" (0.148.0: escolhe
 * um dos 3 slots com esquerda/direita, A carrega):
 * le o SD de volta e comeca de novo no menu
 * principal (ARCADE). Zerou uma vez naquele slot
 * (zeradas>=1 no arquivo dele) = Sombra desbloqueado
 * jogavel e fica liberado; slot vazio/nunca zerou =
 * continua bloqueado, com aviso claro, sem apagar o
 * desbloqueio dos outros slots. Trocar de slot salva
 * o progresso do slot atual antes; se a zerada atual
 * nao gravar no SD, a troca e cancelada (nada se
 * perde). Devolve 1 se o Sombra esta liberado no
 * slot carregado. */
static int carregarJogoSalvoSlot(int slot){
 if(slot<1||slot>3)slot=1;
 int trocou=slot!=slotAtivo;
 if(trocou){
  /* guarda o slot atual antes de sair dele */
  salvarPontos();salvarDesafios();
  salvarSobrevivencia();
  if(zeradasArcade>0&&!salvarZeradas()){
   jogoSalvoAvisar(
    "Não deu pra salvar o slot atual no SD · troca cancelada");
   atualizarInfoSlots();
   return sombraLiberado();}
  salvarAutoPendente=0;
  slotAtivo=slot;slotEscolhido=slot;
  resetProgressoSlot(); /* vazio = comeca do zero */
  salvarSlotAtivo();}
 carregarPontos();carregarDesafios();
 carregarSobrevivencia();carregarAcessibilidade();
 carregarBonecoRec();
 int leuZeradas=carregarZeradas();
 replayLerInfo(); /* biblioteca de replays acompanha */
 desafiosAtivo=0;sobrevivenciaAtivo=0;optVeioDaPausa=0;
 zeradaRegistrada=0;sombraLiberadaAgora=0;
 if(escolhaBloqueada(selJogador))selJogador=0;
 if(escolhaBloqueada(selCpu))selCpu=selJogador==0?1:0;
 menuSel=0;tela=TELA_MENU; /* comecar de novo */
 atualizarInfoSlots();
 {char buf[112];
  if(sombraLiberado()&&leuZeradas)
   snprintf(buf,sizeof(buf),
    "Slot %d carregado · zeradas: %d · Sombra liberado: comece de novo!",
    slotAtivo,zeradasArcade);
  else if(sombraLiberado())
   snprintf(buf,sizeof(buf),
    "Sombra liberado nesta sessão · save do slot %d não achado no SD",
    slotAtivo);
  else if(trocou&&!slotInfoExiste[slotAtivo-1])
   snprintf(buf,sizeof(buf),
    "Slot %d vazio · Sombra bloqueado: zere o Arcade uma vez",
    slotAtivo);
  else snprintf(buf,sizeof(buf),
   "Slot %d carregado · Sombra bloqueado: zere o Arcade uma vez",
   slotAtivo);
  jogoSalvoAvisar(buf);}
 return sombraLiberado();}""")

# zerada salva na hora: info dos slots acompanha
troca(""" zeradaSalva=salvarZeradas();}""",
""" zeradaSalva=salvarZeradas();
 if(zeradaSalva)atualizarInfoSlots();}""")

# ---------- UI Opcoes: escolher o slot ----------
troca("""   "caixas de colisão no treino",
   "aperte A e comece de novo no menu"};""",
"""   "caixas de colisão no treino",
   "esquerda/direita escolhe o slot, A carrega"};""")
troca("""   else snprintf(buf,sizeof(buf),"%s","Aperte A"); /* 0.147.0 */
   if(i==optSel&&i<6){textoM("<",618,y+9,25,COR(250,204,21),0);
    textoM(">",782,y+9,25,COR(250,204,21),0);}""",
"""   else snprintf(buf,sizeof(buf),"Slot %d",slotEscolhido);
   if(i==optSel){textoM("<",618,y+9,25,COR(250,204,21),0);
    textoM(">",782,y+9,25,COR(250,204,21),0);}""")
troca("""  if(optSel==6) /* 0.147.0 estado do save antes do A */
   snprintf(buf,sizeof(buf),sombraLiberado()?
    "zeradas: %d · Sombra liberado · aperte A pra começar de novo":
    "ainda não zerou · Sombra bloqueado · zere o Arcade uma vez",
    zeradasArcade);""",
"""  if(optSel==6){ /* 0.148.0 estado do slot escolhido */
   int s=slotEscolhido,z=slotInfoZeradas[s-1];
   if(!slotInfoExiste[s-1]&&s!=slotAtivo)
    snprintf(buf,sizeof(buf),
     "Slot %d · vazio · aperte A pra começar nele",s);
   else if(z>0)
    snprintf(buf,sizeof(buf),
     "Slot %d%s · zeradas: %d · Sombra liberado · A carrega",
     s,s==slotAtivo?" · ativo":"",z);
   else snprintf(buf,sizeof(buf),
    "Slot %d%s · zeradas: %d · Sombra bloqueado · A carrega",
    s,s==slotAtivo?" · ativo":"",z>0?z:0);}""")

# menu: descricao do Arcade mostra o slot ativo
troca(""" char descArcade[48];
 if(zeradasArcade>0)snprintf(descArcade,
  sizeof(descArcade),"zeradas: %d · Sombra liberado",
  zeradasArcade);
 else snprintf(descArcade,sizeof(descArcade),
  "1v1 · 2v2 · 3v3 + chefão");""",
""" char descArcade[64];
 if(zeradasArcade>0)snprintf(descArcade,
  sizeof(descArcade),
  "slot %d · zeradas: %d · Sombra liberado",
  slotAtivo,zeradasArcade);
 else snprintf(descArcade,sizeof(descArcade),
  "slot %d · 1v1 · 2v2 · 3v3 + chefão",slotAtivo);""")

# boot: slot ativo antes de ler o progresso
troca(""" carregarPontos(); /* 0.6.0 placar do SD (falhou = padrao) */""",
""" carregarSlotAtivo(); /* 0.148.0 RFSL1 (sem ele: slot 1) */
 carregarPontos(); /* 0.6.0 placar do SD (falhou = padrao) */""")
troca(""" carregarZeradas(); /* 0.146.0 zeradas (RFZE1) */""",
""" carregarZeradas(); /* 0.146.0 zeradas (RFZE1) */
 atualizarInfoSlots(); /* 0.148.0 info dos 3 slots */""")

# entrar nas Opcoes: cursor no slot ativo + info fresca
troca("""     if(menuSel==7){optPagina=0;optSel=0;}""",
"""     if(menuSel==7){optPagina=0;optSel=0;
      slotEscolhido=slotAtivo;atualizarInfoSlots();}""")

# input Opcoes: esquerda/direita no item 6 gira o slot
troca("""    if(d&&optSel==5)optHitbox=!optHitbox;}""",
"""    if(d&&optSel==5)optHitbox=!optHitbox;
    if(d&&optSel==6){ /* 0.148.0 escolhe o slot */
     slotEscolhido=(slotEscolhido-1+3+d)%3+1;
     somTocar(SOM_MENU_MOVER,-1);d=0;}}""")
troca("""    else{somTocar(SOM_MENU_CONFIRMAR,-1);
     carregarJogoSalvo();}} /* volta ao menu, Sombra se zerou */""",
"""    else{somTocar(SOM_MENU_CONFIRMAR,-1);
     carregarJogoSalvoSlot(slotEscolhido);}}""")

# ---------- imgLut: atlas divididos ----------
import re
ini = D.index("/* 0.57.0 reacao f52-f55")
fim = D.index("/* 0.24.6/0.24.7 skin unica")
novo_imglut = '''/* 0.57.0 reacao f52-f55 + 0.148.0 atlas divididos:
 * codigo do atlas onde o frame mora -- 1 = sheet1
 * (1a metade), 2 = sheet2 (1a metade), 4 = sheets4
 * (2a metade do sheet1), 5 = darkness5 (2a metade do
 * darkness2) -- e o indice dentro dele. Os frames sao
 * os mesmos PNGs de antes, so mudaram de atlas. */
static const signed char REACAO_SHEET[6][4]={
 {5,5,5,5},{2,2,2,2},{4,4,4,4},
 {4,4,4,4},{4,4,4,4},{2,2,2,2}};
static const signed char REACAO_IDX[6][4]={
 {6,11,12,7},{21,22,23,24},{11,12,13,14},
 {10,11,12,13},{11,12,13,14},{22,23,24,25}};
/* 0.58.0 agachar/taunt/vitoria f56-f58 (idem) */
static const signed char MEIO58_SHEET[6][3]={
 {5,5,5},{1,1,1},{2,2,2},{4,4,4},{4,4,4},{2,2,2}};
static const signed char MEIO58_IDX[6][3]={
 {8,13,14},{31,32,33},{21,22,23},
 {14,15,16},{15,16,17},{12,14,15}};
/* 0.59.0 tonto-meio f59 (idem) */
static const signed char TONTO59_SHEET[6]={5,1,2,4,4,2};
static const signed char TONTO59_IDX[6]={
 9,34,24,17,18,10};
/* 0.148.0 pulo-meio f51: atlas/indice por lutador */
static const signed char PULO51_SHEET[6]={5,1,4,4,4,2};
static const signed char PULO51_IDX[6]={10,30,10,9,10,21};
/* 0.69.0 contagem REAL de imagens de cada atlas (a
 * mesma dos arquivos .t3s, conferida no teste): todo
 * indice e validado contra ela antes do GetImage.
 * Ordem: Darkness/Batuta/Nuscas/Piu/Mushi/Alex.
 * 0.148.0 N1/N2 sao as 1as metades dos atlas
 * divididos; ATLAS_N4 e a 2a metade do sheet1 (0 =
 * nao dividiu) e ATLAS_CORTE1 o frame onde ela
 * comeca (99 = sheet1 inteiro num atlas so). */
static const signed char ATLAS_N1[6]={16,35,20,21,20,30};
static const signed char ATLAS_N2[6]={15,25,25,21,21,26};
static const signed char ATLAS_N4[6]={14,0,15,18,19,0};
static const signed char ATLAS_CORTE1[6]={16,99,20,21,20,99};
#define ATLAS_DARK5_N 15 /* 0.148.0 2a metade darkness2 */
#define ATLAS_DARK3_N 12 /* 0.126.0 f60-f71 desenho D */
#define ATLAS_BATUTA3_N 12 /* 0.135.0 f60-f71 desenho D Batuta */
#define ATLAS_NUSCAS3_N 12 /* 0.137.0 f60-f71 desenho D Nuscas */
#define ATLAS_ALEX3_N 12 /* 0.139.0 f56-f67 desenho D Alex */
#define ATLAS_PIU3_N 12 /* 0.141.0 f60-f71 desenho C Piu */
#define ATLAS_MUSHI3_N 12 /* 0.143.0 f60-f71 desenho E Mushi */
#define ATLAS_FUNDOS_N 1 /* 0.142.0 so o logo (8888) */
#define ATLAS_CENARIOS_N 3 /* 0.142.0 bar/terror/treino (5551) */
#define ATLAS_RETRATOS_N 6 /* um retrato por lutador */
static int imgAtlasOk(C2D_SpriteSheet sheet,int idx,int n){
 return sheet&&idx>=0&&idx<n;}
/* 0.148.0 imagem pelo codigo do atlas (1/2/4/5) com
 * indice validado; devolve 1 e preenche *img, ou 0
 * se aquele atlas nao carregou/indice fora */
static int imgAtlasCodigo(int quem,int codigo,int idx,
 C2D_Image*img){
 C2D_SpriteSheet sheet=NULL;int n=0;
 if(codigo==1){sheet=sheets[quem];n=ATLAS_N1[quem];}
 else if(codigo==2){sheet=sheets2[quem];n=ATLAS_N2[quem];}
 else if(codigo==4){sheet=sheets4[quem];n=ATLAS_N4[quem];}
 else if(codigo==5&&quem==0){
  sheet=darkness5;n=ATLAS_DARK5_N;}
 if(!imgAtlasOk(sheet,idx,n))return 0;
 *img=C2D_SpriteSheetGetImage(sheet,idx);return 1;}
/* frame logico do sheet1 (0-29): 1a metade no sheets,
 * 2a metade (frame>=corte) no sheets4 */
static int imgFolha1(int quem,int frame,C2D_Image*img){
 if(frame>=ATLAS_CORTE1[quem])
  return imgAtlasCodigo(quem,4,
   frame-ATLAS_CORTE1[quem],img);
 return imgAtlasCodigo(quem,1,frame,img);}
/* posicao logica do sheet2 (frame-30): Darkness
 * pos>=15 mora no darkness5 */
static int imgFolha2(int quem,int pos,C2D_Image*img){
 if(quem==0&&pos>=15)
  return imgAtlasCodigo(quem,5,pos-15,img);
 return imgAtlasCodigo(quem,2,pos,img);}
static C2D_Image imgLut(int quem,int frame){
 C2D_Image img;img.tex=NULL;img.subtex=NULL;
 if(quem<0)quem=0;if(quem>=N_LUTADORES)quem=N_LUTADORES-1;
 if(frame<0)frame=0;if(frame>131)frame=131; /* 0.143.0 f131 */
 if(frame>=60){ /* desenho novo f60+ por lutador
  * (atlas *3 proprio); sem ele cai na guarda f0 */
  C2D_SpriteSheet sheet3=NULL;int base=0,n3=0;
  if(frame>=120){sheet3=mushi3;base=120;
   n3=ATLAS_MUSHI3_N;if(quem!=4)sheet3=NULL;}
  else if(frame>=108){sheet3=piu3;base=108;
   n3=ATLAS_PIU3_N;if(quem!=3)sheet3=NULL;}
  else if(frame>=96){sheet3=alex3;base=96;
   n3=ATLAS_ALEX3_N;if(quem!=5)sheet3=NULL;}
  else if(frame>=84){sheet3=nuscas3;base=84;
   n3=ATLAS_NUSCAS3_N;if(quem!=2)sheet3=NULL;}
  else if(frame>=72){sheet3=batuta3;base=72;
   n3=ATLAS_BATUTA3_N;if(quem!=1)sheet3=NULL;}
  else{sheet3=darkness3;base=60;
   n3=ATLAS_DARK3_N;if(quem!=0)sheet3=NULL;}
  if(imgAtlasOk(sheet3,frame-base,n3))
   return C2D_SpriteSheetGetImage(sheet3,frame-base);
  if(imgFolha1(quem,0,&img))return img;
  if(imgFolha2(quem,0,&img))return img;
  return img;}
 if(frame==59){ /* 0.59.0 tonto-meio */
  int cod=TONTO59_SHEET[quem];
  if(imgAtlasCodigo(quem,cod,TONTO59_IDX[quem],&img))
   return img;
  if(cod==1||cod==4){ /* equivalente f40 no sheet2 */
   if(imgFolha2(quem,10,&img))return img;}
  else if(imgFolha1(quem,20,&img))return img;
  return img;}
 if(frame>=56){int k=frame-56; /* agachar/taunt/vitoria */
  int cod=MEIO58_SHEET[quem][k];
  if(imgAtlasCodigo(quem,cod,MEIO58_IDX[quem][k],&img))
   return img;
  if(cod==1||cod==4){
   int eq=k==0?12:k==1?14:15;
   if(imgFolha2(quem,eq,&img))return img;}
  else{int eq=k==0?23:k==1?27:28;
   if(imgFolha1(quem,eq,&img))return img;}
  return img;}
 if(frame>=52){int k=frame-52; /* reacao */
  int cod=REACAO_SHEET[quem][k];
  if(imgAtlasCodigo(quem,cod,REACAO_IDX[quem][k],&img))
   return img;
  if(cod==1||cod==4){
   int eq=(k==0?40:k==1?41:k==2?43:42)-30;
   if(imgFolha2(quem,eq,&img))return img;}
  else{int eq=k==0?20:k==1?22:k==2?24:23;
   if(imgFolha1(quem,eq,&img))return img;}
  return img;}
 if(frame==51){ /* pulo-meio */
  if(imgAtlasCodigo(quem,PULO51_SHEET[quem],
     PULO51_IDX[quem],&img))return img;
  if(quem==0||quem==5){
   if(imgFolha1(quem,12,&img))return img;}
  else if(imgFolha2(quem,6,&img))return img;
  return img;}
 if(frame>=30){
  if(imgFolha2(quem,frame-30,&img))return img;
  if(imgFolha1(quem,FRAME_EQ_SHEET1[frame-30],&img))
   return img;
  return img;}
 if(imgFolha1(quem,frame,&img))return img;
 if(imgFolha2(quem,FRAME_EQ_SHEET2[frame]-30,&img))
  return img;
 return img;}
'''
D = D[:ini] + novo_imglut + D[fim:]
print("imgLut reescrito (atlas divididos)")

# ---------- carga/filtro/free dos atlas novos ----------
troca(""" sheets2[5]=C2D_SpriteSheetLoadFromMem(alex2_t3x,alex2_t3x_size);""",
""" sheets2[5]=C2D_SpriteSheetLoadFromMem(alex2_t3x,alex2_t3x_size);
 /* 0.148.0 2as metades dos atlas divididos (frames
  * principais, prioridade igual ao sheet2, antes do
  * desenho novo *3): se faltar memoria o imgLut usa
  * o frame equivalente, sem crash */
 sheets4[0]=C2D_SpriteSheetLoadFromMem(darkness4_t3x,darkness4_t3x_size);
 sheets4[2]=C2D_SpriteSheetLoadFromMem(nuscas4_t3x,nuscas4_t3x_size);
 sheets4[3]=C2D_SpriteSheetLoadFromMem(piu4_t3x,piu4_t3x_size);
 sheets4[4]=C2D_SpriteSheetLoadFromMem(mushi4_t3x,mushi4_t3x_size);
 darkness5=C2D_SpriteSheetLoadFromMem(darkness5_t3x,darkness5_t3x_size);""")
troca("""  if(imgAtlasOk(sheets2[i],0,ATLAS_N2[i])){
   C3D_TexSetFilter(C2D_SpriteSheetGetImage(sheets2[i],0).tex,
    GPU_LINEAR,GPU_LINEAR);}}""",
"""  if(imgAtlasOk(sheets2[i],0,ATLAS_N2[i])){
   C3D_TexSetFilter(C2D_SpriteSheetGetImage(sheets2[i],0).tex,
    GPU_LINEAR,GPU_LINEAR);}
  if(imgAtlasOk(sheets4[i],0,ATLAS_N4[i])){
   C3D_TexSetFilter(C2D_SpriteSheetGetImage(sheets4[i],0).tex,
    GPU_LINEAR,GPU_LINEAR);}}
 if(imgAtlasOk(darkness5,0,ATLAS_DARK5_N))
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(darkness5,0).tex,
   GPU_LINEAR,GPU_LINEAR);""")
troca(""" for(int i=0;i<N_LUTADORES;i++){
  if(sheets[i]){C2D_SpriteSheetFree(sheets[i]);}
  if(sheets2[i]){C2D_SpriteSheetFree(sheets2[i]);}}""",
""" for(int i=0;i<N_LUTADORES;i++){
  if(sheets[i]){C2D_SpriteSheetFree(sheets[i]);}
  if(sheets2[i]){C2D_SpriteSheetFree(sheets2[i]);}
  if(sheets4[i]){C2D_SpriteSheetFree(sheets4[i]);}}
 if(darkness5)C2D_SpriteSheetFree(darkness5);""")

MAIN.write_text(D)
print("main.c 0.148.0 aplicado")
