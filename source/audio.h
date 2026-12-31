/* Aquela Galera The Fighting Game 3DS (audio 0.120.0)
 * 0.120.0 DARKNESS (1/6) sons de assinatura de
 * garra/sombra/lua (whiff da garra, chute,
 * impacto, defesa, super/SDM, MAX, entrada,
 * vitoria): era o unico sem (caia nos genericos);
 * especial Treva/unico/teleporte/direcionais/
 * taunt/selecao dele ja tinham motivo proprio.
 * Sem bola roxa, sem soco fechado, sem voz. — audio NDSP sintetizado por codigo.
 * 0.117.0 MUSHI (6/6) sons de assinatura de
 * judo/tatame/pegada/falante (whiff, impacto,
 * defesa/postura, carga do Tremor, super/SDM,
 * MAX, entrada, vitoria, com bla-bla/birra/
 * pausa sintetizados sem imitar voz real, sem
 * raio); especial Tremor/unico Arremesso/
 * frente Agarrao/tras Postura/taunt/selecao
 * dele ja tinham motivo proprio.
 * 0.112.0 PIU (5/6) sons de assinatura de beat/
 * rima/pato (whiff, impacto, defesa, super/SDM,
 * MAX, entrada, vitoria, com quack sintetizado
 * na entrada/vitoria/super/SDM); especial nota/
 * unico rima/taunt beat+pato/pandeiro/trompete/
 * selecao dele ja tinham motivo proprio.
 * 0.107.0 ALEX (4/6) sons de assinatura de corte/
 * sumico/drama de poser (whiff, impacto, defesa,
 * super/SDM, MAX, entrada, vitoria); especial/
 * unico/taunt/direcionais/selecao dele ja tinham
 * motivo proprio (tras ganhou o whoosh do sumico
 * que faltava). Sem punho de fogo/projétil.
 * 0.102.0 NUSCAS (3/6) sons de assinatura de giro/
 * vento/folha (whiff, impacto, defesa, super/SDM,
 * MAX, entrada, vitoria); especial/unico/taunt/
 * direcionais/selecao dele ja tinham motivo giratorio
 * proprio (sem beep de PC desde a 0.24.0).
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
       SOM_CORACAO, /* 0.4.0 vida baixa */
       SOM_DEFESA_PERFEITA, /* 0.29.0 just defend */
       SOM_CRUZADO, /* 0.30.0 ataque cruzado */
       SOM_ESCAPE_AGARRAO, /* 0.31.0 escape de agarrão */
       SOM_ROLAMENTO, /* 0.32.0 rolamento de recuperacao */
       SOM_PUNIU, /* 0.33.0 punicao: estalo seco */
       SOM_CONTRA_ATAQUE, /* 0.34.0 estalo agudo subindo */
       SOM_REVERSAL, /* 0.35.0 estalo grave subindo */
       SOM_CANCELA_DEFESA, /* 0.36.0 empurrao grave descendo */
       SOM_REC_AEREA, /* 0.37.0 whoosh agudo subindo */
       SOM_GUARDA_QUEBRADA, /* 0.38.0 vidro/metal quebrando */
       SOM_MODO_MAX, /* 0.39.0 power-up: acorde subindo */
       SOM_EMPURRAO_CD, /* 0.41.0 baque grave do CD */
       /* 0.45.0 sons que faltavam (anexados no fim: os
        * valores antigos nao mudam) */
       SOM_VS, /* tela VS: impacto + acorde curto */
       SOM_VITORIA, /* fim da luta: jingle original subindo */
       SOM_SELECAO, /* confirmar lutador: assinatura dele
                      * (quem 0..5; 6 = Assombrado, sombra) */
       SOM_ATTRACT, /* demonstracao comecando: chamada */
       SOM_TONTURA, /* 0.50.0 dizzy: sino girando */
       SOM_SUPER, /* 0.62.0 super/desespero: power chord
                      * + sino + baque (anexado no fim) */
       SOM_PRIMEIRO_GOLPE, /* 0.64.0 sino de abertura do
                      * round (anexado no fim) */
       SOM_ESQUIVA, /* 0.75.0 esquiva rolando: whoosh
                      * subindo proprio (anexado no fim) */
       /* 0.96.0 BATUTA (2/6) sons de assinatura que
        * faltavam/foram genericos (anexados no fim: os
        * valores antigos nao mudam; quem=1, Assombrado
        * forma-Batuta herda pelo quem) */
       SOM_BATUTA_SOCO, /* whiff soco pesado dele */
       SOM_BATUTA_CHUTE, /* whiff chute/rasteira/CD dele */
       SOM_BATUTA_IMPACTO, /* acerto dele: baque sismico */
       SOM_BATUTA_DEFESA, /* armadura/Guarda/defesa dele */
       SOM_BATUTA_CARGA, /* Punho Sismico carregando */
       SOM_BATUTA_SUPER, /* Onda Sismica Gigante */
       SOM_BATUTA_SDM, /* SDM: mais grave e longo */
       SOM_BATUTA_MAX, /* Modo MAX dele */
       SOM_BATUTA_ENTRADA, /* assinatura da entrada */
       SOM_BATUTA_VITORIA, /* assinatura da vitoria */
       /* 0.102.0 NUSCAS (3/6) sons de assinatura que
        * faltavam/foram genericos (anexados no fim: os
        * valores antigos nao mudam; quem=2, Assombrado
        * forma-Nuscas herda pelo quem). Giro/vento/
        * folha, sem computador/erro/glitch. */
       SOM_NUSCAS_SOCO, /* whiff soco girando dele */
       SOM_NUSCAS_CHUTE, /* whiff chute/CD dele */
       SOM_NUSCAS_IMPACTO, /* acerto dele: folha/vento */
       SOM_NUSCAS_DEFESA, /* defesa dele: folhas seguram */
       SOM_NUSCAS_SUPER, /* GIRO SAMAMBAIA TOTAL */
       SOM_NUSCAS_SDM, /* SDM: redemoinho mais fundo */
       SOM_NUSCAS_MAX, /* Modo MAX dele */
       SOM_NUSCAS_ENTRADA, /* assinatura da entrada */
       SOM_NUSCAS_VITORIA, /* assinatura da vitoria */
       /* 0.107.0 ALEX (4/6) sons de assinatura que
        * faltavam/foram genericos (anexados no fim: os
        * valores antigos nao mudam; quem=5, Assombrado
        * forma-Alex herda pelo quem). Corte seco,
        * sumico/aparicao e drama de poser, sem punho
        * de fogo, projetil ou voz imitada. */
       SOM_ALEX_SOCO, /* whiff soco rapido dele */
       SOM_ALEX_CHUTE, /* whiff chute/CD dele */
       SOM_ALEX_IMPACTO, /* acerto dele: corte seco */
       SOM_ALEX_DEFESA, /* defesa dele: corte aparado */
       SOM_ALEX_SUPER, /* CORTE PELAS COSTAS */
       SOM_ALEX_SDM, /* SDM: sequencia mais funda */
       SOM_ALEX_MAX, /* Modo MAX dele */
       SOM_ALEX_ENTRADA, /* assinatura da entrada */
       SOM_ALEX_VITORIA, /* assinatura da vitoria */
       /* 0.112.0 PIU (5/6) sons de assinatura que
        * faltavam/foram genericos (anexados no fim: os
        * valores antigos nao mudam; quem=3, Assombrado
        * forma-Piu herda pelo quem). Beat de rap,
        * rima, guizo de pandeiro e quack de pato
        * sintetizados originais, sem voz imitada,
        * sem teclado/notas embutidos. */
       SOM_PIU_SOCO, /* whiff soco no beat dele */
       SOM_PIU_CHUTE, /* whiff chute/CD dele */
       SOM_PIU_IMPACTO, /* acerto dele: bumbo+caixa */
       SOM_PIU_DEFESA, /* defesa dele: guizo aparado */
       SOM_PIU_SUPER, /* BEAT FINAL DA TURMA */
       SOM_PIU_SDM, /* SDM: beat maior + quack duplo */
       SOM_PIU_MAX, /* Modo MAX dele: beat subindo */
       SOM_PIU_ENTRADA, /* assinatura da entrada */
       SOM_PIU_VITORIA, /* assinatura da vitoria */
       /* 0.117.0 MUSHI (6/6) sons de assinatura que
        * faltavam/foram genericos (anexados no fim: os
        * valores antigos nao mudam; quem=4, Assombrado
        * forma-Mushi herda pelo quem). Judo/tatame/
        * pegada e esforco falante sintetizados
        * originais, sem voz imitada, sem raio/avental. */
       SOM_MUSHI_SOCO, /* whiff soco dele */
       SOM_MUSHI_CHUTE, /* whiff chute/CD dele */
       SOM_MUSHI_IMPACTO, /* acerto dele: baque tatame */
       SOM_MUSHI_DEFESA, /* defesa/postura dele */
       SOM_MUSHI_CARGA, /* Tremor no Chao carregando */
       SOM_MUSHI_SUPER, /* JUDO QUE JOGA LONGE */
       SOM_MUSHI_SDM, /* SDM: mais fundo e falante */
       SOM_MUSHI_MAX, /* Modo MAX dele */
       SOM_MUSHI_ENTRADA, /* assinatura da entrada */
       SOM_MUSHI_VITORIA, /* assinatura da vitoria */
       /* 0.120.0 DARKNESS (1/6) sons de assinatura
        * que faltavam/foram genericos (anexados no
        * fim: os valores antigos nao mudam; quem=0,
        * Assombrado forma-Darkness herda pelo quem).
        * Rasgo de garra, sombra e sino da lua
        * sintetizados originais, sem bola roxa,
        * sem punho fechado e sem voz imitada. */
       SOM_DARK_SOCO, /* whiff da garra: rasgo */
       SOM_DARK_CHUTE, /* whiff chute/CD dele */
       SOM_DARK_IMPACTO, /* acerto dele: rasgo+baque */
       SOM_DARK_DEFESA, /* defesa dele: garra aparada */
       SOM_DARK_SUPER, /* super dele: rasgoes na lua */
       SOM_DARK_SDM, /* SDM: mais fundo e longo */
       SOM_DARK_MAX, /* Modo MAX dele */
       SOM_DARK_ENTRADA, /* assinatura da entrada */
       SOM_DARK_VITORIA, /* assinatura da vitoria */
       /* 2026-12-22 narrador de combo (Guigo): chamada
        * sintetizada propria por marco, sem voz gravada;
        * anexados no fim, valores antigos nao mudam.
        * COMBO = marco 5 (entusiasmo do video) */
       SOM_NARRADOR_COMBO,
       SOM_NARRADOR_COMBO3, /* 3: meio entediado, descendo */
       SOM_NARRADOR_COMBO7 }; /* 7+: muito empolgado */

/* musicas: mesma numeracao de cenarioAtual (1..7) +
 * 0 menu. MUSICA_CENARIOS_2026_12_30: uma faixa
 * ORIGINAL sintetizada por cenario (metal/rock n
 * roll, sem asset oficial/copiado), troca ao entrar
 * no cenario via audioAtualizar(cenarioAtual);
 * so a faixa atual fica no heap linear (leve Old).
 * 1 Usina metal, 2 Chatuba metal sombrio, 3 Praca
 * manha rock n roll, 4 Praca tarde riff melodico,
 * 5 Bar Amarelinho boogie, 6 Garage grind/punk,
 * 7 Praca noite metal melodico. Nomes TERROR/
 * TREINO mantidos (IDs antigos de save/replay). */
enum { MUSICA_MENU=0,MUSICA_USINA=1,MUSICA_TERROR=2,
       MUSICA_TREINO=3,MUSICA_PRACA=4,
       MUSICA_AMARELINHO=5,MUSICA_GARAGE=6,
       MUSICA_PRACA_NOITE=7,
       /* INTRO_3_VARIANTES_2026_12_30 riff metal pesadao
        * ORIGINAL da intro nova aprovada (15,40s, SEM
        * loop: toca uma vez ate o logo e para; pular a
        * intro troca pra musica do titulo e corta).
        * data/riff_intro_metal.bin PCM16 mono 22050Hz,
        * convertido do riff-intro-metal.wav aprovado
        * (downmix + 44100->22050, ganho 0,85). IDs 0..7
        * intactos (save/replay nao mudam). */
       MUSICA_INTRO_RIFF=8 };

void audioInit(void);   /* guarda DSP: falhou = mudo, sem crash */
void audioExit(void);
/* chamar todo frame: troca a musica ao entrar/sair da luta e
 * respeita as opcoes Som/Musica na hora (liga/desliga). */
void audioAtualizar(int musicaDesejada,int somLigado,int musicaLigada);
void somTocar(int tipo,int quem);
/* 2026-12-25 narrador de combo com voz TTS pt-BR EMBUTIDA
 * (data/narrador_combos.bin, mesmo pacote Mobile/R36S;
 * frases dos marcos 3/5/7/10/.../40 com a emocao do Guigo
 * no audio). NAO e voz gravada humana. Marco sem frase
 * (>40) ou pacote invalido cai na chamada sintetizada. */
void somNarradorCombo(int marco);
/* VOZES_2026_12_29 falas entrada/taunt/vitoria dos 11
 * (data/vozes_personagens.bin, AGVZ; quem 0..11, 7 sem
 * fala, tipo 0 entrada 1 taunt 2 vitoria, pan do lado).
 * Vozes sinteticas originais pt-BR, nao imitacao. */
void somVozPersonagem(int quem,int tipo,float pan);
/* 0.4.0 pan estereo: -1 esquerda, 0 centro, +1 direita
 * (posicao do lutador na tela de cima) */
void somTocarPos(int tipo,int quem,float pan);

#endif
