#!/usr/bin/env python3
"""0.156.3: decisoes do Guigo (2026-12-20 17:13-17:15 -03).
1) Corredor do Terror (ID 2) = cenario do chefao Sombra
   (etapa final do Arcade + onda do Sombra na
   Sobrevivencia), fora das opcoes/aleatorio/PvP/attract.
   Save antigo com Terror na opcao abre como Aleatorio;
   replay/snapshot/PvP antigos com ID 2 desenham sem crash.
2) SOCD ultima apertada vence nos dois eixos, menus e
   luta (canais local/remoto); soltar volta pra outra.
3) Plateia generica da Usina fica (so registro).
Substituicoes exatas, cada uma conferida 1x."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
P = BASE / 'source/main.c'
t = P.read_text()


def troca(texto, velho, novo, nome):
    n = texto.count(velho)
    assert n == 1, f'{nome}: {n} ocorrencias'
    return texto.replace(velho, novo)


# ---------- cabecalho + versao ----------
t = troca(t, """/* 3DS 0.156.2 (MORPH FANTASMA DO DARKNESS FORA +""",
"""/* 3DS 0.156.3 (DECISOES DO GUIGO 2026-12-20: TERROR
 * DO CHEFAO + SOCD ULTIMA APERTADA + PLATEIA FICA):
 * (1) Corredor do Terror (ID 2) sai dos cenarios
 * comuns (opcoes/aleatorio/PvP/attract so giram
 * Usina do Metal/Pratica/Praca da Roldao) e vira o
 * cenario da luta do chefao Sombra -- etapa final
 * do Arcade (1v1/2v2/3v3, vence ate a opcao fixa)
 * e onda do Sombra na Sobrevivencia (onda%7==0).
 * ID preservado: save antigo com Terror na opcao
 * abre como Aleatorio sem crash, replay/snapshot/
 * PvP antigos com cenario 2 seguem desenhando o
 * Terror (atlas/heap intocados, gfx.zip 569).
 * (2) SOCD: vale a ULTIMA direcao apertada
 * (last-input-priority) nos dois eixos, menus e
 * luta (D-pad+Circle Pad, convidado PvP antigo);
 * soltar a ultima volta pra outra segurada, sem
 * re-disparar dash/pulo; mash/idade da guarda/hop
 * pelo bruto (sem farm de defesa perfeita, igual
 * antes); buffer le a direcao atual por cima da
 * do aperto. Dois lados no MESMO quadro:
 * direita/baixo vencem (desempate deterministico).
 * (3) Plateia generica da Usina do Metal FICA
 * como esta (decisao dele; nada mexido nela).
 * Sem tocar frame data/dano/caixas/super 70/PvP
 * v3 SNAP_TAM 201/save 3 slots+autosave/Carregar
 * jogo salvo/Sombra apos zerar/narrador pt-BR;
 * folhas Darkness D, Batuta D, Nuscas D, Alex D,
 * Piu C cordao reto, Mushi E, Sombra D, uma skin,
 * magrinhos, sem raposa. Teste novo
 * tools/test_terror_socd_v1563.py. Sem devkitARM
 * local o .cia so sai no CI + aparelho real --
 * sem upload/link, ainda nao e a vez do Guigo
 * testar, sem 100%/igual ao video.
 * 3DS 0.156.2 (MORPH FANTASMA DO DARKNESS FORA +""", 'cabecalho')
t = troca(t, '#define VERSAO_JOGO "0.156.2"',
          '#define VERSAO_JOGO "0.156.3"', 'versao')

# ---------- SOCD ultima apertada ----------
velho = t[t.index('/* 0.70.0 LIMPEZA SOCD'):t.index('/* fisico -> logico')]
novo = '''/* 0.156.3 SOCD ULTIMA APERTADA (decisao do Guigo
 * 2026-12-20, substitui o neutro da 0.70.0,
 * paridade Mobile 0.161.3): esquerda+direita (e
 * cima+baixo) seguradas juntas, vale a ULTIMA
 * direcao apertada no eixo; soltar a ultima volta
 * pra outra se ainda segurada. No 3DS o oposto
 * nasce da UNIAO D-pad + Circle Pad (um pra cada
 * lado) e dos bits de um convidado PvP de versao
 * antiga. Cada canal (local/remoto) guarda o
 * bruto anterior e o vencedor de cada eixo: borda
 * de subida do bruto vira o vencedor; vencedor
 * solto com o oposto segurado, o oposto reassume.
 * Os dois lados subindo no MESMO quadro:
 * direita/baixo vencem (desempate deterministico).
 * Diagonal normal passa inteira. O estado
 * SEGURADO le o resolvido; as BORDAS (dash/pulo)
 * so valem pra direcao vencedora (soltar a
 * vencedora nao re-dispara o ja segurado); o mash
 * da tontura, a idade da guarda e o corte do hop
 * leem o BRUTO (sem farm de defesa perfeita).
 * Menus: o loop principal resolve o segurado e
 * filtra o down pra vencedora (ultima apertada
 * move o foco; repeticao segue a vencedora). */
typedef struct { u32 prev; int venceH,venceV; } SocdCanal;
static SocdCanal socdLocal,socdRemoto;
static u32 resolverDirecoesSocd(u32 k,SocdCanal*c){
 u32 prev=c->prev;
 if((k&KEY_LEFT)&&!(prev&KEY_LEFT))c->venceH=-1;
 if((k&KEY_RIGHT)&&!(prev&KEY_RIGHT))c->venceH=1;
 if((k&KEY_UP)&&!(prev&KEY_UP))c->venceV=-1;
 if((k&KEY_DOWN)&&!(prev&KEY_DOWN))c->venceV=1;
 if(c->venceH==-1&&!(k&KEY_LEFT))
  c->venceH=(k&KEY_RIGHT)?1:0;
 if(c->venceH==1&&!(k&KEY_RIGHT))
  c->venceH=(k&KEY_LEFT)?-1:0;
 if(c->venceV==-1&&!(k&KEY_UP))
  c->venceV=(k&KEY_DOWN)?1:0;
 if(c->venceV==1&&!(k&KEY_DOWN))
  c->venceV=(k&KEY_UP)?-1:0;
 if(!c->venceH)
  c->venceH=(k&KEY_RIGHT)?1:(k&KEY_LEFT)?-1:0;
 if(!c->venceV)
  c->venceV=(k&KEY_DOWN)?1:(k&KEY_UP)?-1:0;
 c->prev=k&(KEY_LEFT|KEY_RIGHT|KEY_UP|KEY_DOWN);
 k&=~(KEY_LEFT|KEY_RIGHT|KEY_UP|KEY_DOWN);
 if(c->venceH==-1)k|=KEY_LEFT;
 if(c->venceH==1)k|=KEY_RIGHT;
 if(c->venceV==-1)k|=KEY_UP;
 if(c->venceV==1)k|=KEY_DOWN;
 return k;}
/* buffer do golpe: por eixo, a direcao ATUAL (a
 * ultima apertada de verdade) vence a guardada no
 * aperto; eixo sem direcao atual usa a do aperto */
static u32 socdUniaoAtual(u32 atual,u32 guardado){
 u32 r=atual|guardado;
 if(atual&(KEY_LEFT|KEY_RIGHT))
  r=(r&~(KEY_LEFT|KEY_RIGHT))|
   (atual&(KEY_LEFT|KEY_RIGHT));
 if(atual&(KEY_UP|KEY_DOWN))
  r=(r&~(KEY_UP|KEY_DOWN))|(atual&(KEY_UP|KEY_DOWN));
 return r;}
'''
t = t.replace(velho, novo)

t = troca(t, """/* fisico -> logico (so luta/pacote PvP; menus nao passam
 * aqui). Direcoes/START/SELECT atravessam, com o
 * segurado ja limpo SOCD (o down fica bruto: mash
 * conta aperto novo e dash/pulo sao barrados no
 * atualizarLutador pela direcao ativa no neutro).""",
"""/* fisico -> logico (so luta/pacote PvP; menus resolvem
 * no loop principal). Direcoes/START/SELECT
 * atravessam, com o segurado ja resolvido pelo SOCD
 * ultima apertada (o down ja veio filtrado pra
 * vencedora do loop; mash conta aperto novo).""",
'traduzir doc')
t = troca(t, """ u32 h=limparDirecoesSocd(heldF&(KEY_LEFT|KEY_RIGHT|
  KEY_UP|KEY_DOWN|KEY_START|KEY_SELECT));""",
""" u32 h=resolverDirecoesSocd(heldF&(KEY_LEFT|KEY_RIGHT|
  KEY_UP|KEY_DOWN|KEY_START|KEY_SELECT),&socdLocal);""",
'traduzir resolve')
t = troca(t, """    bh=limparDirecoesSocd(held|bufHeldF[idx]); /* 0.70.0 */""",
"""    bh=socdUniaoAtual(held,bufHeldF[idx]); /* 0.156.3 */""",
'buffer uniao')
t = troca(t, """  /* 0.70.0 SOCD: cima apertado com baixo segurado nao
   * pula nem fica no buffer (soltar o baixo nao
   * re-dispara); cima ativo no neutro bufferiza igual */""",
"""  /* 0.156.3 SOCD ultima apertada: cima apertado com
   * baixo segurado vira o vencedor e pula; soltar o
   * cima devolve o baixo (agacha) sem re-disparar */""",
'pulo comentario')
t = troca(t, """   /* 0.70.0 convidado antigo mandando opostos: host
    * limpa o segurado e guarda o bruto p/ idade/hop */
   remotoHeldBruta=bitsParaTeclas(p[0]);
   remotoHeld=limparDirecoesSocd(remotoHeldBruta);""",
"""   /* 0.156.3 convidado antigo mandando opostos: host
    * resolve pela ultima apertada (canal remoto) e
    * guarda o bruto p/ idade/hop */
   remotoHeldBruta=bitsParaTeclas(p[0]);
   remotoHeld=resolverDirecoesSocd(remotoHeldBruta,
    &socdRemoto);""", 'remoto resolve')
t = troca(t, """  if(frame-pvpUltimoInput>30)remotoHeld=remotoHeldBruta=0;""",
"""  if(frame-pvpUltimoInput>30){remotoHeld=remotoHeldBruta=0;
   socdRemoto.prev=0;socdRemoto.venceH=socdRemoto.venceV=0;}""",
'remoto timeout')

# loop principal: resolve + filtra down + repeticao vencedora
t = troca(t, """  down|=analog&~analogPrev;held|=analog;analogPrev=analog;
  /* segurar o D-pad repete nos menus/selecao (responsivo,
   * sem afetar a luta nem a digitacao do IP) */
  {static u32 repDir=0;static int repTimer=0;
   u32 dirHeld=held&(KEY_UP|KEY_DOWN|KEY_LEFT|KEY_RIGHT);""",
"""  down|=analog&~analogPrev;held|=analog;analogPrev=analog;
  /* 0.156.3 SOCD ultima apertada (menus e luta): o
   * canal local resolve o segurado e o down de
   * direcao so passa pra vencedora -- apertar o
   * oposto com um lado segurado move pra ele;
   * soltar a vencedora nao gera down novo */
  u32 heldResolvido=resolverDirecoesSocd(held,&socdLocal);
  down=(down&~(KEY_UP|KEY_DOWN|KEY_LEFT|KEY_RIGHT))|
   (down&heldResolvido&(KEY_UP|KEY_DOWN|KEY_LEFT|KEY_RIGHT));
  /* segurar o D-pad repete nos menus/selecao (responsivo,
   * sem afetar a luta nem a digitacao do IP); a
   * repeticao segue a direcao vencedora do SOCD */
  {static u32 repDir=0;static int repTimer=0;
   u32 dirHeld=heldResolvido&
    (KEY_UP|KEY_DOWN|KEY_LEFT|KEY_RIGHT);""", 'loop socd')

# ---------- cenario: Terror do chefao ----------
velho_esc = t[t.index('/* 0.73.0 decisao central do cenario'):
              t.index('/* define o lutador do lado')]
novo_esc = '''/* 0.156.3 decisao central do cenario (decisoes do
 * Guigo 2026-12-20, paridade Mobile 0.161.3): a
 * luta do chefao Sombra -- etapa final do Arcade
 * e onda do Sombra na Sobrevivencia -- e sempre
 * no Corredor do Terror (2), vencendo ate a opcao
 * fixa. Nos comuns o Terror nao entra: opcao fixa
 * manda (1 Usina/3 Pratica/4 Praca da Roldao), no
 * Aleatorio a Sobrevivencia alterna Praca/Usina,
 * a penultima do Arcade (Darkness) e na Praca e
 * VS/Treino/Desafios/PvP sorteiam entre os 3
 * comuns. IDs antigos preservados (save/replay/
 * PvP com 2 abrem desenhando o Terror). */
static int escolherCenario(void){
 if(arcadeEtapaFinal())return 2; /* chefao: Terror */
 if(sobrevivenciaAtivo&&sobrevivenciaOponente()==
    IDX_ASSOMBRADO)return 2; /* onda do Sombra */
 if(optCenario==1||optCenario==3||optCenario==4)
  return optCenario;
 if(sobrevivenciaAtivo)
  return ondasVencidas%2==0?4:1; /* praca/usina */
 if(arcadePenultimo())return 4; /* Darkness: Praca */
 {static const int comuns[3]={1,3,4};
  return comuns[rand()%3];}}
'''
t = t.replace(velho_esc, novo_esc)

t = troca(t, """  optSom=opt[2];optMusica=opt[3];optCenario=opt[4];""",
"""  optSom=opt[2];optMusica=opt[3];optCenario=opt[4];
  /* 0.156.3 save antigo com Terror (2) na opcao
   * abre como Aleatorio, sem crash */
  if(optCenario==2)optCenario=0;""", 'opcao salva')
t = troca(t, """    optCenario==0?"Aleatório":optCenario==1?"Usina do Metal":
    optCenario==2?"Terror":optCenario==3?"Prática":
    "Praça da Roldão"); /* 0.73.0 palco; nome 0.153.0 */""",
"""    optCenario==0?"Aleatório":optCenario==1?"Usina do Metal":
    optCenario==3?"Prática":
    "Praça da Roldão"); /* 0.156.3 Terror fora das opcoes */""",
'opcoes rotulo')
t = troca(t, """    if(d&&optSel==4)optCenario=(optCenario+5+d)%5; /* 0.73.0 */""",
"""    if(d&&optSel==4){ /* 0.156.3 ciclo so dos comuns:
     * Aleatorio/Usina/Pratica/Praca (Terror e do chefao) */
     static const int ciclo[4]={0,1,3,4};int ci=0;
     for(int k=0;k<4;k++)if(ciclo[k]==optCenario)ci=k;
     optCenario=ciclo[(ci+4+d)%4];}""", 'opcoes ciclo')
t = troca(t, """ cenarioAtual=1+(attractRodada%4); /* 0.73.0 gira os 4 */""",
""" {static const int comuns[3]={1,3,4};
  cenarioAtual=comuns[attractRodada%3];} /* 0.156.3 demo sem Terror */""",
'attract cenario')
t = troca(t, """ snprintf(dyn1[4],96,"OPÇÕES: controles/acessível/Praça da Roldão · REPLAYS: X fixa");""",
""" snprintf(dyn1[4],96,"Opostas: vale a última · Terror é o palco do chefão");""",
'comandos linha')

# so a mencao historica do changelog fica
assert t.count('limparDirecoesSocd') == 1, t.count('limparDirecoesSocd')
P.write_text(t)
print('3DS 0.156.3 aplicado')
