#!/usr/bin/env python3
"""Aplica 0.134.0 CPU LE A GUARDA POR NIVEL (paridade
R36S v2.15.0) sobre a 0.133.0. So decisao da CPU:
frame data/dano/caixa/custo/super canonico intactos,
PvP v3 sem campo novo (SNAP_TAM 201), nenhum PNG."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
p = BASE / "source/main.c"
s = p.read_text()
assert '#define VERSAO_JOGO "0.133.0"' in s


def troca(velho, novo, n=1):
    global s
    assert s.count(velho) == n, (velho[:70], s.count(velho))
    s = s.replace(velho, novo)


troca("/* 3DS 0.133.0 (CPU LE O PLACAR --",
      """/* 3DS 0.134.0 (CPU LE A GUARDA POR NIVEL --
 * paridade R36S v2.15.0, auditoria pos-6/6, partes
 * dificeis primeiro; folha D do Batuta 2/6 e poses
 * restantes do Darkness dependem de aprovacao do
 * Guigo). Era a lacuna depois de kit/castigo/oki/
 * relogio-vida/canto/estado/ameaca/tontura/recurso/
 * placar: o medidor de guarda era o unico lido so
 * em penhasco binario (guarda<30 pressiona/foge/
 * cancela/perfeita desde a 0.38.0) -- oponente com
 * guarda 31, a 2 defendidos da quebra, decidia
 * IDENTICO a guarda cheia 100 (ataca perto base 70,
 * avanca media 78, especial sem os +18 da pressao)
 * e em 29 tudo mudava de uma vez (86/90/+18), tell
 * de robo sem pressao crescente; ela mesma com
 * guarda 31 pulava/soltava especial igual a cheia.
 * A tontura (0.131.0) ja era gradual; a guarda nao.
 * Nivel derivado do estado que ja existe (sem campo
 * novo): 1 = guarda<65, 2 = <50, 3 = <35 (dreno
 * 4-22 por defendido, regen apos 120f sem defender;
 * guarda quebrada = 0, castigo/oki manda sozinho).
 * Oponente descendo: avanca/ataca/hop/corrida/
 * especial que drena/kit que drena/CD/cruzado sobem
 * um fio por nivel, recuo/surpresa caem, super/MAX/
 * forte chamam um fio mais (defendido drena no
 * teto); agarrao (Mushi/Batuta/Nuscas) fura e nao
 * drena: sem bonus de pressao pra ele, igual a
 * tontura. Ela descendo: avanca/ataca/pulo/cruzado/
 * especial/kit punivel descontam, recuo/defesa/
 * defesa perfeita/cancela/esquiva/kit defensivo/
 * recuo pago/rima sobem; fechamento (vida de chip)
 * manda no cuidado (pressao fica) e desespero no
 * relogio respeita metade no neutro. Bonus antigos
 * do <30 continuam e os tetos seguram a soma; CD
 * passa a ser considerado ja no nivel 2 (<50).
 * Provocacao nunca com janela de guarda aberta nem
 * com a propria guarda descendo. So na DECISAO,
 * escala por dificuldade e teto/piso (facil le
 * metade, nunca sempre, nunca zero); attract
 * espelha, treino/PvP nao sorteiam. Frame data/
 * dano/caixas/custos/balanceamento/super canonico
 * (70) intactos, PvP v3 sem campo novo (SNAP_TAM
 * 201, host local), nenhum PNG novo (gfx.zip 397,
 * SystemMode 64MB, RGBA5551, linear ~27MB<32MB),
 * desenho D/HUD retrato Opcao A/logo/banner/icone/
 * magrinho/uma skin/sem raposa/bola roxa/Darkness
 * so garra penultimo + Assombrado chefao intactos.
 * Honestidade: nada de desenho novo -- segue
 * recombinacao fina das poses aprovadas + folha D,
 * nao desenho a mao quadro a quadro padrao KOF
 * 2002, nao e 100% nem igual ao video ainda;
 * restam folha nova do Darkness/Batuta 2/6, vozes
 * reais, rastreador/espacos, subir em bloco/CI/
 * aparelho real. Teste novo
 * tools/test_cpu_guarda_nivel.py. Sem devkitARM
 * local o .cia so sai no CI + 3DS real -- ainda nao
 * e a vez do Guigo testar, sem upload). */
/* 3DS 0.133.0 (CPU LE O PLACAR --""")
troca('#define VERSAO_JOGO "0.133.0"',
      '#define VERSAO_JOGO "0.134.0"')

# helpers da guarda depois do placar
troca("""/* 0.132.0 CPU LE O RECURSO PROPRIO (paridade R36S""",
      """/* 0.134.0 CPU LE A GUARDA POR NIVEL (paridade R36S
 * v2.15.0): nivel do medidor de quem esta em idx --
 * 1 = guarda<65, 2 = <50, 3 = <35; derivado do
 * estado, sem campo novo (PvP v3 intacto). Morto ou
 * guarda quebrada = 0: castigo/oki manda sozinho. */
static int cpuGuardaNivel(int idx){
 Lutador*l=&lut[idx];
 if(l->hp<=0||l->guardaQuebrada>0)return 0;
 if(l->guarda<35)return 3; /* 1-2 defendidos */
 if(l->guarda<50)return 2;
 if(l->guarda<65)return 1;
 return 0;}
/* ajusta chance pela guarda: deltaPressao x nivel do
 * oponente + deltaCuidado x nivel dela, mesma
 * escala/teto do relogio/canto/ameaca/tontura */
static int cpuGuardaAjusta(int chance,int pressao,
    int cuidado,int dif,int deltaPressao,
    int deltaCuidado,int teto){
 chance+=cpuRelogioEscala(deltaPressao*pressao+
  deltaCuidado*cuidado,dif);
 if(chance<3)chance=3;
 if(chance>teto)chance=teto;
 return chance;}
/* 0.132.0 CPU LE O RECURSO PROPRIO (paridade R36S""")

# variaveis na decisao (so lado CPU; attract espelha)
troca(""" int placarPressao=cpuLado?cpuPlacarPressao(idx):0;
 int placarCuidado=cpuLado?cpuPlacarCuidado(idx):0;""",
      """ int placarPressao=cpuLado?cpuPlacarPressao(idx):0;
 int placarCuidado=cpuLado?cpuPlacarCuidado(idx):0;
 /* 0.134.0 guarda por nivel: pressao = oponente
  * descendo (drenar ate quebrar), cuidado = ela
  * descendo. Castigo/oki (tonto/guarda quebrada/
  * caido) manda e zera os dois; fechamento (chip)
  * manda no cuidado, a pressao fica (attract
  * espelha; treino/PvP nao sorteiam) */
 int guardaPressao=cpuLado?cpuGuardaNivel(1-idx):0;
 int guardaCuidado=cpuLado?cpuGuardaNivel(idx):0;
 if(o->tonto>0||o->guardaQuebrada>0||
    o->quedaTimer>0)
  guardaPressao=guardaCuidado=0;
 else if(fechamento)guardaCuidado=0;""")

# MAX: +15% drena mais; MAX nao protege a guarda dela
troca("""   chMaxCpu=cpuPlacarAjusta(chMaxCpu,placarPressao,
    placarCuidado,difCpu,4,2,80);
   if(rand()%100<chMaxCpu)tentarModoMax(idx);}}""",
      """   chMaxCpu=cpuPlacarAjusta(chMaxCpu,placarPressao,
    placarCuidado,difCpu,4,2,80);
   /* 0.134.0 MAX drena a guarda descendo mais
    * rapido; a dela descendo nao se protege */
   chMaxCpu=cpuGuardaAjusta(chMaxCpu,guardaPressao,
    guardaCuidado,difCpu,2,-1,80);
   if(rand()%100<chMaxCpu)tentarModoMax(idx);}}""")

# cancela defesa: guarda propria descendo cancela mais
troca("""  if(rand()%100<cpuPlacarAjusta(cpuRecursoAjusta(
     cpuTonturaAjusta(
     (l->guarda<30?chCancelaBaixa:chCancela)
     [chefaoAtivo?2:optDificuldade],
     0,tonturaCuidado,difCpu,0,3,85),0,
     cpuRecursoEconomia(idx,30),difCpu,0,-2,85),
     0,placarCuidado,difCpu,0,3,85))""",
      """  if(rand()%100<cpuGuardaAjusta(cpuPlacarAjusta(
     cpuRecursoAjusta(
     cpuTonturaAjusta(
     (l->guarda<30?chCancelaBaixa:chCancela)
     [chefaoAtivo?2:optDificuldade],
     0,tonturaCuidado,difCpu,0,3,85),0,
     cpuRecursoEconomia(idx,30),difCpu,0,-2,85),
     0,placarCuidado,difCpu,0,3,85),
     0,guardaCuidado,difCpu,0,3,85))
   /* 0.134.0 guarda descendo: sai da pressao antes
    * do penhasco do <30 (bonus antigo continua) */""")

# CD: considerado ja no nivel 2; pressao drena, cuidado arrisca
troca("  if(defendendo||encurralado||o->guarda<30){",
      """  if(defendendo||encurralado||o->guarda<30||
     guardaPressao>=2){ /* 0.134.0 nivel 2 ja chama */""")
troca("""   if(rand()%100<cpuPlacarAjusta(cpuRecursoAjusta(
    cpuTonturaAjusta(
    cpuAmeacaAjusta(
    cpuCantoAjusta(
    chEmpurrao[chefaoAtivo?2:optDificuldade],
    canto,difCpu,10,0,75),
    ameacaRespeito,difCpu,-3,75),
    tonturaPressao,tonturaCuidado,difCpu,3,-3,75),
    recursoPressao,0,difCpu,3,0,75),
    placarPressao,placarCuidado,difCpu,3,-2,75))""",
      """   if(rand()%100<cpuGuardaAjusta(cpuPlacarAjusta(
    cpuRecursoAjusta(
    cpuTonturaAjusta(
    cpuAmeacaAjusta(
    cpuCantoAjusta(
    chEmpurrao[chefaoAtivo?2:optDificuldade],
    canto,difCpu,10,0,75),
    ameacaRespeito,difCpu,-3,75),
    tonturaPressao,tonturaCuidado,difCpu,3,-3,75),
    recursoPressao,0,difCpu,3,0,75),
    placarPressao,placarCuidado,difCpu,3,-2,75),
    guardaPressao,guardaCuidado,difCpu,3,-2,75))
    /* 0.134.0 CD defendido drena; startup 14 com a
     * propria guarda descendo arrisca */""")

# super neutro: defendido drena no teto
troca("""   chSup=cpuPlacarAjusta(chSup,placarPressao,
    placarCuidado,difCpu,5,3,72);
   if(rand()%100<chSup)iniciarSuper(idx);}}""",
      """   chSup=cpuPlacarAjusta(chSup,placarPressao,
    placarCuidado,difCpu,5,3,72);
   /* 0.134.0 super defendido drena a guarda no
    * teto: contra guarda descendo chama mais */
   chSup=cpuGuardaAjusta(chSup,guardaPressao,
    guardaCuidado,difCpu,2,-1,72);
   if(rand()%100<chSup)iniciarSuper(idx);}}""")

# kits dos 6: so leitura que drena ganha pressao;
# agarrao fura e nao drena (sem bonus), defensiva sobe
troca("""   if(rand()%100<cpuPlacarAjusta(cpuRecursoAjusta(
     cpuTonturaAjusta(
     (leituraD>=2?cpuAmeacaAjusta(
     chDarknessKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chDarknessKit[difCpu]),
     leituraD>=3?tonturaPressao:0,tonturaCuidado,
     difCpu,4,leituraD==1?3:-4,70),
     leituraD>=2?recursoPressao:0,
     cpuRecursoEconomia(idx,leituraD==4?50:20),
     difCpu,3,-3,70),
     leituraD>=2?placarPressao:0,placarCuidado,
     difCpu,3,leituraD==1?3:-2,70)){
     /* 0.133.0 placar no kit */""",
      """   if(rand()%100<cpuGuardaAjusta(cpuPlacarAjusta(
     cpuRecursoAjusta(
     cpuTonturaAjusta(
     (leituraD>=2?cpuAmeacaAjusta(
     chDarknessKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chDarknessKit[difCpu]),
     leituraD>=3?tonturaPressao:0,tonturaCuidado,
     difCpu,4,leituraD==1?3:-4,70),
     leituraD>=2?recursoPressao:0,
     cpuRecursoEconomia(idx,leituraD==4?50:20),
     difCpu,3,-3,70),
     leituraD>=2?placarPressao:0,placarCuidado,
     difCpu,3,leituraD==1?3:-2,70),
     leituraD>=3?guardaPressao:0,guardaCuidado,
     difCpu,2,leituraD==1?3:-2,70)){
     /* 0.134.0 garra/treva drenam; passo e cuidado */""")
troca("""   if(rand()%100<cpuPlacarAjusta(cpuRecursoAjusta(
     cpuTonturaAjusta(
     (leitura>=3?cpuAmeacaAjusta(
     chBatutaKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chBatutaKit[difCpu]),
     (leitura==2||leitura==4)?tonturaPressao:0,
     tonturaCuidado,difCpu,4,leitura==1?3:-4,70),
     leitura>=2?recursoPressao:0,
     cpuRecursoEconomia(idx,
      leitura==4?50:leitura==3?0:20),
     difCpu,3,-3,70),
     leitura>=2?placarPressao:0,placarCuidado,
     difCpu,3,leitura==1?3:-2,70)){
     /* 0.133.0 placar no kit */""",
      """   if(rand()%100<cpuGuardaAjusta(cpuPlacarAjusta(
     cpuRecursoAjusta(
     cpuTonturaAjusta(
     (leitura>=3?cpuAmeacaAjusta(
     chBatutaKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chBatutaKit[difCpu]),
     (leitura==2||leitura==4)?tonturaPressao:0,
     tonturaCuidado,difCpu,4,leitura==1?3:-4,70),
     leitura>=2?recursoPressao:0,
     cpuRecursoEconomia(idx,
      leitura==4?50:leitura==3?0:20),
     difCpu,3,-3,70),
     leitura>=2?placarPressao:0,placarCuidado,
     difCpu,3,leitura==1?3:-2,70),
     (leitura==2||leitura==4)?guardaPressao:0,
     guardaCuidado,difCpu,2,leitura==1?3:-2,70)){
     /* 0.134.0 prensa/punho drenam; agarrao fura */""")
troca("""   if(rand()%100<cpuPlacarAjusta(cpuRecursoAjusta(
     cpuTonturaAjusta(
     (leituraN>=2?cpuAmeacaAjusta(
     chNuscasKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chNuscasKit[difCpu]),
     (leituraN==2||leituraN==4)?tonturaPressao:0,
     tonturaCuidado,difCpu,4,leituraN==1?3:-4,70),
     leituraN>=2?recursoPressao:0,
     cpuRecursoEconomia(idx,leituraN==2?0:20),
     difCpu,3,-3,70),
     leituraN>=2?placarPressao:0,placarCuidado,
     difCpu,3,leituraN==1?3:-2,70)){
     /* 0.133.0 placar no kit */""",
      """   if(rand()%100<cpuGuardaAjusta(cpuPlacarAjusta(
     cpuRecursoAjusta(
     cpuTonturaAjusta(
     (leituraN>=2?cpuAmeacaAjusta(
     chNuscasKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chNuscasKit[difCpu]),
     (leituraN==2||leituraN==4)?tonturaPressao:0,
     tonturaCuidado,difCpu,4,leituraN==1?3:-4,70),
     leituraN>=2?recursoPressao:0,
     cpuRecursoEconomia(idx,leituraN==2?0:20),
     difCpu,3,-3,70),
     leituraN>=2?placarPressao:0,placarCuidado,
     difCpu,3,leituraN==1?3:-2,70),
     (leituraN==2||leituraN==4)?guardaPressao:0,
     guardaCuidado,difCpu,2,leituraN==1?3:-2,70)){
     /* 0.134.0 giro/chute drenam; agarrao fura */""")
troca("""   if(rand()%100<cpuPlacarAjusta(cpuRecursoAjusta(
    cpuTonturaAjusta(
    cpuAmeacaAjusta(
    ((leituraA==2||leituraA==3)?
    cpuCantoAjusta(chAlexKit[difCpu],canto,difCpu,
     -16,10,70):chAlexKit[difCpu]),
    leituraA>=2?ameacaRespeito:0,difCpu,-2,70),
    leituraA>=3?tonturaPressao:0,tonturaCuidado,
    difCpu,2,leituraA==1?3:-2,70),
    leituraA>=2?recursoPressao:0,
    cpuRecursoEconomia(idx,leituraA<=2?20:0),
    difCpu,2,-3,70),
    leituraA>=2?placarPressao:0,placarCuidado,
    difCpu,2,leituraA==1?3:-2,70)){
    /* 0.133.0 placar no kit, Alex metade */""",
      """   if(rand()%100<cpuGuardaAjusta(cpuPlacarAjusta(
    cpuRecursoAjusta(
    cpuTonturaAjusta(
    cpuAmeacaAjusta(
    ((leituraA==2||leituraA==3)?
    cpuCantoAjusta(chAlexKit[difCpu],canto,difCpu,
     -16,10,70):chAlexKit[difCpu]),
    leituraA>=2?ameacaRespeito:0,difCpu,-2,70),
    leituraA>=3?tonturaPressao:0,tonturaCuidado,
    difCpu,2,leituraA==1?3:-2,70),
    leituraA>=2?recursoPressao:0,
    cpuRecursoEconomia(idx,leituraA<=2?20:0),
    difCpu,2,-3,70),
    leituraA>=2?placarPressao:0,placarCuidado,
    difCpu,2,leituraA==1?3:-2,70),
    leituraA>=3?guardaPressao:0,guardaCuidado,
    difCpu,1,leituraA==1?3:-1,70)){
    /* 0.134.0 costas/avanco drenam metade */""")
troca("""   if(rand()%100<cpuPlacarAjusta(cpuRecursoAjusta(
     cpuTonturaAjusta(
     ((leituraP==1||leituraP==3)?
     cpuAmeacaAjusta(chPiuKit[difCpu],ameacaRespeito,
      difCpu,-2,70):chPiuKit[difCpu]),
     (leituraP==1||leituraP==3)?tonturaPressao:0,
     tonturaCuidado,difCpu,2,
     (leituraP==1||leituraP==3)?-2:3,70),
     (leituraP==1||leituraP==3)?recursoPressao:0,
     cpuRecursoEconomia(idx,
      (leituraP==2||leituraP==3)?20:0),
     difCpu,2,-3,70),
     (leituraP==1||leituraP==3)?placarPressao:0,
     placarCuidado,difCpu,2,
     (leituraP==1||leituraP==3)?-2:3,70)){
     /* 0.133.0 placar no kit, Piu metade */""",
      """   if(rand()%100<cpuGuardaAjusta(cpuPlacarAjusta(
     cpuRecursoAjusta(
     cpuTonturaAjusta(
     ((leituraP==1||leituraP==3)?
     cpuAmeacaAjusta(chPiuKit[difCpu],ameacaRespeito,
      difCpu,-2,70):chPiuKit[difCpu]),
     (leituraP==1||leituraP==3)?tonturaPressao:0,
     tonturaCuidado,difCpu,2,
     (leituraP==1||leituraP==3)?-2:3,70),
     (leituraP==1||leituraP==3)?recursoPressao:0,
     cpuRecursoEconomia(idx,
      (leituraP==2||leituraP==3)?20:0),
     difCpu,2,-3,70),
     (leituraP==1||leituraP==3)?placarPressao:0,
     placarCuidado,difCpu,2,
     (leituraP==1||leituraP==3)?-2:3,70),
     (leituraP==1||leituraP==3)?guardaPressao:0,
     guardaCuidado,difCpu,1,
     (leituraP==1||leituraP==3)?-1:3,70)){
     /* 0.134.0 nota/pandeiro drenam metade */""")
troca("""   if(rand()%100<cpuPlacarAjusta(cpuRecursoAjusta(
    cpuTonturaAjusta(
    cpuAmeacaAjusta(
    ((leituraM==2||leituraM==3)?
    cpuCantoAjusta(chMushiKit[difCpu],canto,difCpu,
     -16,0,70):chMushiKit[difCpu]),
    leituraM>=2?ameacaRespeito:0,difCpu,-4,70),
    leituraM==4?tonturaPressao:0,tonturaCuidado,
    difCpu,4,leituraM==1?3:-4,70),
    leituraM>=2?recursoPressao:0,
    cpuRecursoEconomia(idx,leituraM==3?25:
     leituraM==4?0:20),
    difCpu,3,-3,70),
    leituraM>=2?placarPressao:0,placarCuidado,
    difCpu,3,leituraM==1?3:-2,70)){
    /* 0.133.0 placar no kit */""",
      """   if(rand()%100<cpuGuardaAjusta(cpuPlacarAjusta(
    cpuRecursoAjusta(
    cpuTonturaAjusta(
    cpuAmeacaAjusta(
    ((leituraM==2||leituraM==3)?
    cpuCantoAjusta(chMushiKit[difCpu],canto,difCpu,
     -16,0,70):chMushiKit[difCpu]),
    leituraM>=2?ameacaRespeito:0,difCpu,-4,70),
    leituraM==4?tonturaPressao:0,tonturaCuidado,
    difCpu,4,leituraM==1?3:-4,70),
    leituraM>=2?recursoPressao:0,
    cpuRecursoEconomia(idx,leituraM==3?25:
     leituraM==4?0:20),
    difCpu,3,-3,70),
    leituraM>=2?placarPressao:0,placarCuidado,
    difCpu,3,leituraM==1?3:-2,70),
    leituraM==4?guardaPressao:0,guardaCuidado,
    difCpu,2,leituraM==1?3:-2,70)){
    /* 0.134.0 so o tremor drena; agarrao fura */""")

# defesa: esquiva/anti-aereo/reacao/perfeita/fuga
troca("""        cpuRelogioEscala(6*tonturaCuidado+
         3*placarCuidado,dif)&& /* 0.133.0 rola fora */""",
      """        cpuRelogioEscala(6*tonturaCuidado+
         3*placarCuidado+6*guardaCuidado,dif)&&
        /* 0.134.0 guarda descendo rola pra fora */""")
troca("""      int chAa=cpuPlacarAjusta(cpuTonturaAjusta(
       cpuRelogioAjusta(chAA[dif],regime,dif,7,-5,88),
       tonturaPressao,tonturaCuidado,dif,3,-2,88),
       placarPressao,placarCuidado,dif,2,1,88);
       /* 0.133.0 nao deixa pular no match point */""",
      """      int chAa=cpuGuardaAjusta(cpuPlacarAjusta(
       cpuTonturaAjusta(
       cpuRelogioAjusta(chAA[dif],regime,dif,7,-5,88),
       tonturaPressao,tonturaCuidado,dif,3,-2,88),
       placarPressao,placarCuidado,dif,2,1,88),
       guardaPressao,guardaCuidado,dif,2,-2,88);
       /* 0.134.0 anti-aereo limpo drena na defesa */""")
troca("""     chance=cpuPlacarAjusta(cpuTonturaAjusta(
      cpuAmeacaAjusta(
      cpuRelogioAjusta(chance,regime,dif,5,-3,88),
      ameacaCpu,dif,3,88),
      0,tonturaCuidado,dif,0,3,88),
      0,placarCuidado,dif,0,3,88);
      /* 0.133.0 defende o match point contra */""",
      """     chance=cpuGuardaAjusta(cpuPlacarAjusta(
      cpuTonturaAjusta(
      cpuAmeacaAjusta(
      cpuRelogioAjusta(chance,regime,dif,5,-3,88),
      ameacaCpu,dif,3,88),
      0,tonturaCuidado,dif,0,3,88),
      0,placarCuidado,dif,0,3,88),
      0,guardaCuidado,dif,0,3,88);
      /* 0.134.0 guarda descendo defende mais certo */""")
troca("""       else if(l->iaAntiAereo!=3&&rand()%100<
        (dif==2?45:dif==1?30:15)+(l->guarda<30?25:0)-
        (canto<0?20:0)){ /* 0.127.0 encurralada:
        * dash pra tras e a parede, defende mais */""",
      """       else if(l->iaAntiAereo!=3&&rand()%100<
        (dif==2?45:dif==1?30:15)+(l->guarda<30?25:0)+
        cpuRelogioEscala(4*guardaCuidado,dif)-
        (canto<0?20:0)){ /* 0.134.0 foge descendo;
        * encurralada dash e parede, defende */""")
troca("""         cpuRelogioEscala(2*tonturaCuidado+
          2*placarCuidado,dif)){ /* 0.133.0 perfeita */""",
      """         cpuRelogioEscala(2*tonturaCuidado+
          2*placarCuidado+2*guardaCuidado,dif)){
          /* 0.134.0 perfeita drena metade: tenta */""")

# neutro: avanca/recua/ataca por nivel (desespero metade)
troca("""    int avancaLonge=cpuPlacarAjusta(cpuRecursoAjusta(
     cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?96:90,
      regime,dif,-18,6,97),canto,dif,4,2,97),
     ameacaRespeito,dif,regime<0?-1:-2,97),
     tonturaPressao,tonturaCuidado,dif,2,-2,97),
     recursoPressao,0,dif,2,0,97),
     placarPressao,placarCuidado,dif,2,-2,97);
     /* 0.133.0 fecha avancando; contra, solido */""",
      """    int avancaLonge=cpuGuardaAjusta(cpuPlacarAjusta(
     cpuRecursoAjusta(
     cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?96:90,
      regime,dif,-18,6,97),canto,dif,4,2,97),
     ameacaRespeito,dif,regime<0?-1:-2,97),
     tonturaPressao,tonturaCuidado,dif,2,-2,97),
     recursoPressao,0,dif,2,0,97),
     placarPressao,placarCuidado,dif,2,-2,97),
     guardaPressao,guardaCuidado,dif,2,
     regime<0?-1:-2,97);
     /* 0.134.0 fecha a guarda avancando */""")
troca("""     cpuRelogioEscala(4*tonturaCuidado-
      3*tonturaPressao-3*recursoPressao+
      3*placarCuidado-3*placarPressao,dif):0);
     /* 0.133.0 recuo longe le o placar */""",
      """     cpuRelogioEscala(4*tonturaCuidado-
      3*tonturaPressao-3*recursoPressao+
      3*placarCuidado-3*placarPressao+
      3*guardaCuidado-3*guardaPressao,dif):0);
     /* 0.134.0 recuo longe le a guarda */""")
troca("""    int avancaMedia=cpuPlacarAjusta(cpuRecursoAjusta(
     cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?90:78,
      regime,dif,-14,10,95),canto,dif,6,4,96),
     ameacaRespeito,dif,regime<0?-1:-3,96),
     tonturaPressao,tonturaCuidado,dif,3,-3,96),
     recursoPressao,0,dif,3,0,96),
     placarPressao,placarCuidado,dif,3,-2,96);
     /* 0.133.0 avanca pra fechar; contra, solido */""",
      """    int avancaMedia=cpuGuardaAjusta(cpuPlacarAjusta(
     cpuRecursoAjusta(
     cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?90:78,
      regime,dif,-14,10,95),canto,dif,6,4,96),
     ameacaRespeito,dif,regime<0?-1:-3,96),
     tonturaPressao,tonturaCuidado,dif,3,-3,96),
     recursoPressao,0,dif,3,0,96),
     placarPressao,placarCuidado,dif,3,-2,96),
     guardaPressao,guardaCuidado,dif,2,
     regime<0?-1:-2,96);
     /* 0.134.0 avanca pra drenar; descendo, solido */""")
troca("""    int recuaMedia=cpuPlacarAjusta(cpuRecursoAjusta(
     cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?6:10,
      regime,dif,8,-6,24),canto,dif,-6,-4,24),
     canto>0?0:ameacaRespeito,dif,regime<0?2:5,24),
     tonturaPressao,canto>0?0:tonturaCuidado,dif,
     -3,5,24),canto>0?0:recursoPressao,0,dif,
     -3,0,24),canto>0?0:placarPressao,
     canto>0?0:placarCuidado,dif,-3,3,24);
     /* 0.133.0 nao recua fechando; respira contra */""",
      """    int recuaMedia=cpuGuardaAjusta(cpuPlacarAjusta(
     cpuRecursoAjusta(
     cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?6:10,
      regime,dif,8,-6,24),canto,dif,-6,-4,24),
     canto>0?0:ameacaRespeito,dif,regime<0?2:5,24),
     tonturaPressao,canto>0?0:tonturaCuidado,dif,
     -3,5,24),canto>0?0:recursoPressao,0,dif,
     -3,0,24),canto>0?0:placarPressao,
     canto>0?0:placarCuidado,dif,-3,3,24),
     canto>0?0:guardaPressao,
     canto>0?0:guardaCuidado,dif,-2,3,24);
     /* 0.134.0 nao devolve a pressao de guarda */""")
troca("""    int atacaPerto=cpuPlacarAjusta(cpuRecursoAjusta(
     cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?86:70,
      regime,dif,-16,12,92),canto,dif,8,4,94),
     ameacaRespeito,dif,
     regime<0?(l->quem==3?0:-1):(l->quem==3?-1:-3),94),
     tonturaPressao,tonturaCuidado,dif,
     l->quem==3?2:4,l->quem==3?-2:-4,94),
     recursoPressao,0,dif,l->quem==3?2:3,0,94),
     placarPressao,placarCuidado,dif,
     l->quem==3?2:3,l->quem==3?-1:-2,94);
     /* 0.133.0 ataca pra fechar, Piu metade */""",
      """    int atacaPerto=cpuGuardaAjusta(cpuPlacarAjusta(
     cpuRecursoAjusta(
     cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?86:70,
      regime,dif,-16,12,92),canto,dif,8,4,94),
     ameacaRespeito,dif,
     regime<0?(l->quem==3?0:-1):(l->quem==3?-1:-3),94),
     tonturaPressao,tonturaCuidado,dif,
     l->quem==3?2:4,l->quem==3?-2:-4,94),
     recursoPressao,0,dif,l->quem==3?2:3,0,94),
     placarPressao,placarCuidado,dif,
     l->quem==3?2:3,l->quem==3?-1:-2,94),
     guardaPressao,guardaCuidado,dif,
     l->quem==3?1:2,
     regime<0?-1:(l->quem==3?-1:-2),94);
     /* 0.134.0 ataca pra quebrar, Piu metade */""")
troca("""    int recuaPerto=cpuPlacarAjusta(cpuRecursoAjusta(
     cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?8:14,
      regime,dif,8,-8,26),canto,dif,-10,-6,26),
     canto>0?0:ameacaRespeito,dif,regime<0?2:5,26),
     tonturaPressao,canto>0?0:tonturaCuidado,dif,
     -4,5,26),canto>0?0:recursoPressao,0,dif,
     -3,0,26),canto>0?0:placarPressao,
     canto>0?0:placarCuidado,dif,-3,3,26);
     /* 0.133.0 recuo perto le o placar */""",
      """    int recuaPerto=cpuGuardaAjusta(cpuPlacarAjusta(
     cpuRecursoAjusta(
     cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?8:14,
      regime,dif,8,-8,26),canto,dif,-10,-6,26),
     canto>0?0:ameacaRespeito,dif,regime<0?2:5,26),
     tonturaPressao,canto>0?0:tonturaCuidado,dif,
     -4,5,26),canto>0?0:recursoPressao,0,dif,
     -3,0,26),canto>0?0:placarPressao,
     canto>0?0:placarCuidado,dif,-3,3,26),
     canto>0?0:guardaPressao,
     canto>0?0:guardaCuidado,dif,-2,3,26);
     /* 0.134.0 recuo perto le a guarda */""")
troca("""       rand()%100<(dif==0?18:dif==1?32:48)+
        cpuRelogioEscala(8*tonturaCuidado+
         6*placarCuidado,dif)){ /* 0.133.0 sai */""",
      """       rand()%100<(dif==0?18:dif==1?32:48)+
        cpuRelogioEscala(8*tonturaCuidado+
         6*placarCuidado+6*guardaCuidado,dif)){
         /* 0.134.0 guarda baixa sai mais */""")

# hop / pulo longe / especial / forte
troca("""    if(dist>105&&dist<215&&r<cpuPlacarAjusta(
       cpuRecursoAjusta(
       cpuTonturaAjusta(
       cpuAmeacaAjusta(
       cpuCantoAjusta(
       cpuRelogioAjusta(dif==0?10:dif==1?22:32,
        regime,dif,-8,10,45),canto,dif,-12,8,50),
       ameacaRespeito,dif,-4,50),
       tonturaPressao,tonturaCuidado,dif,2,-4,50),
       recursoPressao,0,dif,2,0,50),
       placarPressao,placarCuidado,dif,2,-3,50)){""",
      """    if(dist>105&&dist<215&&r<cpuGuardaAjusta(
       cpuPlacarAjusta(
       cpuRecursoAjusta(
       cpuTonturaAjusta(
       cpuAmeacaAjusta(
       cpuCantoAjusta(
       cpuRelogioAjusta(dif==0?10:dif==1?22:32,
        regime,dif,-8,10,45),canto,dif,-12,8,50),
       ameacaRespeito,dif,-4,50),
       tonturaPressao,tonturaCuidado,dif,2,-4,50),
       recursoPressao,0,dif,2,0,50),
       placarPressao,placarCuidado,dif,2,-3,50),
       guardaPressao,guardaCuidado,dif,1,-2,50)){
       /* 0.134.0 hop fecha; descendo nao pula */""")
troca("""    else if(dist>=215&&r<cpuPlacarAjusta(
       cpuTonturaAjusta(
       cpuAmeacaAjusta(
       cpuCantoAjusta(
       cpuRelogioAjusta(dif==0?6:14,
        regime,dif,-6,10,30),canto,dif,-6,6,36),
       ameacaRespeito,dif,-4,36),
       tonturaPressao,tonturaCuidado,dif,2,-4,36),
       placarPressao,placarCuidado,dif,1,-2,36)){""",
      """    else if(dist>=215&&r<cpuGuardaAjusta(
       cpuPlacarAjusta(
       cpuTonturaAjusta(
       cpuAmeacaAjusta(
       cpuCantoAjusta(
       cpuRelogioAjusta(dif==0?6:14,
        regime,dif,-6,10,30),canto,dif,-6,6,36),
       ameacaRespeito,dif,-4,36),
       tonturaPressao,tonturaCuidado,dif,2,-4,36),
       placarPressao,placarCuidado,dif,1,-2,36),
       0,guardaCuidado,dif,0,-2,36)){
       /* 0.134.0 pulo longe com guarda baixa nao */""")
troca("""    if(!cima&&r<cpuPlacarAjusta(cpuRecursoAjusta(
       cpuTonturaAjusta(
       cpuAmeacaAjusta(""",
      """    if(!cima&&r<cpuGuardaAjusta(cpuPlacarAjusta(
       cpuRecursoAjusta(
       cpuTonturaAjusta(
       cpuAmeacaAjusta(""")
troca("""       placarPressao,placarCuidado,dif,
       (l->quem==3||l->quem==5)?1:2,
       (l->quem==3||l->quem==5)?-1:-2,72)&&
       /* 0.133.0 especial fecha; contra, solido */""",
      """       placarPressao,placarCuidado,dif,
       (l->quem==3||l->quem==5)?1:2,
       (l->quem==3||l->quem==5)?-1:-2,72),
       guardaPressao,guardaCuidado,dif,
       (l->quem==3||l->quem==5)?1:2,
       regime<0?-1:((l->quem==3||l->quem==5)?-1:-2),
       72)&&
       /* 0.134.0 especial que drena fecha a guarda */""")
troca("""     int forteCpu=l->energia>=50&&rand()%100<
      cpuPlacarAjusta(cpuRecursoAjusta(
       cpuTonturaAjusta(
       cpuAmeacaAjusta(
       cpuRelogioAjusta(35,regime,dif,-18,20,70),
       ameacaRespeito,dif,-4,70),
       tonturaPressao,tonturaCuidado,dif,4,-4,70),
       recursoPressao,cpuRecursoEconomia(idx,50),
       dif,3,-6,70),placarPressao,placarCuidado,
       dif,3,2,70)+""",
      """     int forteCpu=l->energia>=50&&rand()%100<
      cpuGuardaAjusta(cpuPlacarAjusta(
      cpuRecursoAjusta(
       cpuTonturaAjusta(
       cpuAmeacaAjusta(
       cpuRelogioAjusta(35,regime,dif,-18,20,70),
       ameacaRespeito,dif,-4,70),
       tonturaPressao,tonturaCuidado,dif,4,-4,70),
       recursoPressao,cpuRecursoEconomia(idx,50),
       dif,3,-6,70),placarPressao,placarCuidado,
       dif,3,2,70),guardaPressao,guardaCuidado,
       dif,2,-2,70)+
      /* 0.134.0 forte defendido drena no teto */""")

# unico/direcional/recuo/rima/provocacao: fatias do r
troca("""       cpuRelogioEscala(2*tonturaPressao-
        2*tonturaCuidado+2*recursoPressao+
        2*placarPressao-2*placarCuidado,dif)&&
       /* 0.133.0 costas fecha; contra arrisca menos */""",
      """       cpuRelogioEscala(2*tonturaPressao-
        2*tonturaCuidado+2*recursoPressao+
        2*placarPressao-2*placarCuidado+
        2*guardaPressao-2*guardaCuidado,dif)&&
       /* 0.134.0 costas drena; descendo arrisca menos */""")
troca("""       cpuRelogioEscala(2*placarPressao-
        2*placarCuidado,dif)&&
       /* 0.133.0 arremesso le o placar */""",
      """       cpuRelogioEscala(2*placarPressao-
        2*placarCuidado-2*guardaCuidado,dif)&&
       /* 0.134.0 arremesso fura: so cuidado */""")
troca("""       cpuRelogioEscala(2*recursoPressao+
        2*placarPressao-2*placarCuidado,dif)&&
       /* 0.133.0 agarrao fecha; contra, solido */""",
      """       cpuRelogioEscala(2*recursoPressao+
        2*placarPressao-2*placarCuidado-
        2*guardaCuidado,dif)&&
       /* 0.134.0 agarrao fura: so cuidado */""")
troca("""       cpuRelogioEscala(2*placarPressao-
        2*placarCuidado,dif)&&
       /* 0.133.0 teleporte le o placar */""",
      """       cpuRelogioEscala(2*placarPressao-
        2*placarCuidado-2*guardaCuidado,dif)&&
       /* 0.134.0 teleporte nao drena: so cuidado */""")
troca("""       cpuRelogioEscala(2*placarPressao-
        2*placarCuidado,dif)&&
       /* 0.133.0 agarrao giratorio le o placar */""",
      """       cpuRelogioEscala(2*placarPressao-
        2*placarCuidado-2*guardaCuidado,dif)&&
       /* 0.134.0 agarrao giratorio fura: cuidado */""")
troca("""       r<80-cpuRelogioEscala(2*recursoPressao+
        2*placarPressao-2*placarCuidado,dif)&&
       /* 0.133.0 rima cura contra; nao enrola fechando */""",
      """       r<80-cpuRelogioEscala(2*recursoPressao+
        2*placarPressao-2*placarCuidado+
        2*guardaPressao-2*guardaCuidado,dif)&&
       /* 0.134.0 rima com guarda descendo; nao enrola
        * com a janela de quebra aberta */""")
troca("""       tonturaPressao==0&&tonturaCuidado==0&&
       /* 0.131.0 nao provoca com janela de tontura
        * aberta nem quase tonta */""",
      """       tonturaPressao==0&&tonturaCuidado==0&&
       guardaPressao==0&&guardaCuidado==0&&
       /* 0.134.0 nao provoca com janela de guarda
        * aberta nem com a propria descendo */""")
troca("""       cpuRelogioEscala(2*((l->quem==4?0:
        tonturaPressao)-tonturaCuidado+
        recursoPressao-
        cpuRecursoEconomia(idx,20)+
        placarPressao-placarCuidado),dif)&&
       /* 0.133.0 direcional de 20 le o placar */""",
      """       cpuRelogioEscala(2*((l->quem==4?0:
        tonturaPressao)-tonturaCuidado+
        recursoPressao-
        cpuRecursoEconomia(idx,20)+
        placarPressao-placarCuidado+
        (l->quem==4?0:guardaPressao)-
        guardaCuidado),dif)&&
       /* 0.134.0 direcional drena (agarrao do Mushi
        * fura: sem pressao pra ele) */""")
troca("""       r<96-cpuRelogioEscala(2*recursoPressao+
        2*cpuRecursoEconomia(idx,20)+
        2*placarPressao-2*placarCuidado,dif)&&
       /* 0.133.0 recuo pago: nao fechando, sim contra */""",
      """       r<96-cpuRelogioEscala(2*recursoPressao+
        2*cpuRecursoEconomia(idx,20)+
        2*placarPressao-2*placarCuidado+
        2*guardaPressao-2*guardaCuidado,dif)&&
       /* 0.134.0 recuo pago: descendo sim, drenando nao */""")

# cruzado/surpresa/corrida/super cancel
troca("""      cpuRelogioEscala(3*tonturaPressao+
       3*recursoPressao+3*placarPressao,dif)+
      cpuRelogioEscala(4*tonturaCuidado+
       4*placarCuidado,dif);
      /* 0.133.0 cruzado fecha; contra nao arrisca */""",
      """      cpuRelogioEscala(3*tonturaPressao+
       3*recursoPressao+3*placarPressao+
       3*guardaPressao,dif)+
      cpuRelogioEscala(4*tonturaCuidado+
       4*placarCuidado+4*guardaCuidado,dif);
      /* 0.134.0 cruzado drena; descendo nao arrisca */""")
troca("""       cpuRelogioEscala(tonturaCuidado+
        recursoPressao+placarPressao+
        placarCuidado,dif)&&
       !dirTras&&!cima){ /* 0.133.0 surpresa nunca
        * e o plano em match point */""",
      """       cpuRelogioEscala(tonturaCuidado+
        recursoPressao+placarPressao+
        placarCuidado+guardaCuidado,dif)&&
       !dirTras&&!cima){ /* 0.134.0 surpresa com a
        * guarda descendo nunca e o plano */""")
troca("""        8*ameacaRespeito+8*tonturaCuidado-
        8*tonturaPressao-8*recursoPressao-
        8*placarPressao+4*placarCuidado,dif):0)||
        /* 0.133.0 corre pra fechar; contra, contida */""",
      """        8*ameacaRespeito+8*tonturaCuidado-
        8*tonturaPressao-8*recursoPressao-
        8*placarPressao+4*placarCuidado-
        8*guardaPressao+8*guardaCuidado,dif):0)||
        /* 0.134.0 corre pra drenar; descendo, contida */""")
troca("""     if(rand()%100<cpuPlacarAjusta(cpuRecursoAjusta(
        cpuTonturaAjusta(
        ((canto>0&&(l->quem==4||
        l->quem==5)&&o->tonto==0&&
        o->guardaQuebrada==0)?
       cpuCantoAjusta(chSuperCancel[dif],canto,dif,
        -14,0,62):chSuperCancel[dif]),
        tonturaPressao,tonturaCuidado,dif,4,-2,72),
        recursoPressao,0,dif,3,0,72),
        placarPressao,placarCuidado,dif,4,2,72))
      iniciarSuper(idx); /* 0.133.0 cancel fecha */}""",
      """     if(rand()%100<cpuGuardaAjusta(cpuPlacarAjusta(
        cpuRecursoAjusta(
        cpuTonturaAjusta(
        ((canto>0&&(l->quem==4||
        l->quem==5)&&o->tonto==0&&
        o->guardaQuebrada==0)?
       cpuCantoAjusta(chSuperCancel[dif],canto,dif,
        -14,0,62):chSuperCancel[dif]),
        tonturaPressao,tonturaCuidado,dif,4,-2,72),
        recursoPressao,0,dif,3,0,72),
        placarPressao,placarCuidado,dif,4,2,72),
        guardaPressao,guardaCuidado,dif,2,-1,72))
      iniciarSuper(idx); /* 0.134.0 cancel drena */}""")

p.write_text(s)
print("0.134.0 aplicado")
