#!/usr/bin/env python3
"""0.140.0 CPU LE A VIDA DO OPONENTE POR NIVEL
(paridade R36S v2.20.0): nivel 1 oponente <=35%,
2 <=25% (super mata), 3 chip (fechamento).
Pressao gradual + gasto sem overkill. So decisao."""
import shutil
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"
README = BASE / "README.md"
shutil.copy(MAIN, BASE / "tools/main-antes-v140-cpu-vida-oponente.c.bak")
shutil.copy(README, BASE / "tools/README-antes-v140-cpu-vida-oponente.md.bak")
D = MAIN.read_text()
assert '#define VERSAO_JOGO "0.139.0"' in D
assert "cpuVidaOponente" not in D


def troca(velho, novo, vezes=1):
    global D
    assert D.count(velho) == vezes, (velho[:70], D.count(velho))
    D = D.replace(velho, novo)


CAB = """/* 3DS 0.140.0 (CPU LE A VIDA DO OPONENTE POR
 * NIVEL -- pressao gradual e gasto sem overkill;
 * paridade R36S v2.20.0, auditoria pos-Alex D
 * 4/6, partes dificeis primeiro; Piu 5/6 aguarda
 * folha aprovada, sem desenho novo): espelho da
 * propria vida (0.138.0) e fim do penhasco do
 * fechamento -- a vida do oponente so existia em
 * chip (<=1/12, pressao de uma vez: ataca de
 * perto 70->86, especial 32->50, super +10,
 * forte +10); a 35/25% ela decidia IDENTICO a
 * vida cheia e no chip gastava super 65 e MAX 70
 * no dificil em quem cai num poke, com a energia
 * atravessando o round. Agora nivel derivado do
 * estado (sem campo novo): 1 = oponente <=35%,
 * 2 = <=25% (super mata), 3 = chip (fechamento
 * de sempre). Pressao gradual (dificil, regime
 * 0): ataca de perto 70->73/76/86, avanca media
 * 78->81/84/90, avanca longe 90->92/94/96,
 * especial 32->35/38/50 (Alex 42->44/46/60),
 * forte 35->38/41/44 (o +10 do chip vira degrau
 * 3/6/9), kit ofensivo 55->57/59/61 (Alex/Piu
 * metade; leitura defensiva/recuo/rima desce),
 * CD 65->67/69/71, recuo colado 14->11/8/8
 * devolve menos espaco, corrida fecha de mais
 * longe, cancel do combo que pegou 65->67/69/71
 * (garra 55->57/59/61), unico/direcional/
 * cruzado idem, taunt nunca com oponente
 * descendo. Gasto com leitura: super 55->57/60
 * na faixa que mata e 51 no chip (overkill:
 * guarda os 70 pro proximo round; castigo
 * tonto/guarda quebrada nao desconta),
 * super-cancel 60->62/65/56, MAX 70->70/68/64
 * (nao liga a janela pra fechar quem cai num
 * poke; desespero respeita metade). Pressao nao
 * entra no SDM pronto do oponente (respeito da
 * ameaca manda; no chip o fechamento manda),
 * castigo/oki nao passa, escala por dificuldade
 * (facil metade, normal 3/4, nunca sempre, piso
 * 3), attract espelha, treino/PvP nao sorteiam.
 * So decisao da CPU: frame data/dano/caixas/
 * custos/balanceamento/super canonico 70
 * intactos, PvP v3 sem campo novo (SNAP_TAM
 * 201), nenhum PNG novo (gfx.zip 436 integro,
 * SystemMode 64MB, RGBA5551, texturas ~26,1MB
 * < teto 32MB, sem 3D obrigatorio), desenho D
 * Darkness/Batuta/Nuscas/Alex/HUD retrato Opcao
 * A/logo/banner/icone/magrinho/uma skin/sem
 * raposa/bola roxa/Darkness so garra penultimo
 * + Assombrado chefao intactos, pt-BR, KOF nao
 * Smash. Teste novo
 * tools/test_cpu_vida_oponente.py (antes no
 * backup: sem cpuVidaOponente, numeros
 * identicos a 100/35/25%; harness dos helpers
 * reais, clips identicos). Renders-espelho
 * 470-472 guardados sem apresentar (regra 3
 * imagens/3h, proxima 22:04 de 2026-12-19;
 * espelho, nao captura do 3DS). Honestidade:
 * nada de desenho novo -- segue recombinacao
 * fina das poses aprovadas + quadros D
 * Darkness/Batuta/Nuscas/Alex, nao desenho a
 * mao quadro a quadro padrao KOF 2002, nao e
 * 100% nem igual ao video ainda; restam Piu
 * 5/6, Mushi 6/6, vozes reais, rastreador/
 * espacos, subir em bloco/CI/aparelho real.
 * Sem devkitARM local: .cia so no CI + teste no
 * 3DS real -- ainda nao e a vez do Guigo
 * testar, sem upload).
 * 3DS 0.139.0 (ALEX 4/6: DESENHO NOVO OPCAO D"""
troca("/* 3DS 0.139.0 (ALEX 4/6: DESENHO NOVO OPCAO D", CAB)
troca('#define VERSAO_JOGO "0.139.0"', '#define VERSAO_JOGO "0.140.0"')

# helpers depois da propria vida (mesmos degraus:
# cpuVidaNivel ja le quem esta em idx)
troca("""static int cpuVidaAjusta(int chance,int nivel,
    int dif,int deltaPorNivel,int teto){
 chance+=cpuRelogioEscala(deltaPorNivel*nivel,dif);
 if(chance<3)chance=3;
 if(chance>teto)chance=teto;
 return chance;}
static void atualizarLutador""",
"""static int cpuVidaAjusta(int chance,int nivel,
    int dif,int deltaPorNivel,int teto){
 chance+=cpuRelogioEscala(deltaPorNivel*nivel,dif);
 if(chance<3)chance=3;
 if(chance>teto)chance=teto;
 return chance;}
/* 0.140.0 CPU LE A VIDA DO OPONENTE POR NIVEL
 * (paridade R36S v2.20.0): mesmos degraus da
 * propria vida lendo o outro lado -- 1 =
 * oponente <=35%, 2 = <=25% (super mata), 3 =
 * chip (fechamento de sempre); derivado do
 * estado, sem campo novo (PvP v3 intacto). */
static int cpuVidaOponenteNivel(int idx){
 return cpuVidaNivel(1-idx);}
/* ajusta chance pela vida do oponente: delta x
 * nivel, mesma escala/teto do relogio/canto */
static int cpuVidaOponenteAjusta(int chance,
    int nivel,int dif,int deltaPorNivel,int teto){
 chance+=cpuRelogioEscala(deltaPorNivel*nivel,dif);
 if(chance<3)chance=3;
 if(chance>teto)chance=teto;
 return chance;}
static void atualizarLutador""")

# leitura no atualizarLutador (attract espelha;
# treino/PvP cpuLado=0 nao sorteiam)
troca(""" int vidaCuidado=(fechamento||o->tonto>0||
  o->guardaQuebrada>0||o->quedaTimer>0)?0:vidaNivel;""",
""" int vidaCuidado=(fechamento||o->tonto>0||
  o->guardaQuebrada>0||o->quedaTimer>0)?0:vidaNivel;
 /* 0.140.0 vida do oponente por nivel: fecha =
  * nivel cru fora do castigo/oki (cancel do
  * combo que pegou mata ate SDM pronto);
  * pressao zera no SDM pronto do oponente (o
  * respeito da ameaca manda; no chip o
  * fechamento manda); degrau 1/2 pros sitios
  * onde o chip ja esta no penhasco do pressao */
 int vidaOpNivel=cpuLado?cpuVidaOponenteNivel(idx):0;
 int vidaOpFecha=(o->tonto>0||o->guardaQuebrada>0||
  o->quedaTimer>0)?0:vidaOpNivel;
 int vidaOpPressao=(o->energia>=SUPER_CUSTO&&
  vidaOpNivel>=2&&!fechamento)?0:vidaOpFecha;
 int vidaOpDegrau=vidaOpPressao==3?0:vidaOpPressao;""")

# MAX: nao liga a janela pra fechar quem cai num
# poke (25% -2, chip -6; desespero metade;
# castigo nao desconta)
troca("""   chMaxCpu=cpuVidaAjusta(chMaxCpu,vidaNivel,
    difCpu,3,80);
   if(rand()%100<chMaxCpu)tentarModoMax(idx);}}""",
"""   chMaxCpu=cpuVidaAjusta(chMaxCpu,vidaNivel,
    difCpu,3,80);
   /* 0.140.0 oponente a 25/chip: MAX desconta
    * (energia e janela valem mais no proximo
    * round; desespero metade, castigo nao) */
   chMaxCpu=cpuVidaOponenteAjusta(chMaxCpu,1,
    difCpu,(o->tonto>0||o->guardaQuebrada>0)?0:
    (vidaOpNivel==3?-6:vidaOpNivel==2?-2:0)/
    (regime<0?2:1),80);
   if(rand()%100<chMaxCpu)tentarModoMax(idx);}}""")

# aberturas: CD + 6 kits (3 espacos) e
# super-cancel (5 espacos); cancela-defesa (2
# espacos, defesa) fica fora
troca("\n   if(rand()%100<cpuVidaAjusta(cpuGuardaAjusta(",
      "\n   if(rand()%100<cpuVidaOponenteAjusta(\n"
      "     cpuVidaAjusta(cpuGuardaAjusta(", vezes=7)
troca("\n     if(rand()%100<cpuVidaAjusta(cpuGuardaAjusta(",
      "\n     if(rand()%100<cpuVidaOponenteAjusta(\n"
      "        cpuVidaAjusta(cpuGuardaAjusta(")

# CD empurrao: derruba/drena pra fechar (+2)
troca("vidaCuidado,difCpu,-2,75))",
      "vidaCuidado,difCpu,-2,75),\n"
      "    vidaOpPressao,difCpu,2,75)) "
      "/* 0.140.0 CD fecha */")

# super neutro: faixa que mata chama (+2/+5),
# chip desconta (overkill, -4; castigo nao);
# sai o penhasco +10 do fechamento
troca("   if(fechamento){chSup+=10;if(chSup>72)chSup=72;}\n", "")
troca("""   chSup=cpuVidaAjusta(chSup,vidaNivel,difCpu,3,72);
   if(rand()%100<chSup)iniciarSuper(idx);}}""",
"""   chSup=cpuVidaAjusta(chSup,vidaNivel,difCpu,3,72);
   /* 0.140.0 super na faixa que mata (oponente
    * 35/25%) chama mais; no chip desconta --
    * overkill, guarda os 70 pro proximo round
    * (castigo tonto/guarda quebrada nao) */
   chSup=cpuVidaOponenteAjusta(chSup,1,difCpu,
    (o->tonto>0||o->guardaQuebrada>0)?0:
    vidaOpNivel==3?-4:vidaOpNivel==2?5:
    vidaOpNivel==1?2:0,72);
   if(rand()%100<chSup)iniciarSuper(idx);}}""")

# kits dos 6: ofensivo +2 (Alex/Piu +1),
# defensivo/recuo/rima desce
KITS = [
    ("vidaCuidado,difCpu,leituraD==1?2:(regime<0?-1:-2),70)){ /* 0.138.0 vida */",
     "vidaCuidado,difCpu,leituraD==1?2:(regime<0?-1:-2),70),\n"
     "     vidaOpPressao,difCpu,leituraD==1?-2:2,70)){"
     " /* 0.140.0 kit fecha; passo desce */"),
    ("vidaCuidado,difCpu,leitura==1?2:(regime<0?-1:-2),70)){ /* 0.138.0 vida */",
     "vidaCuidado,difCpu,leitura==1?2:(regime<0?-1:-2),70),\n"
     "     vidaOpPressao,difCpu,leitura==1?-2:2,70)){"
     " /* 0.140.0 kit fecha; guarda desce */"),
    ("vidaCuidado,difCpu,leituraN==1?2:(regime<0?-1:-2),70)){ /* 0.138.0 vida */",
     "vidaCuidado,difCpu,leituraN==1?2:(regime<0?-1:-2),70),\n"
     "     vidaOpPressao,difCpu,leituraN==1?-2:2,70)){"
     " /* 0.140.0 kit fecha; recuo desce */"),
    ("vidaCuidado,difCpu,leituraA==1?2:-1,70)){ /* 0.138.0 vida */",
     "vidaCuidado,difCpu,leituraA==1?2:-1,70),\n"
     "     vidaOpPressao,difCpu,leituraA==1?-1:1,70)){"
     " /* 0.140.0 kit fecha metade; recuo desce */"),
    ("vidaCuidado,difCpu,leituraP==4?2:-1,70)){",
     "vidaCuidado,difCpu,leituraP==4?2:-1,70),\n"
     "     vidaOpPressao,difCpu,\n"
     "     (leituraP==1||leituraP==3)?1:-1,70)){"
     " /* 0.140.0 nota/pandeiro fecham metade */"),
    ("vidaCuidado,difCpu,leituraM==1?2:(regime<0?-1:-2),70)){ /* 0.138.0 vida */",
     "vidaCuidado,difCpu,leituraM==1?2:(regime<0?-1:-2),70),\n"
     "     vidaOpPressao,difCpu,leituraM==1?-2:2,70)){"
     " /* 0.140.0 kit fecha; postura desce */"),
]
for velho, novo in KITS:
    troca(velho, novo)

# neutro: degrau 1/2 (chip ja esta no pressao)
troca("int avancaLonge=cpuVidaAjusta(cpuGuardaAjusta(",
      "int avancaLonge=cpuVidaOponenteAjusta(\n"
      "     cpuVidaAjusta(cpuGuardaAjusta(")
troca("vidaCuidado,dif,regime<0?-1:-2,97);",
      "vidaCuidado,dif,regime<0?-1:-2,97),\n"
      "     vidaOpDegrau,dif,2,97);"
      " /* 0.140.0 fecha de longe */")
troca("3*vidaCuidado,dif):0); /* 0.138.0 vida */",
      "3*vidaCuidado-3*vidaOpDegrau,dif):0);"
      " /* 0.140.0 nao devolve espaco */")
troca("int avancaMedia=cpuVidaAjusta(cpuGuardaAjusta(",
      "int avancaMedia=cpuVidaOponenteAjusta(\n"
      "     cpuVidaAjusta(cpuGuardaAjusta(")
troca("vidaCuidado,dif,regime<0?-1:-2,96);",
      "vidaCuidado,dif,regime<0?-1:-2,96),\n"
      "     vidaOpDegrau,dif,3,96);"
      " /* 0.140.0 fecha de media */")
troca("int recuaMedia=cpuVidaAjusta(cpuGuardaAjusta(",
      "int recuaMedia=cpuVidaOponenteAjusta(\n"
      "     cpuVidaAjusta(cpuGuardaAjusta(")
troca("canto>0?0:vidaCuidado,dif,3,24);",
      "canto>0?0:vidaCuidado,dif,3,24),\n"
      "     canto>0?0:vidaOpDegrau,dif,-2,24);"
      " /* 0.140.0 nao devolve (canto manda) */")
troca("int atacaPerto=cpuVidaAjusta(cpuGuardaAjusta(",
      "int atacaPerto=cpuVidaOponenteAjusta(\n"
      "     cpuVidaAjusta(cpuGuardaAjusta(")
troca("""     vidaCuidado,dif,
     regime<0?-1:(l->quem==3?-1:-2),94);""",
"""     vidaCuidado,dif,
     regime<0?-1:(l->quem==3?-1:-2),94),
     vidaOpDegrau,dif,l->quem==3?2:3,94);
     /* 0.140.0 ataca pra fechar, Piu metade */""")
troca("int recuaPerto=cpuVidaAjusta(cpuGuardaAjusta(",
      "int recuaPerto=cpuVidaOponenteAjusta(\n"
      "     cpuVidaAjusta(cpuGuardaAjusta(")
troca("canto>0?0:vidaCuidado,dif,3,26);",
      "canto>0?0:vidaCuidado,dif,3,26),\n"
      "     canto>0?0:vidaOpDegrau,dif,-3,26);"
      " /* 0.140.0 recuo colado desce (canto manda) */")

# especial neutro: degrau 1/2 (chip no pressao)
troca("if(!cima&&r<cpuVidaAjusta(cpuGuardaAjusta(",
      "if(!cima&&r<cpuVidaOponenteAjusta(\n"
      "       cpuVidaAjusta(cpuGuardaAjusta(")
troca("""       72),vidaCuidado,dif,
       regime<0?-1:((l->quem==3||l->quem==5)?-1:-2),
       72)&& /* 0.138.0 especial punivel c/ vida baixa */""",
"""       72),vidaCuidado,dif,
       regime<0?-1:((l->quem==3||l->quem==5)?-1:-2),
       72),vidaOpDegrau,dif,
       (l->quem==3||l->quem==5)?2:3,72)&&
       /* 0.140.0 especial fecha; 0.138.0 punivel */""")

# forte: degrau 3/6/9 no lugar do +10 do chip
troca("""     int forteCpu=l->energia>=50&&rand()%100<
      cpuVidaAjusta(cpuGuardaAjusta(cpuPlacarAjusta(""",
"""     int forteCpu=l->energia>=50&&rand()%100<
      cpuVidaOponenteAjusta(cpuVidaAjusta(
      cpuGuardaAjusta(cpuPlacarAjusta(""")
troca("""       dif,2,-2,70),vidaCuidado,dif,-2,70)+
      /* 0.138.0 forte punivel com vida baixa */
      /* 0.134.0 forte defendido drena no teto */
      (fechamento?10:0)&& /* 0.133.0 forte gasta
       * pra fechar/sobreviver; economia relaxada */""",
"""       dif,2,-2,70),vidaCuidado,dif,-2,70),
      vidaOpPressao,dif,3,70)&&
      /* 0.140.0 forte sobe por nivel do oponente
       * (o +10 do chip vira degrau 3/6/9);
       * 0.138.0 forte punivel com vida baixa;
       * 0.134.0 forte defendido drena no teto */""")

# unico/direcional/recuo pago: fatia abre pra
# fechar (+2/nivel); rima e recuo pago encolhem
# (termo dentro da escala subtraida: +2 encolhe)
troca("-2*guardaCuidado-2*vidaCuidado,dif)&& /* 0.138.0 vida */",
      "-2*guardaCuidado-2*vidaCuidado+\n"
      "        2*vidaOpPressao,dif)&& /* 0.140.0 unico fecha */",
      vezes=3)
troca("2*guardaCuidado+2*vidaCuidado,dif)&& /* 0.138.0 agarrao fura: so cuidado */",
      "2*guardaCuidado+2*vidaCuidado+\n"
      "        2*vidaOpPressao,dif)&& /* 0.140.0 agarrao fecha */")
troca("""        2*tonturaCuidado+2*recursoPressao+
        2*placarPressao-2*placarCuidado+
        2*guardaPressao-2*guardaCuidado-
       2*vidaCuidado,dif)&& /* 0.138.0 vida */""",
"""        2*tonturaCuidado+2*recursoPressao+
        2*placarPressao-2*placarCuidado+
        2*guardaPressao-2*guardaCuidado-
       2*vidaCuidado+2*vidaOpPressao,dif)&&
       /* 0.140.0 costas fecham */""")
troca("""       r<80-cpuRelogioEscala(2*recursoPressao+
        2*placarPressao-2*placarCuidado+
        2*guardaPressao-2*guardaCuidado-
       2*vidaCuidado,dif)&& /* 0.138.0 vida */""",
"""       r<80-cpuRelogioEscala(2*recursoPressao+
        2*placarPressao-2*placarCuidado+
        2*guardaPressao-2*guardaCuidado-
       2*vidaCuidado+2*vidaOpPressao,dif)&&
       /* 0.140.0 rima nao enrola o fechamento */""")
troca("        guardaCuidado-vidaCuidado),dif)&&",
      "        guardaCuidado-vidaCuidado+\n"
      "        vidaOpPressao),dif)&&"
      " /* 0.140.0 direcional fecha */")
troca("""       r<96-cpuRelogioEscala(2*recursoPressao+
        2*cpuRecursoEconomia(idx,20)+
        2*placarPressao-2*placarCuidado+
        2*guardaPressao-2*guardaCuidado-
       2*vidaCuidado,dif)&& /* 0.138.0 vida */""",
"""       r<96-cpuRelogioEscala(2*recursoPressao+
        2*cpuRecursoEconomia(idx,20)+
        2*placarPressao-2*placarCuidado+
        2*guardaPressao-2*guardaCuidado-
       2*vidaCuidado+2*vidaOpPressao,dif)&&
       /* 0.140.0 recuo pago nao devolve o fecho */""")

# cruzado: limiar desce pra fechar cruzando
troca("""      cpuRelogioEscala(4*tonturaCuidado+
       4*placarCuidado+4*guardaCuidado,dif);""",
"""      cpuRelogioEscala(4*tonturaCuidado+
       4*placarCuidado+4*guardaCuidado,dif)-
      cpuRelogioEscala(3*vidaOpPressao,dif);
      /* 0.140.0 cruza pra fechar */""")

# taunt: nunca com oponente descendo
troca("       vidaNivel==0&& /* 0.138.0 nem morrendo */",
      "       vidaNivel==0&&vidaOpNivel==0&&\n"
      "       /* 0.140.0 nem com oponente descendo */")

# corrida: fecha de mais longe (-8/nivel no
# limiar; canto continua mandando)
troca("        4*vidaCuidado,dif):0)|| /* 0.138.0 vida */",
      "        4*vidaCuidado-8*vidaOpPressao,dif):0)||\n"
      "        /* 0.140.0 corre pra fechar */")

# super-cancel: faixa que mata chama, chip
# desconta (mesma leitura do super neutro)
troca("        vidaNivel,dif,3,72))",
      "        vidaNivel,dif,3,72),1,dif,\n"
      "        vidaOpNivel==3?-4:vidaOpNivel==2?5:\n"
      "        vidaOpNivel==1?2:0,72)) "
      "/* 0.140.0 gasto */")

# cancel do combo que pegou: emenda pra fechar
# (+2/nivel cru fora do castigo; SDM pronto
# nao segura o combo que ja pegou)
troca("\n            rand()%100<cpuVidaAjusta(cpuRecursoAjusta(",
      "\n            rand()%100<cpuVidaOponenteAjusta(\n"
      "             cpuVidaAjusta(cpuRecursoAjusta(")
troca("&&rand()%100<cpuVidaAjusta(cpuRecursoAjusta(",
      "&&rand()%100<cpuVidaOponenteAjusta(\n"
      "       cpuVidaAjusta(cpuRecursoAjusta(",
      vezes=5)
troca("vidaNivel,dif,2,90)){",
      "vidaNivel,dif,2,90),vidaOpFecha,dif,2,90)){"
      " /* 0.140.0 emenda pra fechar */", vezes=6)

MAIN.write_text(D)
print("main.c 0.140.0 aplicado; cpuVidaOponenteAjusta x",
      D.count("cpuVidaOponenteAjusta("))
