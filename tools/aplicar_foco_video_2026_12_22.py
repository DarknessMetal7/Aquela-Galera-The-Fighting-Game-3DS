#!/usr/bin/env python3
"""Foco video 0.159.0 (Guigo 2026-12-22): Darkness + Batuta
animados jogaveis (dupla do video), Sombra chefao pra testar
contra, resto guardado como DLC (nada apagado), Usina do
Metal padrao em toda luta. Trava reversivel: FOCO_VIDEO 0
volta selecao/modos/cenario de antes. Nao copia asset."""
from pathlib import Path
import shutil

BASE = Path(__file__).resolve().parent.parent
P = BASE / "source/main.c"
s = P.read_text()
orig = s

def rep(old, new, n=1):
    global s
    assert s.count(old) >= n, f"nao achei: {old[:90]!r} ({s.count(old)})"
    s = s.replace(old, new, n)

rep('#define VERSAO_JOGO "0.158.0"', '#define VERSAO_JOGO "0.159.0"')
# trava + helpers junto dos IDs
rep('''#define IDX_DARKNESS 0 /* penultimo do Arcade (0.40.0) */
#define IDX_ASSOMBRADO 6 /* sombra, sem estilo proprio */''',
    '''#define IDX_DARKNESS 0 /* penultimo do Arcade (0.40.0) */
#define IDX_BATUTA 1 /* dupla do video com o Darkness */
#define IDX_ASSOMBRADO 6 /* sombra, sem estilo proprio */
/* 0.159.0 FOCO VIDEO (Guigo 2026-12-22): pra testar logo,
 * so Darkness + Batuta animados jogaveis e a Sombra chefao
 * pra testar contra, na Usina do Metal. Outros guardados
 * como DLC (codigo/atlas intactos, nao selecionaveis nem
 * oponentes). FOCO_VIDEO 0 volta o de antes. */
#define FOCO_VIDEO 1
static int focoJogavel(int q){return q==IDX_DARKNESS||
 q==IDX_BATUTA;}
static int focoOponente(int q){return focoJogavel(q)||
 q==IDX_ASSOMBRADO;}''')
# estilo aleatorio / passo da selecao so na dupla
rep('''static int estiloAleatorio(void){
 return ESTILOS[rand()%N_ESTILOS];}''',
    '''static int estiloAleatorio(void){
 if(FOCO_VIDEO)return rand()%2; /* Darkness/Batuta */
 return ESTILOS[rand()%N_ESTILOS];}''')
rep('''static int passoSelecao(int atual,int dir){
 for(int i=0;i<N_SELECAO;i++)if(ORDEM_SELECAO[i]==atual)''',
    '''static int passoSelecao(int atual,int dir){
 if(FOCO_VIDEO)return focoJogavel(atual)?1-atual:0;
 for(int i=0;i<N_SELECAO;i++)if(ORDEM_SELECAO[i]==atual)''')
# trava central: jogavel so a dupla (Sombra so chefao)
rep('''static int escolhaBloqueada(int escolha){
 return escolha==IDX_ASSOMBRADO&&!sombraLiberado();}''',
    '''static int escolhaBloqueada(int escolha){
 if(FOCO_VIDEO)return !focoJogavel(escolha);
 return escolha==IDX_ASSOMBRADO&&!sombraLiberado();}''')
# Sombra copia so Darkness<->Batuta (estiloAleatorio ja limita;
# troca nunca repete o atual, entao alterna a dupla)
# cenario: Usina padrao
rep('static int optSel=0,optCenario=0,optDificuldade=1,optSom=1,optMusica=1;',
    'static int optSel=0,optCenario=1,optDificuldade=1,optSom=1,optMusica=1;'
    ' /* 0.159.0 padrao Usina */')
rep('''static int escolherCenario(void){
 if(arcadeEtapaFinal())return 2; /* chefao: Terror */''',
    '''static int escolherCenario(void){
 if(FOCO_VIDEO)return 1; /* Usina do Metal, padrao do video */
 if(arcadeEtapaFinal())return 2; /* chefao: Terror */''')
rep('''    if(d&&optSel==4){ /* 0.156.3 ciclo so dos comuns:''',
    '''    if(d&&optSel==4&&FOCO_VIDEO)optCenario=1; /* foco: Usina */
    else if(d&&optSel==4){ /* 0.156.3 ciclo so dos comuns:''')
# sobrevivencia: oponentes so dupla + Sombra no fim do ciclo
rep('''static void prepararSobrevivencia(void){
 int k=0;''',
    '''static void prepararSobrevivencia(void){
 int k=0;
 if(FOCO_VIDEO){ int outro=focoJogavel(selJogador)?
   1-selJogador:1;
  for(int i=0;i<10;i++)sobrevivenciaOrdem[i]=i%2?selJogador:outro;
  sobrevivenciaOrdemSel=selJogador;return; }''')
rep(''' return pos==10?IDX_DARKNESS:IDX_ASSOMBRADO;}''',
    ''' if(FOCO_VIDEO)return pos==11?IDX_ASSOMBRADO:
  focoJogavel(selJogador)?1-selJogador:1;
 return pos==10?IDX_DARKNESS:IDX_ASSOMBRADO;}''')
# arcade curto do foco
rep('''static void prepararArcade(void){
 if(ehTime()){arcadeTotal=3;arcadeIdx=0;prepararEtapaArcade();return;}''',
    '''static void prepararArcade(void){
 if(FOCO_VIDEO&&ehTime()){arcadeTotal=1;arcadeIdx=0;
  prepararEtapaArcade();return;}
 if(ehTime()){arcadeTotal=3;arcadeIdx=0;prepararEtapaArcade();return;}
 if(FOCO_VIDEO){ /* outro do video, depois Sombra chefao */
  arcadeOrdem[0]=focoJogavel(selJogador)?1-selJogador:1;
  arcadeTotal=1;arcadeIdx=0;return; }''')
rep('''static void prepararEtapaArcade(void){
 if(!ehTime())return;''',
    '''static void prepararEtapaArcade(void){
 if(!ehTime())return;
 if(FOCO_VIDEO){ int outro=focoJogavel(selJogador)?
   1-selJogador:1;
  /* etapa comum e final fecham com a Sombra (chefao na final) */
  for(int i=0;i<tamTime;i++){timeCpu[i]=i==tamTime-1?
    IDX_ASSOMBRADO:(i%2?selJogador:outro);skinTimeCpu[i]=0;}
  return; }''')
# time da CPU (VS) so dupla + Sombra no fim
rep('''static void sortearTimeCpuEx(int semAssombrado,int semDarkness){
 for(int i=0;i<tamTime;i++){int q,repete;''',
    '''static void sortearTimeCpuEx(int semAssombrado,int semDarkness){
 if(FOCO_VIDEO){ for(int i=0;i<tamTime;i++){
   timeCpu[i]=i==tamTime-1&&!semAssombrado?IDX_ASSOMBRADO:
     (i%2?IDX_DARKNESS:IDX_BATUTA);skinTimeCpu[i]=0;}return; }
 for(int i=0;i<tamTime;i++){int q,repete;''')
rep('''static void prepararSelecaoTime(void){
 selTimeEtapa=0;
 if(modo==MODO_VERSUS)sortearTimeCpu();
 while(jaNoTimeJog(selJogador))selJogador=passoSelecao(selJogador,1);}''',
    '''static void prepararSelecaoTime(void){
 selTimeEtapa=0;
 if(modo==MODO_VERSUS)sortearTimeCpu();
 if(FOCO_VIDEO){if(!focoJogavel(selJogador))selJogador=0;}
 else while(jaNoTimeJog(selJogador))
  selJogador=passoSelecao(selJogador,1);}''')
# attract Darkness x Batuta na Usina
rep(''' static const signed char pares[13][2]={
  {0,5},{7,8},{1,4},{9,10},{3,2},{11,7},{4,0},
  {8,1},{2,9},{5,3},{10,11},{0,6},{3,1}};''',
    ''' static const signed char pares[13][2]={
  {0,1},{0,1},{0,1},{0,1},{0,1},{0,1},{0,1},
  {0,1},{0,1},{0,1},{0,1},{0,6},{0,1}};
 /* 0.159.0 foco: demo Darkness x Batuta (+1 Sombra);
  * pares antigos guardados no historico/README (DLC) */''')
rep(''' {static const int comuns[3]={1,3,4};
  cenarioAtual=comuns[attractRodada%3];} /* 0.156.3 demo sem Terror */''',
    ''' {static const int comuns[3]={1,3,4};
  cenarioAtual=FOCO_VIDEO?1:comuns[attractRodada%3];}''')
# X troca oponente: Darkness -> Batuta -> Sombra chefao
rep('''     else{do{selCpu=(selCpu+1)%N_SELECAO;}
      while(selCpu==selJogador||escolhaBloqueada(selCpu));
      skinCpu=0;somTocar(SOM_MENU_MOVER,-1);}}''',
    '''     else if(FOCO_VIDEO){ /* oponente: dupla + Sombra chefao */
      selCpu=selCpu==0?1:selCpu==1?IDX_ASSOMBRADO:0;
      skinCpu=0;somTocar(SOM_MENU_MOVER,-1);}
     else{do{selCpu=(selCpu+1)%N_SELECAO;}
      while(selCpu==selJogador||escolhaBloqueada(selCpu));
      skinCpu=0;somTocar(SOM_MENU_MOVER,-1);}}''')
# time: repetir a dupla e permitido (2 jogaveis, time de 3)
s = s.replace('while(ehTime()&&jaNoTimeJog(selJogador));',
              'while(!FOCO_VIDEO&&ehTime()&&jaNoTimeJog(selJogador));')
s = s.replace('while(jaNoTimeJog(selJogador));}',
              'while(!FOCO_VIDEO&&jaNoTimeJog(selJogador));}')
rep('''     else if(ehTime()){
      if(jaNoTimeJog(selJogador))somTocar(SOM_MENU_ERRO,-1);''',
    '''     else if(ehTime()){
      if(!FOCO_VIDEO&&jaNoTimeJog(selJogador))
       somTocar(SOM_MENU_ERRO,-1);''')
rep('''  else if(ehTime()&&!prontoLocal&&selTimeEtapa<tamTime){
   if(jaNoTimeJog(selJogador))somTocar(SOM_MENU_ERRO,-1);''',
    '''  else if(ehTime()&&!prontoLocal&&selTimeEtapa<tamTime){
   if(!FOCO_VIDEO&&jaNoTimeJog(selJogador))
    somTocar(SOM_MENU_ERRO,-1);''')
# selCpu herdado: Sombra oponente vale, resto DLC nao
rep('''   if(escolhaBloqueada(selCpu))
    selCpu=selJogador==0?1:0; /* 0.146.0 herdado */''',
    '''   if(FOCO_VIDEO?!focoOponente(selCpu):escolhaBloqueada(selCpu))
    selCpu=selJogador==0?1:0; /* 0.146.0 herdado */''')
rep(''' if(escolhaBloqueada(selJogador))selJogador=0;
 if(escolhaBloqueada(selCpu))selCpu=selJogador==0?1:0;''',
    ''' if(escolhaBloqueada(selJogador))selJogador=0;
 if(FOCO_VIDEO?!focoOponente(selCpu):escolhaBloqueada(selCpu))
  selCpu=selJogador==0?1:0;''')
# PvP: amigo so Darkness/Batuta no foco
rep('''   selRemoto=p[2]%N_SELECAO;skinRemoto=0;
   prontoRemoto=p[4]?1:0;
   for(int k=0;k<3;k++){timeCpu[k]=p[5+k*2]%N_SELECAO;
    skinTimeCpu[k]=0;}}''',
    '''   selRemoto=p[2]%N_SELECAO;skinRemoto=0;
   if(FOCO_VIDEO&&!focoJogavel(selRemoto))selRemoto=1;
   prontoRemoto=p[4]?1:0;
   for(int k=0;k<3;k++){timeCpu[k]=p[5+k*2]%N_SELECAO;
    if(FOCO_VIDEO&&!focoJogavel(timeCpu[k]))timeCpu[k]=k%2;
    skinTimeCpu[k]=0;}}''')
rep('''   for(int k=0;k<3;k++){
    timeJog[k]=p[3+k*2]%N_SELECAO;skinTimeJog[k]=0;
    timeCpu[k]=p[9+k*2]%N_SELECAO;skinTimeCpu[k]=0;}''',
    '''   for(int k=0;k<3;k++){
    timeJog[k]=p[3+k*2]%N_SELECAO;skinTimeJog[k]=0;
    timeCpu[k]=p[9+k*2]%N_SELECAO;skinTimeCpu[k]=0;
    if(FOCO_VIDEO){if(!focoJogavel(timeJog[k]))timeJog[k]=0;
     if(!focoJogavel(timeCpu[k]))timeCpu[k]=1;}}''')
rep('''   int cen=p[1];if(cen<1||cen>4)cen=1; /* 0.73.0 praca */''',
    '''   int cen=p[1];if(cen<1||cen>4)cen=1; /* 0.73.0 praca */
   if(FOCO_VIDEO)cen=1; /* Usina padrao */''')
# desenho da selecao: DLC escurecido, Sombra chefao sem cadeado
rep('''    if(quemSel==IDX_ASSOMBRADO&&escolhaBloqueada(quemSel)){
     rectM(x,y0,38,64,CORA(4,2,12,150));
     cadeadoM(x+19,y0+36,0.9f);} /* 0.146.0 */''',
    '''    if(FOCO_VIDEO&&quemSel>1&&quemSel!=IDX_ASSOMBRADO){
     rectM(x,y0,38,64,CORA(4,2,12,170));
     textoM("DLC",x+19,y0+36,10,COR(255,170,170),0);}
    if(quemSel==IDX_ASSOMBRADO&&FOCO_VIDEO)
     textoM("CHEFÃO",x+19,y0+36,8,COR(255,170,170),0);
    else if(quemSel==IDX_ASSOMBRADO&&escolhaBloqueada(quemSel)){
     rectM(x,y0,38,64,CORA(4,2,12,150));
     cadeadoM(x+19,y0+36,0.9f);} /* 0.146.0 */''')
rep('''   textoM("PENÚLTIMO: DARKNESS",640,438,11,
    COR(250,204,21),0);}} /* 0.40.0 */''',
    '''   textoM(FOCO_VIDEO?"DEPOIS: SOMBRA CHEFÃO":
    "PENÚLTIMO: DARKNESS",640,438,11,
    COR(250,204,21),0);}} /* 0.40.0 */''')

assert s != orig
shutil.copy(P, BASE / "tools/main-antes-v159-foco-video.c.bak")
P.write_text(s)
print("ok foco video 3DS aplicado; backup tools/main-antes-v159-foco-video.c.bak")
