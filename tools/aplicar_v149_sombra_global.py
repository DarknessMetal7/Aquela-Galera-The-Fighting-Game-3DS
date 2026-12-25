#!/usr/bin/env python3
"""0.149.0 SOMBRA GLOBAL (esclarecimento do Guigo):
liberou uma vez, fica liberado em TODOS os slots,
igual Mobile/R36S -- a 0.148.0 liberava por slot
(trocar pra slot vazio bloqueava de novo).
Desbloqueio/contador de zeradas vira GLOBAL e
monotonico: vale a MAIOR zeradas entre os arquivos
RFZE1 dos 3 slots e a sessao, nunca diminui (slot
vazio, arquivo zeradas=0/corrompido ou troca de slot
nunca relockam); gravar continua no arquivo do slot
ativo (sem criar arquivo nos outros slots, pra slot
vazio seguir vazio), sempre com o valor global.
Progresso por slot mantido: placar RFPT3, desafios
RFDS1 e recorde de Sobrevivencia RFSV1 seguem de
cada slot. Migracao sem perder: nenhum formato novo,
save de hoje (slot 1 sem sufixo ou qualquer slot com
zeradas>=1) ja libera global na leitura. UI (ajuda
das Opcoes, menu, avisos de carregar/bloqueado)
mostra zeradas (geral) + liberado pra sempre.
Backup: tools/main-antes-v149-sombra-global.c.bak.
Rodar uma vez. Nao sobe nada pro GitHub."""
import shutil
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"
shutil.copyfile(MAIN, BASE / "tools/main-antes-v149-sombra-global.c.bak")
D = MAIN.read_text()


def troca(velho, novo, vezes=1):
    global D
    assert D.count(velho) == vezes, (velho[:70], D.count(velho))
    D = D.replace(velho, novo)


# ---------- cabecalho + versao ----------
troca("/* 3DS 0.148.0 (3 SLOTS DE SAVE + ATLAS DIVIDIDOS,",
"""/* 3DS 0.149.0 (SOMBRA GLOBAL: liberou uma vez, fica
 * liberado em todos os slots; esclarecimento do
 * Guigo, igual Mobile/R36S -- corrige a 0.148.0, que
 * liberava POR SLOT: trocar pra slot vazio bloqueava
 * de novo). Desbloqueio e contador de zeradas sao
 * GLOBAIS e MONOTONICOS: zeradasArcade vale a MAIOR
 * zeradas entre os arquivos RFZE1 dos 3 slots e a
 * sessao (zeradasPersistidasMax), nunca diminui --
 * slot vazio, arquivo com zeradas=0/corrompido e
 * troca de slot nunca relockam; resetProgressoSlot
 * nao zera mais o contador. Gravar continua no
 * arquivo do slot ATIVO (atomico + checksum como ja
 * era, sempre com o valor global; nao cria arquivo
 * nos outros slots, pra slot vazio seguir vazio) e
 * salvarZeradas/registrarZeradaArcade sincronizam o
 * maximo do SD antes, pra nunca gravar por cima de
 * um contador maior nem perder a zerada nova.
 * Progresso POR SLOT mantido: placar RFPT3, desafios
 * RFDS1 e recorde de Sobrevivencia RFSV1 sao de cada
 * slot (trocar restaura os dele, vazio comeca do
 * zero neles); opcoes/controles/acessibilidade/
 * boneco/replays seguem globais. Migracao sem
 * perder: nenhum formato novo -- save de hoje com
 * zeradas>=1 em qualquer slot (slot 1 sem sufixo
 * incluso) ja libera global na primeira leitura.
 * Trocar de slot so cancela se houver zerada ainda
 * nao gravada em slot nenhum e o SD falhar (se o
 * desbloqueio ja esta gravado em outro slot, a
 * troca segue). UI reflete o global: ajuda das
 * Opcoes mostra ativo/vazio do slot + zeradas
 * (geral) + Sombra liberado pra sempre/bloqueado,
 * menu/pontuacoes mostram zeradas (geral) e os
 * avisos de carregar/bloqueado dizem uma vez pra
 * sempre. Frame data/dano/caixas/PvP v3 SNAP_TAM
 * 201/replay/gameplay/gfx.zip 468 intactos, pt-BR.
 * Teste novo tools/test_sombra_global_slots.py
 * (harness C: maior entre slots, slot vazio nao
 * relocka, zeradas=0 nao relocka, progresso por
 * slot, migracao, SD) + suite completa. Sem
 * devkitARM local o .cia so sai no CI + teste no
 * 3DS real -- ainda nao e a vez do Guigo testar,
 * sem upload). */
/* 3DS 0.148.0 (3 SLOTS DE SAVE + ATLAS DIVIDIDOS,""")
troca('#define VERSAO_JOGO "0.148.0"',
      '#define VERSAO_JOGO "0.149.0"')

# ---------- contador global (declaracao/comentarios) ----------
troca("""/* 0.146.0 SOMBRA jogavel so depois da 1a zerada do
 * Arcade: contador persistente (RFZE1 no SD),
 * flag 1x por corrida e aviso da 1a liberacao.""",
"""/* 0.146.0 SOMBRA jogavel so depois da 1a zerada do
 * Arcade: contador persistente (RFZE1 no SD),
 * flag 1x por corrida e aviso da 1a liberacao.
 * 0.149.0 contador GLOBAL e monotonico (maior
 * zeradas entre os 3 slots e a sessao, nunca
 * diminui): liberou uma vez, fica liberado em
 * todos os slots, igual Mobile/R36S.""")
troca("""/* 0.148.0 3 slots de save: slotAtivo (1..3) e onde o
 * progresso (zeradas/placar/desafios/Sobrevivencia)
 * le/grava; slotEscolhido e o cursor das Opcoes;""",
"""/* 0.148.0 3 slots de save: slotAtivo (1..3) e onde o
 * progresso por slot (placar/desafios/Sobrevivencia)
 * le/grava e onde o contador GLOBAL de zeradas
 * (0.149.0) grava; slotEscolhido e o cursor das
 * Opcoes;""")

# ---------- leitura/escrita das zeradas: maior entre slots ----------
troca("""static int carregarZeradas(void){ /* 0.147.0: 1 = leu do SD */
 int z=0;
 char arq[64],bak[64]; /* 0.148.0 zeradas do slot ativo */
 caminhoSlot(arq,sizeof(arq),"real-fighters-zeradas",
  slotAtivo,"txt");
 caminhoSlot(bak,sizeof(bak),"real-fighters-zeradas",
  slotAtivo,"bak");
 if(lerZeradasArquivo(arq,&z)||
    lerZeradasArquivo(bak,&z)){
  zeradasArcade=z;return 1;}
 return 0;} /* sem arquivo valido: nao inventa nem apaga */""",
"""/* 0.149.0 maior zeradas gravada em QUALQUER slot
 * (txt ou .bak de cada um); -1 = nenhum arquivo
 * valido. E a fonte do contador global: um slot
 * com zeradas>=1 libera o Sombra em todos. */
static int zeradasPersistidasMax(void){
 int maior=-1;
 for(int s=1;s<=3;s++){
  char arq[64],bak[64];int z=-1;
  caminhoSlot(arq,sizeof(arq),"real-fighters-zeradas",
   s,"txt");
  caminhoSlot(bak,sizeof(bak),"real-fighters-zeradas",
   s,"bak");
  if(lerZeradasArquivo(arq,&z)||
     lerZeradasArquivo(bak,&z)){
   if(z>maior)maior=z;}}
 return maior;}
static int carregarZeradas(void){ /* 1 = leu do SD */
 /* 0.149.0 global monotonico: sobe pro maior entre
  * os slots, nunca desce (slot vazio, arquivo com
  * zeradas=0 ou corrompido nao relockam o que a
  * sessao/outro slot ja liberou) */
 int maior=zeradasPersistidasMax();
 if(maior<0)return 0; /* sem valido: nao inventa */
 if(maior>zeradasArcade)zeradasArcade=maior;
 return 1;}""")
troca("""static int salvarZeradas(void){
 char buf[128];""",
"""static int salvarZeradas(void){
 /* 0.149.0 sincroniza o maximo do SD antes de
  * gravar: o arquivo do slot ativo recebe o valor
  * GLOBAL, nunca um contador menor que o de outro
  * slot (e nao cria arquivo nos outros slots) */
 int maior=zeradasPersistidasMax();
 if(maior>zeradasArcade)zeradasArcade=maior;
 char buf[128];""")
troca('{char arq[64],tmp[64],bak[64]; /* 0.148.0 slot ativo */\n'
      '  caminhoSlot(arq,sizeof(arq),"real-fighters-zeradas",',
      '{char arq[64],tmp[64],bak[64]; /* 0.149.0 global no ativo */\n'
      '  caminhoSlot(arq,sizeof(arq),"real-fighters-zeradas",')

# info dos slots tambem sincroniza o global
troca("  slotInfoZeradas[s-1]=z;slotInfoExiste[s-1]=existe;}}",
"""  slotInfoZeradas[s-1]=z;slotInfoExiste[s-1]=existe;
  /* 0.149.0 info fresca tambem sobe o global */
  if(z>zeradasArcade)zeradasArcade=z;}}""")

# ---------- reset do slot nao relocka ----------
troca("""/* progresso zerado pra entrar num slot vazio (ou
 * trocar de slot): placar/desafios/recorde/zeradas
 * voltam ao padrao ANTES de ler os arquivos do slot;
 * opcoes/controles/acessibilidade/boneco globais nao
 * sao tocados aqui */""",
"""/* progresso zerado pra entrar num slot vazio (ou
 * trocar de slot): placar/desafios/recorde voltam ao
 * padrao ANTES de ler os arquivos do slot; o
 * contador GLOBAL de zeradas/Sombra (0.149.0) NAO
 * reseta -- liberou uma vez, fica liberado;
 * opcoes/controles/acessibilidade/boneco globais nao
 * sao tocados aqui */""")
troca(" zeradasArcade=0;sombraLiberadaAgora=0;}",
      " sombraLiberadaAgora=0; /* 0.149.0 global fica */}")

# ---------- carregar/trocar slot ----------
troca("""/* Opcoes > "Carregar jogo salvo" (0.148.0: escolhe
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
 * slot carregado. */""",
"""/* Opcoes > "Carregar jogo salvo" (0.148.0: escolhe
 * um dos 3 slots com esquerda/direita, A carrega):
 * le o SD de volta e comeca de novo no menu
 * principal (ARCADE). 0.149.0: zerou uma vez em
 * QUALQUER slot = Sombra liberado pra sempre em
 * todos (contador global monotonico, maior zeradas
 * entre os slots); slot vazio comeca do zero no
 * placar/desafios/recorde dele, mas NAO relocka o
 * Sombra. Nunca zerou em slot nenhum = bloqueado,
 * com aviso claro. Trocar de slot salva o progresso
 * do slot atual antes; a troca so cancela se houver
 * zerada ainda nao gravada em slot nenhum e o SD
 * falhar (nada se perde). Devolve 1 se o Sombra
 * esta liberado (global). */""")
troca("""  if(zeradasArcade>0&&!salvarZeradas()){""",
"""  /* 0.149.0 so cancela se a zerada ainda nao esta
   * gravada em slot nenhum (global ja salvo em
   * outro slot nao se perde trocando; nunca zerou
   * nao grava zeradas=0 a toa) */
  if(zeradasArcade>0&&
     zeradasArcade>zeradasPersistidasMax()&&
     !salvarZeradas()){""")
troca(""" {char buf[112];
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
  jogoSalvoAvisar(buf);}""",
""" {char buf[128]; /* 0.149.0 aviso reflete o global */
  if(sombraLiberado()&&trocou&&
     !slotInfoExiste[slotAtivo-1])
   snprintf(buf,sizeof(buf),
    "Slot %d vazio · zeradas (geral): %d · Sombra liberado pra sempre!",
    slotAtivo,zeradasArcade);
  else if(sombraLiberado()&&leuZeradas)
   snprintf(buf,sizeof(buf),
    "Slot %d carregado · zeradas (geral): %d · Sombra liberado pra sempre!",
    slotAtivo,zeradasArcade);
  else if(sombraLiberado())
   snprintf(buf,sizeof(buf),
    "Sombra liberado pra sempre nesta sessão · save não achado no SD");
  else if(trocou&&!slotInfoExiste[slotAtivo-1])
   snprintf(buf,sizeof(buf),
    "Slot %d vazio · Sombra bloqueado: zere o Arcade uma vez pra sempre",
    slotAtivo);
  else snprintf(buf,sizeof(buf),
   "Slot %d carregado · Sombra bloqueado: zere o Arcade uma vez pra sempre",
   slotAtivo);
  jogoSalvoAvisar(buf);}""")
# aviso cabe no buffer do jogoSalvoAviso (96 -> 128)
troca('static char jogoSalvoAviso[96]="";',
      'static char jogoSalvoAviso[128]=""; /* 0.149.0 */')

# ---------- registrar zerada: sincroniza antes de somar ----------
troca(""" zeradaRegistrada=1;
 if(zeradasArcade<999999)zeradasArcade++;
 sombraLiberadaAgora=zeradasArcade==1;""",
""" zeradaRegistrada=1;
 carregarZeradas(); /* 0.149.0 soma sobre o global */
 int antes=zeradasArcade;
 if(zeradasArcade<999999)zeradasArcade++;
 sombraLiberadaAgora=antes==0; /* 1a vez na vida */""")

# ---------- UI: ajuda das Opcoes reflete o global ----------
troca("""  if(optSel==6){ /* 0.148.0 estado do slot escolhido */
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
    s,s==slotAtivo?" · ativo":"",z>0?z:0);}""",
"""  if(optSel==6){ /* 0.149.0 slot + zeradas GLOBAL */
   int s=slotEscolhido;
   if(sombraLiberado())
    snprintf(buf,sizeof(buf),
     "Slot %d%s%s · zeradas (geral): %d · Sombra liberado pra sempre · A carrega",
     s,s==slotAtivo?" · ativo":"",
     slotInfoExiste[s-1]?"":" · vazio",zeradasArcade);
   else snprintf(buf,sizeof(buf),
    "Slot %d%s%s · zeradas (geral): %d · Sombra bloqueado: zere uma vez · A carrega",
    s,s==slotAtivo?" · ativo":"",
    slotInfoExiste[s-1]?"":" · vazio",zeradasArcade);}""")

# menu + pontuacoes: zeradas (geral)
troca('  "slot %d · zeradas: %d · Sombra liberado",',
      '  "slot %d · zeradas (geral): %d · Sombra liberado",')
troca('   "MELHORES DO ARCADE · ZERADAS: %d · "',
      '   "MELHORES DO ARCADE · ZERADAS (GERAL): %d · "')

# avisos de bloqueado: uma vez pra sempre
troca('  textoM("BLOQUEADO · zere o Arcade pra liberar",',
      '  textoM("BLOQUEADO · zere uma vez pra sempre",')
troca('''  textoM("SOMBRA bloqueado: zere o Arcade uma vez "
   "pra liberar",480,462,15,COR(255,170,170),0);}''',
      '''  textoM("SOMBRA bloqueado: zere o Arcade uma vez "
   "pra liberar pra sempre",480,462,15,COR(255,170,170),0);}''')
troca('  textoM("SOMBRA BLOQUEADO — zere o Arcade uma vez!",',
      '  textoM("SOMBRA BLOQUEADO — zere uma vez pra sempre!",')
troca('    "BLOQUEADO: zere o Arcade pra liberar");',
      '    "BLOQUEADO: zere o Arcade uma vez pra sempre");')

# boot: comentario da leitura global
troca(' carregarZeradas(); /* 0.146.0 zeradas (RFZE1) */',
      ' carregarZeradas(); /* 0.149.0 maior RFZE1 dos slots */')

MAIN.write_text(D)
print("main.c 0.149.0 Sombra global aplicado")
