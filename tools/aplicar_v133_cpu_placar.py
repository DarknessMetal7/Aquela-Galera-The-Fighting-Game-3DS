#!/usr/bin/env python3
"""Aplica 0.133.0 CPU LE O PLACAR (paridade R36S
v2.14.0) sobre a 0.132.0. So decisao da CPU: frame
data/dano/caixa/custo/super canonico intactos, PvP
v3 sem campo novo (SNAP_TAM 201), nenhum PNG."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
p = BASE / "source/main.c"
s = p.read_text()
assert '#define VERSAO_JOGO "0.132.0"' in s


def troca(velho, novo, n=1):
    global s
    assert s.count(velho) == n, (velho[:70], s.count(velho))
    s = s.replace(velho, novo)


troca("/* 3DS 0.132.0 (CPU LE O RECURSO PROPRIO --",
      """/* 3DS 0.133.0 (CPU LE O PLACAR -- paridade R36S
 * v2.14.0, auditoria pos-6/6, partes dificeis
 * primeiro; folha D do Batuta 2/6 e poses restantes
 * do Darkness dependem de aprovacao do Guigo). Era
 * a lacuna depois de kit/castigo/oki/relogio-vida/
 * canto/estado/ameaca/tontura/recurso: a decisao da
 * CPU nao lia vitorias nem timeIdx nenhuma vez --
 * 0-0, match point dela (1-0), match point contra
 * (0-1) e round decisivo (1-1) jogavam identico,
 * provocava no match point, esperava 5-10s pra
 * decidir o super num round que fecha a luta e a
 * economia do recurso (0.132.0) guardava o super
 * pra um round que pode nao existir. Agora dois
 * niveis derivados do estado que ja existe (sem
 * campo novo): PRESSAO = ela fecha a luta vencendo
 * este round (solo vitorias==1; time oponente no
 * ultimo lutador), CUIDADO = ela perde a luta
 * perdendo este round (solo oponente com 1; time
 * ela no ultimo); decisivo = os dois. Sobrevivencia
 * (1 round/onda) fica fora. So na DECISAO, escala
 * por dificuldade e teto/piso (nunca sempre, nunca
 * zero): pressao avanca/ataca/hop/especial/kit
 * ofensivo/CD/cruzado/corrida sobem, recuo/surpresa
 * caem e super/MAX/forte gastam pra fechar;
 * cuidado joga solido -- avanca/ataca/hop/kit
 * ofensivo/cruzado descontam um fio, recuo/defesa/
 * defesa perfeita/cancela/esquiva/kit defensivo
 * sobem, mas super/MAX/forte tambem sobem (recurso
 * guardado nao serve se a luta acaba) e a economia
 * do recurso relaxa 1 nivel em qualquer match
 * point; decisivo soma os dois (pressao solida,
 * gasta, defende, sem firula). Provocacao nunca
 * sai em match point; espera do super/MAX limita
 * em 181/151f pra decisao existir no round.
 * Castigo/oki seguem com ferramenta propria e os
 * tetos seguram o empilhamento. Frame data/dano/
 * caixas/custos/balanceamento/super canonico (70)
 * intactos, PvP v3 sem campo novo (SNAP_TAM 201,
 * host local), nenhum PNG novo (gfx.zip 397,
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
 * tools/test_cpu_placar.py. Sem devkitARM local o
 * .cia so sai no CI + 3DS real -- ainda nao e a vez
 * do Guigo testar, sem upload). */
/* 3DS 0.132.0 (CPU LE O RECURSO PROPRIO --""")
troca('#define VERSAO_JOGO "0.132.0"',
      '#define VERSAO_JOGO "0.133.0"')

# helpers do placar ANTES do recurso (a economia le)
troca("""/* 0.132.0 CPU LE O RECURSO PROPRIO (paridade R36S""",
"""/* 0.133.0 CPU LE O PLACAR (paridade R36S v2.14.0):
 * pressao = ela fecha a luta vencendo este round
 * (solo: vitorias==1, primeiro a 2; time: oponente
 * no ultimo lutador); cuidado = ela perde a luta
 * perdendo este round (solo: oponente com 1; time:
 * ela no ultimo). Decisivo = os dois. Derivado do
 * estado, sem campo novo (PvP v3 intacto);
 * sobrevivencia (1 round/onda) nao tem match point. */
static int cpuPlacarPressao(int idx){
 if(lut[idx].hp<=0||lut[1-idx].hp<=0||
    sobrevivenciaAtivo)return 0;
 if(ehTime())return (idx==0?timeIdxCpu:timeIdxJog)
  >=tamTime-1;
 return lut[idx].vitorias==1;}
static int cpuPlacarCuidado(int idx){
 if(lut[idx].hp<=0||lut[1-idx].hp<=0||
    sobrevivenciaAtivo)return 0;
 if(ehTime())return (idx==0?timeIdxJog:timeIdxCpu)
  >=tamTime-1;
 return lut[1-idx].vitorias==1;}
/* ajusta chance pelo placar: deltaPressao x pressao
 * + deltaCuidado x cuidado, mesma escala/teto do
 * relogio/canto/ameaca/tontura/recurso */
static int cpuPlacarAjusta(int chance,int pressao,
    int cuidado,int dif,int deltaPressao,
    int deltaCuidado,int teto){
 chance+=cpuRelogioEscala(deltaPressao*pressao+
  deltaCuidado*cuidado,dif);
 if(chance<3)chance=3;
 if(chance>teto)chance=teto;
 return chance;}
/* 0.132.0 CPU LE O RECURSO PROPRIO (paridade R36S""")

# economia relaxa 1 nivel em match point
troca("""static int cpuRecursoEconomia(int idx,int custo){
 Lutador*l=&lut[idx];
 if(l->hp<=0||custo<=0)return 0;
 if(l->energia>=SUPER_CUSTO)
  return l->energia-custo<SUPER_CUSTO?2:0;
 if(l->maxTimer>0)return 0; /* janela do MAX manda */
 if(l->energia>=MAX_CUSTO)
  return custo>=MAX_CUSTO?2:1;
 return 0;}""",
"""static int cpuRecursoEconomia(int idx,int custo){
 Lutador*l=&lut[idx];int eco;
 if(l->hp<=0||custo<=0)return 0;
 if(l->energia>=SUPER_CUSTO)
  eco=l->energia-custo<SUPER_CUSTO?2:0;
 else if(l->maxTimer>0)return 0; /* MAX manda */
 else if(l->energia>=MAX_CUSTO)
  eco=custo>=MAX_CUSTO?2:1;
 else return 0;
 /* 0.133.0 match point (dela, contra ou decisivo):
  * guardar o super pra um round que pode nao
  * existir vale menos -- economia relaxa 1 nivel */
 if(eco>0&&(cpuPlacarPressao(idx)||
    cpuPlacarCuidado(idx)))eco--;
 return eco;}""")

# variaveis na decisao (so lado CPU; attract espelha)
troca(""" int recursoPressao=cpuLado?cpuRecursoPressao(idx):0;
 if(fechamento||o->tonto>0||o->guardaQuebrada>0||
    o->quedaTimer>0)recursoPressao=0;""",
""" int recursoPressao=cpuLado?cpuRecursoPressao(idx):0;
 if(fechamento||o->tonto>0||o->guardaQuebrada>0||
    o->quedaTimer>0)recursoPressao=0;
 /* 0.133.0 placar: pressao fecha a luta neste
  * round, cuidado perde a luta neste round,
  * decisivo os dois (attract espelha; treino/PvP
  * nao sorteiam porque cpuLado e 0 neles) */
 int placarPressao=cpuLado?cpuPlacarPressao(idx):0;
 int placarCuidado=cpuLado?cpuPlacarCuidado(idx):0;""")

# MAX: gasta pra fechar/sobreviver + espera limitada
troca(" if(regime==-2&&l->iaMaxEspera>61)l->iaMaxEspera=61;",
""" if(regime==-2&&l->iaMaxEspera>61)l->iaMaxEspera=61;
 /* 0.133.0 match point: a decisao do MAX nao pode
  * esperar 4-8s num round que fecha a luta */
 if((placarPressao||placarCuidado)&&
    l->iaMaxEspera>151)l->iaMaxEspera=151;""")
troca("""   chMaxCpu=cpuRecursoAjusta(chMaxCpu,0,
    cpuRecursoEconomia(idx,MAX_CUSTO),difCpu,0,-6,80);
   if(rand()%100<chMaxCpu)tentarModoMax(idx);}}""",
"""   chMaxCpu=cpuRecursoAjusta(chMaxCpu,0,
    cpuRecursoEconomia(idx,MAX_CUSTO),difCpu,0,-6,80);
   /* 0.133.0 MAX pra fechar (pressao) e pra nao
    * perder a luta guardando recurso (cuidado) */
   chMaxCpu=cpuPlacarAjusta(chMaxCpu,placarPressao,
    placarCuidado,difCpu,4,2,80);
   if(rand()%100<chMaxCpu)tentarModoMax(idx);}}""")

# cancela defesa: cuidado cancela mais
troca("""  if(rand()%100<cpuRecursoAjusta(cpuTonturaAjusta(
     (l->guarda<30?chCancelaBaixa:chCancela)
     [chefaoAtivo?2:optDificuldade],
     0,tonturaCuidado,difCpu,0,3,85),0,
     cpuRecursoEconomia(idx,30),difCpu,0,-2,85))""",
"""  if(rand()%100<cpuPlacarAjusta(cpuRecursoAjusta(
     cpuTonturaAjusta(
     (l->guarda<30?chCancelaBaixa:chCancela)
     [chefaoAtivo?2:optDificuldade],
     0,tonturaCuidado,difCpu,0,3,85),0,
     cpuRecursoEconomia(idx,30),difCpu,0,-2,85),
     0,placarCuidado,difCpu,0,3,85))
   /* 0.133.0 pode perder a luta: sai da pressao */""")

# CD
troca("""   if(rand()%100<cpuRecursoAjusta(cpuTonturaAjusta(
    cpuAmeacaAjusta(
    cpuCantoAjusta(
    chEmpurrao[chefaoAtivo?2:optDificuldade],
    canto,difCpu,10,0,75),
    ameacaRespeito,difCpu,-3,75),
    tonturaPressao,tonturaCuidado,difCpu,3,-3,75),
    recursoPressao,0,difCpu,3,0,75))""",
"""   if(rand()%100<cpuPlacarAjusta(cpuRecursoAjusta(
    cpuTonturaAjusta(
    cpuAmeacaAjusta(
    cpuCantoAjusta(
    chEmpurrao[chefaoAtivo?2:optDificuldade],
    canto,difCpu,10,0,75),
    ameacaRespeito,difCpu,-3,75),
    tonturaPressao,tonturaCuidado,difCpu,3,-3,75),
    recursoPressao,0,difCpu,3,0,75),
    placarPressao,placarCuidado,difCpu,3,-2,75))
    /* 0.133.0 CD fecha; startup 14 arrisca contra */""")

# super neutro + espera limitada
troca(" if(regime==-2&&l->iaSuperEspera>61)l->iaSuperEspera=61;",
""" if(regime==-2&&l->iaSuperEspera>61)l->iaSuperEspera=61;
 /* 0.133.0 match point: super nao espera 5-10s */
 if((placarPressao||placarCuidado)&&
    l->iaSuperEspera>181)l->iaSuperEspera=181;""")
troca("""   chSup=cpuRecursoAjusta(chSup,recursoPressao,0,
    difCpu,3,0,72);
   if(rand()%100<chSup)iniciarSuper(idx);}}""",
"""   chSup=cpuRecursoAjusta(chSup,recursoPressao,0,
    difCpu,3,0,72);
   /* 0.133.0 super pra fechar a luta; contra o
    * match point idem (guardar nao serve); no
    * decisivo os dois somam, teto segura */
   chSup=cpuPlacarAjusta(chSup,placarPressao,
    placarCuidado,difCpu,5,3,72);
   if(rand()%100<chSup)iniciarSuper(idx);}}""")

# kits dos 6: ofensivo pressao/cuidado, defensivo cuidado
kits = [
 ("""   if(rand()%100<cpuRecursoAjusta(cpuTonturaAjusta(
     (leituraD>=2?cpuAmeacaAjusta(
     chDarknessKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chDarknessKit[difCpu]),
     leituraD>=3?tonturaPressao:0,tonturaCuidado,
     difCpu,4,leituraD==1?3:-4,70),
     leituraD>=2?recursoPressao:0,
     cpuRecursoEconomia(idx,leituraD==4?50:20),
     difCpu,3,-3,70)){ /* 0.132.0 recurso proprio */""",
  """   if(rand()%100<cpuPlacarAjusta(cpuRecursoAjusta(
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
     /* 0.133.0 placar no kit */"""),
 ("""   if(rand()%100<cpuRecursoAjusta(cpuTonturaAjusta(
     (leitura>=3?cpuAmeacaAjusta(
     chBatutaKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chBatutaKit[difCpu]),
     (leitura==2||leitura==4)?tonturaPressao:0,
     tonturaCuidado,difCpu,4,leitura==1?3:-4,70),
     leitura>=2?recursoPressao:0,
     cpuRecursoEconomia(idx,
      leitura==4?50:leitura==3?0:20),
     difCpu,3,-3,70)){ /* 0.132.0 recurso proprio */""",
  """   if(rand()%100<cpuPlacarAjusta(cpuRecursoAjusta(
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
     /* 0.133.0 placar no kit */"""),
 ("""   if(rand()%100<cpuRecursoAjusta(cpuTonturaAjusta(
     (leituraN>=2?cpuAmeacaAjusta(
     chNuscasKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chNuscasKit[difCpu]),
     (leituraN==2||leituraN==4)?tonturaPressao:0,
     tonturaCuidado,difCpu,4,leituraN==1?3:-4,70),
     leituraN>=2?recursoPressao:0,
     cpuRecursoEconomia(idx,leituraN==2?0:20),
     difCpu,3,-3,70)){ /* 0.132.0 recurso proprio */""",
  """   if(rand()%100<cpuPlacarAjusta(cpuRecursoAjusta(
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
     /* 0.133.0 placar no kit */"""),
 ("""   if(rand()%100<cpuRecursoAjusta(cpuTonturaAjusta(
    cpuAmeacaAjusta(
    ((leituraA==2||leituraA==3)?
    cpuCantoAjusta(chAlexKit[difCpu],canto,difCpu,
     -16,10,70):chAlexKit[difCpu]),
    leituraA>=2?ameacaRespeito:0,difCpu,-2,70),
    leituraA>=3?tonturaPressao:0,tonturaCuidado,
    difCpu,2,leituraA==1?3:-2,70),
    leituraA>=2?recursoPressao:0,
    cpuRecursoEconomia(idx,leituraA<=2?20:0),
    difCpu,2,-3,70)){ /* 0.132.0 recurso proprio */""",
  """   if(rand()%100<cpuPlacarAjusta(cpuRecursoAjusta(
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
    /* 0.133.0 placar no kit, Alex metade */"""),
 ("""   if(rand()%100<cpuRecursoAjusta(cpuTonturaAjusta(
     ((leituraP==1||leituraP==3)?
     cpuAmeacaAjusta(chPiuKit[difCpu],ameacaRespeito,
      difCpu,-2,70):chPiuKit[difCpu]),
     (leituraP==1||leituraP==3)?tonturaPressao:0,
     tonturaCuidado,difCpu,2,
     (leituraP==1||leituraP==3)?-2:3,70),
     (leituraP==1||leituraP==3)?recursoPressao:0,
     cpuRecursoEconomia(idx,
      (leituraP==2||leituraP==3)?20:0),
     difCpu,2,-3,70)){ /* 0.132.0 recurso proprio */""",
  """   if(rand()%100<cpuPlacarAjusta(cpuRecursoAjusta(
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
     /* 0.133.0 placar no kit, Piu metade */"""),
 ("""   if(rand()%100<cpuRecursoAjusta(cpuTonturaAjusta(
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
    difCpu,3,-3,70)){ /* 0.132.0 recurso proprio */""",
  """   if(rand()%100<cpuPlacarAjusta(cpuRecursoAjusta(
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
    /* 0.133.0 placar no kit */"""),
]
for velho, novo in kits:
    troca(velho, novo)

# defesa: esquiva/anti-aereo/reacao/perfeita/guarda baixa
troca("""     if(rand()%100<(chefaoAtivo?65:dif==2?55:dif==1?30:10)+
        cpuRelogioEscala(6*tonturaCuidado,dif)&&""",
"""     if(rand()%100<(chefaoAtivo?65:dif==2?55:dif==1?30:10)+
        cpuRelogioEscala(6*tonturaCuidado+
         3*placarCuidado,dif)&& /* 0.133.0 rola fora */""")
troca("""      int chAa=cpuTonturaAjusta(
       cpuRelogioAjusta(chAA[dif],regime,dif,7,-5,88),
       tonturaPressao,tonturaCuidado,dif,3,-2,88);""",
"""      int chAa=cpuPlacarAjusta(cpuTonturaAjusta(
       cpuRelogioAjusta(chAA[dif],regime,dif,7,-5,88),
       tonturaPressao,tonturaCuidado,dif,3,-2,88),
       placarPressao,placarCuidado,dif,2,1,88);
       /* 0.133.0 nao deixa pular no match point */""")
troca("""     chance=cpuTonturaAjusta(cpuAmeacaAjusta(
      cpuRelogioAjusta(chance,regime,dif,5,-3,88),
      ameacaCpu,dif,3,88),
      0,tonturaCuidado,dif,0,3,88);""",
"""     chance=cpuPlacarAjusta(cpuTonturaAjusta(
      cpuAmeacaAjusta(
      cpuRelogioAjusta(chance,regime,dif,5,-3,88),
      ameacaCpu,dif,3,88),
      0,tonturaCuidado,dif,0,3,88),
      0,placarCuidado,dif,0,3,88);
      /* 0.133.0 defende o match point contra */""")
troca("""         chPerfeita[dif]+(l->guarda<30?20:0)+
         cpuRelogioEscala(2*ameacaCpu,dif)+
         cpuRelogioEscala(2*tonturaCuidado,dif)){""",
"""         chPerfeita[dif]+(l->guarda<30?20:0)+
         cpuRelogioEscala(2*ameacaCpu,dif)+
         cpuRelogioEscala(2*tonturaCuidado+
          2*placarCuidado,dif)){ /* 0.133.0 perfeita */""")
troca("""       rand()%100<(dif==0?18:dif==1?32:48)+
        cpuRelogioEscala(8*tonturaCuidado,dif)){""",
"""       rand()%100<(dif==0?18:dif==1?32:48)+
        cpuRelogioEscala(8*tonturaCuidado+
         6*placarCuidado,dif)){ /* 0.133.0 sai */""")

# neutro
troca("""    int avancaLonge=cpuRecursoAjusta(cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?96:90,
      regime,dif,-18,6,97),canto,dif,4,2,97),
     ameacaRespeito,dif,regime<0?-1:-2,97),
     tonturaPressao,tonturaCuidado,dif,2,-2,97),
     recursoPressao,0,dif,2,0,97); /* 0.132.0 */""",
"""    int avancaLonge=cpuPlacarAjusta(cpuRecursoAjusta(
     cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?96:90,
      regime,dif,-18,6,97),canto,dif,4,2,97),
     ameacaRespeito,dif,regime<0?-1:-2,97),
     tonturaPressao,tonturaCuidado,dif,2,-2,97),
     recursoPressao,0,dif,2,0,97),
     placarPressao,placarCuidado,dif,2,-2,97);
     /* 0.133.0 fecha avancando; contra, solido */""")
troca("""     cpuRelogioEscala(4*tonturaCuidado-
      3*tonturaPressao-3*recursoPressao,dif):0);
     /* 0.132.0 com super/MAX nao recua de longe */""",
"""     cpuRelogioEscala(4*tonturaCuidado-
      3*tonturaPressao-3*recursoPressao+
      3*placarCuidado-3*placarPressao,dif):0);
     /* 0.133.0 recuo longe le o placar */""")
troca("""    int avancaMedia=cpuRecursoAjusta(cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?90:78,
      regime,dif,-14,10,95),canto,dif,6,4,96),
     ameacaRespeito,dif,regime<0?-1:-3,96),
     tonturaPressao,tonturaCuidado,dif,3,-3,96),
     recursoPressao,0,dif,3,0,96); /* 0.132.0 */""",
"""    int avancaMedia=cpuPlacarAjusta(cpuRecursoAjusta(
     cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?90:78,
      regime,dif,-14,10,95),canto,dif,6,4,96),
     ameacaRespeito,dif,regime<0?-1:-3,96),
     tonturaPressao,tonturaCuidado,dif,3,-3,96),
     recursoPressao,0,dif,3,0,96),
     placarPressao,placarCuidado,dif,3,-2,96);
     /* 0.133.0 avanca pra fechar; contra, solido */""")
troca("""    int recuaMedia=cpuRecursoAjusta(cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?6:10,
      regime,dif,8,-6,24),canto,dif,-6,-4,24),
     canto>0?0:ameacaRespeito,dif,regime<0?2:5,24),
     tonturaPressao,canto>0?0:tonturaCuidado,dif,
     -3,5,24),canto>0?0:recursoPressao,0,dif,
     -3,0,24); /* 0.132.0 pressao nao recua */""",
"""    int recuaMedia=cpuPlacarAjusta(cpuRecursoAjusta(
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
     /* 0.133.0 nao recua fechando; respira contra */""")
troca("""    int atacaPerto=cpuRecursoAjusta(cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?86:70,
      regime,dif,-16,12,92),canto,dif,8,4,94),
     ameacaRespeito,dif,
     regime<0?(l->quem==3?0:-1):(l->quem==3?-1:-3),94),
     tonturaPressao,tonturaCuidado,dif,
     l->quem==3?2:4,l->quem==3?-2:-4,94),
     recursoPressao,0,dif,l->quem==3?2:3,0,94);
     /* 0.132.0 super/MAX chama ataque, Piu metade */""",
"""    int atacaPerto=cpuPlacarAjusta(cpuRecursoAjusta(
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
     /* 0.133.0 ataca pra fechar, Piu metade */""")
troca("""    int recuaPerto=cpuRecursoAjusta(cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?8:14,
      regime,dif,8,-8,26),canto,dif,-10,-6,26),
     canto>0?0:ameacaRespeito,dif,regime<0?2:5,26),
     tonturaPressao,canto>0?0:tonturaCuidado,dif,
     -4,5,26),canto>0?0:recursoPressao,0,dif,
     -3,0,26); /* 0.132.0 pressao nao recua */""",
"""    int recuaPerto=cpuPlacarAjusta(cpuRecursoAjusta(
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
     /* 0.133.0 recuo perto le o placar */""")

# hop / pulo longe / especial / forte
troca("""    if(dist>105&&dist<215&&r<cpuRecursoAjusta(
       cpuTonturaAjusta(
       cpuAmeacaAjusta(
       cpuCantoAjusta(
       cpuRelogioAjusta(dif==0?10:dif==1?22:32,
        regime,dif,-8,10,45),canto,dif,-12,8,50),
       ameacaRespeito,dif,-4,50),
       tonturaPressao,tonturaCuidado,dif,2,-4,50),
       recursoPressao,0,dif,2,0,50)){ /* 0.132.0 */""",
"""    if(dist>105&&dist<215&&r<cpuPlacarAjusta(
       cpuRecursoAjusta(
       cpuTonturaAjusta(
       cpuAmeacaAjusta(
       cpuCantoAjusta(
       cpuRelogioAjusta(dif==0?10:dif==1?22:32,
        regime,dif,-8,10,45),canto,dif,-12,8,50),
       ameacaRespeito,dif,-4,50),
       tonturaPressao,tonturaCuidado,dif,2,-4,50),
       recursoPressao,0,dif,2,0,50),
       placarPressao,placarCuidado,dif,2,-3,50)){
       /* 0.133.0 hop fecha; contra nao pula a toa */""")
troca("""    else if(dist>=215&&r<cpuTonturaAjusta(
       cpuAmeacaAjusta(
       cpuCantoAjusta(
       cpuRelogioAjusta(dif==0?6:14,
        regime,dif,-6,10,30),canto,dif,-6,6,36),
       ameacaRespeito,dif,-4,36),
       tonturaPressao,tonturaCuidado,dif,2,-4,36)){""",
"""    else if(dist>=215&&r<cpuPlacarAjusta(
       cpuTonturaAjusta(
       cpuAmeacaAjusta(
       cpuCantoAjusta(
       cpuRelogioAjusta(dif==0?6:14,
        regime,dif,-6,10,30),canto,dif,-6,6,36),
       ameacaRespeito,dif,-4,36),
       tonturaPressao,tonturaCuidado,dif,2,-4,36),
       placarPressao,placarCuidado,dif,1,-2,36)){
       /* 0.133.0 pulo longe le o placar */""")
troca("""    if(!cima&&r<cpuRecursoAjusta(cpuTonturaAjusta(
       cpuAmeacaAjusta(""",
"""    if(!cima&&r<cpuPlacarAjusta(cpuRecursoAjusta(
       cpuTonturaAjusta(
       cpuAmeacaAjusta(""")
troca("""       recursoPressao,0,dif,
       (l->quem==3||l->quem==5)?1:2,0,72)&&
       /* 0.132.0 especial sem custo aproveita */""",
"""       recursoPressao,0,dif,
       (l->quem==3||l->quem==5)?1:2,0,72),
       placarPressao,placarCuidado,dif,
       (l->quem==3||l->quem==5)?1:2,
       (l->quem==3||l->quem==5)?-1:-2,72)&&
       /* 0.133.0 especial fecha; contra, solido */""")
troca("""     int forteCpu=l->energia>=50&&rand()%100<
      cpuRecursoAjusta(cpuTonturaAjusta(
       cpuAmeacaAjusta(
       cpuRelogioAjusta(35,regime,dif,-18,20,70),
       ameacaRespeito,dif,-4,70),
       tonturaPressao,tonturaCuidado,dif,4,-4,70),
       recursoPressao,cpuRecursoEconomia(idx,50),
       dif,3,-6,70)+
      (fechamento?10:0)&& /* 0.132.0 forte nao
       * derruba o super nem adia a toa; no MAX
       * (+15%) sobe */""",
"""     int forteCpu=l->energia>=50&&rand()%100<
      cpuPlacarAjusta(cpuRecursoAjusta(
       cpuTonturaAjusta(
       cpuAmeacaAjusta(
       cpuRelogioAjusta(35,regime,dif,-18,20,70),
       ameacaRespeito,dif,-4,70),
       tonturaPressao,tonturaCuidado,dif,4,-4,70),
       recursoPressao,cpuRecursoEconomia(idx,50),
       dif,3,-6,70),placarPressao,placarCuidado,
       dif,3,2,70)+
      (fechamento?10:0)&& /* 0.133.0 forte gasta
       * pra fechar/sobreviver; economia relaxada */""")

# unico/direcional/recuo/rima/provocacao: fatias do r
troca("""       cpuRelogioEscala(2*tonturaPressao-
        2*tonturaCuidado+2*recursoPressao,dif)&&
       /* 0.131.0 costas; 0.132.0 sem custo abre
        * com super/MAX */""",
"""       cpuRelogioEscala(2*tonturaPressao-
        2*tonturaCuidado+2*recursoPressao+
        2*placarPressao-2*placarCuidado,dif)&&
       /* 0.133.0 costas fecha; contra arrisca menos */""")
troca("""       r<82-(canto>0?cpuRelogioEscala(6,dif):0)-
       cpuRelogioEscala(2*ameacaRespeito,dif)-
       cpuRelogioEscala(2*tonturaCuidado+
        2*cpuRecursoEconomia(idx,25),dif)&&
       /* 0.132.0 arremesso de 25 economiza */""",
"""       r<82-(canto>0?cpuRelogioEscala(6,dif):0)-
       cpuRelogioEscala(2*ameacaRespeito,dif)-
       cpuRelogioEscala(2*tonturaCuidado+
        2*cpuRecursoEconomia(idx,25),dif)+
       cpuRelogioEscala(2*placarPressao-
        2*placarCuidado,dif)&&
       /* 0.133.0 arremesso le o placar */""")
troca("""       r<80-cpuRelogioEscala(2*ameacaRespeito,dif)-
       cpuRelogioEscala(2*tonturaCuidado,dif)+
       cpuRelogioEscala(2*recursoPressao,dif)&&
       /* 0.131.0 agarrao nao enche; 0.132.0 sem
        * custo abre com super/MAX */""",
"""       r<80-cpuRelogioEscala(2*ameacaRespeito,dif)-
       cpuRelogioEscala(2*tonturaCuidado,dif)+
       cpuRelogioEscala(2*recursoPressao+
        2*placarPressao-2*placarCuidado,dif)&&
       /* 0.133.0 agarrao fecha; contra, solido */""")
troca("""       r<77-(canto>0?cpuRelogioEscala(4,dif):0)-
       cpuRelogioEscala(2*ameacaRespeito,dif)-
       cpuRelogioEscala(2*tonturaCuidado+
        2*cpuRecursoEconomia(idx,20),dif)&&
       /* 0.132.0 teleporte de 20 economiza */""",
"""       r<77-(canto>0?cpuRelogioEscala(4,dif):0)-
       cpuRelogioEscala(2*ameacaRespeito,dif)-
       cpuRelogioEscala(2*tonturaCuidado+
        2*cpuRecursoEconomia(idx,20),dif)+
       cpuRelogioEscala(2*placarPressao-
        2*placarCuidado,dif)&&
       /* 0.133.0 teleporte le o placar */""")
troca("""       r<78-cpuRelogioEscala(2*ameacaRespeito,dif)-
       cpuRelogioEscala(2*tonturaCuidado+
        2*cpuRecursoEconomia(idx,20),dif)&&
       /* 0.132.0 agarrao giratorio economiza */""",
"""       r<78-cpuRelogioEscala(2*ameacaRespeito,dif)-
       cpuRelogioEscala(2*tonturaCuidado+
        2*cpuRecursoEconomia(idx,20),dif)+
       cpuRelogioEscala(2*placarPressao-
        2*placarCuidado,dif)&&
       /* 0.133.0 agarrao giratorio le o placar */""")
troca("""    if(l->quem==3&&l->hp*2<hpMaxLut(idx)&&r>=70&&
       r<80-cpuRelogioEscala(2*recursoPressao,dif)&&
       /* 0.132.0 rima nao desperdica a janela */""",
"""    if(l->quem==3&&l->hp*2<hpMaxLut(idx)&&r>=70&&
       r<80-cpuRelogioEscala(2*recursoPressao+
        2*placarPressao-2*placarCuidado,dif)&&
       /* 0.133.0 rima cura contra; nao enrola fechando */""")
troca("""    if(!cima&&dist>200&&l->atkTimer==0&&l->energia<70&&
       l->maxTimer==0&& /* 0.132.0 nao provoca no MAX */""",
"""    if(!cima&&dist>200&&l->atkTimer==0&&l->energia<70&&
       l->maxTimer==0&&placarPressao==0&&
       placarCuidado==0&& /* 0.133.0 nunca provoca
        * em match point (dela, contra ou decisivo) */""")
troca("""       r<90-cpuRelogioEscala(2*ameacaRespeito,dif)+
       cpuRelogioEscala(2*((l->quem==4?0:
        tonturaPressao)-tonturaCuidado+
        recursoPressao-
        cpuRecursoEconomia(idx,20)),dif)&&
       /* 0.132.0 direcional de 20 le recurso */""",
"""       r<90-cpuRelogioEscala(2*ameacaRespeito,dif)+
       cpuRelogioEscala(2*((l->quem==4?0:
        tonturaPressao)-tonturaCuidado+
        recursoPressao-
        cpuRecursoEconomia(idx,20)+
        placarPressao-placarCuidado),dif)&&
       /* 0.133.0 direcional de 20 le o placar */""")
troca("""    if(l->energia>=20&&dist<70&&r>=90&&
       r<96-cpuRelogioEscala(2*recursoPressao+
        2*cpuRecursoEconomia(idx,20),dif)&&
       /* 0.132.0 recuo pago nao desperdica */""",
"""    if(l->energia>=20&&dist<70&&r>=90&&
       r<96-cpuRelogioEscala(2*recursoPressao+
        2*cpuRecursoEconomia(idx,20)+
        2*placarPressao-2*placarCuidado,dif)&&
       /* 0.133.0 recuo pago: nao fechando, sim contra */""")

# cruzado/surpresa/corrida/super cancel
troca("""      cpuRelogioEscala(4*ameacaRespeito,dif)-
      cpuRelogioEscala(3*tonturaPressao+
       3*recursoPressao,dif)+
      cpuRelogioEscala(4*tonturaCuidado,dif);
      /* 0.132.0 cruzado aproveita super/MAX */""",
"""      cpuRelogioEscala(4*ameacaRespeito,dif)-
      cpuRelogioEscala(3*tonturaPressao+
       3*recursoPressao+3*placarPressao,dif)+
      cpuRelogioEscala(4*tonturaCuidado+
       4*placarCuidado,dif);
      /* 0.133.0 cruzado fecha; contra nao arrisca */""")
troca("""       cpuRelogioEscala(ameacaRespeito,dif)-
       cpuRelogioEscala(tonturaPressao,dif)+
       cpuRelogioEscala(tonturaCuidado+
        recursoPressao,dif)&&
       !dirTras&&!cima){ /* 0.132.0 surpresa nao
        * desperdica a janela */""",
"""       cpuRelogioEscala(ameacaRespeito,dif)-
       cpuRelogioEscala(tonturaPressao,dif)+
       cpuRelogioEscala(tonturaCuidado+
        recursoPressao+placarPressao+
        placarCuidado,dif)&&
       !dirTras&&!cima){ /* 0.133.0 surpresa nunca
        * e o plano em match point */""")
troca("""        8*ameacaRespeito+8*tonturaCuidado-
        8*tonturaPressao-8*recursoPressao,dif):0)||
        /* 0.132.0 corre pra cobrar super/MAX */""",
"""        8*ameacaRespeito+8*tonturaCuidado-
        8*tonturaPressao-8*recursoPressao-
        8*placarPressao+4*placarCuidado,dif):0)||
        /* 0.133.0 corre pra fechar; contra, contida */""")
troca("""     if(rand()%100<cpuRecursoAjusta(cpuTonturaAjusta(
        ((canto>0&&(l->quem==4||
        l->quem==5)&&o->tonto==0&&
        o->guardaQuebrada==0)?
       cpuCantoAjusta(chSuperCancel[dif],canto,dif,
        -14,0,62):chSuperCancel[dif]),
        tonturaPressao,tonturaCuidado,dif,4,-2,72),
        recursoPressao,0,dif,3,0,72))
      iniciarSuper(idx); /* 0.132.0 MAX+super */}""",
"""     if(rand()%100<cpuPlacarAjusta(cpuRecursoAjusta(
        cpuTonturaAjusta(
        ((canto>0&&(l->quem==4||
        l->quem==5)&&o->tonto==0&&
        o->guardaQuebrada==0)?
       cpuCantoAjusta(chSuperCancel[dif],canto,dif,
        -14,0,62):chSuperCancel[dif]),
        tonturaPressao,tonturaCuidado,dif,4,-2,72),
        recursoPressao,0,dif,3,0,72),
        placarPressao,placarCuidado,dif,4,2,72))
      iniciarSuper(idx); /* 0.133.0 cancel fecha */}""")

p.write_text(s)
print("0.133.0 aplicada, cpuPlacar x", s.count("cpuPlacar"))
