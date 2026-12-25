#!/usr/bin/env python3
"""0.157.0: 5 novos lutadores jogaveis (IDs 7-11 no fim,
Sombra segue 6) + Piu=Victor Saga na ficha + atlas sob
demanda (so o conjunto da tela/luta residente). Sprites
provisorios derivados, aguardando folha A-E do Guigo."""
import pathlib

BASE = pathlib.Path(__file__).resolve().parent.parent
P = BASE / "source/main.c"
s = P.read_text()


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:90])
    s = s.replace(old, new)


# ---------- versao + atlas novos ----------
rep('#include "sombra_t3x.h" /* 0.150.0 Sombra letra D */',
    '#include "sombra_t3x.h" /* 0.150.0 Sombra letra D */\n'
    '#include "joao_t3x.h" /* 0.157.0 provisorio, folha A-E pendente */\n'
    '#include "jonathan_t3x.h"\n#include "rafael_t3x.h"\n'
    '#include "gil_t3x.h"\n#include "pv_t3x.h"')
rep('#define VERSAO_JOGO "0.156.3"', '#define VERSAO_JOGO "0.157.0"')

# ---------- constantes/IDs ----------
rep('''#define N_LUTADORES 6 /* estilos copiaveis (com sprite) */
#define IDX_DARKNESS 0 /* penultimo do Arcade (0.40.0) */
#define IDX_ASSOMBRADO 6 /* 7o da selecao: sombra, sem sprite */
#define N_SELECAO 7''',
    '''/* 0.157.0 elenco 11 + Sombra: IDs antigos intactos
 * (0-5 turma, 6 Sombra chefao/desbloqueavel) e os 5
 * novos NO FIM (7 Joao Sequela, 8 Jonathan, 9 Rafael,
 * 10 Gil, 11 PV) -- save/replay antigos abrem iguais.
 * Arrays por quem tem 12 posicoes (6 = ficha do Sombra
 * ou dummy); estilos copiaveis sao 11 (sem o 6). */
#define N_LUTADORES 12 /* IDs 0..11 (inclui Sombra) */
#define N_ESTILOS 11 /* jogaveis/copiaveis (sem Sombra) */
#define IDX_DARKNESS 0 /* penultimo do Arcade (0.40.0) */
#define IDX_ASSOMBRADO 6 /* sombra, sem estilo proprio */
#define N_SELECAO 12
static const int ESTILOS[N_ESTILOS]={0,1,2,3,4,5,7,8,9,10,11};
static int ehEstilo(int q){return q>=0&&q<N_LUTADORES&&
 q!=IDX_ASSOMBRADO;}
static int estiloAleatorio(void){
 return ESTILOS[rand()%N_ESTILOS];}
static int proximoEstilo(int q){
 for(int i=0;i<N_ESTILOS;i++)if(ESTILOS[i]==q)
  return ESTILOS[(i+1)%N_ESTILOS];return 0;}
/* retratos.t3s: 6 antigos na ordem de sempre + 5 novos */
static int retratoIdx(int q){return q<6?q:q-1;}
/* grade da selecao: 11 jogaveis e o Sombra por ultimo
 * (o ID dele continua 6; so a posicao na grade muda) */
static const int ORDEM_SELECAO[N_SELECAO]={
 0,1,2,3,4,5,7,8,9,10,11,6};
static int passoSelecao(int atual,int dir){
 for(int i=0;i<N_SELECAO;i++)if(ORDEM_SELECAO[i]==atual)
  return ORDEM_SELECAO[(i+dir+N_SELECAO)%N_SELECAO];
 return 0;}''')

# ---------- Piu = Victor Saga (ficha, folha C intacta) ----------
rep('{"PIU","Atrapalhado do Rap","Poi Pangua","PIU POI PANGUA"',
    '{"PIU","Atrapalhado do Rap","Poi Pangua (Victor Saga)",'
    '"PIU POI PANGUA (VICTOR SAGA)"')

# ---------- fichas novas ----------
rep(''' {"SOMBRA","Copia o Estilo de Todos","O Chefão","SOMBRA, O CHEFÃO",105,3.6f,13.5f,1.02f,6,9,13,6.5f,COR_CONST(235,60,60),
  "Olhos Vermelhos"},
};''',
    ''' {"SOMBRA","Copia o Estilo de Todos","O Chefão","SOMBRA, O CHEFÃO",105,3.6f,13.5f,1.02f,6,9,13,6.5f,COR_CONST(235,60,60),
  "Olhos Vermelhos"},
 /* 0.157.0 novos (provisorios: sprite derivado, folha
  * A-E pendente; mesma altura/escala 1.02 de todos,
  * Jonathan gordinho e Rafael magrao so na largura do
  * sprite; ninguem musculoso; uma skin) */
 {"JOÃO","Zoner Técnico","Sequela","JOÃO SEQUELA",100,3.5f,13.2f,1.02f,5,7,10,4.2f,COR_CONST(125,160,200),
  "Provisório"},
 {"JONATHAN","Tanque Trabalhador","Coutinho","JONATHAN COUTINHO",135,2.6f,11.0f,1.02f,8,11,16,4.4f,COR_CONST(255,140,50),
  "Provisório"},
 {"RAFAEL","Magrão Chato","Nazario","RAFAEL NAZARIO",95,3.8f,14.2f,1.02f,5,8,10,0.0f,COR_CONST(250,220,60),
  "Provisório"},
 {"GIL","All-Rounder","Marvila Junior","GIL MARVILA JUNIOR",105,3.7f,13.8f,1.02f,6,8,12,0.0f,COR_CONST(60,220,200),
  "Provisório"},
 {"PV","Rushdown Veloz","Paulo Vitor","PAULO VITOR (PV)",92,4.6f,15.0f,1.02f,5,7,11,0.0f,COR_CONST(240,80,180),
  "Provisório"},
};''')

rep('''static const char*SUPER_NOME[N_LUTADORES]={
 "GARRAS DO ECLIPSE","ONDA SÍSMICA GIGANTE",
 "GIRO SAMAMBAIA TOTAL","BEAT FINAL DA TURMA",
 "JUDÔ QUE JOGA LONGE","CORTE PELAS COSTAS"};
static const int SUPER_DANO[N_LUTADORES]={24,24,22,23,25,23};''',
    '''static const char*SUPER_NOME[N_LUTADORES]={
 "GARRAS DO ECLIPSE","ONDA SÍSMICA GIGANTE",
 "GIRO SAMAMBAIA TOTAL","BEAT FINAL DA TURMA",
 "JUDÔ QUE JOGA LONGE","CORTE PELAS COSTAS",
 "—","FORMATAÇÃO GERAL","TURNO COMPLETO",
 "NÃO PARA DE FALAR","MARVILA TOTAL","PV NO TALO"};
static const int SUPER_DANO[N_LUTADORES]=
 {24,24,22,23,25,23,23,23,25,22,23,22};''')

rep(''' /* ALEX impulsivo boxeador: quica na guarda, bem inclinado */
 {6.0f,1.15f,21,11,1.10f,1.02f,1.10f,1.10f,1.45f,2,3,5},
};''',
    ''' /* ALEX impulsivo boxeador: quica na guarda, bem inclinado */
 {6.0f,1.15f,21,11,1.10f,1.02f,1.10f,1.10f,1.45f,2,3,5},
 {2.6f,0.70f,13,6,0.80f,0.90f,0.70f,1.05f,0.85f,2,4,7}, /* dummy Sombra */
 /* JOAO seco/tecnico: contido, inclina pouco */
 {2.2f,0.65f,12,5,0.85f,0.85f,0.70f,0.95f,0.80f,2,4,8},
 /* JONATHAN gordinho pesado: passo forte, poeirao */
 {5.2f,0.52f,18,8,1.35f,0.60f,1.55f,0.72f,0.65f,3,5,9},
 /* RAFAEL magrao chato: gesticula, quica falando */
 {4.2f,1.00f,16,8,1.05f,1.10f,0.80f,1.12f,1.25f,2,3,6},
 /* GIL all-rounder de ritmo: equilibrado */
 {3.4f,0.82f,15,7,0.95f,0.90f,0.90f,1.02f,1.00f,2,4,7},
 /* PV rushdown: rapido, inclinado, quica */
 {6.4f,1.22f,22,11,1.12f,1.05f,1.05f,1.14f,1.50f,2,3,5},
};''')

rep('''static const float ESTILO_HOLD_MUL[N_LUTADORES]={
 1.00f,1.25f,0.90f,0.75f,1.15f,0.80f};
static const float ESTILO_FATOR_ADD[N_LUTADORES]={
 0.00f,-0.08f,0.04f,0.08f,-0.04f,0.06f};''',
    '''static const float ESTILO_HOLD_MUL[N_LUTADORES]={
 1.00f,1.25f,0.90f,0.75f,1.15f,0.80f,
 1.00f,1.05f,1.28f,0.85f,0.95f,0.78f};
static const float ESTILO_FATOR_ADD[N_LUTADORES]={
 0.00f,-0.08f,0.04f,0.08f,-0.04f,0.06f,
 0.00f,-0.02f,-0.09f,0.05f,0.01f,0.07f};''')

# ---------- frame data / mecanicas ----------
rep(''' /* ALEX rapido: soco/dash rapidissimos, sumico nas costas */
 {{3,3,8,13,8,5},{7,3,13,15,10,9},{7,6,12,16,10,12},
  {6,5,11,17,0,14},{8,5,11,15,9,10},{3,1,9,0,0,0}},
};''',
    ''' /* ALEX rapido: soco/dash rapidissimos, sumico nas costas */
 {{3,3,8,13,8,5},{7,3,13,15,10,9},{7,6,12,16,10,12},
  {6,5,11,17,0,14},{8,5,11,15,9,10},{3,1,9,0,0,0}},
 {{4,3,8,14,9,6},{7,4,13,17,11,11},{10,3,16,16,11,9},
  {6,1,10,0,0,0},{4,5,7,13,8,9},{3,1,12,0,0,0}}, /* dummy */
 /* JOAO zoner: projetil lento, avanco empurra, contra */
 {{4,3,9,13,8,5},{8,3,14,15,9,10},{12,1,20,16,11,9},
  {7,4,14,14,0,12},{6,5,13,15,10,16},{4,1,12,0,0,0}},
 /* JONATHAN grappler: lento, pesado, agarrao */
 {{6,4,13,17,11,10},{10,4,18,19,13,15},{12,1,22,18,12,14},
  {8,6,18,20,0,18},{8,5,14,17,11,20},{5,4,11,13,9,14}},
 /* RAFAEL keepaway: cutuca longe, chute recupera mal */
 {{3,3,8,12,8,7},{7,3,16,15,9,12},{5,6,12,13,9,8},
  {5,1,12,0,0,0},{8,3,17,16,10,13},{3,1,10,0,0,0}},
 /* GIL all-rounder: tempos medios em tudo */
 {{4,3,8,14,9,6},{7,4,12,16,10,10},{6,5,11,14,9,9},
  {5,4,14,15,9,8},{7,4,13,14,9,10},{4,1,11,0,0,0}},
 /* PV rushdown: tudo rapido e curto */
 {{3,3,7,12,8,4},{6,3,11,14,9,8},{5,5,10,13,8,7},
  {6,4,13,15,9,9},{5,5,10,14,9,10},{3,1,9,0,0,0}},
};''')

rep(''' {9,9,10,2,3,4,0.36f},  /* ALEX rapido, some facil */
};''',
    ''' {9,9,10,2,3,4,0.36f},  /* ALEX rapido, some facil */
 {11,10,8,3,3,4,0.32f}, /* dummy Sombra */
 {11,10,8,3,3,5,0.32f}, /* JOAO seco */
 {13,12,7,4,6,8,0.26f}, /* JONATHAN pesado */
 {10,10,9,3,4,4,0.34f}, /* RAFAEL magrao */
 {10,10,9,3,3,4,0.33f}, /* GIL ritmo */
 {9,9,10,2,3,3,0.37f},  /* PV acelerado */
};''')

rep('static int arcadeIdx=0,arcadeOrdem[6],arcadeTotal=5;',
    'static int arcadeIdx=0,arcadeOrdem[12],arcadeTotal=5;')

# ---------- desafios 60 bits ----------
rep('static const char*ESP_CURTO[N_LUTADORES]={\n'
    ' "TREVA","SÍSMICO","GIRO","BEAT","TREMOR","SOCÃO"};\n'
    'static const char*FRENTE_CURTO[N_LUTADORES]={\n'
    ' "GARRA","PRENSA","GIRATÓRIO","PANDEIRO","AGARRÃO",\n'
    ' "SUMIÇO"};',
    'static const char*ESP_CURTO[N_LUTADORES]={\n'
    ' "TREVA","SÍSMICO","GIRO","BEAT","TREMOR","SOCÃO",\n'
    ' "—","DIAGNÓSTICO","PISADA","CUTUCADA","PASSO","ACELERADO"};\n'
    'static const char*FRENTE_CURTO[N_LUTADORES]={\n'
    ' "GARRA","PRENSA","GIRATÓRIO","PANDEIRO","AGARRÃO",\n'
    ' "SUMIÇO","—","UPGRADE","OMBRO","COMPASSO","VIRADA","MARCHA"};')
rep('static unsigned long long desafiosFeitos=0; /* 35 bits */',
    'static unsigned long long desafiosFeitos=0; /* 60 bits: 12x5 */')
rep('for(int i=0;i<35;i++)', 'for(int i=0;i<60;i++)')
rep('if(v>=1ULL<<35)return 0; /* bit fora dos 35 = lixo */',
    'if(v>=1ULL<<60)return 0; /* bit fora dos 60 = lixo; '
    'arquivo antigo (35 bits) segue valido */')
rep('"feitos %d/35 · START troca · SELECT reposiciona"',
    '"feitos %d/60 · START troca · SELECT reposiciona"')
rep('"Desafio %d/5 %s · feitos %d/35"',
    '"Desafio %d/5 %s · feitos %d/60"')

# ---------- sobrevivencia: ciclo de 12 ----------
rep('static int sobrevivenciaOrdem[5]={1,2,3,4,5};',
    'static int sobrevivenciaOrdem[10]={1,2,3,4,5,7,8,9,10,11};')
rep(''' int k=0;
 for(int i=1;i<N_LUTADORES;i++)
  if(i!=selJogador)sobrevivenciaOrdem[k++]=i;
 if(k<5)sobrevivenciaOrdem[k++]=selJogador; /* espelho */''',
    ''' int k=0;
 for(int i=0;i<N_ESTILOS;i++){int q=ESTILOS[i];
  if(q!=IDX_DARKNESS&&q!=selJogador)
   sobrevivenciaOrdem[k++]=q;}
 if(k<10)sobrevivenciaOrdem[k++]=selJogador; /* espelho */''')
rep(''' int pos=(ondaAtual-1)%7;
 if(pos<5)return sobrevivenciaOrdem[pos];
 return pos==5?IDX_DARKNESS:IDX_ASSOMBRADO;}''',
    ''' int pos=(ondaAtual-1)%12; /* 10 amigos+Darkness+Sombra */
 if(pos<10)return sobrevivenciaOrdem[pos];
 return pos==10?IDX_DARKNESS:IDX_ASSOMBRADO;}''')
rep('return onda<1?0:(onda-1)/7;}',
    'return onda<1?0:(onda-1)/12;}')
rep('if(onda%7==0)pct=pct*130/100;',
    'if(onda%12==0)pct=pct*130/100;')
rep('if(ondaVencida%7==0)pct+=10;',
    'if(ondaVencida%12==0)pct+=10;')
rep('return 250*onda+(onda%7==0?1000:0);}',
    'return 250*onda+(onda%12==0?1000:0);}')

P.write_text(s)
print("parte 1 ok")

# ---------- kits dos novos ----------
rep(''' else if(tipo==POSE_ESPECIAL)
  l->atkPendente=1; /* projetil so sai no fim do startup */}''',
    ''' else if(tipo==POSE_ESPECIAL&&l->quem==9){
  /* RAFAEL Cutucada Infinita: avanca cutucando longe */
  l->dirTipo=3;l->dirTotal=l->atkTotal;
  l->dirMov=l->atkStartup+l->atkActive;
  l->dirVel=l->virado*(forte?5.4f:4.6f);
  l->dirDano=(int)(FICHAS[9].dEsp*(forte?1.6f:1));
  l->dirAlcance=68;l->dirEmpurrao=6;
  if(forte){l->atkHitstun+=3;l->atkBlockstun+=2;}}
 else if(tipo==POSE_ESPECIAL&&l->quem==10){
  /* GIL Passo da Marvila: avanco de ombro equilibrado */
  l->dirTipo=3;l->dirTotal=l->atkTotal;
  l->dirMov=l->atkStartup+l->atkActive;
  l->dirVel=l->virado*(forte?6.4f:5.6f);
  l->dirDano=(int)(FICHAS[10].dEsp*(forte?1.6f:1));
  l->dirAlcance=60;l->dirEmpurrao=10;
  if(forte){l->atkHitstun+=3;l->atkBlockstun+=2;}}
 else if(tipo==POSE_ESPECIAL&&l->quem==11){
  /* PV Acelerado: dash-golpe baixo veloz */
  l->atkAltura=1;l->dirTipo=3;l->dirTotal=l->atkTotal;
  l->dirMov=l->atkStartup+l->atkActive;
  l->dirVel=l->virado*(forte?8.0f:7.0f);
  l->dirDano=(int)(FICHAS[11].dEsp*(forte?1.6f:1));
  l->dirAlcance=58;l->dirEmpurrao=8;
  if(forte){l->atkHitstun+=3;l->atkBlockstun+=2;}}
 else if(tipo==POSE_ESPECIAL)
  l->atkPendente=1; /* projetil: Joao Diagnostico Seco
   * (lento) e Jonathan Pisada de Pai (onda baixa) */}''')
rep('proj[idx].y=(l->quem==4?16:52)+l->y;\n'
    ' proj[idx].altura=l->quem==4?1:0;',
    'proj[idx].y=((l->quem==4||l->quem==8)?16:52)+l->y;\n'
    ' proj[idx].altura=(l->quem==4||l->quem==8)?1:0;')

rep(''' else if(l->quem==1) /* agarrao potente com armadura curta */
  {l->armaduraTimer=l->atkStartup+l->atkActive;l->atkPendente=1;}
 else l->atkPendente=1;}''',
    ''' else if(l->quem==1) /* agarrao potente com armadura curta */
  {l->armaduraTimer=l->atkStartup+l->atkActive;l->atkPendente=1;}
 else if(l->quem==8) /* JONATHAN Abraco de Obra: agarrao
   * de comando com armadura curta, arremessa */
  {l->armaduraTimer=l->atkStartup+l->atkActive;l->atkPendente=1;}
 else if(l->quem==10){ /* GIL Subida Limpa: anti-aereo
   * vertical curto (salta golpeando pra cima) */
  l->dirTipo=3;l->dirTotal=l->atkTotal;l->dirMov=6;
  l->dirVel=l->virado*2.2f;l->dirDano=13;l->dirAlcance=62;
  l->dirEmpurrao=10;l->atkAltura=2;
  if(l->y==0){l->vy=9.5f;l->vx=0;}}
 else if(l->quem==11){ /* PV Corte de PV: salto curto
   * com chute descendente */
  l->pose=POSE_CHUTE;l->atkTipo=POSE_CHUTE;
  l->dirTipo=3;l->dirTotal=l->atkTotal;l->dirMov=8;
  l->dirVel=l->virado*5.2f;l->dirDano=12;l->dirAlcance=60;
  l->dirEmpurrao=10;if(l->y==0){l->vy=8.5f;l->vx=0;}}
 else l->atkPendente=1;}''')

rep(''' else if(l->quem==1||l->quem==2||l->quem==4){
  /* agarrao indefensavel (altura 3) nos frames ativos:''',
    ''' else if(l->quem==7){ /* JOAO Sem Mimimi Tecnico:
   * postura seca que segura um golpe e empurra */
  l->escudoTimer=64;l->pose=POSE_TAUNT;l->atkPendente=0;
  soltarFaiscas(l->x,CHAO_Y-80,COR(125,160,200));}
 else if(l->quem==9){ /* RAFAEL Fala Mais: provoca
   * falando sem parar, +energia (sem cura) */
  l->energia+=26;if(l->energia>100)l->energia=100;
  l->pose=POSE_TAUNT;l->atkPendente=0;}
 else if(l->quem==1||l->quem==2||l->quem==4||l->quem==8){
  /* agarrao indefensavel (altura 3) nos frames ativos:''')
rep('int dano=l->quem==1?17:l->quem==2?13:20; /* 0.49.0 */',
    'int dano=l->quem==1?17:l->quem==2?13:l->quem==8?18:20;')
rep('float emp=l->quem==1?18:l->quem==2?12:14;',
    'float emp=l->quem==1?18:l->quem==2?12:l->quem==8?16:14;')
rep('o->vy=l->quem==4?10.5f:l->quem==2?9.0f:8.0f;',
    'o->vy=l->quem==4?10.5f:l->quem==2?9.0f:'
    'l->quem==8?8.5f:8.0f;')

rep('''  else{ /* ALEX Sumico pras Costas: some invuln. e
    reaparece atras do rival atacando (dirTipo 4) */''',
    '''  else if(l->quem==7){ /* JOAO Upgrade Forcado:
    avanco curto com ferramenta, empurra pro canto */
   l->pose=POSE_ESPECIAL;l->dirTotal=l->atkTotal;l->dirMov=8;
   l->dirVel=l->virado*5.0f;l->dirDano=12;l->dirAlcance=58;
   l->dirEmpurrao=20;}
  else if(l->quem==8){ /* JONATHAN Ombro Sem Mimimi:
    ombrada com armadura de um golpe */
   l->pose=POSE_ESPECIAL;l->dirTotal=l->atkTotal;l->dirMov=9;
   l->dirVel=l->virado*4.2f;l->dirDano=16;l->dirAlcance=58;
   l->dirEmpurrao=22;l->armaduraTimer=l->atkStartup+l->atkActive;}
  else if(l->quem==9){ /* RAFAEL Perna de Compasso:
    chute alto de longo alcance, recupera mal se errar */
   l->pose=POSE_CHUTE;l->atkTipo=POSE_CHUTE;l->atkAltura=2;
   l->dirTotal=l->atkTotal;l->dirMov=6;
   l->dirVel=l->virado*3.4f;l->dirDano=11;l->dirAlcance=72;
   l->dirEmpurrao=12;}
  else if(l->quem==10){ /* GIL Virada de Ritmo: troca
    de lado curta, vulneravel no fim */
   l->pose=POSE_ESPECIAL;l->dirTipo=4;l->dirTotal=l->atkTotal;
   l->dirMov=0;l->dirVel=0;l->dirDano=10;l->dirAlcance=58;
   l->dirEmpurrao=10;l->invuln=l->atkStartup;}
  else if(l->quem==11){ /* PV Troca de Marcha: segundo
    avanco rapido */
   l->pose=POSE_ESPECIAL;l->dirTotal=l->atkTotal;l->dirMov=8;
   l->dirVel=l->virado*7.4f;l->dirDano=11;l->dirAlcance=60;
   l->dirEmpurrao=10;}
  else{ /* ALEX Sumico pras Costas: some invuln. e
    reaparece atras do rival atacando (dirTipo 4) */''')

rep('''  else{ /* ALEX Sumir Recuando: some pra tras invuln. */''',
    '''  else if(l->quem==7){ /* JOAO recuo seco com postura */
   l->pose=POSE_TAUNT;l->dirTotal=l->atkTotal;l->dirMov=7;
   l->dirVel=-l->virado*3.8f;l->dirDano=0;l->dirAlcance=62;
   l->dirEmpurrao=14;l->escudoTimer=60;}
  else if(l->quem==8){ /* JONATHAN recuo firme: postura
    pesada empurra quem encostar */
   l->pose=POSE_TAUNT;l->dirTotal=l->atkTotal;l->dirMov=7;
   l->dirVel=-l->virado*3.2f;l->dirDano=0;l->dirAlcance=64;
   l->dirEmpurrao=18;l->escudoTimer=66;}
  else if(l->quem==9){ /* RAFAEL Fala Mais: esquiva
    curta pra tras provocando (+energia, sem farm) */
   l->pose=POSE_ESPECIAL;l->dirTotal=l->atkTotal;l->dirMov=8;
   l->dirVel=-l->virado*5.8f;l->dirDano=0;l->dirAlcance=0;
   l->dirEmpurrao=0;l->invuln=13;
   l->energia+=8;if(l->energia>100)l->energia=100;}
  else if(l->quem==10){ /* GIL recuo de ritmo invuln. */
   l->pose=POSE_ESPECIAL;l->dirTotal=l->atkTotal;l->dirMov=8;
   l->dirVel=-l->virado*5.4f;l->dirDano=0;l->dirAlcance=0;
   l->dirEmpurrao=0;l->invuln=12;}
  else if(l->quem==11){ /* PV recuo acelerado invuln. */
   l->pose=POSE_AGACHAR;l->dirTotal=l->atkTotal;l->dirMov=7;
   l->dirVel=-l->virado*6.4f;l->dirDano=0;l->dirAlcance=0;
   l->dirEmpurrao=0;l->invuln=12;}
  else{ /* ALEX Sumir Recuando: some pra tras invuln. */''')

# ---------- tontura ----------
rep('static const int TONTURA_LIMIAR[6]={100,118,100,85,105,95};',
    'static const int TONTURA_LIMIAR[N_LUTADORES]=\n'
    ' {100,118,100,85,105,95,105,95,120,88,100,85};')

# ---------- sombra copia estilos novos / sorteios ----------
rep('l->quem=rand()%N_LUTADORES;l->skin=0;',
    'l->quem=estiloAleatorio();l->skin=0;')
rep('l->quem=(l->quem+1)%N_LUTADORES;l->skin=0;',
    'l->quem=proximoEstilo(l->quem);l->skin=0;')
rep('int novo;do{novo=rand()%N_LUTADORES;}while(novo==l->quem);',
    'int novo;do{novo=estiloAleatorio();}while(novo==l->quem);')
rep('do{q=rand()%(semAssombrado?N_LUTADORES:N_SELECAO);',
    'do{q=semAssombrado?estiloAleatorio():rand()%N_SELECAO;')
rep(''' for(int i=0;i<n;i++){int q,repete;
  do{q=1+rand()%(N_LUTADORES-1);repete=0;''',
    ''' for(int i=0;i<n;i++){int q,repete;
  do{q=estiloAleatorio();repete=q==IDX_DARKNESS;''')
rep(''' int k=0;
 for(int i=1;i<N_LUTADORES;i++)
  if(i!=selJogador)arcadeOrdem[k++]=i;''',
    ''' int k=0; /* 10 amigos (sem Darkness/jogador) */
 for(int i=0;i<N_ESTILOS;i++){int q=ESTILOS[i];
  if(q!=IDX_DARKNESS&&q!=selJogador)arcadeOrdem[k++]=q;}''')
rep('if(jaNoTimeJog(selJogador))selJogador=(selJogador+1)%N_SELECAO;}',
    'while(jaNoTimeJog(selJogador))'
    'selJogador=passoSelecao(selJogador,1);}')
rep(''' static const signed char pares[8][2]={
  {0,5},{1,4},{3,2},{4,0},{2,1},{5,3},{0,6},{3,1}};''',
    ''' static const signed char pares[13][2]={
  {0,5},{7,8},{1,4},{9,10},{3,2},{11,7},{4,0},
  {8,1},{2,9},{5,3},{10,11},{0,6},{3,1}};''')
rep('selJogador=pares[attractRodada%8][0];\n'
    ' selCpu=pares[attractRodada%8][1];',
    'selJogador=pares[attractRodada%13][0];\n'
    ' selCpu=pares[attractRodada%13][1];')

# ---------- CPU kit dos novos ----------
rep(' int iaMushiEspera; /* 0.118.0 CPU Mushi: teto da decisao do kit */',
    ' int iaMushiEspera; /* 0.118.0 CPU Mushi: teto da decisao do kit */\n'
    ' int iaNovosEspera; /* 0.157.0 CPU dos 5 novos: teto do kit */')
rep('l->iaMushiEspera=0; /* 0.118.0 */',
    'l->iaMushiEspera=0; /* 0.118.0 */\n   l->iaNovosEspera=0; /* 0.157.0 */', n=3)
rep(''' /* 0.3.10 buffer de 8 frames: apertar A/B/X/Y ou cima durante''',
    ''' /* 0.157.0 CPU dos 5 novos usa o kit pelo arquétipo:
  * Joao controla de longe (Diagnostico) e empurra de
  * perto (Upgrade); Jonathan agarra/ombra de perto;
  * Rafael cutuca de media e recua falando de perto;
  * Gil mistura passo/virada/subida; PV acelera de
  * media. Uma decisao por teto, chance por dificuldade,
  * nunca sempre; treino/PvP nao sorteiam. */
 if(l->iaNovosEspera>0)l->iaNovosEspera--;
 if(l->quem>=7&&(idx==1||attractAtivo)&&
    modo!=MODO_PVP&&modo!=MODO_TREINO&&
    fase==FASE_LUTANDO&&l->iaNovosEspera==0&&
    l->hp>0&&o->hp>0&&l->y==0&&!ocupado(l)&&
    l->escudoTimer==0){
  float distN=fabsf(o->x-l->x);int leituraN=0;
  /* 1 especial 2 frente 3 tras 4 unico */
  if(l->quem==7)leituraN=distN>=130&&!proj[idx].ativo?1:
   distN<=95&&l->energia>=20?2:0;
  else if(l->quem==8)leituraN=distN<58&&o->y==0?4:
   distN<=110&&l->energia>=20?2:
   distN>=150&&!proj[idx].ativo?1:0;
  else if(l->quem==9)leituraN=distN<52&&l->energia>=20?3:
   distN<=120?1:distN<=150&&l->energia>=20?2:0;
  else if(l->quem==10)leituraN=o->y>40&&distN<=90?4:
   distN<=120?1:distN<=150&&l->energia>=20?2:0;
  else leituraN=distN>=60&&distN<=150?1:
   distN<60&&l->energia>=20?2:0;
  if(leituraN){
   static const int chNovosKit[3]={12,32,55};
   l->iaNovosEspera=270+rand()%181;
   if(rand()%100<chNovosKit[difCpu]){
    if(leituraN==1)atacar(l,POSE_ESPECIAL,0);
    else if(leituraN==2)golpeDirecional(idx,1);
    else if(leituraN==3)golpeDirecional(idx,2);
    else golpeUnico(idx);
    l->iaAcao=0;}}}
 /* 0.3.10 buffer de 8 frames: apertar A/B/X/Y ou cima durante''')

P.write_text(s)
print("parte 2 ok")

# ---------- atlas sob demanda (heap Old) ----------
rep('#define ATLAS_RETRATOS_N 6 /* um retrato por lutador */',
    '#define ATLAS_RETRATOS_N 11 /* um retrato por jogavel */\n'
    '#define ATLAS_NOVO_N 82 /* atlas unico dos novos f00-71+f159-168 */')

rep('''static C2D_Image imgLut(int quem,int frame){
 C2D_Image img;img.tex=NULL;img.subtex=NULL;
 if(quem<0)quem=0;if(quem>=N_LUTADORES)quem=N_LUTADORES-1;''',
    '''static C2D_Image imgLut(int quem,int frame){
 C2D_Image img;img.tex=NULL;img.subtex=NULL;
 if(quem<0||quem>=N_LUTADORES)quem=0;''')
rep(''' if(frame>=60){ /* desenho novo f60+ por lutador''',
    ''' if(quem>=7){ /* 0.157.0 atlas unico provisorio:
   * f00-f71 direto, f159-f168 nos indices 72-81;
   * faixa da assinatura antiga (72-158) cai no
   * ciclo f60-f71 dele, sem indice fora do limite */
  int idx=frame<=71?frame:frame>=159?72+(frame-159):
   60+(frame%12);
  if(imgAtlasOk(sheets[quem],idx,ATLAS_NOVO_N))
   return C2D_SpriteSheetGetImage(sheets[quem],idx);
  return img;}
 if(quem==IDX_ASSOMBRADO)quem=0; /* estilo nao sorteado */
 if(frame>=60){ /* desenho novo f60+ por lutador''')

# loader inserido depois de desenharFundo
rep('''static Faisca*novaParticula(float x,float y,int tipo,u32 cor){''',
    '''/* 0.157.0 ATLAS SOB DEMANDA (heap linear do Old):
 * antes os 6 lutadores + Sombra ficavam TODOS
 * residentes (~30,4MB de textura); com 11 jogaveis
 * isso estouraria. Agora so o conjunto da tela fica
 * residente: luta/selecao = o par (Sombra copia um
 * estilo por vez e troca o atlas junto), titulo/
 * splash/intro/ending = a turma antiga (+ campeao
 * novo no ending), menu = Darkness/Batuta/Alex.
 * Fundos/cenarios/retratos/Sombra seguem residentes.
 * Trocar de conjunto libera os atlas fora dele antes
 * de carregar os novos (pico = conjunto novo + base).
 * Fragmentacao do linear so o aparelho prova. */
static int atlasResidente[N_LUTADORES];
static C2D_SpriteSheet carregarAtlas(const void*dados,
 unsigned tam){
 C2D_SpriteSheet sh=C2D_SpriteSheetLoadFromMem(dados,tam);
 if(sh&&C2D_SpriteSheetCount(sh)>0)
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(sh,0).tex,
   GPU_LINEAR,GPU_LINEAR);
 return sh;}
static void liberarLutador(int quem){
 if(sheets[quem]){C2D_SpriteSheetFree(sheets[quem]);
  sheets[quem]=NULL;}
 if(sheets2[quem]){C2D_SpriteSheetFree(sheets2[quem]);
  sheets2[quem]=NULL;}
 if(sheets4[quem]){C2D_SpriteSheetFree(sheets4[quem]);
  sheets4[quem]=NULL;}
 if(sheets5[quem]){C2D_SpriteSheetFree(sheets5[quem]);
  sheets5[quem]=NULL;}
 if(quem==0){if(darkness3){C2D_SpriteSheetFree(darkness3);
   darkness3=NULL;}
  if(darkness5){C2D_SpriteSheetFree(darkness5);
   darkness5=NULL;}}
 else if(quem==1&&batuta3){C2D_SpriteSheetFree(batuta3);
  batuta3=NULL;}
 else if(quem==2&&nuscas3){C2D_SpriteSheetFree(nuscas3);
  nuscas3=NULL;}
 else if(quem==3&&piu3){C2D_SpriteSheetFree(piu3);
  piu3=NULL;}
 else if(quem==4&&mushi3){C2D_SpriteSheetFree(mushi3);
  mushi3=NULL;}
 else if(quem==5&&alex3){C2D_SpriteSheetFree(alex3);
  alex3=NULL;}
 atlasResidente[quem]=0;}
static void carregarLutador(int quem){
 if(atlasResidente[quem]||!ehEstilo(quem))return;
 atlasResidente[quem]=1;
 switch(quem){
 case 0:
  sheets[0]=carregarAtlas(darkness_t3x,darkness_t3x_size);
  sheets2[0]=carregarAtlas(darkness2_t3x,darkness2_t3x_size);
  sheets4[0]=carregarAtlas(darkness4_t3x,darkness4_t3x_size);
  darkness5=carregarAtlas(darkness5_t3x,darkness5_t3x_size);
  darkness3=carregarAtlas(darkness3_t3x,darkness3_t3x_size);
  break;
 case 1:
  sheets[1]=carregarAtlas(batuta_t3x,batuta_t3x_size);
  sheets2[1]=carregarAtlas(batuta2_t3x,batuta2_t3x_size);
  batuta3=carregarAtlas(batuta3_t3x,batuta3_t3x_size);
  break;
 case 2:
  sheets[2]=carregarAtlas(nuscas_t3x,nuscas_t3x_size);
  sheets2[2]=carregarAtlas(nuscas2_t3x,nuscas2_t3x_size);
  sheets4[2]=carregarAtlas(nuscas4_t3x,nuscas4_t3x_size);
  sheets5[2]=carregarAtlas(nuscas5_t3x,nuscas5_t3x_size);
  nuscas3=carregarAtlas(nuscas3_t3x,nuscas3_t3x_size);
  break;
 case 3:
  sheets[3]=carregarAtlas(piu_t3x,piu_t3x_size);
  sheets2[3]=carregarAtlas(piu2_t3x,piu2_t3x_size);
  sheets4[3]=carregarAtlas(piu4_t3x,piu4_t3x_size);
  sheets5[3]=carregarAtlas(piu5_t3x,piu5_t3x_size);
  piu3=carregarAtlas(piu3_t3x,piu3_t3x_size);
  break;
 case 4:
  sheets[4]=carregarAtlas(mushi_t3x,mushi_t3x_size);
  sheets2[4]=carregarAtlas(mushi2_t3x,mushi2_t3x_size);
  sheets4[4]=carregarAtlas(mushi4_t3x,mushi4_t3x_size);
  mushi3=carregarAtlas(mushi3_t3x,mushi3_t3x_size);
  break;
 case 5:
  sheets[5]=carregarAtlas(alex_t3x,alex_t3x_size);
  sheets2[5]=carregarAtlas(alex2_t3x,alex2_t3x_size);
  sheets5[5]=carregarAtlas(alex5_t3x,alex5_t3x_size);
  alex3=carregarAtlas(alex3_t3x,alex3_t3x_size);
  break;
 case 7:sheets[7]=carregarAtlas(joao_t3x,joao_t3x_size);break;
 case 8:sheets[8]=carregarAtlas(jonathan_t3x,
  jonathan_t3x_size);break;
 case 9:sheets[9]=carregarAtlas(rafael_t3x,rafael_t3x_size);break;
 case 10:sheets[10]=carregarAtlas(gil_t3x,gil_t3x_size);break;
 case 11:sheets[11]=carregarAtlas(pv_t3x,pv_t3x_size);break;
 default:break;}}
static void garantirLutadores(const int*lista,int n){
 for(int i=0;i<N_ESTILOS;i++){int q=ESTILOS[i],quer=0;
  for(int k=0;k<n;k++)if(lista[k]==q)quer=1;
  if(!quer&&atlasResidente[q])liberarLutador(q);}
 for(int k=0;k<n;k++)carregarLutador(lista[k]);}
static void atlasTurma(int extra){
 int lista[7]={0,1,2,3,4,5,extra};
 garantirLutadores(lista,ehEstilo(extra)&&extra>=7?7:6);}
static void atlasMenu(void){
 static const int lista[3]={0,1,5};
 garantirLutadores(lista,3);}
static void atlasLuta(void){
 int lista[2]={lut[0].quem,lut[1].quem};
 garantirLutadores(lista,2);}
static void atlasSelecao(void){
 int cpu=modo==MODO_PVP?selRemoto:
  ehTime()?timeCpu[0]:
  sobrevivenciaAtivo?sobrevivenciaOponente():
  modo==MODO_ARCADE?(arcadeIdx<arcadeTotal?
   arcadeOrdem[arcadeIdx]:selCpu):selCpu;
 int lista[2]={selJogador,cpu};
 garantirLutadores(lista,2);}
static Faisca*novaParticula(float x,float y,int tipo,u32 cor){''')

# frameIdleClip assinatura dos novos
rep('''static int frameIdleClip(int quem,int desloc){
 return CLIPS[CLIP_IDLE].q[clipQuadroCiclo(&CLIPS[CLIP_IDLE],''',
    '''static int frameIdleClip(int quem,int desloc){
 if(quem>=7){ /* assinatura provisoria f60-f71 */
  static const int seq[12]={60,66,61,67,62,68,
   63,69,64,70,65,71};
  return seq[((frameCena+desloc)/7)%12];}
 return CLIPS[CLIP_IDLE].q[clipQuadroCiclo(&CLIPS[CLIP_IDLE],''')

# assinatura entrada/taunt/vitoria/idle/max/tonto dos novos
rep(''' /* 0.90.0 ASSINATURA do Darkness tick a tick: a''',
    ''' /* 0.157.0 ASSINATURA dos novos: mesma caixa da base
  * (hurtbox/hitbox intactas), visual no ciclo f60-f71
  * derivado do progresso do clip base -- entrada,
  * taunt, vitoria, idle, MAX e tonto. So desenho;
  * convidado/replay derivam dos mesmos campos. */
 if(l->quem>=7&&(baseId==CLIP_ENTRADA||
    baseId==CLIP_TAUNT||baseId==CLIP_VITORIA||
    baseId==CLIP_IDLE||baseId==CLIP_MAX||
    baseId==CLIP_TONTO)){
  static ClipQuadro copiaNovo[2];
  static const int seqN[12]={60,66,61,67,62,68,
   63,69,64,70,65,71};
  int n=CLIPS[baseId].n;
  int k=n>1?baseQi*11/(n-1):0;if(k>11)k=11;
  copiaNovo[idx]=*base;
  copiaNovo[idx].frame=seqN[k];
  if(clipId)*clipId=baseId;if(qi)*qi=baseQi;
  return &copiaNovo[idx];}
 /* 0.90.0 ASSINATURA do Darkness tick a tick: a''')

# retrato HUD indice novo
rep(''' if(quem<0||quem>=N_LUTADORES||
    !imgAtlasOk(retratos,quem,ATLAS_RETRATOS_N))return;
 C2D_Image img=C2D_SpriteSheetGetImage(retratos,quem);''',
    ''' if(!ehEstilo(quem)||
    !imgAtlasOk(retratos,retratoIdx(quem),
     ATLAS_RETRATOS_N))return;
 C2D_Image img=C2D_SpriteSheetGetImage(retratos,
  retratoIdx(quem));''')
rep(''' else if(imgAtlasOk(retratos,quem,ATLAS_RETRATOS_N)){
  C2D_Image img=C2D_SpriteSheetGetImage(retratos,quem);''',
    ''' else if(ehEstilo(quem)&&
    imgAtlasOk(retratos,retratoIdx(quem),ATLAS_RETRATOS_N)){
  C2D_Image img=C2D_SpriteSheetGetImage(retratos,
   retratoIdx(quem));''')

# plateia da Usina: silhueta dos residentes da luta
rep('''    int fasePose=(i+fileira*3+frameCena/42)%5;
    int poseP=(excit>1.8f&&fasePose<3)?FR_TAUNT:
     fasePose==1?FR_TAUNT:frameIdleClip(i%6,i*11);
    spriteT(i%6,1+(i%5),poseP,''',
    '''    int fasePose=(i+fileira*3+frameCena/42)%5;
    /* 0.157.0 plateia generica com a silhueta dos
     * lutadores residentes da luta (atlas sob demanda) */
    int quemPlateia=(i%2)?lut[1].quem:lut[0].quem;
    int poseP=(excit>1.8f&&fasePose<3)?FR_TAUNT:
     fasePose==1?FR_TAUNT:frameIdleClip(quemPlateia,i*11);
    spriteT(quemPlateia,0,poseP,''')

P.write_text(s)
print("parte 3 ok")

# ---------- selecao: grade 12 + escada dinamica ----------
rep(''' /* grade 6+10+10+6: 7 lutadores (Assombrado e o 7o), resto ? */''',
    ''' /* grade 6+10+10+6: 11 jogaveis + Sombra por ultimo
  * (ORDEM_SELECAO), resto ? -- celula com retrato
  * fixo + nome curto, legivel sem carregar 11 atlas */''')
rep('''   if(idx<N_SELECAO){rectM(x,y0,38,64,COR(24,10,46));
    if(idx==IDX_ASSOMBRADO)
     retratoSombraM(x+1,y0+1,36,62,
      idx==selJogador?skinJogador:idx==cpu?skinCpuDraw:0,
      COR(139,92,246));
    else recorteM(idx,idx==selJogador?skinJogador:idx==cpu?skinCpuDraw:0,
             x+1,y0+1,36,62,0.14f,0.86f,0.44f,0);
    caixaM(x,y0,38,64,CORA(0,0,0,0),CORA(190,198,220,200));
    if(idx==IDX_ASSOMBRADO&&escolhaBloqueada(idx)){
     rectM(x,y0,38,64,CORA(4,2,12,150));
     cadeadoM(x+19,y0+36,0.9f);} /* 0.146.0 */
    if(idx==selJogador){caixaM(x-2,y0-2,42,68,CORA(0,0,0,0),COR(250,204,21));''',
    '''   if(idx<N_SELECAO){int quemSel=ORDEM_SELECAO[idx];
    rectM(x,y0,38,64,COR(24,10,46));
    if(quemSel==IDX_ASSOMBRADO)
     retratoSombraM(x+1,y0+1,36,46,0,COR(139,92,246));
    else retratoM(quemSel,0,x+1,y0+1,36,46,0,
      COR(139,92,246));
    textoM(FICHAS[quemSel].nome,x+19,y0+60,9,
     COR(230,222,255),0);
    if(quemSel>=7)textoM("PROV.",x+19,y0+50,8,
     COR(250,220,120),0); /* sprite provisorio */
    caixaM(x,y0,38,64,CORA(0,0,0,0),CORA(190,198,220,200));
    if(quemSel==IDX_ASSOMBRADO&&escolhaBloqueada(quemSel)){
     rectM(x,y0,38,64,CORA(4,2,12,150));
     cadeadoM(x+19,y0+36,0.9f);} /* 0.146.0 */
    if(quemSel==selJogador){caixaM(x-2,y0-2,42,68,CORA(0,0,0,0),COR(250,204,21));''')
rep('''    if(idx==cpu){caixaM(x-2,y0-2,42,68,CORA(0,0,0,0),COR(248,113,113));''',
    '''    if(quemSel==cpu){caixaM(x-2,y0-2,42,68,CORA(0,0,0,0),COR(248,113,113));''')
rep('''    if(ehTime())for(int k=0;k<selTimeEtapa;k++)
     if(timeJog[k]==idx){rectM(x,y0,38,64,CORA(0,0,0,95));''',
    '''    if(ehTime())for(int k=0;k<selTimeEtapa;k++)
     if(timeJog[k]==quemSel){rectM(x,y0,38,64,CORA(0,0,0,95));''')
rep('''     for(int k=0;k<nOpo;k++)if(timeCpu[k]==idx){''',
    '''     for(int k=0;k<nOpo;k++)if(timeCpu[k]==quemSel){''')
rep('''  if(arcadeTotal>=6) /* 0.40.0: 5 amigos + Darkness penultimo */
   snprintf(buf,sizeof(buf),
    "%s -> %s -> %s -> %s -> %s -> %s -> SOMBRA",
    FICHAS[arcadeOrdem[0]].nome,FICHAS[arcadeOrdem[1]].nome,
    FICHAS[arcadeOrdem[2]].nome,FICHAS[arcadeOrdem[3]].nome,
    FICHAS[arcadeOrdem[4]].nome,FICHAS[arcadeOrdem[5]].nome);
  else snprintf(buf,sizeof(buf),
   "%s -> %s -> %s -> %s -> %s -> SOMBRA",
   FICHAS[arcadeOrdem[0]].nome,FICHAS[arcadeOrdem[1]].nome,
   FICHAS[arcadeOrdem[2]].nome,FICHAS[arcadeOrdem[3]].nome,
   FICHAS[arcadeOrdem[4]].nome);
  textoM(buf,480,460,11,COR(200,180,230),0);}''',
    '''  /* 0.157.0 escada inteira: 10 amigos -> Darkness
   * penultimo -> Sombra chefao (nomes curtos) */
  buf[0]=0;
  for(int k=0;k<arcadeTotal;k++){
   char nomeCurto[16];
   snprintf(nomeCurto,sizeof(nomeCurto),"%s%.4s",
    k?" > ":"",FICHAS[arcadeOrdem[k]].nome);
   strncat(buf,nomeCurto,sizeof(buf)-strlen(buf)-1);}
  strncat(buf," > SOMBRA",sizeof(buf)-strlen(buf)-1);
  textoM(buf,480,460,11,COR(200,180,230),0);}''')
# navegacao na ordem da grade (jogador, PvP e VS)
rep('do{selJogador=(selJogador+1)%N_SELECAO;}',
    'do{selJogador=passoSelecao(selJogador,1);}', n=4)
rep('selJogador=(selJogador+N_SELECAO-1)%N_SELECAO;}',
    'selJogador=passoSelecao(selJogador,-1);}', n=2)

# ---------- comandos / estilo / ending ----------
rep('''   "Estilo: rápido, some pras costas",
   "Estilo: copia um lutador e troca"};''',
    '''   "Estilo: rápido, some pras costas",
   "Estilo: copia um lutador e troca",
   "Estilo: zoner técnico seco (provisório)",
   "Estilo: grappler pesado (provisório)",
   "Estilo: keepaway chato (provisório)",
   "Estilo: all-rounder de ritmo (provisório)",
   "Estilo: rushdown veloz (provisório)"};''')
rep('''  "X  SOCÃO RÁPIDO: avança socando"};''',
    '''  "X  SOCÃO RÁPIDO: avança socando","—",
  "X  DIAGNÓSTICO SECO: projétil lento",
  "X  PISADA DE PAI: onda baixa, defende baixo",
  "X  CUTUCADA INFINITA: avança cutucando longe",
  "X  PASSO DA MARVILA: avanço de ombro",
  "X  PV ACELERADO: dash-golpe baixo"};''')
rep('''  "Cima+X  Golpe nas Costas: some e ataca atrás"};''',
    '''  "Cima+X  Golpe nas Costas: some e ataca atrás","—",
  "Cima+X  Sem Mimimi Técnico: postura que segura",
  "Cima+X  Abraço de Obra: agarrão que arremessa",
  "Cima+X  Fala Mais: provoca e ganha energia",
  "Cima+X  Subida Limpa: anti-aéreo vertical",
  "Cima+X  Corte de PV: salto com chute"};''')
rep('''  "Frente+X  Sumiço pras Costas (20)"};''',
    '''  "Frente+X  Sumiço pras Costas (20)","—",
  "Frente+X  Upgrade Forçado empurra (20)",
  "Frente+X  Ombro Sem Mimimi armadura (20)",
  "Frente+X  Perna de Compasso longa (20)",
  "Frente+X  Virada de Ritmo troca lado (20)",
  "Frente+X  Troca de Marcha rápido (20)"};''')
rep('''  "Trás+X  Sumir Recuando invuln. (20)"};''',
    '''  "Trás+X  Sumir Recuando invuln. (20)","—",
  "Trás+X  Recuo seco com postura (20)",
  "Trás+X  Recuo firme com postura (20)",
  "Trás+X  Fala Mais esquiva falando (20)",
  "Trás+X  Recuo de ritmo invuln. (20)",
  "Trás+X  Recuo acelerado invuln. (20)"};''')
rep('''  "Rápido e dramático: some pras costas"};''',
    '''  "Rápido e dramático: some pras costas","—",
  "Seco e técnico: controla a distância média",
  "Gordinho trabalhador: dano alto de perto",
  "Magrão chato: cutuca de longe, fraco no canto",
  "Ritmo equilibrado: avanço, anti-aéreo, combo",
  "Veloz: combos curtos, pouca vida, muita mobilidade"};''')
rep('''  "Y  Provocação dramática: tchan! (+energia)"};''',
    '''  "Y  Provocação dramática: tchan! (+energia)","—",
  "Y  Provocação seca, braços cruzados (+energia)",
  "Y  Provocação bate no peito (+energia)",
  "Y  Provocação falando sem parar (+energia)",
  "Y  Provocação no ritmo (+energia)",
  "Y  Provocação acelerada (+energia)"};''')

rep(''' {"A sombra que copia agora é a campeã.",
  "Ninguém sabe qual estilo ela usa amanhã.",
  "Sombra, O Chefão, tomou o trono."}};''',
    ''' {"A sombra que copia agora é a campeã.",
  "Ninguém sabe qual estilo ela usa amanhã.",
  "Sombra, O Chefão, tomou o trono."},
 {"Diagnóstico fechado: o Sombra caiu.",
  "Sem mimimi: a turma comemora do jeito seco.",
  "João Sequela, o Agente Seco, venceu."},
 {"Turno completo, sem mimimi nenhum.",
  "O pai trabalhador volta pra casa campeão.",
  "Jonathan Coutinho venceu no abraço."},
 {"Ele continua falando depois da vitória.",
  "A turma ouve, rindo: não para de falar.",
  "Rafael Nazario venceu cutucando."},
 {"Ritmo certo do começo ao fim.",
  "A virada final pegou o Sombra de surpresa.",
  "Gil Marvila Junior venceu no ritmo."},
 {"Rápido demais pro Sombra acompanhar.",
  "PV no talo, do primeiro ao último golpe.",
  "Paulo Vitor, o PV, venceu acelerado."}};''')
rep(''' {"A sombra tomou o trono da Usina...",
  "Amanhã, outro estilo. Hoje, meu."}};        /* Assombrado */''',
    ''' {"A sombra tomou o trono da Usina...",
  "Amanhã, outro estilo. Hoje, meu."},        /* Assombrado */
 {"Diagnóstico: vitória confirmada.",
  "Sem mimimi, turma. Eu já sabia."},          /* Joao */
 {"Turno completo! Sem mimimi!",
  "Isso é pelo Christopher, turma!"},          /* Jonathan */
 {"E outra coisa, e mais outra...",
  "Falei que eu vencia, falei ou não falei?"},  /* Rafael */
 {"No ritmo, sem tropeçar.",
  "A virada foi na hora certa."},               /* Gil */
 {"PV no talo, nem vi o Sombra!",
  "Acelera a comemoração aí, turma!"}};         /* PV */''')
rep('''  float cx=endingQuem==IDX_ASSOMBRADO?480:slots[endingQuem];''',
    '''  float cx=(endingQuem==IDX_ASSOMBRADO||endingQuem>=7)?
   480:slots[endingQuem]; /* campeao novo no centro */''')
rep('''  float cx=endingQuem==IDX_ASSOMBRADO?480:
   (85.0f+endingQuem*150.0f+(endingQuem>=3?40:0));''',
    '''  float cx=(endingQuem==IDX_ASSOMBRADO||endingQuem>=7)?480:
   (85.0f+endingQuem*150.0f+(endingQuem>=3?40:0));''')

# comandos pagina 2: novos entram nas linhas existentes
rep('''  "Mushi Agarrão/Postura de Judô · Alex Sumiço/Recuar",''',
    '''  "Novos: João/Jonathan/Rafael/Gil/PV na tela de baixo",''')
rep('''  "GIRO SAMAMBAIA TOTAL · BEAT FINAL DA TURMA",
  "JUDÔ QUE JOGA LONGE · CORTE PELAS COSTAS"};''',
    '''  "GIRO SAMAMBAIA TOTAL · BEAT FINAL DA TURMA · FORMATAÇÃO",
  "TURNO COMPLETO · NÃO PARA DE FALAR · PV NO TALO"};''')

# ---------- telas garantem o conjunto residente ----------
rep('''static void desenharTituloTopo(void){
 C2D_SceneBegin(topTarget);pracaNoiteM(360);''',
    '''static void desenharTituloTopo(void){
 atlasTurma(-1);
 C2D_SceneBegin(topTarget);pracaNoiteM(360);''')
rep('''static void desenharMenuTopo(void){
 C2D_SceneBegin(topTarget);fundoMenuM();''',
    '''static void desenharMenuTopo(void){
 atlasMenu();
 C2D_SceneBegin(topTarget);fundoMenuM();''')
rep('''static void desenharSelecaoTopo(void){
 C2D_SceneBegin(topTarget);fundoMenuM();''',
    '''static void desenharSelecaoTopo(void){
 atlasSelecao();
 C2D_SceneBegin(topTarget);fundoMenuM();''')
rep('''static void desenharIntroTopo(void){''',
    '''static void desenharIntroTopo(void){
 atlasTurma(-1);''')
rep('''static void desenharSplashTopo(void){
 C2D_SceneBegin(topTarget);fundoMenuM();''',
    '''static void desenharSplashTopo(void){
 atlasTurma(-1);
 C2D_SceneBegin(topTarget);fundoMenuM();''')
rep('''static void desenharEndingTopo(void){
 C2D_SceneBegin(topTarget);''',
    '''static void desenharEndingTopo(void){
 atlasTurma(endingQuem);
 C2D_SceneBegin(topTarget);''')
# VS e luta: ancora na abertura das funcoes
import re as _re
for fn in ("desenharVsTopo", "desenharLutaTopo"):
    m = _re.search(r"static void " + fn + r"\(void\)\{\n", s)
    assert m, fn
    s = s[:m.end()] + " atlasLuta();\n" + s[m.end():]

# ---------- main: carga inicial sob demanda ----------
inicio = s.index(" fundos=C2D_SpriteSheetLoadFromMem(fundos_t3x")
fim = s.index(" /* 0.18.0: cenario pixel segue NEAREST")
s = s[:inicio] + ''' /* 0.157.0 base residente (logo/cenarios/retratos/
  * Sombra) + turma antiga pro splash/titulo; o resto
  * carrega sob demanda por tela/luta (atlasTurma/
  * atlasMenu/atlasSelecao/atlasLuta), liberando quem
  * nao esta no conjunto -- heap linear do Old. */
 fundos=C2D_SpriteSheetLoadFromMem(fundos_t3x,fundos_t3x_size);
 cenarios=C2D_SpriteSheetLoadFromMem(cenarios_t3x,cenarios_t3x_size);
 retratos=C2D_SpriteSheetLoadFromMem(retratos_t3x,retratos_t3x_size);
 sombra=carregarAtlas(sombra_t3x,sombra_t3x_size);
 atlasTurma(-1);
''' + s[fim:]
# filtros de startup: loader ja poe LINEAR nos lutadores
i0 = s.index(" for(int i=0;i<N_LUTADORES;i++){\n"
             "  if(imgAtlasOk(sheets[i],0,ATLAS_N1[i])){")
i1 = s.index(" if(imgAtlasOk(darkness3,0,ATLAS_DARK3_N))")
s = s[:i0] + s[i1:]

# ---------- replay v2 / PvP v4 ----------
rep(" hdr[4]=1;hdr[5]=(u8)modoR;",
    " hdr[4]=2;hdr[5]=(u8)modoR; /* v2: IDs 7-11/etapas 12 */")
rep(" if(hdr[4]!=1)return 0; /* versao do formato */",
    " if(hdr[4]!=1&&hdr[4]!=2)return 0; /* v1 antigo abre */")
rep(" if(hdr[9]>2||hdr[10]>8||hdr[11]<1||hdr[11]>8)return 0;",
    " if(hdr[9]>2||hdr[10]>11||hdr[11]<1||hdr[11]>12)return 0;")
rep('#define PVP_PROTO 3 /* 0.11.0: times/skins N no PvP */',
    '#define PVP_PROTO 4 /* 0.157.0: IDs 7-11; versao '
    'diferente recusa com mensagem, sem travar */')
rep("l->quem=get8(b,&p)%N_LUTADORES;get8(b,&p);l->skin=0;",
    "l->quem=get8(b,&p);if(!ehEstilo(l->quem))l->quem=0;\n"
    "  get8(b,&p);l->skin=0;")
rep("superQuem=get8(b,&p)%N_LUTADORES;",
    "superQuem=get8(b,&p);if(!ehEstilo(superQuem))superQuem=0;")

P.write_text(s)
print("parte 4 ok")

# ---------- audio: perfis/motivos dos novos ----------
A = BASE / "source/audio.c"
a = A.read_text()


def repa(old, new, n=1):
    global a
    assert a.count(old) == n, (a.count(old), old[:90])
    a = a.replace(old, new)


repa("static const Perfil PERFIS[6]={",
     "static const Perfil PERFIS[12]={")
repa(''' /* ALEX impulsivo do nada: serra curta e percussiva */
 {0.95f,0.95f,ONDA_SERRA,50,0,0.30f},
};''',
     ''' /* ALEX impulsivo do nada: serra curta e percussiva */
 {0.95f,0.95f,ONDA_SERRA,50,0,0.30f},
 {0.80f,0.90f,ONDA_SERRA,43,0,0.50f}, /* dummy Sombra */
 /* JOAO seco/tecnico: quadrada contida */
 {0.92f,0.88f,ONDA_QUADRADA,52,0,0.10f},
 /* JONATHAN gordinho: grave pesado com sub */
 {0.68f,1.00f,ONDA_QUADRADA,38,0,0.50f},
 /* RAFAEL magrao chato: agudo falante com gate */
 {1.22f,0.82f,ONDA_QUADRADA,66,40,0.0f},
 /* GIL ritmo: triangular equilibrada */
 {1.02f,0.88f,ONDA_TRI,57,0,0.05f},
 /* PV rushdown: serra aguda e rapida */
 {1.28f,0.85f,ONDA_SERRA,62,0,0.15f},
};''')
repa("static Som motivos[6][6];",
     "static Som motivos[12][6];")
repa(''' static const signed char fraseEsp[6][4]={
  {0,6,11,-99},{0,-5,0,-99},{0,0,6,0},{0,4,7,12},{0,12,7,12},{0,-2,3,-99}};
 static const signed char fraseUni[6][5]={
  {0,3,6,11,12},{0,0,-5,-2,0},{0,6,0,6,12},{0,4,7,12,16},
  {0,12,19,12,24},{0,3,0,7,12}};
 static const signed char fraseTaunt[6][4]={
  {0,-4,-9,-99},{0,-3,-7,-99},{12,6,12,-99},{7,12,16,12},
  {12,12,19,-99},{7,3,0,-99}};
 for(int q=0;q<6;q++){const Perfil *p=&PERFIS[q];Render r;''',
     ''' static const signed char fraseEsp[12][4]={
  {0,6,11,-99},{0,-5,0,-99},{0,0,6,0},{0,4,7,12},{0,12,7,12},{0,-2,3,-99},
  {0,-6,-99,-99},{0,0,-4,0},{0,-5,0,-5},{0,4,9,4},{0,7,12,7},{0,12,7,12}};
 static const signed char fraseUni[12][5]={
  {0,3,6,11,12},{0,0,-5,-2,0},{0,6,0,6,12},{0,4,7,12,16},
  {0,12,19,12,24},{0,3,0,7,12},{0,3,6,11,12},
  {0,-4,0,3,0},{0,0,-5,-2,0},{12,12,12,19,12},
  {0,4,7,12,7},{0,7,12,16,19}};
 static const signed char fraseTaunt[12][4]={
  {0,-4,-9,-99},{0,-3,-7,-99},{12,6,12,-99},{7,12,16,12},
  {12,12,19,-99},{7,3,0,-99},{0,-6,-99,-99},
  {0,0,-4,-99},{0,-3,-7,-99},{12,12,12,12},
  {7,12,7,-99},{12,16,19,12}};
 static const int ordemMotivos[11]={0,1,2,3,4,5,7,8,9,10,11};
 for(int qi=0;qi<11;qi++){int q=ordemMotivos[qi];
  const Perfil *p=&PERFIS[q];Render r;''')
repa(" for(int q=0;q<6;q++){Render r=abrirRender(0.50f,260+q);",
     " for(int qi=0;qi<11;qi++){int q=ordemMotivos[qi];\n"
     "  Render r=abrirRender(0.50f,260+q);")
repa("if(quem>=0&&quem<6){s=&motivos[quem][5];",
     "if(quem>=0&&quem<12&&quem!=6){s=&motivos[quem][5];")
repa('''  if(quem>=0&&quem<6){rate=PERFIS[quem].rate;
   volume=0.78f*PERFIS[quem].volume;}}''',
     '''  if(quem>=0&&quem<12&&quem!=6){rate=PERFIS[quem].rate;
   volume=0.78f*PERFIS[quem].volume;}}''')
repa(" else if(quem>=0&&quem<6){",
     " else if(quem>=0&&quem<12&&quem!=6){")
A.write_text(a)
print("audio ok")
