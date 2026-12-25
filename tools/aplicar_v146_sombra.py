#!/usr/bin/env python3
"""0.146.0 SOMBRA (chefao com nome novo, jogavel so
depois de zerar o Arcade uma vez; pedido do Guigo):
aplica as trocas no source/main.c com conferencia
de cada ancora (exatamente N ocorrencias). Interno
mantem IDX_ASSOMBRADO/assombrado (save/PvP/replay).
Rodar uma vez sobre a 0.145.0 (backup
tools/main-antes-v146-sombra.c.bak). Depois, por
paridade com o Mobile 0.152.0, o bloqueio tambem
cobre oponente CPU no X (boneco do treino) e time
CPU sorteado do VS (escolhaBloqueada em selCpu e
sortearTimeCpuEx) -- aplicado direto no main.c e
pinado em test_sombra_desbloqueio.py."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
P = BASE / "source/main.c"
s = P.read_text()
assert '#define VERSAO_JOGO "0.145.0"' in s


def rep(velho, novo, n=1):
    global s
    achou = s.count(velho)
    assert achou == n, f"ancora {achou}x (esperado {n}): {velho[:90]!r}"
    s = s.replace(velho, novo)


# ---------- cabecalho + versao ----------
rep("/* 3DS 0.145.0 (DESENHO NOVO DO RESTANTE DO",
    """/* 3DS 0.146.0 (SOMBRA: chefao com nome novo e
 * JOGAVEL SO DEPOIS DE ZERAR o Arcade uma vez;
 * pedido do Guigo). Visivel vira SOMBRA em tudo
 * (ficha/HUD/VS/selecao/escada/ending/creditos/
 * tela de baixo/comandos); interno mantem
 * IDX_ASSOMBRADO/assombrado/SOMBRA_FIXA, entao
 * save/PvP v3/replay antigos intactos, sem campo
 * novo (SNAP_TAM 201). Bloqueado na selecao do
 * jogador (solo/time: Arcade, VS, treino,
 * desafios, Sobrevivencia e PvP local; roleta
 * nao para nele) com cadeado + texto pt-BR e
 * som de erro ao tentar confirmar; continua
 * chefao CPU final depois do Darkness penultimo,
 * onda 7 da Sobrevivencia, oponente CPU
 * escolhido/sorteado, attract de vitrine e amigo
 * PvP que ja liberou no save dele (nada disso e
 * jogavel pelo jogador local; protocolo igual).
 * Zerada conta 1x por corrida ao vencer a etapa
 * final (transicao pro FIM_LUTA + rede de
 * seguranca no iniciarEnding; flag
 * zeradaRegistrada resetada no inicio da
 * corrida; round/revanche/replay/attract nao
 * contam) e salva NA HORA em arquivo proprio
 * RFZE1 (checksum + atomico .tmp/.bak, padrao
 * RFDS1/RFSV1; RFPT3 intacto, versao antiga
 * ignora o arquivo novo). Save antigo NAO tem
 * prova de zerada: o placar registra ate
 * abandonando e o padrao ja traz quem=6, e
 * desafios/recorde de Sobrevivencia so provam
 * uso do personagem -- migracao honesta:
 * contador comeca 0, sem liberar de graca.
 * Contador de zeradas no menu, nas pontuacoes e
 * no ending; a 1a zerada avisa SOMBRA LIBERADA
 * no fim da luta e na cena final do ending.
 * Folha nova A-E do Sombra ainda NAO aprovada
 * pelo Guigo: nenhuma arte aplicada; auditoria
 * das animacoes atuais (forma padrao procedural
 * + silhueta do estilo copiado no golpe, clips/
 * frame data/caixas do quem) e plano de
 * integracao em tools/SOMBRA-FOLHA-NOVA-
 * INTEGRACAO.md (atlas novo so com letra
 * aprovada e textura medida: hoje ~30,8/32MB).
 * Frame data/dano/caixas/balanceamento/super 70
 * com SDM/logo/HUD retrato A/sons intactos,
 * SystemMode 64MB, sem 3D obrigatorio, leve no
 * Old. Teste novo tools/test_sombra_
 * desbloqueio.py + suite completa. Sem
 * devkitARM local o .cia so sai no CI + teste
 * no 3DS real -- ainda nao e a vez do Guigo
 * testar, sem upload e sem link). */
/* 3DS 0.145.0 (DESENHO NOVO DO RESTANTE DO""")
rep('#define VERSAO_JOGO "0.145.0"',
    '#define VERSAO_JOGO "0.146.0"')

# ---------- ficha visivel: SOMBRA ----------
rep(''' {"ASSOMBRADO","A Sombra que Copia","O Chefão","ASSOMBRADO, O CHEFÃO",105,3.6f,13.5f,1.02f,6,9,13,6.5f,COR_CONST(235,60,60),''',
    ''' {"SOMBRA","Copia o Estilo de Todos","O Chefão","SOMBRA, O CHEFÃO",105,3.6f,13.5f,1.02f,6,9,13,6.5f,COR_CONST(235,60,60),''')

# ---------- estado + helpers ----------
rep("static int pontosArcade=0,pontosRegistrado=0,pontosNovoIdx=-1;",
    """static int pontosArcade=0,pontosRegistrado=0,pontosNovoIdx=-1;
/* 0.146.0 SOMBRA jogavel so depois da 1a zerada do
 * Arcade: contador persistente (RFZE1 no SD),
 * flag 1x por corrida e aviso da 1a liberacao.
 * escolhaBloqueada e a trava central da selecao
 * do jogador (confirmar solo/time, normal e PvP
 * local, + roleta); oponente CPU/amigo/replay/
 * attract nao passam por aqui de proposito. */
static int zeradasArcade=0,zeradaRegistrada=0;
static int sombraLiberadaAgora=0,zeradaSalva=1;
static int selBloqueadoAte=0; /* aviso ate este frame */
static int sombraLiberado(void){return zeradasArcade>0;}
static int escolhaBloqueada(int escolha){
 return escolha==IDX_ASSOMBRADO&&!sombraLiberado();}
static void registrarZeradaArcade(void); /* def. apos lut */""")

# ---------- save RFZE1 (padrao dos outros) ----------
rep("""/* 1x por corrida (derrota/empate/abandonar): recorde""",
    """/* 0.146.0 zeradas do Arcade em arquivo PROPRIO
 * (RFZE1 + checksum, atomico .tmp->.bak->principal
 * igual aos outros): RFPT3/RFDS1/RFBG1/RFSV1/
 * RFAC1/replay intactos e versao antiga ignora o
 * arquivo novo sem perder nada. Carga valida tudo
 * num temp e so comita se fechar; corrompido/fora
 * de faixa = recusado inteiro (tenta o .bak),
 * contador fica 0 (Sombra bloqueado), nunca crash.
 * Sem arquivo = nunca zerou NESTA versao: save
 * antigo nao prova zerada (ver cabecalho). */
#define ZERADAS_ARQ "sdmc:/real-fighters-zeradas.txt"
#define ZERADAS_TMP "sdmc:/real-fighters-zeradas.tmp"
#define ZERADAS_BAK "sdmc:/real-fighters-zeradas.bak"
static int lerZeradasArquivo(const char*caminho,int*z){
 FILE*f=fopen(caminho,"r");if(!f)return 0;
 char tudo[256];int n=0;size_t lidos;
 while(n<(int)sizeof(tudo)-1&&
  (lidos=fread(tudo+n,1,sizeof(tudo)-1-n,f))>0)n+=(int)lidos;
 int erro=ferror(f);fclose(f);
 if(erro||n<=0||n>=(int)sizeof(tudo)-1)return 0;
 tudo[n]=0;
 const char*p=NULL;
 if(!lerMagic(&p,tudo,"RFZE1"))return 0;int v=-1;
 if(!esperaTexto(&p,"ZERADAS"))return 0;
 if(!lerInteiroSeguro(&p,&v))return 0;
 if(v<0||v>999999)return 0;
 if(*p=='\\r')p++;if(*p!='\\n')return 0;p++;
 if(!lerLinhaChk(&p,tudo))return 0;
 *z=v;return 1;}
static void carregarZeradas(void){
 int z=0;
 if(lerZeradasArquivo(ZERADAS_ARQ,&z)||
    lerZeradasArquivo(ZERADAS_BAK,&z))
  zeradasArcade=z;}
static int salvarZeradas(void){
 char buf[128];
 int n=fmtAnexar(buf,sizeof(buf),0,
  "RFZE1\\nZERADAS %d\\n",zeradasArcade);
 if(n<0)return 0;
 unsigned chk=saveChecksum(buf,n);
 n=fmtAnexar(buf,sizeof(buf),n,"CHK %08x\\n",chk);
 if(n<0)return 0;
 return gravarAtomico(ZERADAS_TMP,ZERADAS_BAK,
  ZERADAS_ARQ,buf,n);}
/* 1x por corrida (derrota/empate/abandonar): recorde""")

# ---------- iniciarEnding: rede de seguranca ----------
rep("""static void iniciarEnding(void){
 endingQuem=ehTime()?timeJog[0]:selJogador;""",
    """static void iniciarEnding(void){
 registrarZeradaArcade(); /* 0.146.0 rede 1x */
 if(zeradaRegistrada&&!zeradaSalva)
  zeradaSalva=salvarZeradas(); /* SD voltou: tenta */
 endingQuem=ehTime()?timeJog[0]:selJogador;""")

# ---------- registrarZeradaArcade (def.) ----------
rep("""/* 0.3.16 ASSOMBRADO (jogavel, CPU ou chefao): copia outro""",
    """/* 0.146.0 conta a zerada EXATAMENTE 1x por corrida
 * do Arcade: so ao vencer a etapa final (chefao
 * derrubado, solo ou time), na transicao pro
 * FIM_LUTA (salva na hora, antes de qualquer A/B)
 * e de novo como rede no iniciarEnding -- a flag
 * zeradaRegistrada (resetada no inicio da corrida)
 * faz a 2a chamada virar nada. Round, revanche,
 * tentar de novo, replay (snapshot, nao simula),
 * attract (VS de vitrine) e PvP nao contam. A 1a
 * zerada libera o Sombra jogavel e arma o aviso;
 * se o SD falhar, vale na sessao e o ending tenta
 * salvar de novo (sem prometer o que nao gravou). */
static void registrarZeradaArcade(void){
 if(zeradaRegistrada||attractAtivo||replayAtivo)return;
 if(modo!=MODO_ARCADE||arcadeIdx<arcadeTotal)return;
 if(!(ehTime()?vencedorTime==0:lut[0].vitorias>=2))return;
 zeradaRegistrada=1;
 if(zeradasArcade<999999)zeradasArcade++;
 sombraLiberadaAgora=zeradasArcade==1;
 zeradaSalva=salvarZeradas();}
/* 0.3.16 ASSOMBRADO (jogavel, CPU ou chefao): copia outro""")

# ---------- transicoes pro FIM_LUTA contam na hora ----------
rep("""     vencedorTime=(timeIdxJog>=tamTime&&timeIdxCpu>=tamTime)?2:
      (timeIdxCpu>=tamTime?0:1);
     fase=FASE_FIM_LUTA;somVitoria();} /* 0.96.0 */""",
    """     vencedorTime=(timeIdxJog>=tamTime&&timeIdxCpu>=tamTime)?2:
      (timeIdxCpu>=tamTime?0:1);
     fase=FASE_FIM_LUTA;registrarZeradaArcade();
     somVitoria();} /* 0.96.0 */""")
rep("""   else if(lut[0].vitorias>=2||lut[1].vitorias>=2){fase=FASE_FIM_LUTA;
    somVitoria();} /* 0.96.0 assinatura dele se ele venceu */""",
    """   else if(lut[0].vitorias>=2||lut[1].vitorias>=2){fase=FASE_FIM_LUTA;
    registrarZeradaArcade(); /* 0.146.0 zerou: salva ja */
    somVitoria();} /* 0.96.0 assinatura dele se ele venceu */""")

# ---------- reset da flag no inicio da corrida ----------
rep("""     if(formatoArcade){modo=MODO_ARCADE;prepararArcade();
      pontosArcade=0;pontosEtapaInicio=0;
      pontosRegistrado=0;pontosNovoIdx=-1;""",
    """     if(formatoArcade){modo=MODO_ARCADE;prepararArcade();
      pontosArcade=0;pontosEtapaInicio=0;
      pontosRegistrado=0;pontosNovoIdx=-1;
      zeradaRegistrada=0;sombraLiberadaAgora=0;""")

# ---------- carga no boot ----------
rep(""" carregarBonecoRec(); /* 0.68.0 sequencias (RFBG1) */""",
    """ carregarBonecoRec(); /* 0.68.0 sequencias (RFBG1) */
 carregarZeradas(); /* 0.146.0 zeradas (RFZE1) */""")

# ---------- trava na selecao: PvP local ----------
rep(""" if(roleta>0){roleta--;
  if(frame%3==0){do{selJogador=rand()%N_SELECAO;}
   while(ehTime()&&jaNoTimeJog(selJogador));mudou=1;}
  if(frame%9==0)somTocar(SOM_MENU_MOVER,-1);}""",
    """ if(roleta>0){roleta--;
  if(frame%3==0){do{selJogador=rand()%N_SELECAO;}
   while((ehTime()&&jaNoTimeJog(selJogador))||
    escolhaBloqueada(selJogador));mudou=1;}
  if(frame%9==0)somTocar(SOM_MENU_MOVER,-1);}""")
rep(""" if(down&KEY_A&&roleta==0){
  if(ehTime()&&!prontoLocal&&selTimeEtapa<tamTime){
   if(jaNoTimeJog(selJogador))somTocar(SOM_MENU_ERRO,-1);""",
    """ if(down&KEY_A&&roleta==0){
  if(escolhaBloqueada(selJogador)&&!prontoLocal){
   /* 0.146.0 Sombra bloqueado: nao confirma */
   selBloqueadoAte=frame+150;
   somTocar(SOM_MENU_ERRO,-1);}
  else if(ehTime()&&!prontoLocal&&selTimeEtapa<tamTime){
   if(jaNoTimeJog(selJogador))somTocar(SOM_MENU_ERRO,-1);""")

# ---------- trava na selecao: normal (todos os modos) ----------
rep("""   if(roleta>0){roleta--;if(frame%9==0)somTocar(SOM_MENU_MOVER,-1);
    if(frame%3==0){do{selJogador=rand()%N_SELECAO;}
     while(ehTime()&&jaNoTimeJog(selJogador));""",
    """   if(roleta>0){roleta--;if(frame%9==0)somTocar(SOM_MENU_MOVER,-1);
    if(frame%3==0){do{selJogador=rand()%N_SELECAO;}
     while((ehTime()&&jaNoTimeJog(selJogador))||
      escolhaBloqueada(selJogador));""")
rep("""    if(down&KEY_A){
     if(ehTime()){
      if(jaNoTimeJog(selJogador))somTocar(SOM_MENU_ERRO,-1);""",
    """    if(down&KEY_A){
     if(escolhaBloqueada(selJogador)){
      /* 0.146.0 Sombra bloqueado em todo modo:
       * solo/time, Arcade/VS/treino/desafios/
       * Sobrevivencia -- nao confirma, avisa */
      selBloqueadoAte=frame+150;
      somTocar(SOM_MENU_ERRO,-1);}
     else if(ehTime()){
      if(jaNoTimeJog(selJogador))somTocar(SOM_MENU_ERRO,-1);""")

# ---------- cadeado por codigo (sem PNG novo) ----------
rep("""static void circuloM(float cx,float cy,float r,u32 c){
 C2D_DrawCircleSolid(SX(cx),SY(cy),0.45f,SW(r),c);}""",
    """static void circuloM(float cx,float cy,float r,u32 c){
 C2D_DrawCircleSolid(SX(cx),SY(cy),0.45f,SW(r),c);}
/* 0.146.0 cadeado do Sombra bloqueado, por codigo
 * (6 primitivas, sem PNG/textura nova): arco +
 * corpo dourado + buraco escuro, centro cx,cy. */
static void cadeadoM(float cx,float cy,float esc){
 u32 ouro=COR(250,204,21);
 linhaM(cx-9*esc,cy-2*esc,cx-9*esc,cy-13*esc,ouro);
 linhaM(cx-9*esc,cy-13*esc,cx+9*esc,cy-13*esc,ouro);
 linhaM(cx+9*esc,cy-13*esc,cx+9*esc,cy-2*esc,ouro);
 rectM(cx-13*esc,cy-3*esc,26*esc,20*esc,ouro);
 circuloM(cx,cy+5*esc,3.4f*esc,COR(30,16,8));
 rectM(cx-1.6f*esc,cy+5*esc,3.2f*esc,7*esc,
  COR(30,16,8));}""")

# ---------- selecao desenhada: bloqueado claro ----------
rep(""" if(cpu==IDX_ASSOMBRADO)
  retratoSombraM(832,12,112,112,skinCpuDraw,COR(248,113,113));""",
    """ if(escolhaBloqueada(selJogador)){ /* 0.146.0 */
  rectM(16,12,112,112,CORA(4,2,12,115));
  cadeadoM(72,72,1.7f);}
 if(cpu==IDX_ASSOMBRADO)
  retratoSombraM(832,12,112,112,skinCpuDraw,COR(248,113,113));""")
rep(""" snprintf(buf,sizeof(buf),"%s - %s",FICHAS[selJogador].apelido,FICHAS[selJogador].titulo);
 textoM(buf,138,488,13,COR(216,180,254),0);""",
    """ if(escolhaBloqueada(selJogador))
  textoM("BLOQUEADO · zere o Arcade pra liberar",
   138,488,13,COR(255,150,150),0);
 else{snprintf(buf,sizeof(buf),"%s - %s",
   FICHAS[selJogador].apelido,FICHAS[selJogador].titulo);
  textoM(buf,138,488,13,COR(216,180,254),0);}""")
rep("""    caixaM(x,y0,38,64,CORA(0,0,0,0),CORA(190,198,220,200));
    if(idx==selJogador){""",
    """    caixaM(x,y0,38,64,CORA(0,0,0,0),CORA(190,198,220,200));
    if(idx==IDX_ASSOMBRADO&&escolhaBloqueada(idx)){
     rectM(x,y0,38,64,CORA(4,2,12,150));
     cadeadoM(x+19,y0+36,0.9f);} /* 0.146.0 */
    if(idx==selJogador){""")
rep(""" if(modo==MODO_PVP&&prontoLocal)
  textoM("PRONTO",138,392,24,COR(74,222,128),0);""",
    """ if(escolhaBloqueada(selJogador)){
  rectM(230,446,500,22,CORA(8,4,24,215));
  textoM("SOMBRA bloqueado: zere o Arcade uma vez "
   "pra liberar",480,462,15,COR(255,170,170),0);}
 if(modo==MODO_PVP&&prontoLocal)
  textoM("PRONTO",138,392,24,COR(74,222,128),0);""")
rep(""" placaMenuM(350,468,260,52,1);
 if(ehTime()&&modo==MODO_PVP){""",
    """ placaMenuM(350,468,260,52,1);
 if(escolhaBloqueada(selJogador)&&!prontoLocal)
  textoM("BLOQUEADO",480,503,26,COR(255,170,170),0);
 else if(ehTime()&&modo==MODO_PVP){""")
rep(""" textoM("versão " VERSAO_JOGO,480,533,12,COR(150,130,185),0);""",
    """ if(frame<selBloqueadoAte){ /* tentou confirmar */
  caixaM(240,404,480,40,CORA(60,8,18,240),
   COR(235,60,60));
  textoM("SOMBRA BLOQUEADO — zere o Arcade uma vez!",
   480,431,19,COR(255,255,255),0);}
 textoM("versão " VERSAO_JOGO,480,533,12,COR(150,130,185),0);""")

# ---------- contador: menu + pontuacoes ----------
rep(""" const char*desc[9]={"1v1 · 2v2 · 3v3 + chefão",""",
    """ char descArcade[48];
 if(zeradasArcade>0)snprintf(descArcade,
  sizeof(descArcade),"zeradas: %d · Sombra liberado",
  zeradasArcade);
 else snprintf(descArcade,sizeof(descArcade),
  "1v1 · 2v2 · 3v3 + chefão");
 const char*desc[9]={descArcade,""")
rep("""   "MELHORES DO ARCADE · SOBREVIVÊNCIA: %d ONDAS · %06d",
   sobrevivenciaRecordeOndas,sobrevivenciaRecordePontos);""",
    """   "MELHORES DO ARCADE · ZERADAS: %d · "
   "SOBREVIVÊNCIA: %d ONDAS · %06d",
   zeradasArcade,sobrevivenciaRecordeOndas,
   sobrevivenciaRecordePontos);""")

# ---------- tela de baixo: bloqueado ----------
rep("""  texto(10,80,0.46f,COR(255,255,255),"Copia o estilo de um lutador");
  texto(10,94,0.46f,COR(255,255,255),"e troca a cada 8s ou 1/3 da vida");""",
    """  if(tela==TELA_SELECAO&&escolhaBloqueada(selJogador)){
   texto(10,80,0.46f,COR(255,170,170),
    "BLOQUEADO: zere o Arcade pra liberar");
   texto(10,94,0.46f,COR(255,255,255),
    "Ele continua o chefão final do Arcade");}
  else{
   texto(10,80,0.46f,COR(255,255,255),
    "Copia o estilo de um lutador");
   texto(10,94,0.46f,COR(255,255,255),
    "e troca a cada 8s ou 1/3 da vida");}""")

# ---------- aviso ao desbloquear: fim da luta + ending ----------
rep("""   else textoM(buf,655,330,22,COR(250,204,21),0);}""",
    """   else textoM(buf,655,330,22,COR(250,204,21),0);
   if(campeao){ /* 0.146.0 zerada contada e salva */
    if(sombraLiberadaAgora)snprintf(buf,sizeof(buf),
     "SOMBRA LIBERADA! Jogável nos modos");
    else snprintf(buf,sizeof(buf),
     "Zeradas do Arcade: %d",zeradasArcade);
    textoM(buf,ehTime()?480:655,ehTime()?198:262,
     ehTime()?19:24,COR(250,204,21),0);}}""")
rep("""  textoM(buf,625,432,26,COR(250,204,21),0);
  if((frame/20)%2==0)""",
    """  textoM(buf,625,432,26,COR(250,204,21),0);
  if(sombraLiberadaAgora){ /* 0.146.0 1a zerada */
   textoContornoM("SOMBRA LIBERADA!",625,472,34,
    COR(250,204,21),COR(90,40,0));
   textoM("Agora ele é jogável em todos os modos.",
    625,498,18,COR(255,255,255),0);}
  else{snprintf(buf,sizeof(buf),
    "Zeradas do Arcade: %d",zeradasArcade);
   textoM(buf,625,472,22,COR(216,180,254),0);}
  if((frame/20)%2==0)""")

# ---------- nome visivel SOMBRA (interno intacto) ----------
rep("Darkness penúltimo > Assombrado chefão",
    "Darkness penúltimo > Sombra chefão")
rep('"Assombrado copia o estilo · cruzado: defenda longe"',
    '"Sombra copia o estilo · cruzado: defenda longe"')
rep('textoM("Assombrado, O Chefão (jogável e final do Arcade)",',
    'textoM("Sombra, O Chefão (final do Arcade · jogável ao zerar)",')
rep('"Assombrado, O Chefão, tomou o trono."',
    '"Sombra, O Chefão, tomou o trono."')
rep('"O Assombrado caiu... e está se desfazendo."',
    '"O Sombra caiu... e está se desfazendo."')
rep('"CHEFÃO FINAL: ASSOMBRADO copia estilos!"',
    '"CHEFÃO FINAL: SOMBRA copia estilos!"')
rep('"ASSOMBRADO copia: %s (troca em ~%ds)"',
    '"SOMBRA copia: %s (troca em ~%ds)"')
rep('"ASSOMBRADO COPIA: %s!"', '"SOMBRA COPIA: %s!"')
rep('"ASSOMBRADO VENCEU"', '"SOMBRA VENCEU"', 2)
rep("VOCÊ DERROTOU O ASSOMBRADO!",
    "VOCÊ DERROTOU O SOMBRA!", 2)
rep('"ONDA %d · ASSOMBRADO"', '"ONDA %d · SOMBRA"')
rep('-> ASSOMBRADO"', '-> SOMBRA"', 2)
rep('"ASSOMBRADO"', '"SOMBRA"', 8)

P.write_text(s)
print("main.c 0.146.0 aplicado:", len(s), "bytes")
