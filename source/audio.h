/* Real Fighters 3DS 0.4.2 — audio NDSP sintetizado por codigo.
 * 0.4.2: Mushi falante (bla-bla rapido, birra e pausa de
 * quem demora a entender, sintetizado, sem voz imitada),
 * Alex impulsivo que estressa do nada (surtos abruptos, sem
 * glorificar agressao real) e Nuscas serio/lerdo de PC
 * (beeps e carregamento); Batuta/Piu da 0.4.1 mantidos.
 * 0.4.1: Batuta death metal/punk (riff grave distorcido/
 * palm mute, bateria punk, gutural sintetizado) e Piu rap/
 * rimas/produtor musical bobo (beat de rap sintetizado e
 * taunt alternando rima no beat e som de pato sintetizado),
 * sem voz imitada; direcionais frente/tras com som proprio.
 * Sons improvisados ORIGINAIS (sem assets de terceiros e sem voz
 * imitada): temporarios ate as gravacoes reais de cada lutador.
 * Sem dspfirm.cdc no SD o jogo abre mudo e nunca crasha. */
#ifndef RF_AUDIO_H
#define RF_AUDIO_H

/* efeitos de luta (quem = indice do lutador 0..5, da altura/timbre) */
enum { SOM_PASSO,SOM_PULO,SOM_POUSO,SOM_QUEDA,SOM_DASH,
       SOM_SOCO,SOM_CHUTE,SOM_ACERTO,SOM_ACERTO_FORTE,SOM_DEFESA,
       SOM_ESPECIAL,SOM_UNICO,SOM_TAUNT,
       SOM_DIRECIONAL_FRENTE,SOM_DIRECIONAL_TRAS, /* 0.4.1 */
       SOM_PIU_PATO, /* 0.4.1 pato do nada no idle, discreto */
       /* menu/anuncio (quem = -1) */
       SOM_MENU_MOVER,SOM_MENU_CONFIRMAR,SOM_MENU_VOLTAR,
       SOM_MENU_ERRO,SOM_PRONTO,SOM_LUTEM,SOM_KO,SOM_TEMPO,
       SOM_CORACAO }; /* 0.4.0 vida baixa */

/* musicas: 0 tema de menu, 1 Usina do Metal, 2 Corredor do
 * Terror, 3 Treino (mesma numeracao de cenarioAtual) */
enum { MUSICA_MENU=0,MUSICA_USINA=1,MUSICA_TERROR=2,MUSICA_TREINO=3 };

void audioInit(void);   /* guarda DSP: falhou = mudo, sem crash */
void audioExit(void);
/* chamar todo frame: troca a musica ao entrar/sair da luta e
 * respeita as opcoes Som/Musica na hora (liga/desliga). */
void audioAtualizar(int musicaDesejada,int somLigado,int musicaLigada);
void somTocar(int tipo,int quem);
/* 0.4.0 pan estereo: -1 esquerda, 0 centro, +1 direita
 * (posicao do lutador na tela de cima) */
void somTocarPos(int tipo,int quem,float pan);

#endif
