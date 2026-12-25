#!/usr/bin/env python3
"""0.138.0 CPU LE A PROPRIA VIDA POR NIVEL (paridade
R36S v2.18.0): nivel 1 vida<=35%, 2 <=25% (SDM a
vista), 3 chip <=~8% (espelho do fechamento).
Cuidado gradual + gastar antes de cair. So decisao."""
import shutil
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"
README = BASE / "README.md"
shutil.copy(MAIN, BASE / "tools/main-antes-v138-cpu-vida-propria.c.bak")
shutil.copy(README, BASE / "tools/README-antes-v138-cpu-vida-propria.md.bak")
D = MAIN.read_text()
assert '#define VERSAO_JOGO "0.137.0"' in D
assert "cpuVidaNivel" not in D


def troca(velho, novo, vezes=1):
    global D
    assert D.count(velho) == vezes, (velho[:70], D.count(velho))
    D = D.replace(velho, novo)


CAB = """/* 3DS 0.138.0 (CPU LE A PROPRIA VIDA POR NIVEL --
 * cuidado gradual e gastar antes de cair; paridade
 * R36S v2.18.0, auditoria pos-Nuscas D 3/6, partes
 * dificeis primeiro; Alex 4/6 aguarda aprovacao da
 * folha, sem desenho novo): era o espelho que
 * faltava do fechamento (0.125.0) -- ela lia o
 * oponente em vida de chip e a propria vida so no
 * regime do relogio (diferenca) e na economia do
 * SDM; fora do relogio, com 5% de vida ela atacava
 * de perto 70, recuava 14, soltava especial 32,
 * hop 32, MAX 70 e super 55 no dificil IDENTICOS
 * a vida cheia (um golpe limpo ou um chip defendido
 * entregava o round) e provocava de longe morrendo.
 * Agora nivel derivado do estado (sem campo novo):
 * 1 = vida<=35% (a caminho do SDM), 2 = <=25%
 * (SDM a vista), 3 = chip (hp*12<=maxhp, espelho
 * exato do fechamento). Cuidado gradual (dificil,
 * regime 0): ataca de perto 70->68/66/64 (Piu
 * metade), avanca media 78->76/74/72, recua de
 * perto 14->17/20/23, hop/especial 32->30/28/26,
 * forte 35->33/31/29, kit ofensivo 55->53/51/49
 * (Alex/Piu metade; leitura defensiva/recuo/rima
 * sobe), CD/anti-aereo/unico/direcional/corrida
 * idem, defesa +3/nivel e perfeita +2/nivel (chip
 * defendido tambem mata), cancela-defesa/esquiva/
 * fuga de guarda baixa um fio mais certos, taunt
 * nunca com vida baixa. Gastar antes de cair: MAX
 * 70->73/76/79, super 55->58/61/64 e super-cancel
 * 60->63/66/69 (aqui nao havia bonus SDM na
 * decisao, entao sobe por nivel em vez de so no
 * nivel 1 como no R36S), cancel do combo que
 * pegou 65->67/69/71 (garra 55->57/59/61; a
 * economia do gasto que derruba o super/SDM
 * continua descontando por cima). Fechamento
 * (oponente em chip) manda no cuidado -- os dois
 * em chip, ela fecha -- castigo/oki nao passa por
 * aqui, desespero no relogio respeita metade da
 * agressao. Escala por dificuldade (facil metade,
 * normal 3/4, nunca sempre, piso 3), attract
 * espelha, treino/PvP nao sorteiam. So decisao da
 * CPU: frame data/dano/caixas/custos/balanceamento/
 * super canonico 70 intactos, PvP v3 sem campo
 * novo (SNAP_TAM 201), nenhum PNG novo (gfx.zip
 * 423 integro, SystemMode 64MB, RGBA5551, texturas
 * ~25,1MB<32MB, sem 3D obrigatorio), desenho D
 * Darkness/Batuta/Nuscas/HUD retrato Opcao A/logo/
 * banner/icone/magrinho/uma skin/sem raposa/bola
 * roxa/Darkness so garra penultimo + Assombrado
 * chefao intactos. Teste novo
 * tools/test_cpu_vida_propria.py (antes no backup:
 * sem cpuVidaNivel, numeros identicos com vida
 * 100/35/20/5%; harness dos helpers reais, clips
 * identicos). Renders-espelho 464-466 guardados
 * sem apresentar (regra 3 imagens/3h, proxima
 * 22:04 de 2026-12-19; espelho, nao captura do
 * 3DS). Honestidade: nada de desenho novo -- segue
 * recombinacao fina das poses aprovadas + quadros
 * D Darkness/Batuta/Nuscas, nao desenho a mao
 * quadro a quadro padrao KOF 2002, nao e 100%;
 * restam Alex 4/6 (folha em aprovacao), Piu 5/6,
 * Mushi 6/6, vozes reais, rastreador/espacos,
 * subir em bloco/CI/aparelho real. Sem devkitARM
 * local: .cia so no CI + teste no 3DS real --
 * ainda nao e a vez do Guigo testar, sem upload).
 * 3DS 0.137.0 (NUSCAS 3/6: DESENHO NOVO OPCAO D"""
troca("/* 3DS 0.137.0 (NUSCAS 3/6: DESENHO NOVO OPCAO D", CAB)
troca('#define VERSAO_JOGO "0.137.0"', '#define VERSAO_JOGO "0.138.0"')

# helpers depois do recurso proprio
troca("""static int cpuRecursoAjusta(int chance,int pressao,
    int economia,int dif,int deltaPressao,
    int deltaEconomia,int teto){
 chance+=cpuRelogioEscala(deltaPressao*pressao+
  deltaEconomia*economia,dif);
 if(chance<3)chance=3;
 if(chance>teto)chance=teto;
 return chance;}
static void atualizarLutador""",
"""static int cpuRecursoAjusta(int chance,int pressao,
    int economia,int dif,int deltaPressao,
    int deltaEconomia,int teto){
 chance+=cpuRelogioEscala(deltaPressao*pressao+
  deltaEconomia*economia,dif);
 if(chance<3)chance=3;
 if(chance>teto)chance=teto;
 return chance;}
/* 0.138.0 CPU LE A PROPRIA VIDA POR NIVEL
 * (paridade R36S v2.18.0): 1 = vida<=35% (a
 * caminho do SDM), 2 = <=25% (SDM a vista),
 * 3 = chip (hp*12<=maxhp, espelho exato do
 * fechamento); derivado do estado, sem campo
 * novo (PvP v3 intacto). Morto = 0. */
static int cpuVidaNivel(int idx){
 Lutador*l=&lut[idx];int mx=hpMaxLut(idx);
 if(l->hp<=0||mx<=0)return 0;
 if(l->hp*12<=mx)return 3; /* chip */
 if(l->hp*4<=mx)return 2; /* SDM a vista */
 if(l->hp*100<=mx*35)return 1;
 return 0;}
/* ajusta chance pela propria vida: deltaPorNivel
 * x nivel, mesma escala/teto do relogio/canto */
static int cpuVidaAjusta(int chance,int nivel,
    int dif,int deltaPorNivel,int teto){
 chance+=cpuRelogioEscala(deltaPorNivel*nivel,dif);
 if(chance<3)chance=3;
 if(chance>teto)chance=teto;
 return chance;}
static void atualizarLutador""")

# leitura no atualizarLutador (attract espelha;
# treino/PvP cpuLado=0 nao sorteiam)
troca(""" else if(fechamento)guardaCuidado=0;
 if(cpuLado&&fase==FASE_LUTANDO&&""",
""" else if(fechamento)guardaCuidado=0;
 /* 0.138.0 propria vida por nivel: cuidado zera
  * no fechamento (os dois em chip: ela fecha) e
  * no castigo/oki (cobrar manda); o nivel cru
  * fica pra defesa/gastar antes de cair */
 int vidaNivel=cpuLado?cpuVidaNivel(idx):0;
 int vidaCuidado=(fechamento||o->tonto>0||
  o->guardaQuebrada>0||o->quedaTimer>0)?0:vidaNivel;
 if(cpuLado&&fase==FASE_LUTANDO&&""")

# MAX: gastar antes de cair (+3/nivel, teto 80)
troca("""   chMaxCpu=cpuGuardaAjusta(chMaxCpu,guardaPressao,
    guardaCuidado,difCpu,2,-1,80);
   if(rand()%100<chMaxCpu)tentarModoMax(idx);}}""",
"""   chMaxCpu=cpuGuardaAjusta(chMaxCpu,guardaPressao,
    guardaCuidado,difCpu,2,-1,80);
   /* 0.138.0 vida baixa liga o MAX antes de cair
    * com a energia guardada (economia acima fica) */
   chMaxCpu=cpuVidaAjusta(chMaxCpu,vidaNivel,
    difCpu,3,80);
   if(rand()%100<chMaxCpu)tentarModoMax(idx);}}""")

# cancela-defesa: sair vivo (+2/nivel cru, teto 85)
troca("""  if(rand()%100<cpuGuardaAjusta(cpuPlacarAjusta(
     cpuRecursoAjusta(
     cpuTonturaAjusta(
     (l->guarda<30?chCancelaBaixa:chCancela)""",
"""  if(rand()%100<cpuVidaAjusta(cpuGuardaAjusta(
     cpuPlacarAjusta(
     cpuRecursoAjusta(
     cpuTonturaAjusta(
     (l->guarda<30?chCancelaBaixa:chCancela)""")
troca("""     0,guardaCuidado,difCpu,0,3,85))
   /* 0.134.0 guarda descendo: sai da pressao antes""",
"""     0,guardaCuidado,difCpu,0,3,85),
     vidaNivel,difCpu,2,85))
   /* 0.138.0 vida baixa cancela mais: chip mata */
   /* 0.134.0 guarda descendo: sai da pressao antes""")

# CD empurrao: startup 14 colado (-2 cuidado)
troca("""   if(rand()%100<cpuGuardaAjusta(cpuPlacarAjusta(
    cpuRecursoAjusta(
    cpuTonturaAjusta(
    cpuAmeacaAjusta(
    cpuCantoAjusta(
    chEmpurrao[chefaoAtivo?2:optDificuldade],""",
"""   if(rand()%100<cpuVidaAjusta(cpuGuardaAjusta(
    cpuPlacarAjusta(
    cpuRecursoAjusta(
    cpuTonturaAjusta(
    cpuAmeacaAjusta(
    cpuCantoAjusta(
    chEmpurrao[chefaoAtivo?2:optDificuldade],""")
troca("""    guardaPressao,guardaCuidado,difCpu,3,-2,75))
    /* 0.134.0 CD defendido drena; startup 14 com a""",
"""    guardaPressao,guardaCuidado,difCpu,3,-2,75),
    vidaCuidado,difCpu,-2,75))
    /* 0.138.0 CD colado com vida baixa arrisca */
    /* 0.134.0 CD defendido drena; startup 14 com a""")

# super neutro: gastar antes de cair (+3/nivel)
troca("""   chSup=cpuGuardaAjusta(chSup,guardaPressao,
    guardaCuidado,difCpu,2,-1,72);
   if(rand()%100<chSup)iniciarSuper(idx);}}""",
"""   chSup=cpuGuardaAjusta(chSup,guardaPressao,
    guardaCuidado,difCpu,2,-1,72);
   /* 0.138.0 vida baixa chama o super antes de
    * cair com os 70 guardados (sem bonus SDM na
    * decisao aqui: sobe por nivel, teto 72) */
   chSup=cpuVidaAjusta(chSup,vidaNivel,difCpu,3,72);
   if(rand()%100<chSup)iniciarSuper(idx);}}""")

# kits dos 6: ofensivo -2 (Alex/Piu -1), leitura
# defensiva/recuo/rima +2; desespero metade
KITS = [
    ("leituraD", "leituraD==1?2:(regime<0?-1:-2)"),
    ("leitura", "leitura==1?2:(regime<0?-1:-2)"),
    ("leituraN", "leituraN==1?2:(regime<0?-1:-2)"),
    ("leituraA", "leituraA==1?2:-1"),
    ("leituraM", "leituraM==1?2:(regime<0?-1:-2)"),
]
for var, delta in KITS:
    fim = {"leituraD": "difCpu,2,leituraD==1?3:-2,70)){",
           "leitura": "guardaCuidado,difCpu,2,leitura==1?3:-2,70)){",
           "leituraN": "guardaCuidado,difCpu,2,leituraN==1?3:-2,70)){",
           "leituraA": "difCpu,1,leituraA==1?3:-1,70)){",
           "leituraM": "difCpu,2,leituraM==1?3:-2,70)){"}[var]
    troca(fim, fim[:-3] + f"),\n     vidaCuidado,difCpu,{delta},70)){{"
          " /* 0.138.0 vida */")
# Piu: rima (4) recupera +2, resto -1
troca("""     (leituraP==1||leituraP==3)?-1:3,70)){""",
"""     (leituraP==1||leituraP==3)?-1:3,70),
     vidaCuidado,difCpu,leituraP==4?2:-1,70)){
     /* 0.138.0 rima recupera vida; resto cuidado */""")
# aberturas dos 6 kits (as 6 restantes identicas)
troca("\n   if(rand()%100<cpuGuardaAjusta(cpuPlacarAjusta(",
      "\n   if(rand()%100<cpuVidaAjusta(cpuGuardaAjusta(\n"
      "     cpuPlacarAjusta(", vezes=6)

# esquiva rolando / fuga dash / perfeita / escape
troca("3*placarCuidado+6*guardaCuidado,dif)&&",
      "3*placarCuidado+6*guardaCuidado+\n"
      "         3*vidaNivel,dif)&& /* 0.138.0 vida */")
troca("cpuRelogioEscala(4*guardaCuidado,dif)-",
      "cpuRelogioEscala(4*guardaCuidado+\n"
      "        3*vidaNivel,dif)- /* 0.138.0 vida */")
troca("2*placarCuidado+2*guardaCuidado,dif)){",
      "2*placarCuidado+2*guardaCuidado+\n"
      "         2*vidaNivel,dif)){ /* 0.138.0 vida */")
troca("6*placarCuidado+6*guardaCuidado,dif)){",
      "6*placarCuidado+6*guardaCuidado+\n"
      "        3*vidaNivel,dif)){ /* 0.138.0 vida */")

# anti-aereo: whiff com vida baixa e presente
troca("""      int chAa=cpuGuardaAjusta(cpuPlacarAjusta(""",
"""      int chAa=cpuVidaAjusta(cpuGuardaAjusta(
       cpuPlacarAjusta(""")
troca("""       guardaPressao,guardaCuidado,dif,2,-2,88);
       /* 0.134.0 anti-aereo limpo drena na defesa */""",
"""       guardaPressao,guardaCuidado,dif,2,-2,88),
       vidaCuidado,dif,-2,88);
       /* 0.138.0 vida baixa nao arrisca o whiff */
       /* 0.134.0 anti-aereo limpo drena na defesa */""")

# defesa/postura: +3/nivel cru (chip defendido mata)
troca("""     chance=cpuGuardaAjusta(cpuPlacarAjusta(""",
"""     chance=cpuVidaAjusta(cpuGuardaAjusta(
      cpuPlacarAjusta(""")
troca("""      0,guardaCuidado,dif,0,3,88);
      /* 0.134.0 guarda descendo defende mais certo */""",
"""      0,guardaCuidado,dif,0,3,88),
      vidaNivel,dif,3,88);
      /* 0.138.0 vida baixa defende um fio mais */
      /* 0.134.0 guarda descendo defende mais certo */""")

# neutro: avanca/ataca menos, recua mais (canto manda)
troca("int avancaLonge=cpuGuardaAjusta(cpuPlacarAjusta(",
      "int avancaLonge=cpuVidaAjusta(cpuGuardaAjusta(\n"
      "     cpuPlacarAjusta(")
troca("""     guardaPressao,guardaCuidado,dif,2,
     regime<0?-1:-2,97);
     /* 0.134.0 fecha a guarda avancando */""",
"""     guardaPressao,guardaCuidado,dif,2,
     regime<0?-1:-2,97),
     vidaCuidado,dif,regime<0?-1:-2,97);
     /* 0.138.0 vida baixa avanca menos de longe */
     /* 0.134.0 fecha a guarda avancando */""")
troca("3*guardaCuidado-3*guardaPressao,dif):0);",
      "3*guardaCuidado-3*guardaPressao+\n"
      "      3*vidaCuidado,dif):0); /* 0.138.0 vida */")
troca("int avancaMedia=cpuGuardaAjusta(cpuPlacarAjusta(",
      "int avancaMedia=cpuVidaAjusta(cpuGuardaAjusta(\n"
      "     cpuPlacarAjusta(")
troca("""     guardaPressao,guardaCuidado,dif,2,
     regime<0?-1:-2,96);
     /* 0.134.0 avanca pra drenar; descendo, solido */""",
"""     guardaPressao,guardaCuidado,dif,2,
     regime<0?-1:-2,96),
     vidaCuidado,dif,regime<0?-1:-2,96);
     /* 0.138.0 vida baixa avanca menos de media */
     /* 0.134.0 avanca pra drenar; descendo, solido */""")
troca("int recuaMedia=cpuGuardaAjusta(cpuPlacarAjusta(",
      "int recuaMedia=cpuVidaAjusta(cpuGuardaAjusta(\n"
      "     cpuPlacarAjusta(")
troca("""     canto>0?0:guardaPressao,
     canto>0?0:guardaCuidado,dif,-2,3,24);
     /* 0.134.0 nao devolve a pressao de guarda */""",
"""     canto>0?0:guardaPressao,
     canto>0?0:guardaCuidado,dif,-2,3,24),
     canto>0?0:vidaCuidado,dif,3,24);
     /* 0.138.0 vida baixa cria espaco (canto manda) */
     /* 0.134.0 nao devolve a pressao de guarda */""")
troca("int atacaPerto=cpuGuardaAjusta(cpuPlacarAjusta(",
      "int atacaPerto=cpuVidaAjusta(cpuGuardaAjusta(\n"
      "     cpuPlacarAjusta(")
troca("""     regime<0?-1:(l->quem==3?-1:-2),94);
     /* 0.134.0 ataca pra quebrar, Piu metade */""",
"""     regime<0?-1:(l->quem==3?-1:-2),94),
     vidaCuidado,dif,
     regime<0?-1:(l->quem==3?-1:-2),94);
     /* 0.138.0 vida baixa ataca menos, Piu metade */
     /* 0.134.0 ataca pra quebrar, Piu metade */""")
troca("int recuaPerto=cpuGuardaAjusta(cpuPlacarAjusta(",
      "int recuaPerto=cpuVidaAjusta(cpuGuardaAjusta(\n"
      "     cpuPlacarAjusta(")
troca("""     canto>0?0:guardaPressao,
     canto>0?0:guardaCuidado,dif,-2,3,26);
     /* 0.134.0 recuo perto le a guarda */""",
"""     canto>0?0:guardaPressao,
     canto>0?0:guardaCuidado,dif,-2,3,26),
     canto>0?0:vidaCuidado,dif,3,26);
     /* 0.138.0 vida baixa recua colado (canto manda) */
     /* 0.134.0 recuo perto le a guarda */""")

# hop / pulo longe / especial / forte
troca("""    if(dist>105&&dist<215&&r<cpuGuardaAjusta(""",
"""    if(dist>105&&dist<215&&r<cpuVidaAjusta(
       cpuGuardaAjusta(""")
troca("""       guardaPressao,guardaCuidado,dif,1,-2,50)){
       /* 0.134.0 hop fecha; descendo nao pula */""",
"""       guardaPressao,guardaCuidado,dif,1,-2,50),
       vidaCuidado,dif,regime<0?-1:-2,50)){
       /* 0.138.0 vida baixa nao hoppa pra cima */
       /* 0.134.0 hop fecha; descendo nao pula */""")
troca("""    else if(dist>=215&&r<cpuGuardaAjusta(""",
"""    else if(dist>=215&&r<cpuVidaAjusta(
       cpuGuardaAjusta(""")
troca("""       0,guardaCuidado,dif,0,-2,36)){
       /* 0.134.0 pulo longe com guarda baixa nao */""",
"""       0,guardaCuidado,dif,0,-2,36),
       vidaCuidado,dif,-2,36)){
       /* 0.138.0 vida baixa pula menos de longe */
       /* 0.134.0 pulo longe com guarda baixa nao */""")
troca("""    if(!cima&&r<cpuGuardaAjusta(cpuPlacarAjusta(""",
"""    if(!cima&&r<cpuVidaAjusta(cpuGuardaAjusta(
       cpuPlacarAjusta(""")
troca("""       regime<0?-1:((l->quem==3||l->quem==5)?-1:-2),
       72)&&""",
"""       regime<0?-1:((l->quem==3||l->quem==5)?-1:-2),
       72),vidaCuidado,dif,
       regime<0?-1:((l->quem==3||l->quem==5)?-1:-2),
       72)&& /* 0.138.0 especial punivel c/ vida baixa */""")
troca("""     int forteCpu=l->energia>=50&&rand()%100<
      cpuGuardaAjusta(cpuPlacarAjusta(""",
"""     int forteCpu=l->energia>=50&&rand()%100<
      cpuVidaAjusta(cpuGuardaAjusta(cpuPlacarAjusta(""")
troca("""       dif,3,2,70),guardaPressao,guardaCuidado,
       dif,2,-2,70)+""",
"""       dif,3,2,70),guardaPressao,guardaCuidado,
       dif,2,-2,70),vidaCuidado,dif,-2,70)+
      /* 0.138.0 forte punivel com vida baixa */""")

# unico/direcional: fatia encolhe -2/nivel
troca("2*guardaPressao-2*guardaCuidado,dif)&&",
      "2*guardaPressao-2*guardaCuidado-\n"
      "       2*vidaCuidado,dif)&& /* 0.138.0 vida */",
      vezes=3)
troca("-2*guardaCuidado,dif)&&",
      "-2*guardaCuidado-2*vidaCuidado,dif)&&"
      " /* 0.138.0 vida */", vezes=3)
troca("2*guardaCuidado,dif)&&",
      "2*guardaCuidado+2*vidaCuidado,dif)&&"
      " /* 0.138.0 agarrao fura: so cuidado */")
# direcional (termo entre parenteses)
troca("""        (l->quem==4?0:guardaPressao)-
        guardaCuidado),dif)&&""",
"""        (l->quem==4?0:guardaPressao)-
        guardaCuidado-vidaCuidado),dif)&&
       /* 0.138.0 direcional punivel c/ vida baixa */""")
# corrida: nao corre pra dentro morrendo
troca("8*guardaPressao+8*guardaCuidado,dif):0)||",
      "8*guardaPressao+8*guardaCuidado+\n"
      "        4*vidaCuidado,dif):0)|| /* 0.138.0 vida */")

# taunt: nunca provocando com vida baixa
troca("""       guardaPressao==0&&guardaCuidado==0&&
       /* 0.134.0 nao provoca com janela de guarda""",
"""       guardaPressao==0&&guardaCuidado==0&&
       vidaNivel==0&& /* 0.138.0 nem morrendo */
       /* 0.134.0 nao provoca com janela de guarda""")

# super-cancel: gastar antes de cair (+3/nivel)
troca("""     if(rand()%100<cpuGuardaAjusta(cpuPlacarAjusta(""",
"""     if(rand()%100<cpuVidaAjusta(cpuGuardaAjusta(
        cpuPlacarAjusta(""")
troca("""        guardaPressao,guardaCuidado,dif,2,-1,72))
      iniciarSuper(idx); /* 0.134.0 cancel drena */}""",
"""        guardaPressao,guardaCuidado,dif,2,-1,72),
        vidaNivel,dif,3,72))
      iniciarSuper(idx); /* 0.138.0 vida; 0.134.0 drena */}""")

# cancel do combo que pegou: virada (+2/nivel cru)
troca("""            rand()%100<cpuRecursoAjusta(
             dif==0?15:dif==1?35:55,0,ecoCancel,dif,
             0,-4,90)){ /* 0.136.0 garra paga economiza */""",
"""            rand()%100<cpuVidaAjusta(cpuRecursoAjusta(
             dif==0?15:dif==1?35:55,0,ecoCancel,dif,
             0,-4,90),vidaNivel,dif,2,90)){
             /* 0.138.0 virada; 0.136.0 garra economiza */""")
troca("""rand()%100<cpuRecursoAjusta(
       dif==0?20:dif==1?40:65,0,ecoCancel,dif,0,-4,90)){
       /* 0.136.0 cancel pago economiza */""",
"""rand()%100<cpuVidaAjusta(cpuRecursoAjusta(
       dif==0?20:dif==1?40:65,0,ecoCancel,dif,0,-4,90),
       vidaNivel,dif,2,90)){
       /* 0.138.0 virada; 0.136.0 cancel economiza */""",
      vezes=5)

MAIN.write_text(D)
print("main.c 0.138.0 aplicado; cpuVidaAjusta x",
      D.count("cpuVidaAjusta("))
