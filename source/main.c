/* Real Fighters 3DS 0.3.13 — por DarknessMetal7.
 * Igual ao Mobile, comparando lado a lado: mesmas telas, layout,
 * cores e coordenadas (960x540 escalado p/ 400x240), logo, selecao,
 * luta/HUD, vitoria, pausa/comandos, opcoes e creditos. Personagens
 * de frente um pro outro na selecao e na luta.
 * Todos os modelos 3DS, 64MB, sem 3D. Texto sem acentos.
 * Controles: D-pad anda/pula/abaixa (tras defende), A soco,
 * B chute, X especial, Y taunt (so provoca), L/R troca skin na
 * selecao, baixo+X especial forte, cima+X golpe unico, START pausa.
 * 0.3.5: ritmo KOF rapido igual ao Mobile — andar/corrida/dash
 * +50% (corrida x2.0, dash x2.7), golpes 10/15/19 frames,
 * pulo agil (gravidade 1.05, impulso +25%: ~1/3 menos tempo
 * no ar), projeteis +50%, CPU reage/age mais e corre atras,
 * animacoes e transicoes mais rapidas. Dano/vida/energia e o
 * balanceamento relativo entre lutadores: inalterados.
 * 0.3.6: 6o lutador ALEX FREIRE (placeholder basico da folha de
 * 5 skins enquanto ele acha foto melhor; depois troca imagem/
 * movimentos). Impulsivo, estilo Balrog so no jeito de lutar
 * (socos rapidos, avanco, cabecada/dash punch; sem luvas, nao
 * parecido): vida 110, soco rapido e forte, chute fraco, X =
 * Dash Punch avancando SEM projetil, cima+X cabecada/upper,
 * frente+X soco avancando, tras+X recuo com guarda, Y taunt.
 * Arcade agora sao os outros 5. Fluidez: idle/andar com bob e
 * alternancia de quadros, startup/recuperacao mais curtos com
 * cancelamento em combo no acerto, hitstop curto (3 frames),
 * buffer de botao (8 frames) e CPU mais rapida. Frente a frente
 * auditado em todas as poses/skins (ver spriteM/recorteM).
 * 0.3.8: corrida+pulo de verdade (vx no ar: corrida/dash=pulo
 * longo, andar=pulo normal, parado=vertical; soltar cima cedo
 * pulo baixo, segurar pulo alto; pousar segurando frente retoma
 * a corrida; CPU tambem). CPU tatica por dificuldade: anti-aereo,
 * defende/dash tras contra ataque perto e projetil, pune erro de
 * perto, aproxima correndo/pulo baixo (facil continua acessivel).
 * OPCOES ganhou 'Hitbox no treino' (padrao desligada): so no
 * TREINO desenha hurtbox verde, pushbox amarela, caixa de ataque
 * vermelha nos frames ativos e caixa do projetil. Voltar das
 * opcoes vindas da pausa retorna a luta pausada.
 * 0.3.9: animacao/efeitos estilo KOF, sem mexer em dano/vida/
 * personagens/skins/hitbox/CPU/tela de baixo. Pulo em fases:
 * agachamento/impulso (squash 3 frames), subida rapida esticada,
 * arco parabolico com gravidade assimetrica (queda bem mais
 * rapida, sem flutuar), pose muda subida/apice/queda, sombra
 * encolhe/clareia com a altura, pouso com compressao breve +
 * poeira (segurando frente retoma a corrida). Corrida tipo KOF/
 * Iori: pernas alternando rapido, tronco inclinado pra frente,
 * bracos balancando (arcos de movimento), poeira nos pes e
 * rastro (afterimage). Andar/recuar/agachar fluidos (inclinacao,
 * bob e transicao suave do agachamento). Golpes com antecipacao,
 * arco de movimento, impacto com faisca/anel, hitstop por golpe
 * e recuo suave (pushback com easing, dos dois lados). Reacao
 * diferente ao tomar soco (cabeca pra tras), chute (corpo dobra),
 * poder (flash/anel/empurrao grande) e defesa (arco de guarda);
 * golpe pesado/no ar derruba: cai, fica no chao e levanta com
 * invulnerabilidade curta. K.O. cai no chao com poeira.
 * Cada personagem tem movimentacao propria estilo SNK/KOF
 * (perfil ANIMS): Darkness elegante/sombrio (suave, aura roxa),
 * Batuta pesado/tank (passo forte, muita poeira, apanha sem
 * recuar), Nuscas lento/de computador (micro travadinha de
 * glitch), Piu comico musical saltitante (quica, notas), Mushi
 * cibernetico (passo mecanico, faisca eletrica) e Alex
 * impulsivo boxeador (quica na guarda, tronco bem inclinado).
 * Vale em idle/andar/correr/pular/apanhar/cair. 
 * 0.3.10: mecanica inspirada no KOF 2002 com NOSSOS sprites e
 * regras proprias (sem assets/codigo da SNK). Frame data de
 * verdade na tabela FRAMES: startup/active/recovery, hitstun,
 * blockstun e pushback por golpe E por personagem (Darkness
 * elegante, Batuta pesado, Nuscas lento, Piu comico, Mushi
 * cibernetico, Alex impulsivo), mantendo dano/vida/velocidade
 * e o balanceamento relativo. Projetil e golpe unico so saem
 * no fim do startup (apanhar antes cancela o golpe). Corrida
 * frente frente+segurar (com derrapada ao soltar), dash tras
 * com invulnerabilidade curta e rabo vulneravel, pulo baixo/
 * alto e corrida+pulo com impulso/pouso por personagem
 * (landing recovery maior apos golpe aereo), pushback com
 * transferencia no canto, cancelamento de soco/chute que
 * ACERTOU pra chute/especial/direcional/unico, combo contando
 * so acerto de verdade (defesa nao conta), juggle leve no ar,
 * buffer de 8 frames (botoes e cima) e defesa baixo+tras.
 * 0.3.3: frente+X e tras+X = golpe direcional de cada personagem
 * (20 de energia cada; sem energia nao executa). Frente = direcao
 * do oponente (virado), tras = oposta. Prioridade no X: cima+X
 * unico > baixo+X forte > frente+X > tras+X > X normal.
 * 0.3.13: PvP 2 JOGADORES igual ao Mobile: LOCAL SEM INTERNET
 * (UDS local wireless, sem roteador) e ONLINE (sockets SOC,
 * porta 7777, IP do host). Host = PLAYER 1 esquerda e simula os
 * dois; convidado = PLAYER 2 direita, manda inputs e recebe
 * snapshots ~30x/s. Selecao com PRONTO dos dois, pausa
 * CONTINUAR/COMANDOS/SAIR, revanche so com os dois no A.
 * Personagens/skins/cenarios/balanceamento inalterados.
 */
#include <3ds.h>
#include <citro2d.h>
#include <errno.h>
#include <fcntl.h>
#include <malloc.h>
#include <math.h>
#include <arpa/inet.h>
#include <netinet/in.h>
#include <sys/select.h>
#include <sys/socket.h>
#include <unistd.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "darkness_t3x.h"
#include "batuta_t3x.h"
#include "nuscas_t3x.h"
#include "piu_t3x.h"
#include "mushi_t3x.h"
#include "alex_t3x.h"
#include "fundos_t3x.h"

#define TOP_W 400
#define TOP_H 240
#define BOT_W 320
#define BOT_H 240
#define CHAO_Y 214.0f
/* 0.3.9 gravidade assimetrica do pulo: subida rapida, apice
 * curto e queda bem mais rapida (sem flutuar). Impulso x1.08
 * mantem a altura parecida com a 0.3.8 em menos tempo de ar. */
#define GRAV_SUBIDA 1.22f
#define GRAV_APICE 1.55f
#define GRAV_QUEDA 1.85f
#define PULO_IMPULSO 1.08f
#define QUEDA_MAX 19.5f /* velocidade terminal da queda */
#define COL_BG C2D_Color32(10,6,24,255)
#define COL_BG2 C2D_Color32(24,12,48,255)
#define COL_PANEL C2D_Color32(18,13,38,242)
#define COL_LINE C2D_Color32(91,55,160,255)
#define COL_PURPLE C2D_Color32(147,82,255,255)
#define COL_VIOLET C2D_Color32(196,132,255,255)
#define COL_WHITE C2D_Color32(248,246,255,255)
#define COL_GRAY C2D_Color32(190,181,220,255)
#define COL_GOLD C2D_Color32(255,196,48,255)
#define COL_RED C2D_Color32(235,60,60,255)
#define COL_GREEN C2D_Color32(82,230,142,255)
#define COL_DARK C2D_Color32(8,6,18,255)
#define COL_ORANGE C2D_Color32(255,130,30,255)

enum { POSE_IDLE,POSE_ANDAR,POSE_SOCO,POSE_CHUTE,POSE_ESPECIAL,
       POSE_TAUNT,POSE_AGACHAR,POSE_PULAR,POSE_HIT,POSE_VITORIA };
enum { TELA_TITULO,TELA_MENU,TELA_SELECAO,TELA_LUTA,TELA_OPCOES,TELA_CREDITOS,TELA_PVP };
enum { MODO_ARCADE,MODO_VERSUS,MODO_TREINO,MODO_PVP };
enum { FASE_INTRO,FASE_LUTANDO,FASE_FIM_ROUND,FASE_FIM_LUTA };
/* fundos: 0 logo, 1 bar(Usina), 2 terror, 3 treino.
 * 0.3.12: Usina em proporcao KOF igual ao Mobile (bar 88%,
 * letreiro fora do HUD); asset 400x240 sem esticar na vertical. */

/* cor em inicializador static: C2D_Color32 e funcao inline,
 * nao expressao constante, entao monta o ABGR na mao aqui */
#define COR_CONST(r,g,b) (((u32)255<<24)|((u32)(b)<<16)|((u32)(g)<<8)|(u32)(r))
typedef struct { const char *nome,*titulo,*apelido,*completo; int hpMax;
 float vel,pulo,escala; int dSoco,dChute,dEsp; float velProj; u32 corProj;
 const char *skins[5]; } Ficha;
#define N_LUTADORES 6
static const Ficha FICHAS[N_LUTADORES]={
 {"DARKNESS","Magia das Trevas","Of The Moon","DARKNESS OF THE MOON",100,3.9f,14.4f,1.02f,5,8,12,6.9f,COR_CONST(170,90,255),
  {"Trevas Profundas","Colete Metal","Camisa Roxa","Correntes","Aura Intensa"}},
 {"BATUTA","Tank","O Barbudo","BATUTA, O BARBUDO",130,2.7f,11.3f,1.12f,8,13,18,5.4f,COR_CONST(255,150,50),
  {"Classic","Rock","Metal","Street","Beach Bar"}},
 {"NUSCAS","Atacante Meio Tank","Samambaia","NUSCAS SAMAMBAIA",115,3.3f,13.1f,1.0f,7,11,16,6.3f,COR_CONST(74,222,128),
  {"Camiseta Verde","Regata Preta","Xadrez","Computador","Aura Samambaia"}},
 {"PIU","Comico Musical","Poi Pangua","PIU POI PANGUA",90,4.5f,15.6f,0.88f,4,6,10,7.4f,COR_CONST(56,189,248),
  {"Camiseta Azul","Bone Virado","Regata Azul","Moletom Azul","Aura Azul"}},
 /* Meio tank cibernetico: braco de metal, raio, escudo/overclock.
  * Diferente do Nuscas (computador/lag): aqui e hardware no corpo. */
 {"MUSHI","Meio Tank Cibernetico","Sales Mushimba","MUSHI SALES MUSHIMBA",120,3.0f,12.5f,1.06f,7,11,17,7.2f,COR_CONST(255,220,60),
  {"Azul Cibernetico","Vermelho Plasma","Verde Neon","Roxo Violeta","Amarelo Solar"}},
 /* Impulsivo, socos rapidos e avanco (estilo Balrog so no jeito
  * de lutar, sem luvas): soco forte/rapido, chute fraco, X e
  * Dash Punch avancando sem projetil (velProj nao usado). */
 {"ALEX","Punho Impulsivo","Freire","ALEX FREIRE",110,4.2f,13.8f,1.04f,7,5,14,0.0f,COR_CONST(255,90,40),
  {"Jeans Azul","Chapeu de Mafia","Jaqueta de Couro","Cargo Verde","Jeans Claro"}},
};
static const char *CENARIOS[4]={"Aleatorio","Usina do Metal","Corredor do Terror","Treino"};
/* 0.3.9 perfil de animacao por personagem (so visual: nao muda
 * velocidade/dano/vida de verdade). bobAmp/bobVel = quique do
 * corpo; lean = inclinacao do tronco; esmag = forca do squash
 * (impulso/pouso/apanhar/cair); recuoVisual = quanto o corpo
 * reage ao apanhar; poeiraEsc = poeira nos pes; ciclo = frames
 * por troca de perna; esticPulo = stretch no ar; bracoVel =
 * velocidade do balanco dos bracos. */
typedef struct { float bobAmp,bobVel,leanCorrida,leanAndar,esmag;
 float recuoVisual,poeiraEsc,esticPulo,bracoVel;
 int cicloCorrida,cicloAndar; } AnimPerfil;
static const AnimPerfil ANIMS[N_LUTADORES]={
 /* DARKNESS elegante sombrio: suave, desliza, squash discreto */
 {2.6f,0.70f,13,6,0.80f,0.90f,0.70f,1.05f,0.85f,2,4},
 /* BATUTA pesado tank: passo forte, poeirao, apanha firme */
 {5.0f,0.55f,20,9,1.35f,0.62f,1.55f,0.75f,0.70f,3,5},
 /* NUSCAS lento computador: contido, perna lenta, glitch */
 {1.6f,0.42f,9,4,0.70f,0.85f,0.60f,0.85f,0.55f,3,6},
 /* PIU comico musical saltitante: quica muito, exagera */
 {10.0f,1.25f,18,10,1.25f,1.28f,0.90f,1.30f,1.30f,2,3},
 /* MUSHI cibernetico: mecanico, preciso, faisca eletrica */
 {2.2f,0.90f,15,7,0.85f,0.80f,0.85f,0.95f,0.95f,2,4},
 /* ALEX impulsivo boxeador: quica na guarda, bem inclinado */
 {6.0f,1.15f,21,11,1.10f,1.02f,1.10f,1.10f,1.45f,2,3},
};

/* 0.3.10 frame data (60 fps): startup = frames ate o golpe
 * ficar ativo, active = frames que acertam (especial de
 * projetil/unico sem corpo a corpo: 1 = frame em que sai),
 * recovery = frames vulneravel depois. hitstun/blockstun =
 * quanto quem tomou/defendeu fica preso; pushback = empurrao
 * base (px). Totais perto dos da 0.3.9; o estilo de cada um
 * troca velocidade por stun/pushback, sem mexer em dano/vida. */
enum { MOV_SOCO,MOV_CHUTE,MOV_ESPECIAL,MOV_UNICO,MOV_FRENTE,MOV_TRAS };
typedef struct { int startup,active,recovery,hitstun,blockstun;
 float pushback; } FrameData;
static const FrameData FRAMES[N_LUTADORES][6]={
 /* DARKNESS elegante: tempos limpos, ativo generoso */
 {{3,3,3,11,7,6},{5,4,5,14,9,11},{7,1,9,13,9,9},
  {6,1,10,0,0,0},{4,5,7,13,8,9},{3,1,12,0,0,0}},
 /* BATUTA pesado: comeca tarde, prende e empurra muito */
 {{4,3,4,14,9,10},{7,4,7,17,11,16},{9,1,10,16,11,13},
  {7,4,8,16,10,18},{6,5,7,16,10,20},{5,4,8,13,9,16}},
 /* NUSCAS lento (computador): startup longo, stun bom */
 {{4,3,4,12,8,7},{6,4,6,15,10,12},{8,1,10,14,10,10},
  {8,1,10,12,8,4},{5,5,7,13,8,8},{4,1,11,0,0,0}},
 /* PIU comico: tudo rapido e curto, pouco stun/pushback */
 {{2,3,3,9,6,4},{4,3,5,11,7,8},{6,1,8,11,7,8},
  {5,1,11,0,0,0},{3,4,6,11,7,7},{4,4,8,11,7,14}},
 /* MUSHI cibernetico: preciso, blockstun firme */
 {{3,3,3,11,8,7},{5,4,5,14,10,12},{7,1,8,14,10,11},
  {6,1,10,0,0,0},{4,5,7,14,9,11},{5,4,8,0,0,14}},
 /* ALEX impulsivo: soco/dash rapidissimos, chute comum */
 {{2,3,2,10,6,5},{5,3,5,12,8,9},{5,6,6,15,10,12},
  {5,5,7,15,10,16},{3,5,6,13,8,9},{3,1,11,0,0,0}},
};
/* 0.3.10 movimentacao por personagem: dash frente (arranque
 * da corrida), dash tras + invulnerabilidade (sempre menor
 * que o dash: o rabo e vulneravel), frames de impulso do
 * pulo, landing recovery do pouso, derrapada ao parar de
 * correr e corte do pulo baixo (fracao do impulso). */
typedef struct { int dashFrente,dashTras,invulnTras,puloImpulso,
 pouso,skid; float cortePulo; } Mecanica;
static const Mecanica MECANICAS[N_LUTADORES]={
 {11,10,8,3,3,4,0.32f}, /* DARKNESS elegante */
 {13,12,7,4,6,8,0.26f}, /* BATUTA pesado: pousa/para devagar */
 {12,11,7,4,5,7,0.28f}, /* NUSCAS lento */
 {10,9,9,2,3,3,0.38f},  /* PIU comico saltitante: hop alto */
 {11,10,9,3,4,4,0.30f}, /* MUSHI cibernetico preciso */
 {10,9,8,2,3,5,0.34f},  /* ALEX impulsivo */
};

typedef struct { int quem,skin; float x,y,vx,vy; int hp,energia,virado,pose,poseTimer;
 int atkTimer,atkTipo,atkTotal,hitstun,blockstun,tauntTimer,agachado,andando;
 /* 0.3.10 frame data do golpe atual + cancelamento/buffer */
 int atkMov,atkStartup,atkActive,atkRecovery,atkHitstun,atkBlockstun;
 int atkTocou,atkConectou,atkForte,atkPendente,skidTimer,juggle;
 float atkPush;
 int vitorias,iaTimer,iaAcao,lagTimer,dashTimer,dashDir,correndo,invuln,cortePulo,segFrente;
 int escudoTimer,overclockTimer,iaReacao,iaPuloSegura; /* 0.3.8 CPU tatica/pulo */
 /* 0.3.9 animacao: fases do pulo, pouso, queda/levantar, reacao
  * por golpe, recuo suave e transicao do agachamento */
 int puloTimer,pousoTimer,quedaTimer,quedaPendente,reacaoTipo,movDir;
 float puloVy,recuoVel,agachaBlend;
 /* golpe direcional frente+X/tras+X: tipo 0 nenhum, 1 frente, 2 tras */
 int dirTipo,dirDano,dirTotal,dirMov; float dirAlcance,dirEmpurrao,dirVel; } Lutador;
typedef struct { int ativo; float x,y,vx; int dono,dano,hitstun,blockstun;
 float empurrao; } Projetil;
/* tipo: 0 faisca, 1 anel de impacto, 2 poeira, 3 risco de velocidade */
typedef struct { float x,y,vx,vy; int vida,vidaMax,tipo; float tam; u32 cor; } Faisca;

static C3D_RenderTarget *topTarget,*botTarget;
static C2D_TextBuf textBuf;
static C2D_SpriteSheet sheets[N_LUTADORES],fundos;
static int tela=TELA_TITULO,modo=MODO_ARCADE,menuSel=0,frame=0;
static int selJogador=0,selCpu=1,skinJogador=0,skinCpu=0,roleta=0;
static int arcadeIdx=0,arcadeOrdem[5]; /* 5 oponentes, ordem do array */
static int optSel=0,optCenario=0,optTempo=60,optDificuldade=1,optSom=1,optMusica=1;
static int optHitbox=0,optVeioDaPausa=0; /* 0.3.8 hitbox treino (padrao desligada) */
static int pausaSel=0,mostrandoComandos=0,comboHits=0,comboTimer=0,comboDono=0;
static int ultimoToqueDirF[2]={0,0},ultimoToqueFrameF[2]={-99,-99};
static Lutador lut[2]; static Projetil proj[2]; static Faisca faiscas[90];
static int fase=FASE_INTRO,faseTimer=0,roundAtual=1,tempoRound=3600,pausado=0;
static int vencedorRound=-1,cenarioAtual=1; static float shake=0;
static int hitstop=0; /* 0.3.6: congelamento curto no acerto */
static u32 bufDownF[2]={0,0},bufHeldF[2]={0,0};
static int bufTimerF[2]={0,0}; /* buffer de botao por lutador */
static u32 entradaHeld[2]={0,0}; /* segurado de cada humano (defesa) */
/* 0.3.13 PvP: estado (implementacao apos os creditos) */
static int pvpAtivo=0,pvpHost=0,pvpOnline=0,pvpConectado=0;
static int pvpEtapa=0,pvpSel=0; /* 0 transporte 1 sala 2 ip 3 espera 4 erro */
static char pvpStatus[96]="",pvpDetalhe[160]="",pvpIpHost[32]="";
static int selRemoto=1,skinRemoto=0,prontoLocal=0,prontoRemoto=0;
static int pvpQuem[2]={0,1},pvpSkin[2]={0,0};
static u32 remotoDown=0,remotoHeld=0;
static int revancheLocal=0,revancheRemoto=0,pvpPedidoPausa=0;
static int pvpUltimoPacote=0,pvpEsperaInicio=0,pvpScanTimer=0;
static int pvpComecarPendente=0,pvpComecarTimer=0;
static int ipOct[4]={192,168,0,1},ipSel=0;
static void pvpReceberPacotes(void);
static void pvpEnviarSnapshot(void);
static void pvpSairDaLuta(void);
static void pvpIniciarPartidaHost(int revanche);
static int pvpVigiar(void);
static void pvpReenviarComecar(void);

static float larguraTexto(const char*s,float e){C2D_Text t;float w=0,h=0;
 C2D_TextBufClear(textBuf);C2D_TextParse(&t,textBuf,s);C2D_TextOptimize(&t);
 C2D_TextGetDimensions(&t,e,e,&w,&h);return w;}
static void texto(float x,float y,float e,u32 c,const char*s){C2D_Text t;
 C2D_TextBufClear(textBuf);C2D_TextParse(&t,textBuf,s);C2D_TextOptimize(&t);
 C2D_DrawText(&t,C2D_WithColor,x,y,0.9f,e,e,c);}
static void textoCentro(float cx,float y,float e,u32 c,const char*s){
 texto(cx-larguraTexto(s,e)/2,y,e,c,s);}
static C2D_Image imgLut(int quem,int skin,int pose){
 return C2D_SpriteSheetGetImage(sheets[quem],skin*10+pose);}
static void desenharFundo(int idx,float x,float y,float w,float h){
 if(!fundos)return;
 C2D_Image img=C2D_SpriteSheetGetImage(fundos,idx);
 C2D_DrawImageAt(img,x,y,0.1f,NULL,w/img.subtex->width,h/img.subtex->height);}
static Faisca*novaParticula(float x,float y,int tipo,u32 cor){
 for(int i=0;i<90;i++)if(faiscas[i].vida<=0){Faisca*p=&faiscas[i];
  p->x=x;p->y=y;p->vx=p->vy=0;p->tipo=tipo;p->cor=cor;p->tam=3;
  p->vida=p->vidaMax=10;return p;}return NULL;}
static void soltarFaiscas(float x,float y,u32 cor){int s=0;
 for(int i=0;i<90&&s<10;i++){if(faiscas[i].vida>0)continue;
  faiscas[i].x=x;faiscas[i].y=y;faiscas[i].vx=(rand()%84-42)/10.0f;
  faiscas[i].vy=-(rand()%56)/10.0f;faiscas[i].vida=faiscas[i].vidaMax=9+rand()%7;
  faiscas[i].tipo=0;faiscas[i].tam=3;faiscas[i].cor=cor;s++;}}
/* poeira nos pes (corrida/pouso/queda): dir = pra onde ela voa */
static void soltarPoeira(float x,float dir,int qtd,float forca){
 for(int s=0;s<qtd;s++){Faisca*p=novaParticula(
   x+(rand()%25-12),CHAO_Y-2-(rand()%5),2,C2D_Color32(198,178,150,255));
  if(!p)return;p->vx=dir*(0.4f+(rand()%14)/10.0f)*forca;
  p->vy=-(0.25f+(rand()%9)/10.0f)*forca;
  p->vida=p->vidaMax=13+rand()%10;p->tam=(4+rand()%5)*forca;}}
/* impacto: faiscas direcionais + anel que expande (tipo 0 soco,
 * 1 chute, 2 poder, 3 defesa) */
static void soltarImpacto(float x,float y,float dir,int tipo,u32 cor){
 int qtd=tipo==2?14:tipo==1?11:8;
 for(int s=0;s<qtd;s++){Faisca*p=novaParticula(x,y,0,cor);if(!p)break;
  float ang=(rand()%120-60)/57.3f,vel=(tipo==2?5.2f:3.8f)+(rand()%30)/10.0f;
  p->vx=dir*cosf(ang)*vel;p->vy=sinf(ang)*vel-0.8f;
  p->vida=p->vidaMax=8+rand()%7;p->tam=tipo==2?4:3;}
 Faisca*anel=novaParticula(x,y,1,cor);
 if(anel){anel->vida=anel->vidaMax=tipo==2?13:10;
  anel->tam=tipo==2?7:5;anel->vx=dir*(tipo==2?2.4f:1.6f);}}
/* risco de velocidade atras do corpo (corrida/dash/queda) */
static void soltarRisco(float x,float y,float dir,u32 cor){
 Faisca*p=novaParticula(x,y,3,cor);if(!p)return;
 p->vx=-dir*(2.5f+(rand()%20)/10.0f);p->vy=0;
 p->vida=p->vidaMax=6+rand()%4;p->tam=10+rand()%12;}

/* ---------- luta ---------- */
static void prepararRound(void){
 for(int i=0;i<2;i++){Lutador*l=&lut[i];l->hp=FICHAS[l->quem].hpMax;
  l->x=i==0?125:275; /* 300/660 no Mobile */
  l->y=0;l->vx=l->vy=0;l->virado=i==0?1:-1;l->pose=POSE_IDLE;
  l->poseTimer=l->atkTimer=l->atkTotal=l->hitstun=l->blockstun=l->tauntTimer=0;
  l->agachado=l->andando=l->iaTimer=l->iaAcao=l->lagTimer=0;proj[i].ativo=0;
  l->dashTimer=l->correndo=l->invuln=l->cortePulo=l->segFrente=0;
  l->escudoTimer=l->overclockTimer=l->iaReacao=l->iaPuloSegura=0;
  l->dirTipo=l->dirDano=l->dirTotal=l->dirMov=0;
  l->puloTimer=l->pousoTimer=l->quedaTimer=l->quedaPendente=0;
  l->atkMov=l->atkStartup=l->atkActive=l->atkRecovery=0;
  l->atkHitstun=l->atkBlockstun=l->atkTocou=l->atkConectou=0;
  l->atkForte=l->atkPendente=l->skidTimer=l->juggle=0;l->atkPush=0;
  l->reacaoTipo=l->movDir=0;l->puloVy=l->recuoVel=l->agachaBlend=0;
  l->dirAlcance=l->dirEmpurrao=l->dirVel=0;}
 tempoRound=optTempo*60;fase=FASE_INTRO;faseTimer=75;vencedorRound=-1;
 comboHits=comboTimer=0;hitstop=0;bufTimerF[0]=bufTimerF[1]=0;
 bufDownF[0]=bufDownF[1]=0;}
static void iniciarLuta(void){
 if(modo==MODO_PVP){ /* host esquerda (P1), convidado direita (P2) */
  lut[0].quem=pvpQuem[0];lut[0].skin=pvpSkin[0];
  lut[1].quem=pvpQuem[1];lut[1].skin=pvpSkin[1];}
 else{
  lut[0].quem=selJogador;lut[0].skin=skinJogador;
  lut[1].quem=modo==MODO_ARCADE?arcadeOrdem[arcadeIdx]:selCpu;
  lut[1].skin=skinCpu;}
 lut[0].vitorias=lut[1].vitorias=0;
 lut[0].energia=lut[1].energia=30;roundAtual=1;pausado=0;
 cenarioAtual=optCenario==0?1+rand()%3:optCenario;
 prepararRound();tela=TELA_LUTA;}
static void prepararArcade(void){int k=0;
 for(int i=0;i<N_LUTADORES;i++)if(i!=selJogador)arcadeOrdem[k++]=i;
 arcadeIdx=0;}
static int ocupado(const Lutador*l){return l->atkTimer>0||l->hitstun>0||
 l->blockstun>0||l->tauntTimer>0||l->puloTimer>0||l->pousoTimer>0||
 l->quedaTimer>0||l->quedaPendente;}
/* 0.3.10 cancelamento estilo KOF: soco/chute que ACERTOU
 * (defesa nao cancela) pode emendar outro golpe da janela do
 * primeiro frame ativo ate 3 frames da recovery. Buffer de 8
 * frames faz o comando sair sozinho nessa janela. */
static int podeCancelar(const Lutador*l){
 if(l->atkTimer<=0||!l->atkConectou)return 0;
 if(l->atkMov!=MOV_SOCO&&l->atkMov!=MOV_CHUTE)return 0;
 int dec=l->atkTotal-l->atkTimer;
 return dec>=l->atkStartup&&
  dec<=l->atkStartup+l->atkActive+3&&
  l->hitstun==0&&l->blockstun==0&&l->tauntTimer==0;}
static void iniciarGolpe(Lutador*l,int mov,int pose){
 const FrameData*fd=&FRAMES[l->quem][mov];
 l->atkMov=mov;l->atkStartup=fd->startup;l->atkActive=fd->active;
 l->atkRecovery=fd->recovery;l->atkHitstun=fd->hitstun;
 l->atkBlockstun=fd->blockstun;l->atkPush=fd->pushback;
 l->atkTotal=fd->startup+fd->active+fd->recovery;
 l->atkTimer=l->atkTotal;l->atkTocou=l->atkConectou=0;
 l->atkForte=l->atkPendente=0;l->skidTimer=0;l->dashTimer=0;
 l->pose=pose;l->poseTimer=l->atkTotal;
 /* golpe saindo da corrida desliza um pouco pra frente */
 if(l->correndo&&l->y==0&&(mov==MOV_SOCO||mov==MOV_CHUTE||
    mov==MOV_FRENTE))l->recuoVel+=l->virado*1.15f;}
static void atacar(Lutador*l,int tipo,int forte){
 if((ocupado(l)&&!podeCancelar(l))||fase!=FASE_LUTANDO)return;
 int mov=tipo==POSE_SOCO?MOV_SOCO:tipo==POSE_CHUTE?MOV_CHUTE:
  MOV_ESPECIAL;
 l->dirTipo=0;l->atkTipo=tipo;
 iniciarGolpe(l,mov,tipo);l->atkForte=forte;
 if(tipo==POSE_ESPECIAL&&l->quem==5){ /* ALEX Dash Punch: avanca
   sem projetil; forte (baixo+X) mais rapido e mais dano */
  l->dirTipo=3;l->dirTotal=l->atkTotal;
  l->dirMov=l->atkStartup+l->atkActive;
  l->dirVel=l->virado*(forte?7.2f:6.2f);
  l->dirDano=(int)(FICHAS[5].dEsp*(forte?1.6f:1));
  l->dirAlcance=60;l->dirEmpurrao=forte?16:12;
  if(forte){l->atkHitstun+=3;l->atkBlockstun+=2;}}
 else if(tipo==POSE_ESPECIAL)
  l->atkPendente=1; /* projetil so sai no fim do startup */}
/* dispara o projetil do especial (frame ativo da tabela);
 * apanhar no startup cancela e ele nunca sai, igual KOF */
static void dispararProjetil(int idx){
 Lutador*l=&lut[idx];int forte=l->atkForte;
 if(proj[idx].ativo)return;
 proj[idx].ativo=1;proj[idx].dono=idx;
 proj[idx].x=l->x+l->virado*26;proj[idx].y=52+l->y;
 proj[idx].vx=l->virado*FICHAS[l->quem].velProj*(forte?1.35f:1);
 proj[idx].dano=(int)(FICHAS[l->quem].dEsp*(forte?1.6f:1))+
  (l->overclockTimer>0?3:0);
 proj[idx].hitstun=l->atkHitstun+(forte?3:0);
 proj[idx].blockstun=l->atkBlockstun+(forte?2:0);
 proj[idx].empurrao=l->atkPush+(forte?4:0);}
/* tipo: 0 soco, 1 chute, 2 poder/especial, 3 unico/pesado.
 * hitstun/blockstun vem da tabela FRAMES do golpe. Retorna 0
 * sem efeito (invuln/derrubado), 1 defesa, 2 acertou, 3
 * derrubou, 4 escudo segurou. Dano/vida iguais aos de antes. */
static int receberGolpe(int idx,int dano,float emp,int tipo,
 int hitstun,int blockstun){
 Lutador*l=&lut[idx],*o=&lut[1-idx];int def=0;
 if(l->invuln>0||l->quedaTimer>0||l->quedaPendente)return 0;
 float dir=o->x<l->x?1:-1;
 float ix=l->x-dir*15,iy=CHAO_Y-(tipo==1?52:82)-l->y; /* ponto do impacto */
 if(l->escudoTimer>0){ /* escudo cibernetico: segura tudo, so empurra */
  l->blockstun=blockstun>5?blockstun-3:3;
  l->recuoVel=dir*emp*0.10f;l->reacaoTipo=3;
  soltarImpacto(ix,iy,dir,3,COL_GOLD);
  l->energia+=4;if(l->energia>100)l->energia=100;return 4;}
 int emCombo=l->hitstun>0||l->y>0; /* ja estava preso/no ar */
 if(l->y==0&&l->atkTimer==0&&l->hitstun==0&&l->puloTimer==0){
  if(idx==0||modo==MODO_PVP){u32 h=entradaHeld[idx];
   /* segurar tras defende; baixo+tras defende agachado */
   def=(l->virado>0?(h&KEY_LEFT):(h&KEY_RIGHT))!=0;}
  else def=l->iaAcao==2&&modo!=MODO_TREINO;}
 l->reacaoTipo=tipo;
 if(def){l->hp-=dano>4?1:0;l->blockstun=blockstun;
  l->recuoVel=dir*emp*0.14f; /* recuo suave da defesa */
  if(hitstop<2)hitstop=2;
  soltarImpacto(ix,iy,dir,3,COL_VIOLET);
  soltarPoeira(l->x,dir,3,0.7f);}
 else{l->hp-=dano;l->hitstun=hitstun;
  l->atkTimer=l->tauntTimer=l->puloTimer=0;l->atkPendente=0;
  l->vx*=0.35f;
  l->pose=POSE_HIT;l->poseTimer=l->hitstun;
  hitstop=tipo==0?2:tipo==1?3:5; /* hitstop por golpe */
  shake=tipo==0?2:tipo==1?3:4.5f;
  soltarImpacto(ix,iy,dir,tipo,tipo==2?FICHAS[o->quem].corProj:COL_GOLD);
  /* golpe pesado, poder forte ou acerto no ar derruba (cai,
   * fica no chao e levanta); o resto e recuo suave com easing */
  int derruba=(dano>=16||emp>=18||(l->y>6&&(dano>=8||l->juggle>=2)));
  if(derruba){l->quedaPendente=1;l->vy=tipo==2?6.4f:5.2f;
   l->vx=dir*(tipo==2?3.4f:2.6f);l->recuoVel=0;l->correndo=0;}
  else{l->recuoVel=dir*emp*(tipo==0?0.20f:tipo==1?0.23f:0.26f);
   /* juggle leve: acerto fraco no ar levanta um pouco e
    * mantem o combo; pesado derruba (acima) */
   if(l->y>0){l->juggle++;if(l->vy<4.2f)l->vy=4.2f;}}
  /* combo so conta acerto de verdade, e so emenda se ele ja
   * estava em hitstun/no ar (defesa e golpe solto nao contam) */
  if(idx==1||modo==MODO_PVP){comboHits=emCombo?comboHits+1:1;
   comboTimer=hitstun+12;comboDono=1-idx;}}
 /* pushback no canto: sem espaco pra recuar, quem bateu e
  * empurrado pra tras (senao o combo no canto nao acabava) */
 if(o->y==0&&((dir>0&&l->x>TOP_W-46)||(dir<0&&l->x<46)))
  o->recuoVel-=dir*emp*0.10f;
 l->energia+=6;if(l->energia>100)l->energia=100;
 if(l->hp<0)l->hp=0;
 return def?1:(l->quedaPendente?3:2);}
/* golpe unico (cima+X): energia sai na ativacao e o efeito so
 * acontece no fim do startup (tabela FRAMES); apanhar antes
 * cancela o efeito. Batuta tenta o agarrao nos frames ativos. */
static void golpeUnico(int idx){
 Lutador*l=&lut[idx];
 if((ocupado(l)&&!podeCancelar(l))||fase!=FASE_LUTANDO)return;
 l->dirTipo=0;l->atkTipo=POSE_ESPECIAL;
 iniciarGolpe(l,MOV_UNICO,POSE_ESPECIAL);
 if(l->quem==0&&l->energia>=20){l->energia-=20;l->atkForte=1;}
 else if(l->quem==2&&l->energia>=25){l->energia-=25;l->atkForte=1;}
 else if(l->quem==4&&l->energia>=25){l->energia-=25;l->atkForte=1;}
 if(l->quem==5){ /* ALEX cabecada/upper: avanca de cabeca, 15 */
  l->dirTipo=3;l->dirTotal=l->atkTotal;
  l->dirMov=l->atkStartup+l->atkActive;
  l->dirVel=l->virado*5.4f;
  l->dirDano=15;l->dirAlcance=56;l->dirEmpurrao=16;
  if(l->y==0){l->vy=5.0f;l->vx=0;}} /* sobe um pouco no upper */
 else l->atkPendente=1;}
static void executarUnico(int idx){
 Lutador*l=&lut[idx],*o=&lut[1-idx];
 if((l->quem==0||l->quem==2||l->quem==4)&&!l->atkForte){
  l->atkPendente=0;return;} /* sem energia: so a animacao */
 if(l->quem==0){ /* teleporte (energia ja saiu na ativacao) */
  l->x=o->x+(o->virado>0?-44:44);soltarFaiscas(l->x,CHAO_Y-70,COL_PURPLE);
  l->atkPendente=0;}
 else if(l->quem==1){ /* agarrao/ombrada nos frames ativos */
  int res=0;
  if(fabsf(o->x-l->x)<58)
   res=receberGolpe(1-idx,16,18,3,l->atkHitstun,l->atkBlockstun);
  else if(l->atkTotal-l->atkTimer==l->atkStartup){
   l->x+=l->virado*46; /* ombrada avanca uma vez */
   if(fabsf(o->x-l->x)<48)
    res=receberGolpe(1-idx,13,14,3,l->atkHitstun,l->atkBlockstun);}
  if(res>=1){l->atkTocou=1;l->atkPendente=0;
   if(res>=2)l->atkConectou=1;}}
 else if(l->quem==2){ /* lag: so pega se acertar de verdade */
  int res=receberGolpe(1-idx,4,4,2,l->atkHitstun,l->atkBlockstun);
  if(res>=2)o->lagTimer=156;
  l->atkPendente=0;}
 else if(l->quem==3){l->energia+=26;if(l->energia>100)l->energia=100;
  l->hp+=4;if(l->hp>FICHAS[3].hpMax)l->hp=FICHAS[3].hpMax;
  l->pose=POSE_TAUNT;l->atkPendente=0;} /* danca musical */
 else if(l->quem==4){l->escudoTimer=180;l->overclockTimer=240;
  soltarFaiscas(l->x,CHAO_Y-80,COL_GOLD);l->atkPendente=0;}}
/* Frente+X (dir=1) e tras+X (dir=2), igual ao Mobile: 20 de energia
 * cada, sem energia nao executa (nem cai pro X normal). Frente e a
 * direcao do oponente (virado), tras e a oposta. O avanco/recuo
 * anda nos primeiros dirMov frames; o acerto (dano/alcance/
 * empurrao) e conferido no atualizarLutador. */
static void golpeDirecional(int idx,int dir){
 Lutador*l=&lut[idx];
 if((ocupado(l)&&!podeCancelar(l))||fase!=FASE_LUTANDO||l->y>0)return;
 if(l->energia<20)return;
 l->energia-=20;
 l->dirTipo=dir;l->atkTipo=POSE_ESPECIAL;
 iniciarGolpe(l,dir==1?MOV_FRENTE:MOV_TRAS,POSE_ESPECIAL);
 l->dashTimer=l->correndo=l->segFrente=0;
 if(dir==1){ /* frente+X: avanco com dano */
  if(l->quem==0){ /* Garra das Trevas: 11 */
   l->pose=POSE_SOCO;l->dirTotal=l->atkTotal;l->dirMov=9;l->dirVel=l->virado*5.0f;
   l->dirDano=11;l->dirAlcance=60;l->dirEmpurrao=9;}
  else if(l->quem==1){ /* Cabecada: 14, avanco curto, empurrao grande */
   l->pose=POSE_ESPECIAL;l->dirTotal=l->atkTotal;l->dirMov=8;l->dirVel=l->virado*4.0f;
   l->dirDano=14;l->dirAlcance=56;l->dirEmpurrao=20;}
  else if(l->quem==2){ /* Teclado Voador: 10 + lag 72 se acertar */
   l->pose=POSE_ESPECIAL;l->dirTotal=l->atkTotal;l->dirMov=10;l->dirVel=l->virado*4.7f;
   l->dirDano=10;l->dirAlcance=58;l->dirEmpurrao=8;}
  else if(l->quem==3){ /* Pandeiro Giratorio: 8, avanco rapido */
   l->pose=POSE_SOCO;l->dirTotal=l->atkTotal;l->dirMov=8;l->dirVel=l->virado*6.5f;
   l->dirDano=8;l->dirAlcance=56;l->dirEmpurrao=7;}
  else if(l->quem==4){ /* MUSHI Punho Voltaico: 13 */
   l->pose=POSE_SOCO;l->dirTotal=l->atkTotal;l->dirMov=9;l->dirVel=l->virado*5.0f;
   l->dirDano=13;l->dirAlcance=58;l->dirEmpurrao=11;}
  else{ /* ALEX Soco Avancando: 12, rapido */
   l->pose=POSE_SOCO;l->dirTotal=l->atkTotal;l->dirMov=8;l->dirVel=l->virado*6.2f;
   l->dirDano=12;l->dirAlcance=60;l->dirEmpurrao=9;}}
 else{ /* tras+X: recuo com efeito */
  if(l->quem==0){ /* Passo Sombrio: recuo invulneravel ~14, sem dano */
   l->pose=POSE_ESPECIAL;l->dirTotal=l->atkTotal;l->dirMov=9;l->dirVel=-l->virado*5.3f;
   l->dirDano=0;l->dirAlcance=0;l->dirEmpurrao=0;l->invuln=14;
   soltarFaiscas(l->x,CHAO_Y-70,COL_PURPLE);}
  else if(l->quem==1){ /* Rugido de Guarda: recuo + empurra/6 se perto */
   l->pose=POSE_TAUNT;l->dirTotal=l->atkTotal;l->dirMov=7;l->dirVel=-l->virado*3.4f;
   l->dirDano=6;l->dirAlcance=66;l->dirEmpurrao=16;}
  else if(l->quem==2){ /* Backup: recuo +18 de energia */
   l->pose=POSE_ESPECIAL;l->dirTotal=l->atkTotal;l->dirMov=8;l->dirVel=-l->virado*4.3f;
   l->dirDano=0;l->dirAlcance=0;l->dirEmpurrao=0;
   l->energia+=18;if(l->energia>100)l->energia=100;
   soltarFaiscas(l->x,CHAO_Y-70,COL_GREEN);}
  else if(l->quem==3){ /* Trompete de Recuo: recua + empurra/5 se perto */
   l->pose=POSE_ESPECIAL;l->dirTotal=l->atkTotal;l->dirMov=8;l->dirVel=-l->virado*4.7f;
   l->dirDano=5;l->dirAlcance=64;l->dirEmpurrao=14;}
  else if(l->quem==4){ /* MUSHI Campo Magnetico: recuo + escudo 72 */
   l->pose=POSE_ESPECIAL;l->dirTotal=l->atkTotal;l->dirMov=7;l->dirVel=-l->virado*3.7f;
   l->dirDano=0;l->dirAlcance=66;l->dirEmpurrao=14;
   l->escudoTimer=72;soltarFaiscas(l->x,CHAO_Y-80,COL_GOLD);}
  else{ /* ALEX Guarda Recuada: recua com guarda (escudo 45) */
   l->pose=POSE_AGACHAR;l->dirTotal=l->atkTotal;l->dirMov=7;l->dirVel=-l->virado*4.6f;
   l->dirDano=0;l->dirAlcance=0;l->dirEmpurrao=0;
   l->escudoTimer=45;soltarFaiscas(l->x,CHAO_Y-80,COL_ORANGE);}}
 l->poseTimer=l->atkTotal;}
static void atualizarLutador(int idx,u32 down,u32 held){
 Lutador*l=&lut[idx],*o=&lut[1-idx];const Ficha*f=&FICHAS[l->quem];
 /* humano: P1 sempre; no PvP o host tambem aplica os inputs
  * remotos no lut[1] com o mesmo dash/corrida/pulo/buffer */
 int humano=idx==0||modo==MODO_PVP;
 l->andando=l->agachado=0;l->movDir=0;
 /* recuo suave (pushback com easing) no chao */
 if(l->recuoVel!=0&&l->y==0){l->x+=l->recuoVel;l->recuoVel*=0.78f;
  if(fabsf(l->recuoVel)<0.05f)l->recuoVel=0;}
 if(l->y==0)l->juggle=0;
 if(l->pousoTimer>0)l->pousoTimer--;
 if(l->skidTimer>0)l->skidTimer--;
 if(l->quedaTimer>0&&--l->quedaTimer==0&&l->invuln<8)l->invuln=8;
 /* 0.3.10 buffer de 8 frames: apertar A/B/X/Y ou cima durante
  * golpe, hitstun, pouso ou derrapada guarda o comando e ele
  * executa assim que liberar (ou na janela de cancelamento) */
 if(humano&&fase==FASE_LUTANDO){
  if(down&(KEY_A|KEY_B|KEY_X|KEY_Y|KEY_UP)){
   bufDownF[idx]=down;bufHeldF[idx]=held;bufTimerF[idx]=8;}
  else if(bufTimerF[idx]>0)bufTimerF[idx]--;}
 if(fase==FASE_LUTANDO&&(!ocupado(l)||(podeCancelar(l)&&
    (!humano||bufTimerF[idx]>0||(down&(KEY_A|KEY_B|KEY_X)))))){
  int esq=0,dir=0,cima=0,baixo=0,soco=0,chute=0,esp=0,taunt=0,unico=0;
  int dirFrente=0,dirTras=0; /* CPU: golpe direcional as vezes */
  if(humano){u32 bd=down,bh=held;
   if(!(down&(KEY_A|KEY_B|KEY_X|KEY_Y|KEY_UP))&&bufTimerF[idx]>0&&bufDownF[idx]){
    bd=bufDownF[idx];bh=held|bufHeldF[idx];
    bufTimerF[idx]=0;bufDownF[idx]=0;} /* usa o buffer */
   esq=held&KEY_LEFT;dir=held&KEY_RIGHT;cima=bd&KEY_UP;
   baixo=bh&KEY_DOWN;soco=bd&KEY_A;chute=bd&KEY_B;
   esp=bd&KEY_X;taunt=bd&KEY_Y;unico=(bh&KEY_UP)&&(bd&KEY_X);
   if(soco||chute||esp||taunt||cima)bufDownF[idx]=0;}
  else if(modo!=MODO_TREINO){float dist=fabsf(o->x-l->x);
   /* 0.3.8 CPU tatica: reage a ameaca conforme a dificuldade
    * (facil reage pouco e devagar, dificil le o jogo). A chance
    * so e sorteada com iaReacao zerado; errar poe espera curta
    * (nao e reacao perfeita de frame), acertar poe espera longa. */
   static const int chAA[3]={15,45,75},chDef[3]={20,50,80},
    chPune[3]={25,55,85},chProj[3]={15,45,70};
   int dif=optDificuldade,reagiu=0;
   if(l->y==0&&l->iaReacao==0&&!podeCancelar(l)){
    int ameaca=0,chance=0,acao=0; /* 1 anti-aereo 2 defende 3 pune 4 projetil */
    if(o->y>22&&(l->x-o->x)*o->vx>0&&dist<105){ameaca=1;chance=chAA[dif];
     acao=dist<42?2:1;} /* pulo vindo: anti-aereo, perto demais defende */
    else if(proj[0].ativo&&(l->x-proj[0].x)*proj[0].vx>0&&
            fabsf(proj[0].x-l->x)<95){ameaca=1;chance=chProj[dif];acao=4;}
    else if(o->atkTimer>0&&dist<78&&(o->y==0||dist<55)){
     ameaca=1;
     if(dist<60&&!o->atkConectou&&o->atkTotal-o->atkTimer>=
        o->atkStartup+o->atkActive){chance=chPune[dif];acao=3;}
     else{chance=chDef[dif];acao=2;}} /* ataque perto: defende/dash tras */
    else if(o->tauntTimer>0&&dist<72){ameaca=1;chance=chPune[dif];acao=3;}
    else if(o->dashTimer>0&&dist<85){ameaca=1;chance=chDef[dif];acao=2;}
    if(ameaca){if(rand()%100<chance){reagiu=1;
       l->iaReacao=dif==0?70:dif==1?55:42;
       if(acao==1){if(dist>48)chute=1;else soco=1;l->iaAcao=0;}
       else if(acao==3){if(dist<50)soco=1;else chute=1;l->iaAcao=0;}
       else if(acao==4&&rand()%100<(dif==0?25:50)){
        /* pula por cima do projetil: alto e longo */
        l->iaAcao=1;cima=1;l->iaPuloSegura=99;l->correndo=1;}
       else if(rand()%100<(dif==2?45:dif==1?30:15)){
        /* dash pra tras invulneravel, igual ao jogador */
        l->dashTimer=MECANICAS[l->quem].dashTras;
        l->dashDir=o->x>l->x?-1:1;
        l->invuln=MECANICAS[l->quem].invulnTras;
        l->correndo=0;l->iaAcao=0;}
       else{l->iaAcao=2;if(l->iaTimer<12)l->iaTimer=12;}}
      else l->iaReacao=dif==0?16:dif==1?12:8;}}
   if(!reagiu&&--l->iaTimer<=0){l->iaTimer=(8+rand()%12)/(dif+1)+4; /* 0.3.6 CPU rapida */
    int r=rand()%100;
    if(dist>120)l->iaAcao=r<90?1:0;
    else if(dist>52)l->iaAcao=r<78?1:(r<88?2:0);
    else l->iaAcao=r<70?3:(r<84?2:1);
    /* aproximacao tatica: de longe corre e as vezes entra de
     * pulo baixo (hop) ou pulo alto por cima de projetil/zone */
    if(dist>105&&dist<215&&r<(dif==0?10:dif==1?22:32)){
     l->iaAcao=1;cima=1;l->iaPuloSegura=2;l->correndo=1;}
    else if(dist>=215&&r<(dif==0?6:14)){
     l->iaAcao=1;cima=1;l->iaPuloSegura=99;l->correndo=1;}
    /* Alex CPU: Dash Punch de longe pra encurtar (sem projetil) */
    if(!cima&&dist>90&&dist<240&&r<(l->quem==5?42:32))atacar(l,POSE_ESPECIAL,0);
    if(l->quem==5&&dist>40&&dist<110&&r>=84&&r<92)golpeUnico(idx);
    if(l->quem==4&&l->energia>=25&&l->overclockTimer==0&&r>=70&&r<82)
     golpeUnico(idx);
    /* direcional da CPU: frente+X de media distancia, tras+X de perto */
    if(l->energia>=20&&dist>52&&dist<150&&r>=80&&r<90)dirFrente=1;
    if(l->energia>=20&&dist<70&&r>=90&&r<96)dirTras=1;
    if(r>=96&&!dirTras&&!cima){cima=1; /* pulo surpresa baixo ou alto */
     l->iaPuloSegura=rand()%2?2:99;}}
   if(l->iaAcao==1){if(o->x>l->x)dir=1;else esq=1;}
   /* CPU corre atras (KOF); facil so de bem longe, e pousando de
    * pulo avancando retoma a corrida ate chegar perto */
   if(l->y==0){int corria=l->correndo;
    l->correndo=(l->iaAcao==1&&
     (dist>(dif==0?130:dif==1?85:70)||(l->correndo&&dist>42)));
    if(corria&&!l->correndo&&l->atkTimer==0)
     l->skidTimer=MECANICAS[l->quem].skid;}
   if(l->iaAcao==2){if(o->x>l->x)esq=1;else dir=1;}
   if(l->iaAcao==3&&dist<58){if(rand()%2)soco=1;else chute=1;l->iaAcao=0;}
   /* CPU emenda combo no cancelamento (0.3.6, por dificuldade) */
   if(podeCancelar(l)&&dist<60&&rand()%100<(dif==0?30:dif==1?60:85)){
    if(rand()%100<35){chute=1;soco=0;}else{soco=1;chute=0;}}}
  float vel=f->vel*(l->lagTimer>0?0.4f:1)*(l->overclockTimer>0?1.35f:1);
  int cancelando=l->atkTimer>0; /* so entrou pra emendar golpe */
  if(l->y==0)l->virado=o->x>=l->x?1:-1;
  if(baixo&&l->y==0)l->agachado=1;
  /* KOF: toque duplo frente+segurar=corrida, tras tras=dash tras,
   * segurar frente longe tambem corre (igual ao Mobile 0.9.15) */
  if(humano&&l->y==0&&!l->agachado&&!cancelando){
   int tocou=(down&KEY_RIGHT)?1:(down&KEY_LEFT)?-1:0;
   if(tocou){if(tocou==ultimoToqueDirF[idx]&&frame-ultimoToqueFrameF[idx]<=17){
      if(tocou==l->virado){l->dashTimer=MECANICAS[l->quem].dashFrente;
       l->dashDir=tocou;l->correndo=1;l->skidTimer=0;}
      else{l->dashTimer=MECANICAS[l->quem].dashTras;l->dashDir=tocou;
       l->invuln=MECANICAS[l->quem].invulnTras;l->correndo=0;
       l->skidTimer=0;}
      ultimoToqueDirF[idx]=0;}
     else{ultimoToqueDirF[idx]=tocou;ultimoToqueFrameF[idx]=frame;}}
   int frente=l->virado>0?dir:esq;
   if(frente&&fabsf(o->x-l->x)>90){if(++l->segFrente>18)l->correndo=1;}
   else l->segFrente=0;
   /* soltou a frente correndo: derrapada (skid) por personagem;
    * golpe, pulo e dash cancelam a derrapada */
   if(!frente&&l->correndo&&l->dashTimer==0){
    l->skidTimer=MECANICAS[l->quem].skid;
    soltarPoeira(l->x+l->virado*10,l->virado,4,
                 ANIMS[l->quem].poeiraEsc);}
   if(!frente)l->correndo=0;}
  /* 0.3.8: andar/corrida/dash so no chao; no ar vale o vx do
   * impulso (sem controle aereo, igual KOF/SF) */
  if(!cancelando&&l->y==0&&l->dashTimer>0){l->x+=l->dashDir*vel*2.7f;l->andando=1;
   l->movDir=l->dashDir;l->dashTimer--;
   if(frame%2==0)soltarPoeira(l->x-l->dashDir*10,-l->dashDir,2,ANIMS[l->quem].poeiraEsc);}
  else if(!cancelando&&l->y==0&&!l->agachado&&!unico&&l->skidTimer==0){
   float v=l->correndo?vel*2.0f:vel;
   if(esq){l->x-=v;l->andando=1;l->movDir=-1;}
   if(dir){l->x+=v;l->andando=1;l->movDir=1;}
   if(esq&&dir)l->movDir=0;
   /* poeira nos pes: corrida levanta poeira e risco de velocidade,
    * andar/recuar so um pouquinho */
   if(l->andando&&l->movDir!=0){
    if(l->correndo){if((frame+idx*2)%4==0)
      soltarPoeira(l->x-l->movDir*11,-l->movDir,2,0.95f*ANIMS[l->quem].poeiraEsc);
     if((frame+idx*3)%6==0)
      soltarRisco(l->x-l->movDir*16,CHAO_Y-46-(rand()%36),l->movDir,
                  FICHAS[l->quem].corProj);}
    else if((frame+idx*4)%9==0)
     soltarPoeira(l->x-l->movDir*9,-l->movDir,1,0.5f*ANIMS[l->quem].poeiraEsc);}}
  if(cima&&!cancelando&&l->y==0&&!l->agachado&&!unico){
   /* impulso do pulo (squash) por personagem antes de sair do
    * chao; pulo cancela a derrapada da corrida */
   l->skidTimer=0;
   l->puloTimer=MECANICAS[l->quem].puloImpulso;
   l->puloVy=f->pulo*PULO_IMPULSO;l->cortePulo=1;
   l->pose=POSE_AGACHAR;soltarPoeira(l->x,l->virado,3,0.6f*ANIMS[l->quem].poeiraEsc);
   /* corrida/dash = pulo longo pra frente (dash tras = longo pra
    * tras), andando = pulo normal na direcao, parado = vertical */
   if(l->dashTimer>0){l->vx=l->dashDir*vel*2.3f;
    if(l->vx>8.2f)l->vx=8.2f;if(l->vx<-8.2f)l->vx=-8.2f;l->dashTimer=0;}
   else if(l->correndo){l->vx=l->virado*vel*1.9f;
    if(l->vx>7.4f)l->vx=7.4f;if(l->vx<-7.4f)l->vx=-7.4f;}
   else l->vx=(dir?vel:0)-(esq?vel:0);
   if(idx==1&&l->iaPuloSegura==0)l->iaPuloSegura=99;}
  /* prioridade do X: cima+X unico > baixo+X forte > frente+X >
   * tras+X > X normal. Frente = direcao do oponente (virado),
   * tras = oposta; direcional so no chao e custa 20 (sem energia
   * nao executa). Y taunt so provoca. */
  int frenteX=dirFrente||(esp&&l->y==0&&(l->virado>0?dir:esq));
  int trasX=dirTras||(esp&&l->y==0&&(l->virado>0?esq:dir));
  if(unico)golpeUnico(idx);
  else if(soco)atacar(l,POSE_SOCO,0);
  else if(chute)atacar(l,POSE_CHUTE,0);
  else if(esp&&baixo){int forte=l->energia>=50;
   if(forte)l->energia-=50;atacar(l,POSE_ESPECIAL,forte);}
  else if(frenteX)golpeDirecional(idx,1);
  else if(trasX)golpeDirecional(idx,2);
  else if(esp)atacar(l,POSE_ESPECIAL,0);
  else if(taunt&&!cancelando&&l->y==0){l->dashTimer=l->correndo=0;
   l->tauntTimer=28;l->pose=POSE_TAUNT;
   l->poseTimer=28;l->energia+=12;if(l->energia>100)l->energia=100;}}
 /* 0.3.10: projetil/golpe unico so saem no fim do startup;
  * o agarrao do Batuta tenta durante os frames ativos */
 if(l->atkTimer>0&&l->atkPendente){
  int dec=l->atkTotal-l->atkTimer;
  if(dec>=l->atkStartup){
   if(l->atkMov==MOV_ESPECIAL){dispararProjetil(idx);l->atkPendente=0;}
   else if(l->atkMov==MOV_UNICO){
    if(dec<l->atkStartup+l->atkActive)executarUnico(idx);
    else l->atkPendente=0;}}}
 /* avanco/recuo do golpe direcional nos primeiros dirMov frames */
 if(l->atkTimer>0&&l->dirTipo&&l->atkTimer>l->dirTotal-l->dirMov){
  l->x+=l->dirVel;l->andando=1;l->movDir=l->dirVel>0?1:-1;
  if(frame%3==0)soltarPoeira(l->x-l->movDir*10,-l->movDir,1,0.8f);}
 /* pulo baixo x alto: soltar cima cedo (no impulso ou logo na
  * subida) corta o impulso p/ 30% = hop; segurar = pulo alto.
  * CPU segura cima iaPuloSegura frames (2=baixo, 99=alto). */
 if(l->puloTimer>0){
  if(l->cortePulo){
   int soltou=humano?!(held&KEY_UP):(l->iaPuloSegura>0?--l->iaPuloSegura==0:1);
   if(soltou){l->puloVy=f->pulo*PULO_IMPULSO*MECANICAS[l->quem].cortePulo;
    l->cortePulo=0;}}
  l->x+=l->vx*0.30f; /* desliza um pouco no agachamento */
  if(--l->puloTimer==0){l->vy=l->puloVy;l->pose=POSE_PULAR;
   soltarPoeira(l->x,l->vx>0.5f?-1:l->vx<-0.5f?1:0,7,ANIMS[l->quem].poeiraEsc);
   if(fabsf(l->vx)>3)soltarRisco(l->x,CHAO_Y-30,l->vx>0?1:-1,
                                 FICHAS[l->quem].corProj);}}
 else if(l->cortePulo&&
  l->vy>f->pulo*PULO_IMPULSO*MECANICAS[l->quem].cortePulo){
  int soltou=humano?!(held&KEY_UP):(l->iaPuloSegura>0?--l->iaPuloSegura==0:1);
  if(soltou){l->vy=f->pulo*PULO_IMPULSO*MECANICAS[l->quem].cortePulo;
   l->cortePulo=0;}}
 else l->cortePulo=0;
 /* arco parabolico com gravidade assimetrica: subida rapida,
  * apice curto, queda bem mais rapida (sem flutuar) */
 if(l->vy!=0||l->y>0){float vyAntes=l->vy;
  l->x+=l->vx;l->y+=l->vy;
  float grav=l->vy>2.6f?GRAV_SUBIDA:l->vy>-2.6f?GRAV_APICE:GRAV_QUEDA;
  l->vy-=grav;if(l->vy<-QUEDA_MAX)l->vy=-QUEDA_MAX;
  if(l->y<=0){l->y=0;l->vy=0;l->vx=0;l->cortePulo=0;
   if(l->quedaPendente){ /* caiu de golpe pesado/no ar */
    l->quedaPendente=0;l->quedaTimer=52;l->hitstun=0;l->correndo=0;
    if(shake<3)shake=3;soltarPoeira(l->x,0,14,1.5f*ANIMS[l->quem].poeiraEsc);
    soltarImpacto(l->x,CHAO_Y-8,0,1,C2D_Color32(198,178,150,255));}
   else{ /* pouso: landing recovery por personagem (queda
     * forte +2; golpe aereo que ainda estava ativo +4 e o
     * golpe acaba no pouso, igual KOF) */
    int forte=vyAntes<-10.0f;
    if(l->hitstun==0){
     l->pousoTimer=MECANICAS[l->quem].pouso+(forte?2:0)+
      (l->atkTimer>0?4:0);
     if(l->atkTimer>0){l->atkTimer=0;l->dirTipo=0;l->atkPendente=0;}}
    soltarPoeira(l->x,0,forte?10:6,(forte?1.25f:0.9f)*ANIMS[l->quem].poeiraEsc);}
   /* pousou segurando frente: retoma a corrida; soltou, para */
   if(humano&&!(l->virado>0?(held&KEY_RIGHT):(held&KEY_LEFT)))
    l->correndo=0;}
  else if(l->vy<-11.0f&&(frame+idx)%3==0) /* queda rapida: riscos */
   soltarRisco(l->x+(rand()%25-12),CHAO_Y-60-l->y,
               l->vx>=0?1:-1,C2D_Color32(220,225,255,255));}
 /* transicao suave do agachamento (entra e sai sem tranco) */
 l->agachaBlend+=( (l->agachado?1.0f:0.0f)-l->agachaBlend)*0.45f;
 if(l->agachaBlend<0.02f)l->agachaBlend=0;
 if(l->agachaBlend>0.98f)l->agachaBlend=1;
 if(l->x<28)l->x=28;if(l->x>TOP_W-28)l->x=TOP_W-28;
 if(l->y==0&&o->y==0&&fabsf(l->x-o->x)<34)
  l->x=o->x+(l->x<o->x?-34:34);
 /* acerto corpo a corpo nos frames ATIVOS da tabela FRAMES:
  * soco/chute, direcional frente/tras e avanco do Alex
  * (dirDano/dirAlcance/dirEmpurrao; dano 0 = so empurra).
  * Invulneravel nao consome o golpe: os frames ativos seguem
  * valendo; defesa/escudo consomem, mas nao abrem cancelamento. */
 if(l->atkTimer>0&&!l->atkTocou&&(l->dirTipo||l->atkTipo!=POSE_ESPECIAL)){
  int dec=l->atkTotal-l->atkTimer;
  float alc=l->dirTipo?l->dirAlcance:(l->atkTipo==POSE_SOCO?48:56);
  if(alc>0&&dec>=l->atkStartup&&
     dec<l->atkStartup+l->atkActive&&fabsf(o->x-l->x)<alc&&
     fabsf(o->y-l->y)<60&&(o->x-l->x)*l->virado>0){
   int dano=l->dirTipo?l->dirDano:
    (l->atkTipo==POSE_SOCO?f->dSoco:f->dChute);
   if(dano>0&&l->overclockTimer>0)dano+=2;
   float emp=l->dirTipo?l->dirEmpurrao:l->atkPush;
   if(dano>0){
    int tipo=l->dirTipo==3?2:l->dirTipo?1:
             (l->atkTipo==POSE_SOCO?0:1);
    int res=receberGolpe(1-idx,dano,emp,tipo,
                         l->atkHitstun,l->atkBlockstun);
    if(res>=1){l->atkTocou=1;
     if(res>=2)l->atkConectou=1; /* so acerto cancela/emenda */
     l->energia+=res>=2?8:4;if(l->energia>100)l->energia=100;
     /* recuo suave de quem bateu (mais na defesa, igual KOF) */
     if(l->y==0&&!l->dirTipo)
      l->recuoVel-=l->virado*(res==1?1.05f:0.5f);
     /* Nuscas frente+X: lag de 72 frames so se acertar */
     if(l->dirTipo==1&&l->quem==2&&res>=2)o->lagTimer=72;}}
   else{ /* Campo Magnetico: so empurra, sem dano */
    l->atkTocou=1;
    o->x+=(o->x<l->x?-1:1)*emp;
    if(o->x<28)o->x=28;if(o->x>TOP_W-28)o->x=TOP_W-28;
    soltarFaiscas(o->x-(o->x<l->x?-16:16),CHAO_Y-80-o->y,COL_GOLD);}}}
 if(l->atkTimer>0&&--l->atkTimer==0)l->dirTipo=0;
 if(l->hitstun>0)l->hitstun--;if(l->invuln>0)l->invuln--;
 if(l->blockstun>0)l->blockstun--;if(l->tauntTimer>0)l->tauntTimer--;
 if(l->poseTimer>0)l->poseTimer--;if(l->lagTimer>0)l->lagTimer--;
 if(l->escudoTimer>0)l->escudoTimer--;if(l->overclockTimer>0)l->overclockTimer--;
 if(l->iaReacao>0)l->iaReacao--;
 if(l->quedaTimer>0)l->pose=l->quedaTimer>14?POSE_HIT:POSE_AGACHAR;
 else if(l->quedaPendente)l->pose=POSE_HIT;
 else if(l->puloTimer>0||l->pousoTimer>0)l->pose=POSE_AGACHAR;
 else if(l->blockstun>0)l->pose=POSE_IDLE; /* guarda */
 else if(!ocupado(l)){if(l->y>0)l->pose=POSE_PULAR;
  else if(l->agachado||l->agachaBlend>0.45f)l->pose=POSE_AGACHAR;
  else if(l->andando) /* pernas: corrida alterna rapido (2 frames),
   * andar/recuar mais devagar (4 frames) */
   l->pose=((frame/((l->correndo||l->dashTimer>0)?
     ANIMS[l->quem].cicloCorrida:ANIMS[l->quem].cicloAndar))+idx)%2?
    POSE_ANDAR:POSE_IDLE;
  else l->pose=POSE_IDLE;}}
static void atualizarLutaInterna(u32 down,u32 held){
 if(down&KEY_START&&fase!=FASE_FIM_LUTA){pausado=!pausado;pausaSel=0;mostrandoComandos=0;}
 if(pausado){
  if(mostrandoComandos){if(down&(KEY_B|KEY_A))mostrandoComandos=0;return;}
  int nPausa=modo==MODO_PVP?3:5; /* PvP: CONTINUAR/COMANDOS/SAIR */
  if(down&KEY_UP)pausaSel=(pausaSel+nPausa-1)%nPausa;
  if(down&KEY_DOWN)pausaSel=(pausaSel+1)%nPausa;
  if(down&KEY_B)pausado=0;
  if(down&KEY_A){
   if(modo==MODO_PVP){if(pausaSel==0)pausado=0;
    else if(pausaSel==1)mostrandoComandos=1;
    else pvpSairDaLuta();}
   else if(pausaSel==0)pausado=0;
   else if(pausaSel==1)mostrandoComandos=1;
   else if(pausaSel==2){pausado=0;iniciarLuta();}
   else if(pausaSel==3){optVeioDaPausa=1;optSel=5;tela=TELA_OPCOES;}
   else{pausado=0;tela=TELA_MENU;}}
  return;}
 if(fase==FASE_INTRO){if(--faseTimer<=0)fase=FASE_LUTANDO;return;}
 if(fase==FASE_FIM_ROUND){if(--faseTimer<=0){
   if(lut[0].vitorias>=2||lut[1].vitorias>=2)fase=FASE_FIM_LUTA;
   else{roundAtual++;prepararRound();}}return;}
 if(fase==FASE_FIM_LUTA){
  if(modo==MODO_PVP){ /* revanche so com os dois apertando A */
   if(down&KEY_A)revancheLocal=1;
   if(down&KEY_B)pvpSairDaLuta();
   return;}
  if(down&KEY_A){if(modo==MODO_ARCADE&&lut[0].vitorias>=2&&arcadeIdx<4){
     arcadeIdx++;iniciarLuta();}
    else if(modo==MODO_ARCADE&&lut[0].vitorias>=2)tela=TELA_MENU;
    else iniciarLuta();}
  if(down&KEY_B)tela=TELA_MENU;return;}
 if(hitstop>0){hitstop--;return;} /* 0.3.6 hitstop curto */
 if(comboTimer>0&&--comboTimer==0)comboHits=0;
 entradaHeld[0]=held;
 entradaHeld[1]=modo==MODO_PVP?remotoHeld:held;
 atualizarLutador(0,down,held);
 if(modo==MODO_PVP){atualizarLutador(1,remotoDown,remotoHeld);
  remotoDown=0;}
 else atualizarLutador(1,down,held);
 for(int i=0;i<2;i++){if(!proj[i].ativo)continue;proj[i].x+=proj[i].vx;
  Lutador*alvo=&lut[1-proj[i].dono];
  if(proj[i].x<-20||proj[i].x>TOP_W+20)proj[i].ativo=0;
  else if(fabsf(proj[i].x-alvo->x)<22&&fabsf(proj[i].y-(52+alvo->y))<62){
   int res=receberGolpe(1-proj[i].dono,proj[i].dano,
    proj[i].empurrao,2,proj[i].hitstun,proj[i].blockstun);
   if(res!=0)proj[i].ativo=0;} /* dash invuln atravessa o projetil */
  if(proj[0].ativo&&proj[1].ativo&&fabsf(proj[0].x-proj[1].x)<18){
   proj[0].ativo=proj[1].ativo=0;
   soltarFaiscas(proj[0].x,CHAO_Y-proj[0].y,COL_WHITE);}}
 for(int i=0;i<90;i++){Faisca*pt=&faiscas[i];if(pt->vida<=0)continue;
  pt->vida--;pt->x+=pt->vx;pt->y+=pt->vy;
  if(pt->tipo==0)pt->vy+=0.45f; /* faisca cai */
  else if(pt->tipo==2){pt->vx*=0.88f;pt->vy=pt->vy*0.9f-0.03f;} /* poeira sobe e espalha */
  else if(pt->tipo==1)pt->vx*=0.8f;} /* anel desacelera expandindo */
 if(shake>0)shake-=0.7f;
 if(modo!=MODO_TREINO&&--tempoRound<=0)tempoRound=0;
 if(modo==MODO_TREINO&&lut[1].hp<FICHAS[lut[1].quem].hpMax&&frame%20==0)lut[1].hp++;
 int fim=-1;
 if(lut[0].hp<=0&&lut[1].hp<=0)fim=2;else if(lut[1].hp<=0)fim=0;
 else if(lut[0].hp<=0)fim=1;
 else if(modo!=MODO_TREINO&&tempoRound==0)
  fim=lut[0].hp==lut[1].hp?2:(lut[0].hp>lut[1].hp?0:1);
 if(fim>=0&&modo!=MODO_TREINO){vencedorRound=fim;
  if(fim<2)lut[fim].vitorias++;fase=FASE_FIM_ROUND;faseTimer=100;}
 else if(fim>=0){prepararRound();fase=FASE_LUTANDO;}}
static void atualizarLuta(u32 down,u32 held){
 if(modo==MODO_PVP&&pvpHost){ /* host autoritativo */
  pvpReceberPacotes();
  if(tela!=TELA_LUTA)return; /* caiu/erro */
  if(!pvpVigiar())return;
  if(pvpPedidoPausa){pvpPedidoPausa=0;
   if(fase!=FASE_FIM_LUTA){pausado=!pausado;pausaSel=0;
    mostrandoComandos=0;}}
  if(pausado||fase==FASE_FIM_LUTA)remotoDown=0;
  atualizarLutaInterna(down,held);
  if(tela!=TELA_LUTA)return; /* saiu pela pausa/fim */
  if(fase==FASE_FIM_LUTA&&revancheLocal&&revancheRemoto)
   pvpIniciarPartidaHost(1);
  if(pvpComecarPendente&&frame-pvpComecarTimer>20){
   /* COMECAR pode se perder no UDS: reenvia ate o ACK */
   pvpReenviarComecar();}
  if((frame%2)==0)pvpEnviarSnapshot(); /* ~30x/s */
  return;}
 atualizarLutaInterna(down,held);}

/* ---------- desenho: mesmas coordenadas do Mobile (960x540)
 * escaladas p/ a tela de cima do 3DS (400x240) ---------- */
#define SX(v) ((v)*400.0f/960.0f)
#define SY(v) ((v)*240.0f/540.0f)
#define COR(r,g,b) C2D_Color32(r,g,b,255)
#define CORA(r,g,b,a) C2D_Color32(r,g,b,a)
static void rectM(float x,float y,float w,float h,u32 c){
 C2D_DrawRectSolid(SX(x),SY(y),0.5f,SX(w),SY(h),c);}
static void caixaM(float x,float y,float w,float h,u32 fundo,u32 borda){
 rectM(x,y,w,h,fundo);
 C2D_DrawRectSolid(SX(x),SY(y),0.55f,SX(w),1.5f,borda);
 C2D_DrawRectSolid(SX(x),SY(y+h)-1.5f,0.55f,SX(w),1.5f,borda);
 C2D_DrawRectSolid(SX(x),SY(y),0.55f,1.5f,SY(h),borda);
 C2D_DrawRectSolid(SX(x+w)-1.5f,SY(y),0.55f,1.5f,SY(h),borda);}
static void linhaM(float x1,float y1,float x2,float y2,u32 c){
 C2D_DrawLine(SX(x1),SY(y1),c,SX(x2),SY(y2),c,1,0.4f);}
static void elipseM(float x,float y,float w,float h,u32 c){
 C2D_DrawEllipseSolid(SX(x),SY(y),0.35f,SX(w),SY(h),c);}
static void circuloM(float cx,float cy,float r,u32 c){
 C2D_DrawCircleSolid(SX(cx),SY(cy),0.45f,SX(r),c);}
static void triM(float x1,float y1,float x2,float y2,float x3,float y3,u32 c){
 C2D_DrawTriangle(SX(x1),SY(y1),c,SX(x2),SY(y2),c,SX(x3),SY(y3),c,0.4f);}
/* texto nas coordenadas do Mobile: y e a linha de base, tam em px */
static void textoM(const char*s,float x,float y,float tam,u32 c,int align){
 float e=tam/54.0f;float w=align<0?0:larguraTexto(s,e); /* 0.3.5: fluidez */
 float px=SX(x)-(align==0?w/2:align>0?w:0);
 texto(px+1,SY(y)-tam*SY(1)*0.8f+1,e,COR(0,0,0),s);
 texto(px,SY(y)-tam*SY(1)*0.8f,e,c,s);}
static void textoContornoM(const char*s,float x,float y,float tam,u32 c,u32 cont){
 textoM(s,x-2,y,tam,cont,0);textoM(s,x+2,y,tam,cont,0);
 textoM(s,x,y-2,tam,cont,0);textoM(s,x,y+2,tam,cont,0);
 textoM(s,x,y,tam,c,0);}
static void gradeM(void){
 for(int yy=0;yy<540;yy+=6){float t=yy/540.0f;
  rectM(0,yy,960,6,COR(24-(int)(16*t),10-(int)(6*t),44-(int)(26*t)));}
 for(int x=0;x<=960;x+=60)linhaM(x,0,x,452,CORA(139,92,246,90));
 for(int y=0;y<=452;y+=60)linhaM(0,y,960,y,CORA(139,92,246,90));
 rectM(0,451,960,3,CORA(168,85,247,200));
 for(int i=-8;i<=8;i++)linhaM(480+i*60,452,480+i*150,540,CORA(168,85,247,140));
 for(int j=1;j<=3;j++)linhaM(0,452+j*j*9,960,452+j*j*9,CORA(168,85,247,140));}
static void chamasM(float forca){
 float t=frame/60.0f;
 for(int i=0;i<26;i++){float x=i*(960/25.0f);
  float onda=sinf(t*3.1f+i*1.7f)*0.5f+sinf(t*5.3f+i*0.9f)*0.5f;
  float h=(52+34*(0.5f+0.5f*onda))*forca;
  triM(x-34,540,x+onda*14,540-h,x+34,540,CORA(220,38,38,120));
  triM(x-19,540,x+onda*9,540-h*0.62f,x+19,540,CORA(249,115,22,150));
  float x2=x+18,onda2=sinf(t*3.6f+i*2.2f)*0.5f+sinf(t*5.9f+i*1.1f)*0.5f;
  float h2=(30+22*(0.5f+0.5f*onda2))*forca;
  triM(x2-30,0,x2+onda2*16,h2,x2+30,0,CORA(220,38,38,95));
  triM(x2-16,0,x2+onda2*10,h2*0.62f,x2+16,0,CORA(249,115,22,120));}
 for(int lado=0;lado<2;lado++)for(int i=0;i<9;i++){
  float y=540-i*62,onda=sinf(t*2.7f+i*1.3f+lado*2.1f);
  float comp=(30+20*(0.5f+0.5f*onda))*forca;
  float x0=lado?960:0,dir=lado?-1:1;
  triM(x0,y-30,x0+dir*comp,y-26+onda*10,x0,y+30,CORA(234,88,12,100));}
 for(int i=0;i<46;i++){float s=i*137.5f;
  float y=540-fmodf(t*(34+(i%7)*9)+s,580);
  float x=fmodf(s*7.3f,960)+sinf(t*1.8f+i)*16;
  circuloM(x,y,2.5f+(i%4),i%5==0?CORA(250,204,21,170):CORA(249,115,22,170));}}
static void logoM(float centroY,float altura){
 float larg=altura*174.0f/210.0f,t=frame/60.0f;
 elipseM(480-altura*0.52f,centroY-altura*0.52f,altura*1.04f,altura*1.04f,
         CORA(249,115,22,55));
 for(int i=0;i<30;i++){float ang=i*6.2832f/30;
  float onda=sinf(t*4.2f+i*1.9f)*0.5f+sinf(t*6.7f+i*0.8f)*0.5f;
  float comp=altura*(0.10f+0.07f*(0.5f+0.5f*onda));
  float bx=480+cosf(ang)*larg*0.46f,by=centroY+sinf(ang)*altura*0.44f;
  float px=bx+cosf(ang)*comp+onda*altura*0.03f;
  float py=by+sinf(ang)*comp-comp*0.55f;
  float tx=-sinf(ang)*altura*0.045f,ty=cosf(ang)*altura*0.045f;
  triM(bx-tx,by-ty,px,py,bx+tx,by+ty,CORA(220,38,38,110));}
 desenharFundo(0,SX(480-larg/2),SY(centroY-altura/2),SX(larg),SY(altura));}
/* sprite nas coordenadas do Mobile; virado = direcao que ele olha.
 * Frente a frente sempre (selecao, luta e vitoria, igual ao Mobile).
 * Auditoria 0.3.6 (todas poses/skins dos 6): sprites de perfil
 * nascem olhando p/ direita e os de frente encaram a camera
 * (nunca de costas), EXCETO o idle do Darkness skin 1, que nasce
 * olhando p/ esquerda — sem a correcao abaixo ele ficava de
 * costas pro oponente (inclusive especial/magia: de frente). */
static void spriteT(int quem,int skin,int pose,float cx,float pes,
 float altura,int virado,int flash,float escX,float escY,
 u32 tintCor,float tintForca,float inclinacao){
 if(!sheets[quem])return;
 if(quem==0&&skin==0&&pose==POSE_IDLE)virado=-virado;
 C2D_Image img=imgLut(quem,skin,pose);
 float h=SY(altura)*escY,sc=h/img.subtex->height;
 float w=img.subtex->width*sc*escX,scx=sc*escX;
 C2D_ImageTint tint;
 if(flash)C2D_PlainImageTint(&tint,COL_WHITE,0.75f);
 else C2D_PlainImageTint(&tint,tintCor,tintForca);
 if(inclinacao==0){
  if(virado>=0)C2D_DrawImageAt(img,SX(cx)-w/2,SY(pes)-h,0.6f,&tint,scx,sc);
  else C2D_DrawImageAt(img,SX(cx)+w/2,SY(pes)-h,0.6f,&tint,-scx,sc);
  return;}
 /* tronco inclinado de verdade: 6 fatias horizontais, o topo
  * desloca 'inclinacao' (px do Mobile) e o pe fica no lugar */
 float tp=img.subtex->top,bt=img.subtex->bottom;
 for(int k=0;k<6;k++){float fy0=k/6.0f,fy1=(k+1)/6.0f;
  Tex3DS_SubTexture sub=*img.subtex;C2D_Image fatia=img;
  sub.top=tp+(bt-tp)*fy0;sub.bottom=tp+(bt-tp)*fy1;
  sub.height=(u16)(img.subtex->height/6);fatia.subtex=&sub;
  float desl=inclinacao*(1-(k+0.5f)/6.0f);
  float y=SY(pes)-h+h*fy0;
  if(virado>=0)C2D_DrawImageAt(fatia,SX(cx+desl)-w/2,y,0.6f,&tint,scx,sc);
  else C2D_DrawImageAt(fatia,SX(cx+desl)+w/2,y,0.6f,&tint,-scx,sc);}}
static void spriteM(int quem,int skin,int pose,float cx,float pes,
 float altura,int virado,int flash){
 spriteT(quem,skin,pose,cx,pes,altura,virado,flash,1,1,COL_WHITE,0,0);}
/* arco de movimento (golpe, braco balancando, guarda) */
static void arcoM(float cx,float cy,float raio,float a0,float a1,u32 c,float esp){
 int seg=12;float px=0,py=0;
 for(int i=0;i<=seg;i++){float a=a0+(a1-a0)*i/seg;
  float x=cx+cosf(a)*raio,y=cy+sinf(a)*raio*0.92f;
  if(i>0)C2D_DrawLine(SX(px),SY(py),c,SX(x),SY(y),c,esp,0.68f);
  px=x;py=y;}}
static u32 corAlpha(u32 c,int a){if(a<0)a=0;if(a>255)a=255;
 return (c&0x00FFFFFF)|((u32)a<<24);}
/* retrato/celula: recorte rosto/ombros igual ao Mobile */
static void recorteM(int quem,int skin,float x,float y,float w,float h,
 float fx0,float fx1,float fy1,int esp){
 if(!sheets[quem])return;
 /* idle Darkness skin1 nasce olhando p/ esquerda (auditoria
  * 0.3.6): inverte o espelho p/ retrato nunca ficar de costas */
 if(quem==0&&skin==0)esp=!esp;
 C2D_Image img=imgLut(quem,skin,POSE_IDLE);
 Tex3DS_SubTexture sub=*img.subtex;
 float l=img.subtex->left,r=img.subtex->right;
 float tp=img.subtex->top,bt=img.subtex->bottom;
 sub.left=l+(r-l)*fx0;sub.right=l+(r-l)*fx1;
 sub.bottom=tp+(bt-tp)*fy1;
 sub.width=(u16)(img.subtex->width*(fx1-fx0));
 sub.height=(u16)(img.subtex->height*fy1);
 img.subtex=&sub;
 float scx=SX(w)/sub.width,scy=SY(h)/sub.height;
 if(!esp)C2D_DrawImageAt(img,SX(x),SY(y),0.65f,NULL,scx,scy);
 else C2D_DrawImageAt(img,SX(x+w),SY(y),0.65f,NULL,-scx,scy);}
static void retratoM(int quem,int skin,float x,float y,float w,float h,int esp){
 caixaM(x,y,w,h,CORA(24,10,46,230),COR(139,92,246));
 recorteM(quem,skin,x+4,y+4,w-8,h-8,0.03f,0.97f,0.36f,esp);}

static void desenharTituloTopo(void){
 C2D_SceneBegin(topTarget);gradeM();chamasM(1);logoM(222,408);
 textoM("By DarknessMetal7",480,438,22,COR(216,180,254),0);
 if((frame/18)%2==0)textoM("APERTE A PARA COMECAR",480,486,40,COR(250,204,21),0);
 textoM("versao 0.3.13",480,524,17,COR(150,130,185),0);}
static void desenharMenuTopo(void){
 C2D_SceneBegin(topTarget);gradeM();chamasM(0.72f);logoM(80,148);
 textoM("By DarknessMetal7",480,166,18,COR(216,180,254),0);
 const char*itens[6]={"ARCADE","VERSUS","2 JOGADORES","TREINO",
  "OPCOES","CREDITOS"};
 const char*desc[6]={"escada: 5 lutas","escolha o oponente",
  "local/online","aprenda os golpes",
  "tempo e som","quem fez o jogo"};
 for(int i=0;i<6;i++){float y=184+i*52;
  triM(284,y,698,y,262,y+44,CORA(20,10,38,215));
  triM(698,y,676,y+44,262,y+44,CORA(20,10,38,215));
  linhaM(284,y,698,y,i==menuSel?COR(250,204,21):COR(139,92,246));
  linhaM(262,y+44,676,y+44,i==menuSel?COR(250,204,21):COR(139,92,246));
  linhaM(284,y,262,y+44,COR(139,92,246));
  linhaM(698,y,676,y+44,COR(139,92,246));
  rectM(276,y+6,10,32,COR(109,40,217));
  textoM(">",314,y+32,24,COR(250,204,21),0);
  textoM(itens[i],345,y+32,29,COR(255,255,255),-1);
  textoM(desc[i],668,y+30,15,COR(200,180,230),1);}
 textoM("versao 0.3.13 - D-pad e A",480,524,17,COR(180,160,210),0);}
static void desenharSelecaoTopo(void){
 C2D_SceneBegin(topTarget);
 for(int yy=0;yy<540;yy+=6){float t=yy/540.0f;
  rectM(0,yy,960,6,COR(18-(int)(13*t),14-(int)(11*t),48-(int)(32*t)));}
 elipseM(225,35,510,440,CORA(88,28,135,64));
 for(int x=-40;x<960;x+=80){
  linhaM(x,0,x+70,58,CORA(125,211,252,90));
  linhaM(x+70,0,x,58,CORA(125,211,252,90));}
 linhaM(0,24,960,24,CORA(125,211,252,90));
 linhaM(0,54,960,54,CORA(125,211,252,90));
 float hxs[3]={300,480,660};
 for(int i=0;i<3;i++){float hx=hxs[i];
  triM(hx,66,hx-115,435,hx+115,435,CORA(125,211,252,26));
  elipseM(hx-30,52,60,60,CORA(125,211,252,70));
  elipseM(hx-15,67,30,30,CORA(205,242,255,205));}
 rectM(0,452,960,88,CORA(10,5,26,130));
 rectM(0,452,960,3,CORA(168,85,247,200));
 int cpu=modo==MODO_ARCADE?arcadeOrdem[arcadeIdx]:
  modo==MODO_PVP?selRemoto:selCpu;
 int skinCpuDraw=modo==MODO_PVP?skinRemoto:skinCpu;
 elipseM(16,66,244,458,CORA(168,85,247,76));
 elipseM(700,66,244,458,CORA(239,68,68,64));
 elipseM(52,516,172,22,CORA(0,0,0,150));
 elipseM(736,516,172,22,CORA(0,0,0,150));
 /* grandes de frente um pro outro, se olhando */
 spriteM(selJogador,skinJogador,POSE_IDLE,138,542+sinf(frame/9.0f)*3.0f,484,1,0);
 spriteM(cpu,skinCpuDraw,POSE_IDLE,822,542+sinf((frame+17)/9.0f)*3.0f,484,-1,0);
 caixaM(424,8,112,30,CORA(12,6,28,220),COR(139,92,246));
 textoM("= VOLTAR",480,29,17,COR(255,255,255),0);
 C2D_DrawEllipseSolid(SX(456),SY(56),0.5f,SX(24),SY(20),CORA(165,220,255,0));
 linhaM(456,66,480,56,COR(165,220,255));linhaM(480,56,504,66,COR(165,220,255));
 linhaM(456,66,480,76,COR(165,220,255));linhaM(480,76,504,66,COR(165,220,255));
 textoM(modo==MODO_ARCADE?"ARCADE":modo==MODO_VERSUS?"MODO VERSUS":
        modo==MODO_PVP?(pvpOnline?"2 JOGADORES ONLINE":"2 JOGADORES LOCAL"):
        "MODO TREINO",480,102,15,COR(216,180,254),0);
 char buf[96];
 textoM("COSTUME",14,24,15,COR(250,204,21),-1);
 textoM(FICHAS[selJogador].skins[skinJogador],250,24,13,COR(216,180,254),1);
 rectM(14,30,236,22,COR(250,204,21));
 rectM(14,30,38,22,COR(109,40,217));rectM(212,30,38,22,COR(109,40,217));
 textoM("<",33,47,18,COR(255,255,255),0);textoM(">",231,47,18,COR(255,255,255),0);
 snprintf(buf,sizeof(buf),"%02d / 05",skinJogador+1);
 textoM(buf,132,47,18,COR(30,16,8),0);
 textoM(FICHAS[cpu].skins[skinCpuDraw],710,24,13,COR(216,180,254),-1);
 textoM(modo==MODO_PVP?"COSTUME AMIGO":"COSTUME CPU",946,24,15,COR(248,113,113),1);
 rectM(710,30,236,22,COR(220,38,38));
 rectM(710,30,38,22,COR(60,16,30));rectM(908,30,38,22,COR(60,16,30));
 snprintf(buf,sizeof(buf),"%dP",modo==MODO_PVP?(pvpHost?2:1):2);
 textoM(buf,729,47,14,COR(255,255,255),0);textoM(buf,927,47,14,COR(255,255,255),0);
 snprintf(buf,sizeof(buf),"%02d / 05",skinCpuDraw+1);
 textoM(buf,828,47,18,COR(255,255,255),0);
 /* nomes grandes na canela */
 rectM(6,408,264,44,CORA(8,4,24,165));
 rectM(6,408,264,3,COR(250,204,21));rectM(6,449,264,3,COR(250,204,21));
 rectM(690,408,264,44,CORA(8,4,24,165));
 rectM(690,408,264,3,COR(248,113,113));rectM(690,449,264,3,COR(248,113,113));
 textoContornoM(FICHAS[selJogador].nome,138,442,38,COR(255,255,255),COR(109,40,217));
 textoContornoM(FICHAS[cpu].nome,822,442,38,COR(255,255,255),COR(185,28,28));
 snprintf(buf,sizeof(buf),"%s - %s",FICHAS[selJogador].apelido,FICHAS[selJogador].titulo);
 textoM(buf,138,470,14,COR(216,180,254),0);
 snprintf(buf,sizeof(buf),"%s - %s",FICHAS[cpu].apelido,FICHAS[cpu].titulo);
 textoM(buf,822,470,14,COR(216,180,254),0);
 /* grade 6+10+10+6, primeiros 5 lutadores, resto ? */
 int linhas[4]={6,10,10,6};int idx=0;
 for(int r=0;r<4;r++){int n=linhas[r];
  float larg=n*38+(n-1)*2,x0=480-larg/2,y0=150+r*66;
  for(int c=0;c<n;c++,idx++){float x=x0+c*40;
   if(idx<N_LUTADORES){rectM(x,y0,38,64,COR(24,10,46));
    recorteM(idx,idx==selJogador?skinJogador:idx==cpu?skinCpuDraw:0,
             x+1,y0+1,36,62,0.16f,0.84f,0.38f,0);
    caixaM(x,y0,38,64,CORA(0,0,0,0),CORA(220,228,255,220));
    if(idx==selJogador){caixaM(x-2,y0-2,42,68,CORA(0,0,0,0),COR(250,204,21));
     rectM(x,y0,20,16,COR(250,204,21));
     snprintf(buf,sizeof(buf),"%dP",modo==MODO_PVP?(pvpHost?1:2):1);
     textoM(buf,x+10,y0+13,11,COR(30,16,8),0);}
    if(idx==cpu){caixaM(x-2,y0-2,42,68,CORA(0,0,0,0),COR(248,113,113));
     rectM(x+18,y0,20,16,COR(220,38,38));
     snprintf(buf,sizeof(buf),"%dP",modo==MODO_PVP?(pvpHost?2:1):2);
     textoM(buf,x+28,y0+13,11,COR(255,255,255),0);}}
   else{rectM(x,y0,38,64,CORA(10,8,30,205));
    caixaM(x,y0,38,64,CORA(0,0,0,0),CORA(180,190,255,140));
    caixaM(x+4,y0+4,30,56,CORA(0,0,0,0),CORA(139,92,246,90));
    textoM("?",x+19,y0+43,30,CORA(167,139,250,200),0);}}}
 /* ? preto/vermelho flamejante 2x2 exato */
 elipseM(427,202,106,158,CORA(220,38,38,90));
 caixaM(441,216,78,130,COR(5,2,2),roleta>0?COR(250,204,21):COR(220,38,38));
 u32 coresChama[3]={COR(185,28,28),COR(234,88,12),COR(250,204,21)};
 for(int camada=0;camada<3;camada++){
  float alt=130*(0.78f-camada*0.18f);
  for(int i=0;i<7;i++){float cx=449+i*62.0f/6;
   float trem=sinf(frame/60.0f*11+i*1.7f+camada)*7;
   float h=alt+trem-abs(i-3)*5,larg=11-camada*2.5f;
   triM(cx-larg,344,cx+trem*0.4f,344-h,cx+larg,344,coresChama[camada]);}}
 textoContornoM("?",480,299,72,COR(0,0,0),COR(220,38,38));
 textoM(roleta>0?"ROLETA...":"ALEATORIO",480,338,12,COR(255,255,255),0);
 if(modo!=MODO_ARCADE&&modo!=MODO_PVP){caixaM(281,348,72,64,CORA(12,6,28,235),COR(139,92,246));
  textoM("OPONENTE",317,368,12,COR(248,113,113),0);
  textoM(FICHAS[cpu].nome,317,388,14,COR(255,255,255),0);
  textoM("X TROCAR",317,405,11,COR(216,180,254),0);}
 textoContornoM("VS",480,438,28,COR(250,204,21),COR(109,40,217));
 if(roleta>0)textoM("ROLETA GIRANDO...",480,460,15,COR(200,180,230),0);
 else if(modo==MODO_ARCADE){
  snprintf(buf,sizeof(buf),"Oponentes: %s -> %s -> %s -> %s -> %s",
   FICHAS[arcadeOrdem[0]].nome,FICHAS[arcadeOrdem[1]].nome,
   FICHAS[arcadeOrdem[2]].nome,FICHAS[arcadeOrdem[3]].nome,
   FICHAS[arcadeOrdem[4]].nome);
  textoM(buf,480,460,13,COR(200,180,230),0);}
 else if(modo==MODO_PVP)
  textoM(prontoLocal&&prontoRemoto?"Os dois prontos!":
         prontoLocal?"Esperando o amigo ficar PRONTO...":
         prontoRemoto?"Amigo PRONTO! Escolha e aperte A":
         "Escolha lutador e skin, A = PRONTO",480,460,15,
         COR(200,180,230),0);
 else textoM(modo==MODO_VERSUS?"D-pad num retrato ou cima no ? de chamas":
             "oponente parado, aprenda os golpes",480,460,15,COR(200,180,230),0);
 if(modo==MODO_PVP&&prontoLocal)
  textoM("PRONTO",138,392,24,COR(74,222,128),0);
 if(modo==MODO_PVP&&prontoRemoto)
  textoM("PRONTO",822,392,24,COR(74,222,128),0);
 caixaM(370,472,220,46,modo==MODO_PVP&&prontoLocal?
        COR(22,101,52):COR(109,40,217),COR(250,204,21));
 textoM(modo==MODO_PVP?(prontoLocal&&prontoRemoto?"COMECANDO...":
        prontoLocal?"AGUARDANDO AMIGO":"PRONTO (A)"):"LUTAR! >",
        480,503,modo==MODO_PVP&&prontoLocal?20:24,COR(255,255,255),0);
 textoM("versao 0.3.13",480,533,12,COR(150,130,185),0);
 caixaM(10,490,186,44,CORA(12,6,28,240),COR(250,204,21));
 caixaM(764,490,186,44,CORA(12,6,28,240),COR(248,113,113));
 textoM("PLAYER",20,508,13,COR(255,255,255),-1);
 textoM(modo==MODO_PVP&&!pvpHost?"2":"1",30,531,30,COR(250,204,21),-1);
 retratoM(selJogador,skinJogador,78,495,40,34,0);
 textoM("VOCE",126,522,15,COR(250,204,21),-1);
 textoM("PLAYER",940,508,13,COR(255,255,255),1);
 textoM(modo==MODO_PVP&&!pvpHost?"1":"2",930,531,30,COR(248,113,113),1);
 retratoM(cpu,skinCpuDraw,842,495,40,34,1);
 textoM(modo==MODO_TREINO?"OPONENTE":modo==MODO_PVP?"AMIGO":"CPU",834,522,15,COR(248,113,113),1);}
static void barraVidaM(int idx){
 Lutador*l=&lut[idx];const Ficha*f=&FICHAS[l->quem];
 float x0=idx==0?30:530,frac=(float)l->hp/f->hpMax;
 if(frac<0)frac=0;if(frac>1)frac=1;
 /* barra inclinada estilo KOF */
 if(idx==0){triM(x0,22,x0+400,22,x0,52,COR(60,10,10));
  triM(x0+400,22,x0+378,52,x0,52,COR(60,10,10));}
 else{triM(x0+22,22,x0+400,22,x0,52,COR(60,10,10));
  triM(x0+400,22,x0+400,52,x0,52,COR(60,10,10));}
 u32 cor=frac>0.5f?COR(74,222,128):frac>0.25f?COR(250,204,21):COR(239,68,68);
 float fx=idx==0?x0:x0+400*(1-frac),fw=400*frac;
 triM(fx,22,fx+fw,22,fx,52,cor);triM(fx+fw,22,fx+fw-22,52,fx,52,cor);
 rectM(x0,22,400,8,CORA(255,255,255,110));
 for(float sx=x0+40;sx<x0+400;sx+=40)rectM(sx,22,2,30,CORA(0,0,0,90));
 linhaM(idx==0?x0:x0+22,22,x0+400,22,COR(255,255,255));
 linhaM(x0,52,idx==0?x0+378:x0+400,52,COR(255,255,255));
 linhaM(idx==0?x0:x0+22,22,x0,52,COR(255,255,255));
 linhaM(x0+400,22,idx==0?x0+378:x0+400,52,COR(255,255,255));
 /* energia embaixo */
 float ex=idx==0?30:690,ef=l->energia/100.0f;
 caixaM(ex,502,240,24,CORA(10,5,24,200),COR(56,189,248));
 rectM(idx==0?ex+3:ex+237-234*ef,505,234*ef,18,
       l->energia>=30?COR(56,189,248):COR(30,90,130));
 textoM("ENERGIA",idx==0?ex+6:ex+234,520,14,COR(165,220,255),idx==0?-1:1);}
static void desenharComandosTopo(void){
 rectM(0,0,960,540,CORA(0,0,0,170));
 caixaM(90,54,780,432,CORA(14,7,30,238),COR(250,204,21));
 textoM("COMANDOS",480,102,42,COR(250,204,21),0);
 const char*linhas[17]={
  "D-pad/analogico: andar - agachar - tras/baixo+tras defende",
  "Frente frente + segurar = corrida - soltar derrapa",
  "Corrida+cima pulo longo - cima rapido baixo - segurar alto",
  "Tras tras = dash pra tras invulneravel curto - pouso recupera",
  "A soco - B chute - X especial (ALEX: Dash Punch) - Y taunt",
  "Acerto de soco/chute cancela p/ outro golpe - buffer 8f",
  "Baixo+X = golpe forte (50) - CIMA+X = golpe unico:",
  "DARKNESS Teleporte (20) - BATUTA Agarrao/Ombrada",
  "NUSCAS Lag (25) - PIU Danca - MUSHI Escudo/Overclock (25)",
  "ALEX Cabecada / Upper (cima+X)",
  "FRENTE+X / TRAS+X = golpe direcional (20 cada):",
  "DARKNESS Garra das Trevas / Passo Sombrio",
  "BATUTA Cabecada / Rugido de Guarda",
  "NUSCAS Teclado Voador / Backup (+energia)",
  "PIU Pandeiro Giratorio / Trompete de Recuo",
  "MUSHI Punho Voltaico / Campo Magnetico",
  "ALEX Soco Avancando / Guarda Recuada",
  };
 for(int i=0;i<17;i++)
  textoM(linhas[i],480,122+i*18,(i==6||i==10)?21:19,
         (i==6||i==10)?COR(250,204,21):
         (i>=7)?COR(216,180,254):COR(255,255,255),0);
 caixaM(380,428,200,48,COR(109,40,217),COR(250,204,21));
 textoM("VOLTAR (B)",480,461,26,COR(255,255,255),0);}

/* 0.3.8 hitbox do treino (so MODO_TREINO + opcao ligada).
 * Caixas derivadas das regras reais de acerto, em px da tela de
 * cima convertidos p/ coordenadas do Mobile (x*2.4, y*2.25):
 * hurtbox verde meia-largura 14 e altura 100 (centro a 52 do pe);
 * pushbox amarela meia-largura 17 (separacao de 34 no chao);
 * ataque vermelho: borda em alcance-14 (encosta na hurtbox bem
 * quando |dist|<alcance, como no acerto) e meia-altura 10 no
 * centro 52 (sobrepoe quando |dy|<60); projetil meia 8x12
 * (sobrepoe quando |dx|<22 e |dy|<62, como no acerto). */
static void caixaHitM(float cx,float pe,float meiaL,float base,float alt,
 u32 fundo,u32 borda){
 float x=(cx-meiaL)*2.4f,y=452-(pe+base+alt)*2.25f;
 caixaM(x,y,meiaL*4.8f,alt*2.25f,fundo,borda);}
static void desenharHitboxes(void){
 if(modo!=MODO_TREINO||!optHitbox)return;
 for(int i=0;i<2;i++){Lutador*l=&lut[i];
  caixaHitM(l->x,l->y,17,0,100,CORA(250,204,21,28),CORA(250,204,21,200));
  caixaHitM(l->x,l->y,14,2,100,CORA(74,222,128,70),COR(74,222,128));}
 for(int i=0;i<2;i++){Lutador*l=&lut[i];
  if(l->atkTimer<=0||l->atkTocou)continue;
  if(!l->dirTipo&&l->atkTipo==POSE_ESPECIAL)continue; /* projetil */
  int dec=l->atkTotal-l->atkTimer;
  float alc=l->dirTipo?l->dirAlcance:(l->atkTipo==POSE_SOCO?48:56);
  if(alc<=14||dec<l->atkStartup||
     dec>=l->atkStartup+l->atkActive)continue; /* so frames ativos */
  float ini=l->x+l->virado*8,fimX=l->x+l->virado*(alc-14);
  caixaHitM((ini+fimX)/2,l->y,fabsf(fimX-ini)/2,42,20,
            CORA(235,60,60,110),COR(235,60,60));}
 for(int i=0;i<2;i++)if(proj[i].ativo)
  caixaHitM(proj[i].x,proj[i].y-52,8,40,24,
            CORA(235,60,60,110),COR(235,60,60));
 caixaM(255,476,450,28,CORA(10,5,24,200),COR(139,92,246));
 textoM("verde corpo - amarelo empurrao - vermelho ataque",
        480,496,16,COR(255,255,255),0);}
static void desenharLutaTopo(void){
 float sx=shake>0?(rand()%5-2)*shake/3.0f:0;
 C2D_SceneBegin(topTarget);
 desenharFundo(cenarioAtual,sx,0,TOP_W,TOP_H);
 /* sombras estilo SNK: encolhem e clareiam com a altura do
  * pulo; alargam no impulso/pouso/queda (peso no chao) */
 for(int i=0;i<2;i++){Lutador*l=&lut[i];
  float cx=l->x/SX(1),alt=l->y/112.0f;if(alt>1)alt=1;
  float larg=(76-alt*38)*FICHAS[l->quem].escala*
   (l->quem==1?1.16f:l->quem==3?0.84f:1.0f);
  int aBase=165-(int)(alt*105);
  if(l->puloTimer>0||l->pousoTimer>0){larg*=1.14f;aBase+=25;}
  if(l->quedaTimer>0)larg*=1.3f;
  elipseM(cx-larg,443,2*larg,20,CORA(0,0,0,aBase>40?aBase-40:0));
  elipseM(cx-larg*0.62f,446,2*larg*0.62f,14,CORA(0,0,0,aBase>70?aBase-70:0));
  elipseM(cx-larg*0.38f,448,2*larg*0.38f,10,CORA(0,0,0,aBase));}
 for(int i=1;i>=0;i--){Lutador*l=&lut[i];int pose=l->pose;
  int fimRound=(fase==FASE_FIM_ROUND||fase==FASE_FIM_LUTA);
  if(fimRound){
   if(vencedorRound==i)pose=POSE_VITORIA;
   else if(vencedorRound==1-i)pose=POSE_HIT;}
  /* de frente um pro outro: virado aponta pro oponente (no fim
   * do round/luta, sempre olhando pro outro, mesmo se cruzou) */
  int viradoDraw=fimRound?(lut[1-i].x>=l->x?1:-1):l->virado;
  float altura=252*FICHAS[l->quem].escala;
  float cx=l->x/SX(1),pes=452-l->y/SY(1);
  float escX=1,escY=1,deslX=0,bob=0,inclinacao=0;int flash=0;
  const AnimPerfil*an=&ANIMS[l->quem]; /* movimentacao propria */
  u32 tintCor=COL_WHITE;float tintForca=0;
  int dirMov=l->movDir?l->movDir:(l->vx>0.5f?1:l->vx<-0.5f?-1:viradoDraw);
  if(fimRound&&vencedorRound==1-i){ /* K.O.: cai e fica no chao */
   float prog=fase==FASE_FIM_LUTA?1.0f:(100-faseTimer)/38.0f;
   if(prog<0)prog=0;if(prog>1)prog=1;
   escY=1-0.58f*prog;escX=1+0.26f*prog;deslX=-viradoDraw*30*prog;
   pes=452-(l->y/SY(1))*(1-prog);
   if(prog>0.72f){float a=(prog-0.72f)/0.28f; /* poeira do impacto */
    elipseM(cx-70,438,52,16,CORA(198,178,150,(int)(110*a)));
    elipseM(cx+22,440,58,14,CORA(198,178,150,(int)(90*a)));}}
  else if(fimRound&&vencedorRound==i)
   bob=fabsf(sinf(frame/7.0f))*7.0f; /* vitoria pulando */
  else if(l->puloTimer>0){ /* impulso: squash agachando */
   float q=(float)(MECANICAS[l->quem].puloImpulso-l->puloTimer)/
    MECANICAS[l->quem].puloImpulso;
   escY=1-(0.08f+0.09f*q)*an->esmag;escX=1+(1-escY)*0.95f;
   deslX=dirMov*4*q;inclinacao=dirMov*an->leanAndar*1.3f*q;}
  else if(l->pousoTimer>0){ /* pouso: compressao breve */
   float q=l->pousoTimer/5.0f;escY=1-0.15f*q*an->esmag;
   escX=1+0.13f*q*an->esmag;}
  else if(l->quedaTimer>0){ /* caiu: desliza, chao, levanta */
   if(l->quedaTimer>36){escY=1-0.38f*an->esmag;escX=1+0.18f*an->esmag;
    deslX=-viradoDraw*18*an->recuoVisual;}
   else if(l->quedaTimer>14){escY=1-0.58f*an->esmag;
    if(escY<0.30f)escY=0.30f;escX=1+0.28f*an->esmag;
    deslX=-viradoDraw*26*an->recuoVisual;}
   else{float r=1-l->quedaTimer/14.0f;
    escY=1-(0.55f-0.55f*r)*an->esmag;escX=1+(0.25f-0.25f*r)*an->esmag;
    deslX=-viradoDraw*26*(1-r)*an->recuoVisual;}}
  else if(l->quedaPendente){inclinacao=-viradoDraw*16;
   escY=1.06f;escX=0.94f;deslX=-viradoDraw*10;
   flash=l->hitstun>7;}
  else if(l->hitstun>0){ /* reacao diferente por golpe */
   float k=l->hitstun/13.0f;if(k>1)k=1;
   deslX=-viradoDraw*(l->reacaoTipo==0?6:l->reacaoTipo==1?11:14)*k
         *an->recuoVisual+sinf(frame*2.1f)*2.0f*k;
   inclinacao=-viradoDraw*(l->reacaoTipo==0?9:l->reacaoTipo==1?17:21)*k
              *an->recuoVisual;
   if(l->reacaoTipo==0){escX=1-0.04f*k*an->esmag;
    escY=1+0.02f*k*an->esmag;flash=l->hitstun>6;}
   else if(l->reacaoTipo==1){escY=1-0.09f*k*an->esmag;
    escX=1+0.06f*k*an->esmag;flash=l->hitstun>8;}
   else{escY=1-0.05f*k*an->esmag;escX=1+0.04f*k*an->esmag;
    flash=l->hitstun>8;}}
  else if(l->blockstun>0){ /* defesa: recua atras da guarda */
   float k=l->blockstun/8.0f;deslX=-viradoDraw*7*k;escY=0.98f;
   inclinacao=-viradoDraw*10*k;}
  else if(l->y>0){ /* fases do pulo: subida/apice/queda */
   if(l->vy>2.6f){escY=1+0.07f*an->esticPulo;escX=1-0.07f*an->esticPulo;
    deslX=dirMov*5;inclinacao=dirMov*an->leanCorrida*0.75f;}
   else if(l->vy>-2.6f){escY=1-0.03f*an->esmag;escX=1+0.03f*an->esmag;
    deslX=dirMov*3;inclinacao=dirMov*an->leanAndar;}
   else{escY=1+0.05f*an->esticPulo;escX=1-0.05f*an->esticPulo;
    deslX=dirMov*6;inclinacao=dirMov*an->leanCorrida;}}
  else if(l->atkTimer>0&&l->atkTotal>0){ /* golpe fluido:
    * antecipacao pra tras, arco pra frente, recuo suave */
   int dec=l->atkTotal-l->atkTimer;
   float amp=pose==POSE_CHUTE?19:pose==POSE_SOCO?15:11;
   if(dec<l->atkStartup){ /* antecipacao durante o startup */
    float q=l->atkStartup?(float)dec/l->atkStartup:1;
    deslX=-viradoDraw*5*(1-q);inclinacao=-viradoDraw*11*(1-q);
    escY=0.96f+0.04f*q;escX=0.97f+0.03f*q;}
   else{float pr=(float)dec/l->atkTotal;
    deslX=viradoDraw*amp*0.62f*sinf(3.1416f*pr);
    inclinacao=viradoDraw*15*sinf(3.1416f*pr);
    escX=1+0.06f*sinf(3.1416f*pr);escY=1-0.02f*sinf(3.1416f*pr);}}
  else if(l->tauntTimer>0){bob=sinf(frame/5.0f)*4.0f;
   escY=1+0.03f*sinf(frame/5.0f);}
  else if(l->andando&&l->y==0){
   if(l->correndo||l->dashTimer>0){ /* corrida KOF/Iori: tronco
     * inclinado pra frente, bob rapido das pernas */
    deslX=dirMov*6;inclinacao=dirMov*an->leanCorrida;
    escY=1-0.04f*an->esmag;
    escX=1+0.05f*an->esmag;
    bob=fabsf(sinf(frame*0.78f*an->bobVel+i*1.7f))*an->bobAmp;}
   else if(dirMov==viradoDraw){deslX=viradoDraw*3;
    inclinacao=viradoDraw*an->leanAndar;
    escY=0.99f;bob=fabsf(sinf(frame*0.45f*an->bobVel+i*1.7f))
     *an->bobAmp*0.55f;}
   else{deslX=-viradoDraw*4;inclinacao=-viradoDraw*an->leanAndar*1.15f;
    escX=0.98f;
    bob=fabsf(sinf(frame*0.45f*an->bobVel+i*1.7f))*an->bobAmp*0.42f;}}
  else if(l->skidTimer>0&&l->y==0){ /* derrapada da corrida */
   deslX=viradoDraw*7;inclinacao=viradoDraw*12;escY=0.96f;escX=1.04f;}
  else if(pose==POSE_IDLE&&l->y==0){
   bob=fabsf(sinf((frame+i*17)/9.0f*an->bobVel))*an->bobAmp*0.62f;
   escY=1+0.015f*an->esmag*sinf((frame+i*17)/9.0f*an->bobVel);
   inclinacao=viradoDraw*2.5f*sinf((frame+i*17)/16.0f*an->bobVel);}
  if(l->agachaBlend>0&&l->y==0&&l->atkTimer==0&&l->quedaTimer==0){
   escY*=1-0.07f*l->agachaBlend;escX*=1+0.05f*l->agachaBlend;}
  /* detalhe proprio de cada um (idle/andar/correr) */
  if(!fimRound&&l->y==0&&l->atkTimer==0&&l->hitstun==0){
   if(l->quem==0) /* Darkness: aura roxa suave */
    elipseM(cx+deslX-altura*0.30f,pes-altura*0.98f-bob,
            altura*0.60f,altura*1.02f,CORA(147,82,255,34));
   else if(l->quem==2&&(frame+i*29)%61<2){ /* Nuscas: glitch */
    deslX+=(frame%2?3.5f:-3.5f);tintCor=COR(74,222,128);tintForca=0.28f;}
   else if(l->quem==3){ /* Piu: notinhas musicais flutuando */
    for(int n=0;n<2;n++){float nx=cx+deslX+viradoDraw*(34+n*22);
     float ny=pes-altura*0.78f-bob+sinf(frame/6.0f+n*2.1f)*7;
     elipseM(nx-7,ny,15,11,CORA(56,189,248,190));
     linhaM(nx+7,ny+3,nx+7,ny-17,CORA(56,189,248,190));
     linhaM(nx+7,ny-17,nx+15,ny-12,CORA(56,189,248,190));}}
   else if(l->quem==4&&(frame+i*23)%57<7){ /* Mushi: faisca eletrica */
    float ex=cx+deslX+viradoDraw*30,ey=pes-altura*0.62f-bob;
    linhaM(ex,ey,ex+viradoDraw*13,ey-9,COR(255,220,60));
    linhaM(ex+viradoDraw*13,ey-9,ex+viradoDraw*7,ey+3,COR(255,255,255));
    linhaM(ex+viradoDraw*7,ey+3,ex+viradoDraw*20,ey+8,COR(255,220,60));}}
  /* rastro (afterimage): corrida, dash e queda rapida */
  int rastro=!fimRound&&((l->andando&&l->y==0&&
    (l->correndo||l->dashTimer>0))||(l->y>0&&l->vy<-11.0f));
  if(rastro)for(int g=2;g>=1;g--)
   spriteT(l->quem,l->skin,pose,cx+deslX-dirMov*g*20,pes-bob,
           altura,viradoDraw,0,escX,escY,
           FICHAS[l->quem].corProj,g==1?0.36f:0.55f,inclinacao);
  /* braco de tras balancando (arco) ao andar/correr */
  if(l->andando&&l->y==0&&l->atkTimer==0){
   float velB=(l->correndo?0.78f:0.45f)*an->bracoVel;
   float faseB=sinf(frame*velB+i*1.7f+3.1416f);
   float aC=viradoDraw>0?0.5f+faseB*0.55f:2.64f-faseB*0.55f;
   arcoM(cx+deslX,pes-altura*0.66f,altura*0.21f,aC-0.5f,aC+0.5f,
         CORA(255,255,255,l->correndo?95:60),2.5f);}
  spriteT(l->quem,l->skin,pose,cx+deslX,pes-bob,altura,viradoDraw,
          flash,escX,escY,tintCor,tintForca,inclinacao);
  /* braco da frente balancando, oposto ao de tras */
  if(l->andando&&l->y==0&&l->atkTimer==0){
   float velB=(l->correndo?0.78f:0.45f)*an->bracoVel;
   float faseB=sinf(frame*velB+i*1.7f);
   float aC=viradoDraw>0?0.5f+faseB*0.55f:2.64f-faseB*0.55f;
   arcoM(cx+deslX,pes-altura*0.66f,altura*0.23f,aC-0.55f,aC+0.55f,
         corAlpha(FICHAS[l->quem].corProj,l->correndo?150:90),3.0f);}
  /* arco de movimento do golpe nos frames ativos */
  if(l->atkTimer>0&&l->atkTotal>0&&pose!=POSE_ESPECIAL){
   int dec=l->atkTotal-l->atkTimer;
   if(dec>=l->atkStartup&&dec<l->atkStartup+l->atkActive){
    float pr=l->atkActive>1?
     (float)(dec-l->atkStartup)/(l->atkActive-1):0.5f;
    float cyA=pes-altura*(pose==POSE_CHUTE?0.36f:0.68f);
    float raio=pose==POSE_CHUTE?66:50;
    float aC=viradoDraw>0?-1.15f+pr*2.0f:4.29f-pr*2.0f;
    arcoM(cx+deslX+viradoDraw*16,cyA,raio,aC-0.42f,aC+0.42f,
          CORA(255,240,200,175),3.5f);
    arcoM(cx+deslX+viradoDraw*16,cyA,raio*0.78f,aC-0.36f,aC+0.36f,
          corAlpha(FICHAS[l->quem].corProj,150),2.5f);}}
  /* especial carregando na antecipacao (brilho na mao) */
  if(l->atkTimer>0&&pose==POSE_ESPECIAL&&
     l->atkTotal-l->atkTimer<l->atkStartup)
   circuloM(cx+deslX+viradoDraw*44,pes-altura*0.62f,15+(frame%3)*3,
            corAlpha(FICHAS[l->quem].corProj,150));
  /* arco de guarda na defesa */
  if(l->blockstun>0){
   float a0=viradoDraw>0?-1.15f:1.99f,a1=viradoDraw>0?1.15f:4.29f;
   arcoM(cx+deslX,pes-altura*0.52f,altura*0.34f,a0,a1,
         CORA(196,132,255,205),3.5f);
   arcoM(cx+deslX,pes-altura*0.52f,altura*0.29f,a0,a1,
         CORA(255,255,255,130),2.0f);}
  if(l->lagTimer>0){
   caixaM(l->x/SX(1)-62,452-252*FICHAS[l->quem].escala-52,124,34,
          CORA(8,32,20,225),COR(74,222,128));
   textoM("CARREGANDO...",l->x/SX(1),452-252*FICHAS[l->quem].escala-28,15,
          COR(134,239,172),0);}
  if(l->escudoTimer>0){float cx2=l->x/SX(1),topo=452-252*FICHAS[l->quem].escala-l->y/SY(1);
   elipseM(cx2-72,topo-14,144,272,CORA(96,200,255,42));
   for(int k=0;k<8;k++){float a1=k*6.2832f/8,a2=(k+1)*6.2832f/8;
    linhaM(cx2+cosf(a1)*72,topo+122+sinf(a1)*136,
           cx2+cosf(a2)*72,topo+122+sinf(a2)*136,COR(125,211,252));}}
  if(l->overclockTimer>0)
   textoM("OVERCLOCK!",l->x/SX(1),452-252*FICHAS[l->quem].escala-56-l->y/SY(1),17,
          COR(255,220,60),0);}
 for(int i=0;i<2;i++){if(!proj[i].ativo)continue;
  float px=proj[i].x/SX(1),py=452-proj[i].y/SY(1);
  int quem=lut[proj[i].dono].quem;
  if(quem==2){caixaM(px-34,py-26,68,52,COR(8,32,20),COR(74,222,128));
   rectM(px-34,py-26,68,13,COR(22,101,52));
   circuloM(px-25,py-19,4,COR(220,38,38));circuloM(px-13,py-19,4,COR(250,204,21));
   rectM(px-26,py-7,34,4,COR(134,239,172));
   rectM(px-18,py+2,42,4,COR(134,239,172));
   rectM(px-26,py+11,24,4,COR(134,239,172));
   rectM(px+2,py+8,36,18,COR(220,38,38));
   textoM("ERRO",px+20,py+21,13,COR(255,255,255),0);continue;}
  if(quem==3){circuloM(px,py,30,CORA(56,189,248,90));
   elipseM(px-15,py-4,28,18,COR(250,204,21));
   linhaM(px+11,py+2,px+11,py-34,COR(56,189,248));
   triM(px+11,py-34,px+30,py-28,px+11,py-20,COR(56,189,248));continue;}
  if(quem==4){int dir=proj[i].vx>=0?1:-1; /* raio cibernetico */
   circuloM(px,py,30,CORA(96,200,255,80));
   float pts[7][2]={{-34,0},{-14,-16},{-4,-4},{12,-20},{4,2},{20,8},{36,0}};
   for(int k=0;k<6;k++){
    linhaM(px+dir*pts[k][0],py+pts[k][1],px+dir*pts[k+1][0],py+pts[k+1][1],
           COR(255,220,60));
    linhaM(px+dir*pts[k][0],py+pts[k][1]+4,px+dir*pts[k+1][0],
           py+pts[k+1][1]+4,COR(255,255,255));}
   circuloM(px,py,8,COR(255,255,255));continue;}
  circuloM(px,py,30,CORA(168,85,247,90));
  circuloM(px,py,19,COR(88,28,135));
  circuloM(px-5,py-5,7,COR(216,180,254));}
 for(int i=0;i<90;i++){Faisca*pt=&faiscas[i];if(pt->vida<=0)continue;
  float frac=pt->vidaMax?(float)pt->vida/pt->vidaMax:0;
  if(pt->tipo==0) /* faisca */
   C2D_DrawRectSolid(pt->x,pt->y,0.7f,pt->tam,pt->tam,
                     corAlpha(pt->cor,(int)(255*frac)));
  else if(pt->tipo==1){ /* anel de impacto expandindo */
   float raio=pt->tam+(pt->vidaMax-pt->vida)*2.3f;
   u32 c=corAlpha(pt->cor,(int)(225*frac));float px=0,py=0;
   for(int k=0;k<=14;k++){float a=k*6.2832f/14;
    float x=pt->x+cosf(a)*raio,y=pt->y+sinf(a)*raio*0.78f;
    if(k>0)C2D_DrawLine(px,py,c,x,y,c,2.0f,0.7f);px=x;py=y;}}
  else if(pt->tipo==2){ /* poeira: nuvem que cresce e some */
   float w=pt->tam*(1+(pt->vidaMax-pt->vida)*0.14f);
   C2D_DrawEllipseSolid(pt->x-w/2,pt->y-w*0.22f,0.45f,w,w*0.45f,
                        corAlpha(pt->cor,(int)(105*frac)));}
  else /* risco de velocidade */
   C2D_DrawLine(pt->x,pt->y,corAlpha(pt->cor,(int)(170*frac)),
                pt->x-pt->vx*4.5f,pt->y,
                corAlpha(pt->cor,(int)(170*frac)),2.0f,0.45f);}
 desenharHitboxes(); /* 0.3.8: so treino+ligada */
 /* HUD igual ao Mobile */
 barraVidaM(0);barraVidaM(1);
 caixaM(442,14,76,60,CORA(10,5,24,220),COR(250,204,21));
 char buf[96];
 snprintf(buf,sizeof(buf),"%s",modo==MODO_TREINO?"--":"");
 if(modo!=MODO_TREINO)snprintf(buf,sizeof(buf),"%d",tempoRound/60+1);
 textoM(buf,480,60,40,COR(255,255,255),0);
 if(modo==MODO_ARCADE){snprintf(buf,sizeof(buf),"ARCADE %d/5",arcadeIdx+1);
  textoM(buf,92,122,18,COR(250,204,21),-1);}
 if(comboHits>=2&&comboTimer>0){snprintf(buf,sizeof(buf),"%d HITS!",comboHits);
  if(comboDono==0)textoM(buf,120,150,34,COR(250,204,21),-1);
  else textoM(buf,840,150,34,COR(250,204,21),1);}
 retratoM(lut[0].quem,lut[0].skin,28,60,56,56,0);
 retratoM(lut[1].quem,lut[1].skin,876,60,56,56,1);
 textoM(FICHAS[lut[0].quem].nome,92,96,24,COR(255,255,255),-1);
 textoM(FICHAS[lut[1].quem].nome,868,96,24,COR(255,255,255),1);
 for(int i=0;i<2;i++){
  if(i<lut[0].vitorias)circuloM(252+i*26,88,9,COR(250,204,21));
  else circuloM(252+i*26,88,9,CORA(255,255,255,120));
  if(i<lut[1].vitorias)circuloM(752-i*26,88,9,COR(250,204,21));
  else circuloM(752-i*26,88,9,CORA(255,255,255,120));}
 caixaM(888,104,56,48,CORA(20,10,38,170),COR(139,92,246));
 textoM("II",916,139,24,COR(255,255,255),0);
 if(!(modo==MODO_TREINO&&optHitbox)) /* legenda da hitbox no lugar */
  textoM(cenarioAtual==1?"USINA DO METAL":cenarioAtual==2?"CORREDOR DO TERROR":"PRATICA",
        480,532,14,CORA(255,255,255,170),0);
 if(fase==FASE_INTRO){
  if(faseTimer>30){snprintf(buf,sizeof(buf),"ROUND %d",roundAtual);
   textoM(buf,480,250,84,COR(250,204,21),0);}
  else textoM("LUTEM!",480,250,84,COR(250,204,21),0);}
 else if(fase==FASE_FIM_ROUND)
  textoM(tempoRound==0?"TEMPO ESGOTADO":"K.O.!",480,250,54,COR(250,204,21),0);
 else if(fase==FASE_FIM_LUTA){int v=lut[0].vitorias>=2?0:1;
  int campeao=modo==MODO_ARCADE&&v==0&&arcadeIdx>=4;
  rectM(0,0,960,540,CORA(0,0,0,165));
  spriteM(lut[v].quem,lut[v].skin,POSE_VITORIA,480,332,252*0.78f,
          lut[1-v].x>=lut[v].x?1:-1,0);
  textoM(campeao?"CAMPEAO DO REAL FIGHTERS!":"VITORIA",480,112,40,COR(250,204,21),0);
  textoM(FICHAS[lut[v].quem].completo,480,152,36,COR(255,255,255),0);
  caixaM(280,336,400,62,COR(109,40,217),COR(250,204,21));
  textoM(modo==MODO_PVP?(revancheLocal&&revancheRemoto?"COMECANDO...":
         revancheLocal?"AGUARDANDO AMIGO...":"REVANCHE (A)"):
         modo==MODO_ARCADE&&v==0&&arcadeIdx<4?"PROXIMO OPONENTE >":
         "REVANCHE (A)",480,377,
         modo==MODO_PVP&&revancheLocal?26:32,COR(255,255,255),0);
  if(modo==MODO_PVP&&revancheRemoto&&!revancheLocal)
   textoM("O amigo quer revanche!",480,330,20,COR(74,222,128),0);
  caixaM(340,412,280,54,CORA(20,10,38,220),COR(139,92,246));
  textoM("MENU (B)",480,449,30,COR(255,255,255),0);}
 if(pausado){
  if(mostrandoComandos)desenharComandosTopo();
  else{rectM(0,0,960,540,CORA(0,0,0,170));
   textoM("PAUSADO",480,118,54,COR(255,255,255),0);
   const char*itens[5]={"CONTINUAR","COMANDOS","REINICIAR LUTA","OPCOES","SAIR PRO MENU"};
   const char*itensPvp[3]={"CONTINUAR","COMANDOS","SAIR"};
   int nPausa=modo==MODO_PVP?3:5;
   for(int i=0;i<nPausa;i++){float y=modo==MODO_PVP?190+i*74:140+i*62;
    caixaM(320,y,320,54,CORA(20,10,38,220),
           i==pausaSel?COR(250,204,21):COR(139,92,246));
    textoM(modo==MODO_PVP?itensPvp[i]:itens[i],480,y+36,27,i==pausaSel?COR(250,204,21):COR(255,255,255),0);}}}}
static void desenharOpcoesTopo(void){
 C2D_SceneBegin(topTarget);gradeM();
 textoM("OPCOES",480,72,50,COR(255,255,255),0);
 char buf[96];const char*rot[6]={"Tempo do round","Dificuldade da CPU",
  "Som","Musica","Cenario","Hitbox no treino"};
 for(int i=0;i<6;i++){float y=122+i*52;
  textoM(rot[i],250,y+11,28,COR(255,255,255),-1);
  caixaM(600,y-25,200,50,CORA(20,10,38,200),
         i==optSel?COR(250,204,21):COR(139,92,246));
  if(i==0)snprintf(buf,sizeof(buf),"%d",optTempo);
  else if(i==1)snprintf(buf,sizeof(buf),"%s",
   optDificuldade==0?"Facil":optDificuldade==1?"Normal":"Dificil");
  else if(i==2)snprintf(buf,sizeof(buf),"%s",optSom?"Ligado":"Desligado");
  else if(i==3)snprintf(buf,sizeof(buf),"%s",optMusica?"Ligada":"Desligada");
  else if(i==4)snprintf(buf,sizeof(buf),"%s",
   optCenario==0?"Aleatorio":optCenario==1?"Usina do Metal":
   optCenario==2?"Terror":"Pratica");
  else snprintf(buf,sizeof(buf),"%s",optHitbox?"Ligada":"Desligada");
  textoM(buf,700,y+11,28,COR(250,204,21),0);}
 textoM("D-pad muda - baixo+X = golpe forte",480,440,19,COR(200,180,230),0);
 caixaM(380,452,200,52,CORA(20,10,38,200),COR(139,92,246));
 textoM("VOLTAR (B)",480,487,28,COR(255,255,255),0);}
static void desenharCreditosTopo(void){
 C2D_SceneBegin(topTarget);gradeM();chamasM(0.6f);logoM(150,240);
 textoM("CREDITOS",480,316,44,COR(255,255,255),0);
 textoM("Real Fighters",480,356,28,COR(250,204,21),0);
 textoM("By DarknessMetal7",480,392,30,COR(255,255,255),0);
 textoM("Darkness Of The Moon - Batuta, O Barbudo",480,414,20,COR(216,180,254),0);
 textoM("Nuscas Samambaia - Piu Poi Pangua",480,438,20,COR(216,180,254),0);
 textoM("Mushi Sales Mushimba - Alex Freire",480,462,20,COR(216,180,254),0);
 caixaM(380,478,200,50,CORA(20,10,38,200),COR(139,92,246));
 textoM("VOLTAR (B)",480,512,26,COR(255,255,255),0);}

/* ---------- 0.3.13: PvP 2 jogadores (LOCAL sem internet via
 * UDS + ONLINE via sockets SOC, mesma UX do Mobile) ----------
 * Host (quem cria a sala) e o PLAYER 1, a esquerda, e simula os
 * dois lutadores (autoritativo). Convidado e o PLAYER 2, a
 * direita: manda os inputs e recebe snapshots ~30x/s pra
 * desenhar, sem rodar CPU/fisica. Pacotes pequenos com cabecalho
 * 'R','F',versao,tipo,seq; snapshot compacto (~140 bytes, bem
 * abaixo do UDS_DATAFRAME_MAXSIZE de 0x5C6). Sem servidor central:
 * online e direto no IP do host, porta 7777. */
#define PVP_WLANCOMM_ID 0x524C4654u /* "RLFT", so salas do jogo */
#define PVP_CANAL 1
#define PVP_PORTA 7777
#define PVP_PROTO 1
static const char *PVP_SENHA="realfighters-pvp-7777";
enum { PKT_HELLO=1,PKT_SELECAO,PKT_COMECAR,PKT_INPUT,PKT_SNAPSHOT,
       PKT_PAUSA,PKT_REVANCHE,PKT_ACK,PKT_TCHAU,PKT_PING };
/* transporte */
static int udsLigado=0,udsNaRede=0,udsBindFeito=0;
static udsBindContext udsCtx;
static int socLigado=0;static u32 *socBuffer=NULL;
static int sockEscuta=-1,sockPar=-1,sockConectando=0;
static u8 tcpRx[4096];static int tcpRxLen=0;
static u8 tcpTx[8192];static int tcpTxLen=0;
static u16 pvpSeq=0;static int pvpUltimoEnvio=0;
static void pvpFecharTransporte(void){
 if(udsLigado){
  if(udsNaRede){if(pvpHost)udsDestroyNetwork();
   else udsDisconnectNetwork();udsNaRede=0;}
  if(udsBindFeito){udsUnbind(&udsCtx);udsBindFeito=0;}
  udsExit();udsLigado=0;}
 if(sockPar>=0){close(sockPar);sockPar=-1;}
 if(sockEscuta>=0){close(sockEscuta);sockEscuta=-1;}
 sockConectando=0;tcpRxLen=tcpTxLen=0;
 if(socLigado){socExit();socLigado=0;}
 if(socBuffer){free(socBuffer);socBuffer=NULL;}}
static void pvpErro(const char *msg,const char *det){
 pvpFecharTransporte();pvpConectado=0;pausado=0;
 snprintf(pvpStatus,sizeof(pvpStatus),"%s",msg);
 snprintf(pvpDetalhe,sizeof(pvpDetalhe),"%s",det);
 pvpEtapa=4;tela=TELA_PVP;}
static void pvpConexaoPerdida(void){
 pvpErro("Conexao perdida","O amigo saiu ou a conexao caiu.");}
static int pvpEnviarRaw(const u8 *buf,int len){
 if(len<=0||len>UDS_DATAFRAME_MAXSIZE)return 0;
 if(!pvpOnline){
  if(!udsLigado||!udsNaRede)return 0;
  Result r=udsSendTo(UDS_BROADCAST_NETWORKNODEID,PVP_CANAL,
                     UDS_SENDFLAG_Default,buf,(size_t)len);
  return R_SUCCEEDED(r);}
 if(sockPar<0)return 0;
 if(tcpTxLen+2+len>(int)sizeof(tcpTx))return 0; /* fila cheia: descarta */
 tcpTx[tcpTxLen++]=(u8)(len&0xFF);tcpTx[tcpTxLen++]=(u8)(len>>8);
 memcpy(tcpTx+tcpTxLen,buf,(size_t)len);tcpTxLen+=len;
 return 1;}
static void pvpFlushTcp(void){
 while(sockPar>=0&&tcpTxLen>0){
  int n=send(sockPar,tcpTx,tcpTxLen,0);
  if(n>0){memmove(tcpTx,tcpTx+n,(size_t)(tcpTxLen-n));tcpTxLen-=n;}
  else break; /* EAGAIN ou erro: timeout/desconexao trata */}}
static int pvpEnviar(int tipo,const u8 *payload,int plen){
 u8 buf[256];if(plen>240)return 0;
 buf[0]='R';buf[1]='F';buf[2]=PVP_PROTO;buf[3]=(u8)tipo;
 buf[4]=(u8)(pvpSeq&0xFF);buf[5]=(u8)(pvpSeq>>8);pvpSeq++;
 if(plen>0)memcpy(buf+6,payload,(size_t)plen);
 pvpUltimoEnvio=frame;
 return pvpEnviarRaw(buf,6+plen);}
static void pvpEnviarSimples(int tipo){pvpEnviar(tipo,NULL,0);}
static void pvpEnviarSelecao(void){
 u8 p[3]={(u8)selJogador,(u8)skinJogador,(u8)prontoLocal};
 pvpEnviar(PKT_SELECAO,p,3);}
static void pvpEnviarComecar(void){
 u8 p[6]={(u8)pvpQuem[0],(u8)pvpSkin[0],(u8)pvpQuem[1],
  (u8)pvpSkin[1],(u8)cenarioAtual,(u8)optTempo};
 pvpEnviar(PKT_COMECAR,p,6);pvpComecarTimer=frame;}
void pvpReenviarComecar(void){pvpEnviarComecar();}
void pvpSairDaLuta(void){ /* B/SAIR: avisa e volta ao menu */
 if(pvpConectado)pvpEnviarSimples(PKT_TCHAU);
 pvpFlushTcp();pvpFecharTransporte();
 pvpAtivo=0;pvpConectado=0;pausado=0;modo=MODO_VERSUS;
 tela=TELA_MENU;}
static void pvpEntrarSelecao(void){
 modo=MODO_PVP;prontoLocal=prontoRemoto=0;
 selRemoto=(selJogador+1)%N_LUTADORES;skinRemoto=0;
 revancheLocal=revancheRemoto=0;roleta=0;
 pvpUltimoPacote=frame;tela=TELA_SELECAO;
 pvpEnviarSelecao();}
void pvpIniciarPartidaHost(int revanche){
 if(!revanche){
  pvpQuem[0]=selJogador;pvpSkin[0]=skinJogador;
  pvpQuem[1]=selRemoto;pvpSkin[1]=skinRemoto;}
 revancheLocal=revancheRemoto=0;pausado=0;
 int cen=optCenario==0?1+rand()%3:optCenario; /* host decide */
 iniciarLuta();cenarioAtual=cen;
 pvpEnviarComecar();pvpComecarPendente=1;}
/* serializacao compacta do snapshot (inteiros escalados) */
static u8 snapBuf[256];static int snapPos=0;
static void put8(int v){snapBuf[snapPos++]=(u8)v;}
static void put16(int v){put8(v&0xFF);put8((v>>8)&0xFF);}
static void putEsc(float v,float esc){put16((int)(v*esc));}
static int get8(const u8 *b,int *p){return b[(*p)++];}
static int get16(const u8 *b,int *p){
 int v=b[*p]|(b[*p+1]<<8);*p+=2;return v>32767?v-65536:v;}
void pvpEnviarSnapshot(void){
 if(!pvpAtivo||!pvpHost||!pvpConectado)return;
 snapPos=0;
 put8(fase);put16(faseTimer);put16(tempoRound);put8(roundAtual);
 put8(vencedorRound+1);put8(cenarioAtual);put8(pausado);
 put8(comboHits);put16(comboTimer);put8(comboDono);
 put8((int)(shake*10));put8((revancheLocal?1:0)|(revancheRemoto?2:0));
 for(int i=0;i<2;i++){Lutador *l=&lut[i];
  put8(l->quem);put8(l->skin);putEsc(l->x,2);putEsc(l->y,2);
  putEsc(l->vx,10);putEsc(l->vy,10);put16(l->hp);put8(l->energia);
  put8(l->virado+1);put8(l->pose);put8(l->poseTimer);
  put8(l->atkTimer);put8(l->atkTotal);put8(l->atkTipo);
  put8(l->atkStartup);put8(l->atkActive);put8(l->hitstun);
  put8(l->blockstun);put8(l->tauntTimer);
  put8((l->agachado?1:0)|(l->andando?2:0)|(l->correndo?4:0)|
       (l->quedaPendente?8:0));
  put8(l->dashTimer);put8(l->dashDir+1);put8(l->invuln);
  put8(l->puloTimer);put8(l->pousoTimer);put8(l->quedaTimer);
  put8(l->reacaoTipo);put8(l->movDir+1);
  put8((int)(l->agachaBlend*100));put8(l->vitorias);
  put16(l->escudoTimer);put16(l->overclockTimer);put16(l->lagTimer);}
 for(int i=0;i<2;i++){
  put8(proj[i].ativo);putEsc(proj[i].x,2);putEsc(proj[i].y,2);
  putEsc(proj[i].vx,10);put8(proj[i].dono);}
 pvpEnviar(PKT_SNAPSHOT,snapBuf,snapPos);}
static void pvpAplicarSnapshot(const u8 *b,int len){
 int p=0;if(len<113)return; /* tamanho exato do snapshot */
 int hpAntes[2]={lut[0].hp,lut[1].hp};
 fase=get8(b,&p);if(fase>FASE_FIM_LUTA)fase=FASE_LUTANDO;
 faseTimer=get16(b,&p);tempoRound=get16(b,&p);
 roundAtual=get8(b,&p);vencedorRound=get8(b,&p)-1;
 cenarioAtual=get8(b,&p);if(cenarioAtual<1||cenarioAtual>3)cenarioAtual=1;
 int pausaNova=get8(b,&p);
 if(pausaNova&&!pausado){pausaSel=0;mostrandoComandos=0;}
 pausado=pausaNova;comboHits=get8(b,&p);comboTimer=get16(b,&p);
 comboDono=get8(b,&p);shake=get8(b,&p)/10.0f;
 int rev=get8(b,&p);revancheRemoto=rev&1; /* flag do host */
 if(rev&2)revancheLocal=1;
 for(int i=0;i<2;i++){Lutador *l=&lut[i];
  l->quem=get8(b,&p)%N_LUTADORES;l->skin=get8(b,&p)%5;
  l->x=get16(b,&p)/2.0f;l->y=get16(b,&p)/2.0f;
  l->vx=get16(b,&p)/10.0f;l->vy=get16(b,&p)/10.0f;
  l->hp=get16(b,&p);l->energia=get8(b,&p);
  l->virado=get8(b,&p)-1;if(l->virado==0)l->virado=i==0?1:-1;
  l->pose=get8(b,&p)%10;l->poseTimer=get8(b,&p);
  l->atkTimer=get8(b,&p);l->atkTotal=get8(b,&p);l->atkTipo=get8(b,&p);
  l->atkStartup=get8(b,&p);l->atkActive=get8(b,&p);
  l->hitstun=get8(b,&p);l->blockstun=get8(b,&p);
  l->tauntTimer=get8(b,&p);
  int fl=get8(b,&p);l->agachado=fl&1;l->andando=(fl>>1)&1;
  l->correndo=(fl>>2)&1;l->quedaPendente=(fl>>3)&1;
  l->dashTimer=get8(b,&p);l->dashDir=get8(b,&p)-1;
  l->invuln=get8(b,&p);l->puloTimer=get8(b,&p);
  l->pousoTimer=get8(b,&p);l->quedaTimer=get8(b,&p);
  l->reacaoTipo=get8(b,&p);l->movDir=get8(b,&p)-1;
  l->agachaBlend=get8(b,&p)/100.0f;l->vitorias=get8(b,&p);
  l->escudoTimer=get16(b,&p);l->overclockTimer=get16(b,&p);
  l->lagTimer=get16(b,&p);
  if(l->hp<hpAntes[i]&&tela==TELA_LUTA)
   soltarImpacto(l->x,CHAO_Y-82-l->y,l->virado>0?-1:1,0,COL_GOLD);}
 for(int i=0;i<2;i++){
  proj[i].ativo=get8(b,&p);proj[i].x=get16(b,&p)/2.0f;
  proj[i].y=get16(b,&p)/2.0f;proj[i].vx=get16(b,&p)/10.0f;
  proj[i].dono=get8(b,&p)&1;}}
static u32 bitsParaTeclas(int bits){
 u32 k=0;
 if(bits&1)k|=KEY_LEFT;if(bits&2)k|=KEY_RIGHT;
 if(bits&4)k|=KEY_UP;if(bits&8)k|=KEY_DOWN;
 if(bits&16)k|=KEY_A;if(bits&32)k|=KEY_B;
 if(bits&64)k|=KEY_X;if(bits&128)k|=KEY_Y;
 return k;}
static int teclasParaBits(u32 k){
 int bits=0;
 if(k&KEY_LEFT)bits|=1;if(k&KEY_RIGHT)bits|=2;
 if(k&KEY_UP)bits|=4;if(k&KEY_DOWN)bits|=8;
 if(k&KEY_A)bits|=16;if(k&KEY_B)bits|=32;
 if(k&KEY_X)bits|=64;if(k&KEY_Y)bits|=128;
 return bits;}
static void pvpTratarPacote(const u8 *buf,int len){
 if(len<6||buf[0]!='R'||buf[1]!='F')return;
 if(buf[2]!=PVP_PROTO){
  pvpErro("Versoes diferentes","Os dois precisam da mesma versao do jogo.");
  return;}
 int tipo=buf[3];const u8 *p=buf+6;int plen=len-6;
 pvpUltimoPacote=frame;
 switch(tipo){
 case PKT_HELLO:
  if(!pvpConectado){pvpConectado=1;
   u8 h[2]={PVP_PROTO,(u8)pvpHost};pvpEnviar(PKT_HELLO,h,2);
   if(tela==TELA_PVP)pvpEntrarSelecao();}
  break;
 case PKT_SELECAO:
  if(plen>=3){selRemoto=p[0]%N_LUTADORES;skinRemoto=p[1]%5;
   prontoRemoto=p[2]?1:0;}
  break;
 case PKT_COMECAR:
  if(!pvpHost&&plen>=6){
   pvpQuem[0]=p[0]%N_LUTADORES;pvpSkin[0]=p[1]%5;
   pvpQuem[1]=p[2]%N_LUTADORES;pvpSkin[1]=p[3]%5;
   int cen=p[4];if(cen<1||cen>3)cen=1;
   if(p[5]>=30&&p[5]<=99)optTempo=p[5];
   revancheLocal=revancheRemoto=0;pausado=0;
   iniciarLuta();cenarioAtual=cen;
   pvpEnviarSimples(PKT_ACK);}
  break;
 case PKT_ACK:pvpComecarPendente=0;break;
 case PKT_INPUT:
  if(pvpHost&&plen>=2){remotoHeld=bitsParaTeclas(p[0]);
   remotoDown|=bitsParaTeclas(p[1]);}
  break;
 case PKT_SNAPSHOT:
  if(!pvpHost)pvpAplicarSnapshot(p,plen);
  break;
 case PKT_PAUSA:if(pvpHost)pvpPedidoPausa=1;break;
 case PKT_REVANCHE:if(pvpHost)revancheRemoto=1;break;
 case PKT_TCHAU:
  if(pvpConectado||tela==TELA_SELECAO||tela==TELA_LUTA)
   pvpConexaoPerdida();
  break;
 default:break;}}
void pvpReceberPacotes(void){
 if(!pvpOnline){
  if(!udsLigado||!udsNaRede)return;
  for(int i=0;i<16;i++){
   u8 buf[512];size_t real=0;u16 src=0;
   Result r=udsPullPacket(&udsCtx,buf,sizeof(buf),&real,&src);
   if(R_FAILED(r)||real==0)break;
   pvpTratarPacote(buf,(int)real);
   if(tela==TELA_PVP&&pvpEtapa==4)return; /* erro no meio */}}
 else{
  if(sockPar<0)return;
  for(int i=0;i<8;i++){
   if(tcpRxLen>=(int)sizeof(tcpRx))break;
   int n=recv(sockPar,tcpRx+tcpRxLen,
              sizeof(tcpRx)-(size_t)tcpRxLen,0);
   if(n>0)tcpRxLen+=n;
   else if(n==0){if(pvpConectado)pvpConexaoPerdida();return;}
   else{if(errno!=EAGAIN&&errno!=EWOULDBLOCK&&pvpConectado)
     pvpConexaoPerdida();break;}}
  while(tcpRxLen>=2){
   int len=tcpRx[0]|(tcpRx[1]<<8);
   if(len<6||len>250){tcpRxLen=0;break;} /* fluxo perdido */
   if(tcpRxLen<2+len)break;
   pvpTratarPacote(tcpRx+2,len);
   memmove(tcpRx,tcpRx+2+len,(size_t)(tcpRxLen-2-len));
   tcpRxLen-=2+len;
   if(tela==TELA_PVP&&pvpEtapa==4)return;}}
 pvpFlushTcp();}
/* vigilancia: timeout de pacotes + queda do UDS */
int pvpVigiar(void){ /* retorna 0 se caiu */
 if(!pvpConectado)return 1;
 if(frame-pvpUltimoPacote>360){pvpConexaoPerdida();return 0;}
 if(!pvpOnline&&udsLigado&&(frame%30)==0){
  udsConnectionStatus st;memset(&st,0,sizeof(st));
  if(R_SUCCEEDED(udsGetConnectionStatus(&st))&&st.total_nodes<2){
   pvpConexaoPerdida();return 0;}}
 return 1;}
/* ---------- comecar sala / entrar ---------- */
static void pvpPreparar(int online,int host){
 pvpFecharTransporte();
 pvpAtivo=1;pvpOnline=online;pvpHost=host;pvpConectado=0;
 prontoLocal=prontoRemoto=0;revancheLocal=revancheRemoto=0;
 remotoDown=remotoHeld=0;pvpPedidoPausa=0;pvpComecarPendente=0;
 pvpUltimoPacote=frame;pvpEsperaInicio=frame;pvpScanTimer=0;
 pvpIpHost[0]=0;}
static void pvpErroSimples(const char *msg){
 pvpErro(msg,"Confira o Wi-Fi e tente de novo.");}
static void pvpCriarLocal(void){
 pvpPreparar(0,1);
 if(R_FAILED(udsInit(0x1000,"Jogador"))){
  pvpErroSimples("Nao deu pra ligar o Wi-Fi local");return;}
 udsLigado=1;
 udsNetworkStruct rede;
 udsGenerateDefaultNetworkStruct(&rede,PVP_WLANCOMM_ID,0,2);
 Result r=udsCreateNetwork(&rede,PVP_SENHA,strlen(PVP_SENHA)+1,
  &udsCtx,PVP_CANAL,UDS_DEFAULT_RECVBUFSIZE);
 if(R_FAILED(r)){pvpErroSimples("Nao deu pra criar a sala");return;}
 udsNaRede=1;udsBindFeito=1;pvpEtapa=3;
 snprintf(pvpStatus,sizeof(pvpStatus),"Aguardando amigo...");
 snprintf(pvpDetalhe,sizeof(pvpDetalhe),
  "Local sem internet: os dois 3DS perto um do outro.");}
static void pvpEntrarLocal(void){
 pvpPreparar(0,0);
 if(R_FAILED(udsInit(0x1000,"Jogador"))){
  pvpErroSimples("Nao deu pra ligar o Wi-Fi local");return;}
 udsLigado=1;pvpEtapa=3;pvpScanTimer=0;
 snprintf(pvpStatus,sizeof(pvpStatus),"Procurando sala...");
 snprintf(pvpDetalhe,sizeof(pvpDetalhe),
  "O amigo precisa criar a sala primeiro, perto de voce.");}
static int pvpLigarSoc(void){
 socBuffer=(u32*)memalign(0x1000,0x100000);
 if(!socBuffer)return 0;
 if(R_FAILED(socInit(socBuffer,0x100000))){
  free(socBuffer);socBuffer=NULL;return 0;}
 socLigado=1;return 1;}
static void naoBloqueante(int s){
 fcntl(s,F_SETFL,fcntl(s,F_GETFL,0)|O_NONBLOCK);}
static void pvpCriarOnline(void){
 pvpPreparar(1,1);
 if(!pvpLigarSoc()){pvpErroSimples("Nao deu pra ligar a rede");return;}
 sockEscuta=socket(AF_INET,SOCK_STREAM,0);
 if(sockEscuta<0){pvpErroSimples("Nao deu pra criar a sala");return;}
 int sim=1;setsockopt(sockEscuta,SOL_SOCKET,SO_REUSEADDR,&sim,sizeof(sim));
 struct sockaddr_in end;memset(&end,0,sizeof(end));
 end.sin_family=AF_INET;end.sin_port=htons(PVP_PORTA);
 end.sin_addr.s_addr=htonl(INADDR_ANY);
 if(bind(sockEscuta,(struct sockaddr*)&end,sizeof(end))<0||
    listen(sockEscuta,1)<0){
  pvpErroSimples("Nao deu pra abrir a porta 7777");return;}
 naoBloqueante(sockEscuta);
 struct in_addr ip;memset(&ip,0,sizeof(ip));
 if(SOCU_GetIPInfo(&ip,NULL,NULL)==0&&ip.s_addr!=0)
  snprintf(pvpIpHost,sizeof(pvpIpHost),"%s",inet_ntoa(ip));
 else snprintf(pvpIpHost,sizeof(pvpIpHost),"(sem Wi-Fi?)");
 pvpEtapa=3;
 snprintf(pvpStatus,sizeof(pvpStatus),"Aguardando amigo...");
 snprintf(pvpDetalhe,sizeof(pvpDetalhe),
  "Passe seu IP pro amigo.");}
static void pvpEntrarOnline(void){
 char ipTxt[32];
 snprintf(ipTxt,sizeof(ipTxt),"%d.%d.%d.%d",
  ipOct[0],ipOct[1],ipOct[2],ipOct[3]);
 pvpPreparar(1,0);
 if(!pvpLigarSoc()){pvpErroSimples("Nao deu pra ligar a rede");return;}
 sockPar=socket(AF_INET,SOCK_STREAM,0);
 if(sockPar<0){pvpErroSimples("Nao deu pra conectar");return;}
 naoBloqueante(sockPar);
 struct sockaddr_in end;memset(&end,0,sizeof(end));
 end.sin_family=AF_INET;end.sin_port=htons(PVP_PORTA);
 end.sin_addr.s_addr=inet_addr(ipTxt);
 int r=connect(sockPar,(struct sockaddr*)&end,sizeof(end));
 if(r==0)sockConectando=2; /* ja conectou */
 else if(errno==EINPROGRESS)sockConectando=1;
 else{pvpErro("Nao deu pra conectar",
   "Confira o IP, a sala do amigo e a porta 7777.");return;}
 pvpEtapa=3;
 snprintf(pvpStatus,sizeof(pvpStatus),"Conectando...");
 snprintf(pvpDetalhe,sizeof(pvpDetalhe),"IP do amigo: %s",ipTxt);}
/* scan UDS do convidado: uma varredura por segundo (pode bloquear
 * um pouquinho, com o status ja na tela); B cancela entre elas */
static void pvpScanLocal(void){
 if(frame<pvpScanTimer)return;
 pvpScanTimer=frame+60;
 size_t tamBuf=0x4000;void *buf=malloc(tamBuf);
 if(!buf)return;
 udsNetworkScanInfo *redes=NULL;size_t total=0;
 Result r=udsScanBeacons(buf,tamBuf,&redes,&total,
  PVP_WLANCOMM_ID,0,NULL,false);
 if(R_SUCCEEDED(r)&&total>0&&redes){
  snprintf(pvpStatus,sizeof(pvpStatus),"Sala achada! Conectando...");
  udsNetworkStruct rede=redes[0].network; /* copia antes de liberar */
  free(redes);free(buf);
  Result rc=udsConnectNetwork(&rede,PVP_SENHA,strlen(PVP_SENHA)+1,
   &udsCtx,UDS_BROADCAST_NETWORKNODEID,UDSCONTYPE_Client,
   PVP_CANAL,UDS_DEFAULT_RECVBUFSIZE);
  if(R_SUCCEEDED(rc)){udsNaRede=1;udsBindFeito=1;
   pvpEsperaInicio=frame;
   snprintf(pvpStatus,sizeof(pvpStatus),"Conectado! Cumprimentando...");
   return;}
  pvpScanTimer=frame+120;
  snprintf(pvpStatus,sizeof(pvpStatus),"Procurando sala...");
  return;}
 if(redes)free(redes);
 free(buf);}
/* ---------- telas PvP (atualizacao) ---------- */
static void atualizarPvp(u32 down,u32 held){
 if(pvpEtapa==0){ /* LOCAL / ONLINE / VOLTAR */
  if(down&KEY_UP)pvpSel=(pvpSel+2)%3;
  if(down&KEY_DOWN)pvpSel=(pvpSel+1)%3;
  if(down&KEY_B){tela=TELA_MENU;return;}
  if(down&KEY_A){
   if(pvpSel==2){tela=TELA_MENU;return;}
   pvpOnline=pvpSel; pvpSel=0;pvpEtapa=1;}
  return;}
 if(pvpEtapa==1){ /* CRIAR / ENTRAR / VOLTAR */
  if(down&KEY_UP)pvpSel=(pvpSel+2)%3;
  if(down&KEY_DOWN)pvpSel=(pvpSel+1)%3;
  if(down&KEY_B){pvpEtapa=0;pvpSel=pvpOnline;return;}
  if(down&KEY_A){
   if(pvpSel==2){pvpEtapa=0;pvpSel=pvpOnline;return;}
   if(!pvpOnline){if(pvpSel==0)pvpCriarLocal();else pvpEntrarLocal();}
   else if(pvpSel==0)pvpCriarOnline();
   else pvpEtapa=2; /* digitar IP */}
  return;}
 if(pvpEtapa==2){ /* IP do amigo: D-pad escolhe e muda o numero */
  if(down&KEY_LEFT)ipSel=(ipSel+3)%4;
  if(down&KEY_RIGHT)ipSel=(ipSel+1)%4;
  int passo=(down&KEY_UP)?1:(down&KEY_DOWN)?-1:0;
  if(!passo&&(held&(KEY_UP|KEY_DOWN))&&(frame%6)==0)
   passo=(held&KEY_UP)?1:-1; /* segurar repete */
  if(passo){ipOct[ipSel]=(ipOct[ipSel]+passo+256)%256;}
  if(down&KEY_B){pvpEtapa=1;pvpSel=1;return;}
  if(down&KEY_A)pvpEntrarOnline();
  return;}
 if(pvpEtapa==4){ /* erro */
  if(down&(KEY_B|KEY_A)){pvpAtivo=0;modo=MODO_VERSUS;tela=TELA_MENU;}
  return;}
 /* etapa 3: aguardando/conectando; B cancela e encerra */
 if(down&KEY_B){
  pvpFecharTransporte();pvpAtivo=0;pvpConectado=0;modo=MODO_VERSUS;
  pvpEtapa=1;pvpSel=pvpHost?0:1;return;}
 if(!pvpOnline&&pvpHost){
  udsConnectionStatus st;memset(&st,0,sizeof(st));
  if(R_SUCCEEDED(udsGetConnectionStatus(&st))&&st.total_nodes>=2){
   snprintf(pvpStatus,sizeof(pvpStatus),"Amigo chegou! Cumprimentando...");
   if((frame%30)==0){u8 h[2]={PVP_PROTO,1};
    pvpEnviar(PKT_HELLO,h,2);}}}
 if(!pvpOnline&&!pvpHost){
  if(!udsNaRede)pvpScanLocal();
  else if((frame%30)==0){u8 h[2]={PVP_PROTO,0};
   pvpEnviar(PKT_HELLO,h,2);}}
 if(pvpOnline&&pvpHost&&sockPar<0&&sockEscuta>=0){
  struct sockaddr_in cli;socklen_t clen=sizeof(cli);
  int s=accept(sockEscuta,(struct sockaddr*)&cli,&clen);
  if(s>=0){sockPar=s;naoBloqueante(sockPar);
   snprintf(pvpStatus,sizeof(pvpStatus),"Amigo chegou! Cumprimentando...");
   pvpEsperaInicio=frame;}}
 if(pvpOnline&&!pvpHost&&sockConectando==1){
  fd_set ws;FD_ZERO(&ws);FD_SET(sockPar,&ws);
  struct timeval tv;tv.tv_sec=0;tv.tv_usec=0;
  if(select(sockPar+1,NULL,&ws,NULL,&tv)>0){
   int erro=0;socklen_t elen=sizeof(erro);
   getsockopt(sockPar,SOL_SOCKET,SO_ERROR,&erro,&elen);
   if(erro==0){sockConectando=2;pvpEsperaInicio=frame;
    snprintf(pvpStatus,sizeof(pvpStatus),"Conectado! Cumprimentando...");}
   else{pvpErro("Nao deu pra conectar",
     "Confira o IP, a sala do amigo e a porta 7777.");return;}}
  else if(frame-pvpEsperaInicio>600){
   pvpErro("Nao deu pra conectar",
    "Demorou demais. Confira o IP e a porta 7777.");return;}}
 if(pvpOnline&&sockPar>=0&&(frame%30)==0){
  u8 h[2]={PVP_PROTO,(u8)pvpHost};pvpEnviar(PKT_HELLO,h,2);}
 pvpReceberPacotes();
 /* amigo conectou no transporte mas nao respondeu o HELLO */
 int transporteOk=pvpOnline?(sockPar>=0&&sockConectando!=1):udsNaRede;
 if(transporteOk&&!pvpConectado&&frame-pvpEsperaInicio>900)
  pvpErro("Amigo nao respondeu",
   "Os dois precisam estar na mesma versao do jogo.");}
static void atualizarSelecaoPvp(u32 down){
 pvpReceberPacotes();
 if(tela!=TELA_SELECAO)return; /* caiu/erro */
 if(!pvpVigiar())return;
 if(down&KEY_B){pvpSairDaLuta();return;}
 int mudou=0;
 if(roleta>0){roleta--;if(frame%3==0){selJogador=rand()%N_LUTADORES;mudou=1;}}
 else if(!prontoLocal){
  if(down&KEY_RIGHT){selJogador=(selJogador+1)%N_LUTADORES;mudou=1;}
  if(down&KEY_LEFT){selJogador=(selJogador+N_LUTADORES-1)%N_LUTADORES;mudou=1;}
  if(down&KEY_UP)roleta=60;
  if(down&KEY_L){skinJogador=(skinJogador+4)%5;mudou=1;}
  if(down&KEY_R){skinJogador=(skinJogador+1)%5;mudou=1;}}
 if(down&KEY_A&&roleta==0){prontoLocal=!prontoLocal;mudou=1;}
 if(mudou||(frame%30)==0)pvpEnviarSelecao();
 if(pvpHost&&prontoLocal&&prontoRemoto)
  pvpIniciarPartidaHost(0);}
/* convidado na luta: manda inputs, recebe snapshots, nao simula */
static void atualizarLutaConvidado(u32 down,u32 held){
 pvpReceberPacotes();
 if(tela!=TELA_LUTA)return;
 if(!pvpVigiar())return;
 if(mostrandoComandos){
  if(down&(KEY_B|KEY_A))mostrandoComandos=0;}
 else if(pausado){
  if(down&KEY_UP)pausaSel=(pausaSel+2)%3;
  if(down&KEY_DOWN)pausaSel=(pausaSel+1)%3;
  if(down&KEY_B)pvpEnviarSimples(PKT_PAUSA); /* continuar */
  else if(down&KEY_A){
   if(pausaSel==0)pvpEnviarSimples(PKT_PAUSA);
   else if(pausaSel==1)mostrandoComandos=1;
   else{pvpSairDaLuta();return;}}}
 else if(fase==FASE_FIM_LUTA){
  if(down&KEY_A){revancheLocal=1;pvpEnviarSimples(PKT_REVANCHE);}
  else if(down&KEY_B){pvpSairDaLuta();return;}}
 else if(down&KEY_START){pausaSel=0;pvpEnviarSimples(PKT_PAUSA);}
 /* inputs: direcoes seguradas + botoes como evento */
 u8 inp[2];inp[0]=(u8)teclasParaBits(held);
 inp[1]=(!pausado&&fase!=FASE_FIM_LUTA)?
  (u8)teclasParaBits(down&(KEY_LEFT|KEY_RIGHT|KEY_UP|KEY_DOWN|
                           KEY_A|KEY_B|KEY_X|KEY_Y)):0;
 if(pausado||fase==FASE_FIM_LUTA)inp[0]=0;
 pvpEnviar(PKT_INPUT,inp,2);
 pvpFlushTcp();
 /* particulas locais (efeito visual do convidado) */
 for(int i=0;i<90;i++){Faisca *pt=&faiscas[i];if(pt->vida<=0)continue;
  pt->vida--;pt->x+=pt->vx;pt->y+=pt->vy;
  if(pt->tipo==0)pt->vy+=0.45f;
  else if(pt->tipo==2){pt->vx*=0.88f;pt->vy=pt->vy*0.9f-0.03f;}
  else if(pt->tipo==1)pt->vx*=0.8f;}
 if(shake>0)shake-=0.7f;}
/* desenho da tela PvP (mesmo visual do menu/pausa) */
static void itemPvp(float y,const char *nome,const char *desc,int sel){
 triM(224,y,736,y,202,y+62,sel?CORA(38,18,66,235):CORA(20,10,38,215));
 triM(736,y,714,y+62,202,y+62,sel?CORA(38,18,66,235):CORA(20,10,38,215));
 linhaM(224,y,736,y,sel?COR(250,204,21):COR(139,92,246));
 linhaM(202,y+62,714,y+62,sel?COR(250,204,21):COR(139,92,246));
 linhaM(224,y,202,y+62,COR(139,92,246));
 linhaM(736,y,714,y+62,COR(139,92,246));
 rectM(216,y+8,10,46,COR(109,40,217));
 if(sel)textoM(">",252,y+42,28,COR(250,204,21),0);
 textoM(nome,282,desc?y+30:y+42,29,COR(255,255,255),-1);
 if(desc)textoM(desc,284,y+52,14,COR(200,180,230),-1);}
static void desenharPvpTopo(void){
 C2D_SceneBegin(topTarget);gradeM();chamasM(0.6f);logoM(76,140);
 textoM("2 JOGADORES",480,176,42,COR(250,204,21),0);
 if(pvpEtapa==0){
  itemPvp(206,"LOCAL SEM INTERNET","2 consoles perto, sem roteador",pvpSel==0);
  itemPvp(282,"ONLINE","Wi-Fi, pelo IP do amigo",pvpSel==1);
  itemPvp(358,"VOLTAR",NULL,pvpSel==2);
  textoM("Cada um no seu 3DS, mesmo lutador pode",480,462,18,
         COR(200,180,230),0);}
 else if(pvpEtapa==1){
  textoM(pvpOnline?"ONLINE (Wi-Fi)":"LOCAL SEM INTERNET",480,204,20,
         COR(216,180,254),0);
  itemPvp(222,"CRIAR SALA",pvpOnline?"voce e o PLAYER 1":"voce e o PLAYER 1",pvpSel==0);
  itemPvp(298,"ENTRAR NA SALA",pvpOnline?"digitar o IP do amigo":"procurar a sala dele",pvpSel==1);
  itemPvp(374,"VOLTAR",NULL,pvpSel==2);
  textoM(pvpOnline?"Mesma rede Wi-Fi ou porta 7777 liberada":
         "Os dois perto um do outro, sem internet",480,478,18,
         COR(200,180,230),0);}
 else if(pvpEtapa==2){
  textoM("IP DO AMIGO",480,216,30,COR(255,255,255),0);
  for(int i=0;i<4;i++){float x=268+i*112;char buf[8];
   caixaM(x,238,96,72,CORA(20,10,38,230),
          i==ipSel?COR(250,204,21):COR(139,92,246));
   snprintf(buf,sizeof(buf),"%d",ipOct[i]);
   textoM(buf,x+48,288,40,i==ipSel?COR(250,204,21):COR(255,255,255),0);
   if(i<3)textoM(".",x+104,288,40,COR(255,255,255),0);}
  textoM("Esquerda/direita escolhe - cima/baixo muda",480,356,19,
         COR(200,180,230),0);
  caixaM(330,386,300,56,COR(109,40,217),COR(250,204,21));
  textoM("CONECTAR (A)",480,422,26,COR(255,255,255),0);
  textoM("B volta",480,478,18,COR(200,180,230),0);}
 else if(pvpEtapa==3){
  int pulso=(frame/18)%3;char buf[128];
  snprintf(buf,sizeof(buf),"%s%s",pvpStatus,
           pulso==0?"":pulso==1?".":"..");
  textoM(buf,480,252,32,COR(255,255,255),0);
  if(pvpOnline&&pvpHost&&pvpIpHost[0]){
   textoM("SEU IP:",480,306,20,COR(216,180,254),0);
   textoM(pvpIpHost,480,356,46,COR(250,204,21),0);
   textoM("porta 7777",480,390,20,COR(216,180,254),0);}
  textoM(pvpDetalhe,480,430,17,COR(200,180,230),0);
  if(pvpOnline&&pvpHost)
   textoM("Pela internet: liberar a porta 7777 no roteador",
          480,454,15,COR(200,180,230),0);
  textoM("B cancela",480,490,20,COR(248,113,113),0);}
 else{ /* erro */
  textoM(pvpStatus,480,262,36,COR(248,113,113),0);
  textoM(pvpDetalhe,480,318,19,COR(255,255,255),0);
  caixaM(350,368,260,56,CORA(20,10,38,220),COR(139,92,246));
  textoM("VOLTAR (B)",480,404,26,COR(255,255,255),0);}
 textoM("versao 0.3.13",480,524,17,COR(150,130,185),0);}

/* Tela de baixo: movimentos/comandos do personagem ESCOLHIDO
 * (Darkness os dele, Batuta os dele, Nuscas, Piu, Mushi, Alex), mais os
 * controles fisicos no layout do Mobile (direcional + botoes). */
static void desenharBaixo(void){
 C2D_SceneBegin(botTarget);
 C2D_DrawRectSolid(0,0,0,BOT_W,BOT_H,COR(5,3,10));
 int idxLocal=(modo==MODO_PVP&&!pvpHost)?1:0;
 int quem=tela==TELA_LUTA?lut[idxLocal].quem:selJogador;
 int skin=tela==TELA_LUTA?lut[idxLocal].skin:skinJogador;
 const Ficha*f=&FICHAS[quem];
 /* retrato + nome do escolhido */
 C2D_DrawRectSolid(8,8,0.5f,54,54,COR(24,10,46));
 C2D_DrawRectSolid(8,8,0.55f,54,2,COR(139,92,246));
 if(sheets[quem]){C2D_Image img=imgLut(quem,skin,POSE_IDLE);
  Tex3DS_SubTexture sub=*img.subtex;
  sub.bottom=img.subtex->top+(img.subtex->bottom-img.subtex->top)*0.36f;
  sub.height=(u16)(img.subtex->height*0.36f);img.subtex=&sub;
  if(quem==0&&skin==0) /* nasce p/ esquerda: espelha p/ frente */
   C2D_DrawImageAt(img,60,10,0.6f,NULL,-50.0f/sub.width,50.0f/sub.height);
  else C2D_DrawImageAt(img,10,10,0.6f,NULL,50.0f/sub.width,50.0f/sub.height);}
 texto(70,10,0.58f,COR(255,255,255),f->completo);
 char buf[96];snprintf(buf,sizeof(buf),"%s - %s",f->apelido,f->titulo);
 texto(70,30,0.42f,COR(216,180,254),buf);
 snprintf(buf,sizeof(buf),"Skin: %s",f->skins[skin]);
 texto(70,46,0.42f,COR(250,204,21),buf);
 /* golpes dele */
 const char*esp[N_LUTADORES]={"X  TREVA: orbe das trevas (30)",
  "X  FORCA: onda de forca (30)",
  "X  ERRO: janela de erro do PC (30)",
  "X  SOM: nota musical (30)",
  "X  RAIO: raio cibernetico (30)",
  "X  DASH PUNCH: avanca socando"};
 const char*unico[N_LUTADORES]={"Cima+X  Teleporte das Trevas (20)",
  "Cima+X  Agarrao / Ombrada",
  "Cima+X  Lag: oponente lento (25)",
  "Cima+X  Danca musical: +energia/vida",
  "Cima+X  Escudo/Overclock (25)",
  "Cima+X  Cabecada / Upper"};
 const char*frente[N_LUTADORES]={"Frente+X  Garra das Trevas (20)",
  "Frente+X  Cabecada empurrao (20)",
  "Frente+X  Teclado Voador +lag (20)",
  "Frente+X  Pandeiro Giratorio (20)",
  "Frente+X  Punho Voltaico (20)",
  "Frente+X  Soco Avancando (20)"};
 const char*tras[N_LUTADORES]={"Tras+X  Passo Sombrio invuln. (20)",
  "Tras+X  Rugido de Guarda (20)",
  "Tras+X  Backup +18 energia (20)",
  "Tras+X  Trompete de Recuo (20)",
  "Tras+X  Campo Magnetico escudo (20)",
  "Tras+X  Guarda Recuada (20)"};
 const char*extra[N_LUTADORES]={"Aura roxa com 50+ de energia",
  "Tank: vida 130, golpes fortes, lento",
  "Serio de computador; lerdo (Samambaia)",
  "Comico musical: instrumento so no golpe",
  "Meio tank cibernetico: braco de metal",
  "Impulsivo: soco rapido/forte, chute fraco"};
 texto(10,66,0.46f,COR(250,204,21),"MOVIMENTOS DELE:");
 texto(10,81,0.46f,COR(255,255,255),"A  Soco      B  Chute");
 texto(10,96,0.46f,COR(255,255,255),esp[quem]);
 texto(10,111,0.46f,COR(216,180,254),unico[quem]);
 texto(10,126,0.46f,COR(216,180,254),frente[quem]);
 texto(10,141,0.46f,COR(216,180,254),tras[quem]);
 texto(10,156,0.46f,COR(255,255,255),"Baixo+X  Golpe forte (50)");
 texto(10,171,0.46f,COR(255,255,255),"Y  Taunt (so provoca, +energia)");
 texto(10,186,0.42f,COR(200,180,230),extra[quem]);
 /* tempos dele em frames: startup/ativo/recovery */
 snprintf(buf,sizeof(buf),"Tempos: soco %d/%d/%d chute %d/%d/%d esp %d/%d/%d",
  FRAMES[quem][MOV_SOCO].startup,FRAMES[quem][MOV_SOCO].active,
  FRAMES[quem][MOV_SOCO].recovery,FRAMES[quem][MOV_CHUTE].startup,
  FRAMES[quem][MOV_CHUTE].active,FRAMES[quem][MOV_CHUTE].recovery,
  FRAMES[quem][MOV_ESPECIAL].startup,FRAMES[quem][MOV_ESPECIAL].active,
  FRAMES[quem][MOV_ESPECIAL].recovery);
 texto(10,201,0.42f,COR(74,222,128),buf);
 texto(10,216,0.42f,COR(200,180,230),
  "Frente frente corre, tras tras dash");
 if(tela==TELA_LUTA&&modo==MODO_TREINO&&optHitbox)
  textoCentro(160,230,0.42f,COR(74,222,128),
   "Hitbox: verde corpo, vermelho ataque");
 else if(modo==MODO_PVP&&(tela==TELA_LUTA||tela==TELA_SELECAO)){
  char buf2[64];snprintf(buf2,sizeof(buf2),
   "2 JOGADORES %s - voce e o PLAYER %d",
   pvpOnline?"ONLINE":"LOCAL",pvpHost?1:2);
  textoCentro(160,230,0.42f,COR(150,130,185),buf2);}
 else textoCentro(160,230,0.42f,COR(150,130,185),"By DarknessMetal7");}

int main(void){
 gfxInitDefault();C3D_Init(C3D_DEFAULT_CMDBUF_SIZE);
 C2D_Init(C2D_DEFAULT_MAX_OBJECTS);C2D_Prepare();
 topTarget=C2D_CreateScreenTarget(GFX_TOP,GFX_LEFT);
 botTarget=C2D_CreateScreenTarget(GFX_BOTTOM,GFX_LEFT);
 textBuf=C2D_TextBufNew(4096);
 sheets[0]=C2D_SpriteSheetLoadFromMem(darkness_t3x,darkness_t3x_size);
 sheets[1]=C2D_SpriteSheetLoadFromMem(batuta_t3x,batuta_t3x_size);
 sheets[2]=C2D_SpriteSheetLoadFromMem(nuscas_t3x,nuscas_t3x_size);
 sheets[3]=C2D_SpriteSheetLoadFromMem(piu_t3x,piu_t3x_size);
 sheets[4]=C2D_SpriteSheetLoadFromMem(mushi_t3x,mushi_t3x_size);
 sheets[5]=C2D_SpriteSheetLoadFromMem(alex_t3x,alex_t3x_size);
 fundos=C2D_SpriteSheetLoadFromMem(fundos_t3x,fundos_t3x_size);
 srand((unsigned)svcGetSystemTick());
 int sair=0;
 while(aptMainLoop()&&!sair){
  hidScanInput();u32 down=hidKeysDown(),held=hidKeysHeld();frame++;
  /* analogico (Circle Pad) = D-pad */
  circlePosition cp;hidCircleRead(&cp);static u32 analogPrev=0;u32 analog=0;
  if(cp.dx>45)analog|=KEY_RIGHT;if(cp.dx<-45)analog|=KEY_LEFT;
  if(cp.dy>45)analog|=KEY_UP;if(cp.dy<-45)analog|=KEY_DOWN;
  down|=analog&~analogPrev;held|=analog;analogPrev=analog;
  if(tela==TELA_TITULO){if(down&(KEY_A|KEY_START))tela=TELA_MENU;}
  else if(tela==TELA_MENU){
   if(down&KEY_UP)menuSel=(menuSel+5)%6;
   if(down&KEY_DOWN)menuSel=(menuSel+1)%6;
   if(down&KEY_A){
    if(menuSel==2){pvpEtapa=0;pvpSel=0;tela=TELA_PVP;}
    else if(menuSel<4){modo=menuSel==3?MODO_TREINO:menuSel;
      if(modo==MODO_ARCADE)prepararArcade();
      if(selCpu==selJogador)selCpu=(selJogador+1)%N_LUTADORES;
      tela=TELA_SELECAO;}
     else{optVeioDaPausa=0;tela=menuSel==4?TELA_OPCOES:TELA_CREDITOS;}}
   if(down&KEY_B)sair=1;}
  else if(tela==TELA_PVP)atualizarPvp(down,held);
  else if(tela==TELA_SELECAO&&modo==MODO_PVP)
   atualizarSelecaoPvp(down);
  else if(tela==TELA_SELECAO){
   if(roleta>0){roleta--;if(frame%3==0)selJogador=rand()%N_LUTADORES;
    if(roleta==0){prepararArcade();
     if(selCpu==selJogador)selCpu=(selJogador+1)%N_LUTADORES;}}
   else{
    if(down&KEY_RIGHT)selJogador=(selJogador+1)%N_LUTADORES;
    if(down&KEY_LEFT)selJogador=(selJogador+N_LUTADORES-1)%N_LUTADORES;
    if(down&KEY_UP)roleta=60; /* ? central: aleatorio */
    if(down&KEY_L)skinJogador=(skinJogador+4)%5;
    if(down&KEY_R)skinJogador=(skinJogador+1)%5;
    if(down&KEY_X&&(modo!=MODO_ARCADE)){
     do{selCpu=(selCpu+1)%N_LUTADORES;}while(selCpu==selJogador);
     skinCpu=rand()%5;}
    if(down&KEY_A){if(modo==MODO_ARCADE)prepararArcade();iniciarLuta();}
    if(down&KEY_B)tela=TELA_MENU;}}
  else if(tela==TELA_OPCOES){
   if(down&KEY_UP)optSel=(optSel+5)%6;
   if(down&KEY_DOWN)optSel=(optSel+1)%6;
   int d=(down&KEY_RIGHT)?1:(down&KEY_LEFT)?-1:0;
   if(d&&optSel==0){optTempo+=d*30;if(optTempo<30)optTempo=99;
    if(optTempo>99)optTempo=30;}
   if(d&&optSel==1)optDificuldade=(optDificuldade+3+d)%3;
   if(d&&optSel==2)optSom=!optSom;
   if(d&&optSel==3)optMusica=!optMusica;
   if(d&&optSel==4)optCenario=(optCenario+4+d)%4;
   if(d&&optSel==5)optHitbox=!optHitbox;
   if(down&KEY_B){ /* veio da pausa: volta pra luta pausada */
    if(optVeioDaPausa){optVeioDaPausa=0;tela=TELA_LUTA;pausado=1;}
    else tela=TELA_MENU;}}
  else if(tela==TELA_CREDITOS){if(down&(KEY_B|KEY_A))tela=TELA_MENU;}
  else if(modo==MODO_PVP&&!pvpHost)atualizarLutaConvidado(down,held);
  else atualizarLuta(down,held);
  C3D_FrameBegin(C3D_FRAME_SYNCDRAW);
  if(tela==TELA_TITULO)desenharTituloTopo();
  else if(tela==TELA_MENU)desenharMenuTopo();
  else if(tela==TELA_SELECAO)desenharSelecaoTopo();
  else if(tela==TELA_OPCOES)desenharOpcoesTopo();
  else if(tela==TELA_CREDITOS)desenharCreditosTopo();
  else if(tela==TELA_PVP)desenharPvpTopo();
  else desenharLutaTopo();
  desenharBaixo();
  C3D_FrameEnd(0);}
 pvpFecharTransporte(); /* fecha UDS/SOC se sair no meio do PvP */
 for(int i=0;i<N_LUTADORES;i++)if(sheets[i])C2D_SpriteSheetFree(sheets[i]);
 if(fundos)C2D_SpriteSheetFree(fundos);
 C2D_TextBufDelete(textBuf);C2D_Fini();C3D_Fini();gfxExit();return 0;}
