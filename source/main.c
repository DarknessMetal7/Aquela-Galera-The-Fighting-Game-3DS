/* Aquela Galera The Fighting Game 3DS 0.21.0 (PROFISSIONAL:
 * mixup baixo/alto de verdade -- agachado+A/B golpe BAIXO
 * (hitbox nas pernas, so defende baixo+tras; chute agachado
 * e varrida que derruba), chute em pe e ALTO (so defende
 * em pe), soco/especial/projetil medios; CPU defende a
 * altura certa e usa baixo/unico de todos/forte com energia/
 * provocacao rara de longe; defesa nao sai mais durante
 * provocacao nem pouso. Combo conta dos DOIS lados com dano
 * decrescente no combo (100/90/80... minimo 50%). Impacto
 * pesado (unico/agarrao/varrida) nao cai mais no desenho
 * pequeno de defesa. Barra de vida com dano fantasma que
 * escorre. Fluidez: botao nao se perde mais em frame sem
 * passo de simulacao (passos=0 guardava e descartava o
 * downPendente) e textoM faz 1 parse so (era 3: largura +
 * sombra + texto) -- leve no Old 3DS. Timer mostra o tempo
 * certo (era 61 num round de 60). pt-BR: versao unica
 * VERSAO_JOGO em todas as telas (estava 0.19.0 velha),
 * Roupa/JOGADOR/ACERTOS/ASSALTO, buffer 8f no texto.
 * Sem asset novo (gfx.zip 297), PvP protocolo v3 intacto
 * (altura do golpe e local do host autoritativo).
 * 0.20.1 (AUDITORIA: onda
 * death metal do Batuta no lugar da bola roxa reserva, texto
 * "orbe das trevas" -> chama/garra, pt-BR ROUPA/JOGADOR/skins;
 * K.O. duplo ja era empate). 0.20.0 (BATUTA NO
 * TAMANHO DO MUSHI E MENOS MUSCULOSO, Guigo 2026-12-17: escala
 * da ficha 1.20 -> 1.06, igual a do Mushi, e largura do sprite
 * x0.88 em spriteT (quem==1, contorno idem, sem dobrar);
 * hurtbox/pushbox estreitam junto (x0.90 em hurtboxAtual) e a
 * sombra perde o bonus de largura. Rosto/barba, dano/vida/tank
 * intactos; gfx.zip sem mudanca). 0.19.0 (IMPACTO
 * PROFISSIONAL KOF + HITBOX/HURTBOX/PUSHBOX COERENTES +
 * FLUIDEZ 60Hz): faisca arcade nova (nucleo alongado na
 * direcao do golpe, lascas triangulares com gravidade/atrito
 * e quique no chao, anel FINO expandindo, speedlines curtas,
 * flash de 1 frame no defensor; acabou a estrela de blocos
 * "sol/alvo"), impacto so no contato real hitbox x hurtbox
 * (centro da sobreposicao, projetil idem). Caixas coerentes
 * com o sprite: hurtbox alargada (+3px/lado), hitbox so no
 * membro ativo (soco ate x54, chute x56, especial/dash x54,
 * agarrao x50, projetil 26x26), pushbox resolve dos dois
 * lados com parede e no ar baixo (sem atravessar; pulo alto
 * ainda cruza por cima). Treino: verde corpo, AZUL empurrao,
 * vermelho ataque. Fluidez: timestep fixo 60Hz com
 * acumulador (max 3 passos, sem slow-motion em engasgo),
 * buffer 8f mantido, hitstop proporcional ao dano congelando
 * TUDO (lutadores, projeteis, particulas, shake e flash),
 * facing lock
 * durante golpe/hitstun/blockstun/queda, corrida com
 * aceleracao e derrapada deslizando, recuar 15% mais lento,
 * hit no chao mantem pes no chao (so lanca pesado/KO),
 * sombras mais suaves encolhendo mais no pulo. Rostos
 * aprovados, Darkness magrinho, garra sem bola roxa, Batuta
 * 1.20, sem raposa, logo/banner opcao 1: intactos. Sem asset
 * novo (gfx.zip segue 297 arquivos), PvP protocolo v3
 * intacto (campos novos sao locais). 0.18.0 (ARTE FIEL DE
 * VOLTA + GARRA DAS TREVAS + BATUTA MAIOR): revertida a arte
 * pixel SNK dos PERSONAGENS da 0.17.0 (frames 128px paleta
 * limitada) para os sprites GRANDES FIEIS anteriores de 208px
 * (tools/reverter_arte_fiel.py, fonte backup pre-pixel
 * mobile/tools/sprites-antigos-v22.zip skin1; f00-f29 mesmo
 * MAPA de gerar_frames_mobile.py, f30-f45 quadros desenhados;
 * FR_FRAC/FR_DY conferem, atlas 1024 cabem; filtro dos atlas
 * de lutador volta a LINEAR). Cenario pixel da Usina, impacto
 * KOF e ciclos anti-deslize da 0.17.0 MANTIDOS (cenario/logo/
 * banner/icone sem tocar; fundos seguem NEAREST). Magia do
 * Darkness NAO e mais bola/orbe roxo: chama/garra das trevas
 * ALONGADA (linguas de chama atras, corpo escuro comprido,
 * 3 garras na frente, nucleo violeta; so desenho, hitbox/
 * dano/velocidade do projetil iguais). Batuta mais alto:
 * escala da ficha 1.12 -> 1.20 (altura de luta ~373 -> ~389px
 * virtuais, pes ancorados no mesmo chao; passada do ciclo
 * acompanha a escala). Mecanicas/dano/PvP (protocolo v3)
 * sem mudanca. gfx.zip regenerado (297 arquivos).
 * 0.17.0 (USINA VIVA PIXEL + IMPACTO KOF +
 * ANDAR/CORRER ANTI-DESLIZE = Mobile 0.23.0, so codigo, sem asset novo/copiado:
 * nearest tambem no atlas de fundos (cenario 320x180), veu leve sobre o palco,
 * plateia em 2 fileiras com parallax proprio, letreiro/tubos neon segmentados
 * pixel com falha, placas de radiacao em degraus, faixa neon do piso e camera
 * SO frente/tras (zoom fixo 1, sem subir no pulo, zona morta, offset
 * quantizado); faisca/estrela/anel/speedlines no CENTRO EXATO hitbox x
 * hurtbox (projetil idem), hitstop congela o relogio da cena (frameCena) mas
 * particulas/shake/flash seguem, shake/flash proporcionais ao dano, K.O. com
 * hitstop 10 + explosao no ultimo contato; ciclo andar/correr pela DISTANCIA
 * (fasePasso/passada por escala), recuar ao contrario, dx do passo zerado,
 * poeira/som no contato. Mecanicas/dano/PvP (protocolo intacto) sem mudanca).
 * 0.16.0 (TABELA UNICA 60Hz = Mobile 0.22.0). 0.15.0 — DarknessMetal7.
 * 0.15.0: CHEGAR NO JOGAVEL/LEGIVEL primeiro (Guigo: ainda
 * nao esta igual ao video; video so depois de conferir
 * jogando). So visual, sem asset novo (gfx.zip nao muda),
 * logica/modos/PvP/balanceamento da 0.14.0 intactos:
 * palco escurecido atras dos lutadores (veu escuro sobre o
 * cenario, halo/cones/refletores mais fracos, plateia mais
 * apagada) p/ sprite grande fiel destacar; HUD com placa
 * escura atras dos nomes e faixa mais forte (nome/timer/
 * energia leem por cima de qualquer letreiro); sombra de
 * contato suave (sem buraco preto) que ainda encolhe/clareia
 * no pulo; impacto com ESTRELA no ponto de contato + anel/
 * faiscas (flash da tela mais fraco, nao lava a cena);
 * camera frente/tras mais ampla (perto zoom 1.12, longe
 * afasta ate 0.90 p/ os dois caberem sem cortar no canto);
 * tela de baixo sem corte (linhas mais juntas, lua menor
 * fora do nome, rodape dentro dos 240px, faixas alternadas
 * atras dos comandos). Leve no Old 3DS 64MB: so primitivas
 * citro2d a menos/iguais, sem New-only, sem 3D. Correcao:
 * fechamento liberava sheets2[i] fora do for (i fora de
 * escopo, nao compilava) e o laco ia a N_SELECAO=7 com
 * atlas de 6: agora N_LUTADORES com chaves.
 * 0.14.0: ANIMACAO FRAME A FRAME DESENHADA igual ao Mobile
 * 0.20.0: 16 quadros novos desenhados por lutador (idle2/3,
 * andar2/3, correr2/3, pular2, soco2/chute2 antecipacao,
 * especial2 carregando, hit2, bloquear2, agachar2, cair2,
 * taunt2, vitoria2; folhas mobile/tools/folhas-v20 das poses
 * fieis aprovadas) num 2o atlas por lutador (<quem>2.t3s,
 * frames f30-f45; o 1o atlas ja ocupava ~70% de 1024x1024).
 * Clips sequenciam desenho de verdade e a intro da praca
 * anima quadro a quadro igual ao Mobile (Alex ciclo de
 * andar/antecipacao/soco, Mushi apanha em 2 quadros, amigos
 * preocupados cada um no seu jeito). Darkness magrinho sem
 * musculo, sem raposa. Logica/modos/PvP iguais aos da 0.13.0.
 * 0.13.0: FONTE E CORES DO NOME unificadas com a logo Opcao 1
 * aprovada em TODAS as telas (AQUELA branco brush inclinado,
 * GALERA roxo vibrante grande, THE FIGHTING GAME branco na
 * barra escura, corte vermelho/roxo): gfx/logo.png novo
 * 512x225 transparente da arte aprovada (saiu o gotico
 * laranja/roxo com espinhos do titulo/intro/menu/creditos/
 * splash/formato/PvP), menu principal igual ao Mobile (logo
 * larga no topo a esquerda, paineis embaixo, Batuta/Darkness/
 * Alex fieis a direita; so o controle muda), banner/icone
 * aprovados sem alteracao. gfx.zip regenerado (logo novo).
 * 0.12.0: MENUS MODERNOS combinando com a logo opcao 1
 * (luar roxo + vermelho), sem lavaredas nas pontas e
 * sem lavaredas nas pontas dos menus: saiu a grade roxa
 * synthwave e as chamas do rodape/logo; fundo luar escuro
 * roxo/vermelho (lua roxa, skyline, riscos diagonais limpos,
 * brasas discretas), paineis inclinados limpos com destaque
 * pulsante roxo->vermelho e losango, logo grande a esquerda
 * no menu principal com Alex/Mushi fieis no rodape, titulo/
 * formato/VS CPU-Jogador/transporte PvP/selecao/opcoes/
 * creditos/pontuacoes/pausa/splash/ending no mesmo visual,
 * ? do aleatorio sem chamas, baloes da intro sem encostar e
 * APERTE START em placa limpa; tela de baixo com o mesmo
 * fundo e comandos do lutador. Logica/modos 0.11.0 intactos
 * (Arcade/VS 1v1 2v2 3v3, VS CPU/Jogador, UDS + Wi-Fi
 * internet, sem Bluetooth no 3DS), intro da praca mantida,
 * sprites fieis (Darkness magrinho, sem raposa), poucas
 * primitivas a mais, leve no Old 3DS 64MB. Sem asset novo:
 * gfx.zip nao muda. Sem upload nesta etapa.
 * 0.11.0: FORMATOS 1 VS 1 / 2 VS 2 / 3 VS 3 (igual ao Mobile,
 * so controle/tela de baixo diferem). Menu sem itens
 * redundantes: ARCADE abre 1 VS 1 SOLO, 2 VS 2 DUPLA e
 * 3 VS 3 TEAM; VS abre o formato e depois VS CPU, com
 * D-pad esquerda/direita mudando pra VS JOGADOR. No 3DS o
 * VS JOGADOR e WIRELESS LOCAL sem internet (UDS, consoles
 * perto) ou WI-FI COM INTERNET (online pelo IP do host,
 * porta 7777); Bluetooth/Wi-Fi Direct nao existe no 3DS
 * (so no celular, avisado na tela sem poluir). Arcade nos
 * 3 formatos: escolhe N lutadores em ordem/skins, escada
 * de times CPU de N com eliminacao sequencial (vencedor
 * fica com a vida +15% e a energia), 3 etapas + etapa
 * final cujo ultimo e o Assombrado chefao (vida x1.6,
 * dano +25%, CPU dificil; no 1 VS 1 a escada e a de
 * sempre), pontos e ending do lider do time. VS CPU N:
 * seu time contra time da CPU (X sorteia outro). VS
 * JOGADOR N: PvP UDS/online host autoritativo estendido
 * pra times/skins N, selecao com PRONTO dos dois,
 * eliminacao sincronizada no snapshot e revanche com os
 * dois no A (protocolo v3: HELLO leva o formato do host,
 * SELECAO/COMECAR/SNAPSHOT levam times e indices; versao
 * antiga nao conecta). 3 contra 3 generalizado pra
 * tamanho variavel (tamTime). Sem asset novo: gfx.zip
 * nao muda. Sem upload nesta etapa.
 * 0.10.0: intro da praca a noite/show de metal (Alex soco
 * no Mushi, camera sobe ao luar, APERTE START), titulo ao
 * luar e plateia da Usina com sprites do jogo, logo
 * opcao 1, igual ao Mobile.
 * 0.9.0: NOME NOVO (Guigo): Aquela Galera The Fighting Game
 * no logo (gfx/logo.png redesenhado por codigo, gotica metal
 * + chamas nossas), titulo/menu/splash/creditos, banner do
 * HOME, APP_TITLE e Title do RSF; UniqueId 0xFF406 e
 * ProductCode mantidos (instala por cima do antigo). CLIPS
 * MUGEN quadro a quadro (CLIPS[]: idle 6, andar 8, correr 8,
 * pular 5, soco 5, chute 5, especial 5, apanhar 4, bloquear
 * 3, agachar 3, cair 6, levantar 5, taunt 4, vitoria 4) com
 * timing desigual (ticks por quadro), offset/escala/
 * inclinacao/smear por quadro e eixo nos pes; cada quadro
 * carrega HURTBOX e HITBOX proprias (Caixa local: x pra
 * frente, y sobre os pes) e a COLISAO de verdade usa essas
 * caixas (corpo a corpo, projetil, agarrao do Batuta e
 * pushbox de separacao), iguais as desenhadas no treino
 * (com nome/quadro do clip). Clip derivado do estado (sem
 * campo novo no snapshot: protocolo PvP intacto, convidado
 * ve o mesmo clip). USINA VIVA: plateia em 2 fileiras
 * (fundo/frente com parallax proprio), 4 refletores com
 * cones varrendo e piscando no impacto, plateia pula mais
 * no combo/K.O.; CAMERA frente/tras (zoom 0.95-1.13 pela
 * distancia) e sobe no pulo alto; IMPACTO: hitstop/shake
 * por tipo+dano, flash curto e mais faiscas no golpe forte.
 * Ressalva honesta: os quadros dos clips recombinam os 30
 * frames desenhados do atlas (mesmos sprites fieis do
 * Mobile) com offset/escala/smear -- nao sao desenhos novos
 * pixel a pixel por quadro. gfx mudou (logo): gfx.zip
 * regenerado (gfx/ + icon/banner/banner.wav/RSF na raiz).
 * Sem upload nesta etapa; build + teste no 3DS confirmam.
 * 0.8.0: todas as telas em paridade com o Mobile (so o
 * controle difere): INTRO animada igual (6 amigos entram,
 * Assombrado espreita, logo cai), menu na mesma ordem com
 * PONTUACOES, HUD arcade grande igual (barra 400x40, timer
 * 50, retrato 64, nome 27, losangos, chips 3vs3 com nome),
 * vitoria com vencedor grande a esquerda, Usina com
 * plateia pulando, pausa com painel. Mecanicas, PvP
 * (protocolo intacto), balanceamento e sprites mantidos.
 * 0.7.0: FRAMES GRANDES FIEIS iguais ao Mobile (pedido do
 * Guigo: fiel ao video/amigos, sem generico). Fonte: os
 * MESMOS sprites skin1 do Mobile (14 poses desenhadas por
 * lutador: Darkness magrinho de cabelao roxo e sobretudo,
 * Batuta barbudo de regata, Nuscas de camiseta verde, Piu
 * de bone e camiseta azul, Mushi de camiseta vermelha,
 * Alex de bandana azul e camiseta preta; sem raposa). 30 frames por
 * lutador no atlas (mesma ordem f00-f29), altura em pe
 * 160 -> 208px, recortados no conteudo com tabela
 * FR_FRAC/FR_DY p/ tamanho e pes no chao certos (agachado/
 * caido baixos de verdade). Quadros intermediarios derivados
 * por bob/squash/inclinacao/rotacao leves da pose desenhada
 * certa, igual ao Mobile anima -- nao sao desenhos novos
 * pixel a pixel (ressalva honesta). Skins 2-5 seguem
 * variacao de cor arcade. Mecanicas, balanceamento, PvP
 * (protocolo intacto), 3 Contra 3, Assombrado, cenarios e
 * sons mantidos; 64MB todos os modelos, sem dspfirm abre
 * mudo sem crash, texto sem acentos. gfx mudou: gfx.zip
 * regenerado (gfx/ + icon/banner/banner.wav/RSF na raiz).
 * Sem upload nesta etapa; build no GitHub + teste no 3DS
 * real confirmam (atlas tex3ds incluido).
 * 0.6.0: FLUXO ARCADE COMPLETO estilo video/fliperama, sem
 * asset novo (gfx.zip nao muda): SPLASH de abertura (logo
 * crescendo + By DarknessMetal7, qualquer botao pula) ->
 * TITULO (parado ~12s entra o ATTRACT: demonstracao CPU x
 * CPU com a mesma engine, qualquer botao sai, A/START vai
 * pro menu) -> PONTUACOES (placar de 8, salvo no SD em
 * sdmc:/real-fighters-pontos.txt, falha de leitura/escrita
 * nunca trava) -> volta ao titulo, em loop de fliperama.
 * Tela VS cheia antes da 1a luta (Arcade/Versus/Treino/
 * 3 Contra 3/attract; PvP fora p/ nao dessincronizar, A
 * pula). PONTOS no Arcade: dano, combo, defesa, bonus de
 * round/vida/tempo/perfect, no HUD e na vitoria. ENDING
 * proprio de cada lutador ao vencer o chefao (A na vitoria
 * do campeao) -> placar -> titulo. SELECT no titulo abre
 * as pontuacoes. Tela de cima sempre cheia 400x240 (todas
 * as telas novas no virtual 960x540, sem faixa preta) e a
 * de baixo continua mostrando os MOVIMENTOS (no attract,
 * os do lutador da esquerda; splash/pontos/ending mantem
 * os do lutador escolhido, com rodape da tela atual).
 * Mecanicas, balanceamento, PvP (protocolo intacto),
 * 3 Contra 3, Assombrado e sons mantidos; 64MB todos os
 * modelos, sem dspfirm abre mudo sem crash, sem acentos.
 * 0.5.0: PASSAGEM VISUAL COMPLETA (Guigo achou estranho/
 * colagem): sprites REDESENHADOS quadro a quadro em perfil
 * de luta (30 frames desenhados por lutador: idle x3, andar
 * x4, correr x4, pular x3, soco/chute/especial antecipacao+
 * ativo, apanhar x2, bloquear, agachar, cair, chao,
 * levantar, taunt, vitoria, retrato; 160px, pes alinhados,
 * agachado/caido baixos de verdade sem esticar), cenarios
 * pintados novos (bar metal/terror/treino 640x360) com
 * ambientacao viva, selecao com idle animado, HUD/menus/
 * vitoria limpos, sem arcos de braco nem squash de colagem
 * (transforms minimos, o frame desenhado carrega o
 * movimento). Skins 2-5 viram variacoes de cor arcade
 * (palette swap por tint, nomes mantidos). Mecanicas, PvP
 * UDS local/online (protocolo intacto), 3vs3, Assombrado,
 * balanceamento e sons mantidos; 64MB todos os modelos,
 * sem dspfirm abre mudo sem crash, texto sem acentos.
 * Caracteristicas novas: MUSHI inteligente e talentoso,
 * mas desiste por preocupacoes/dramas (texto/taunt/
 * vitoria/som: suspiro dramatico sintetizado apos o
 * bla-bla); ALEX mais dramatico, conta historia como se
 * ninguem percebesse e os amigos concordam pra ele ficar
 * de boa (humor leve, sem humilhar nem glorificar
 * agressao; taunt com tchan teatral sintetizado).
 * gfx mudou: gfx.zip regenerado. Sem upload nesta etapa.
 * 0.4.2: caracteristicas de todos (Guigo, 2026-12-17), so
 * texto e som, sem mudar visual aprovado/sprites/skins/ordem,
 * mecanicas, balanceamento, PvP, 3vs3 nem Assombrado:
 * MUSHI fala muito, e bom amigo, faz birra e demora a
 * entender (subtitulo, comandos, vitoria, creditos, tela de
 * baixo e taunt bla-bla/birra; sons falantes sintetizados
 * em audio.c: bla-bla rapido, birra e pausa de quem demora
 * a entender, sem voz imitada). ALEX impulsivo, estressa do
 * nada com coisa boba (texto e som abrupto, sem glorificar
 * agressao real). NUSCAS serio, lerdo, de computador, sempre
 * carregando (texto e beeps de PC/carregamento). BATUTA death
 * metal/punk e PIU rap/rimas/produtor/pato mantidos da
 * 0.4.1; Darkness trevas. Signos nunca na tela. Nenhum
 * asset novo, gfx.zip nao mudou; sem dspfirm abre mudo.
 * 0.4.1: identidade ensinada pelo Guigo (2026-12-17), so
 * texto e som, sem mudar visual aprovado/sprites/skins/ordem,
 * mecanicas, balanceamento, PvP, 3vs3 nem Assombrado:
 * BATUTA, O BARBUDO e death metal e punk (subtitulo, tela de
 * baixo, comandos, vitoria e creditos; sons de especial,
 * unico, taunt e direcionais com riff grave distorcido/
 * palm mute, bateria punk e gutural sintetizado, sem voz
 * imitada). PIU nao e roqueiro: e rap, rimas e produtor
 * musical, bobo, e as vezes do nada faz som de pato
 * (instrumentos so nos golpes; especial/unico/direcionais
 * com beat de rap sintetizado e taunt alternando rima no
 * beat e som de pato sintetizado, sem voz imitada; taunt
 * continua so provocando e ganhando energia, e no idle da
 * luta o pato sai raramente do nada, tipo espirro, com
 * cooldown longo, volume discreto e sem efeito mecanico
 * nem interromper animacao/golpe/defesa). Direcionais
 * ganharam som proprio (frente/tras) em audio.c. Nenhum
 * asset novo, gfx.zip nao mudou; sem dspfirm abre mudo.
 * 0.4.0: REMAKE PROFISSIONAL estilo arcade (igual ao Mobile
 * em espirito; personagens aprovados — Darkness magrinho de
 * cabelao roxo —, mecanicas KOF, PvP UDS, 3vs3, Assombrado,
 * tela de baixo com golpes e 64MB/todos os modelos mantidos;
 * nenhum asset novo, sem asset/codigo SNK, gfx.zip nao mudou):
 * CAMERA dinamica de luta (zoom suave 0.97-1.10 pela distancia
 * e altura do pulo, foco no ponto medio, zoom de intro/K.O.;
 * so o mundo mexe, HUD fica fixo), REFLEXO dos lutadores no
 * piso (sprite espelhado e achatado, tingido), AMBIENTACAO
 * viva por cenario (Usina: brasas + neon + feixe varrendo;
 * Terror: flicker de luz + poeira + nevoa baixa; Treino:
 * scanline + aneis holograficos), mais FRAMES (idle 8, correr
 * 8, taunt 6, golpe com antecipacao/ativo em 2 subquadros/
 * recuperacao, apanhar 5 degraus, defesa 4, vitoria 6) e
 * SMEAR de movimento nos frames ativos, shake deterministico
 * (sem rand no desenho), buffer de comandos 8->10f e janela
 * do toque duplo 17->19f (leniencia), analogico com histerese
 * (nao oscila na diagonal), som com PAN estereo pela posicao
 * e musica com camadas novas (audio.c) + coracao com vida
 * baixa. Ressalva honesta: frames intermediarios continuam
 * gerados por codigo das poses existentes (nao sao desenhos
 * novos pixel a pixel) e o sprite fonte segue 140px (upscale
 * NEAREST). Build no GitHub + teste no 3DS real confirmam.
 * 0.3.19: LUTADORES GRANDES na tela de cima, igual ao
 * 0.3.19: LUTADORES GRANDES na tela de cima, igual ao
 * Mobile em espirito (so visual; personagens aprovados,
 * mecanicas/PvP/sons/balanceamento e tela de baixo
 * inalterados, nenhum asset novo, gfx.zip nao mudou):
 * altura de luta base 272 -> 350 (escala da ficha
 * comprimida: Piu ~327, Darkness ~354, Batuta ~373 px
 * virtuais = 145-166 px reais, 60-69% da tela 400x240),
 * pes no mesmo chao (hitbox/projetil alinhados), HUD
 * comprimido pra cima p/ cabeca nao sumir atras dele
 * (barras/nomes/retratos/timer/energia mais finos, texto
 * legivel), cenario com zoom de 16% + parallax leve pelo
 * ponto medio dos lutadores, halo/cones de luz, brilho no
 * piso, colunas escuras de primeiro plano e vinheta
 * (profundidade sem asset novo), sombra de contato e
 * brilho no chao maiores, efeitos maiores (arco do golpe
 * proporcional a altura, projeteis/orbe, impacto, poeira,
 * riscos, rastro, escudo). Leve pro Old 3DS: mesmos
 * sprites/texturas, so transforms e ~30 primitivas a mais.
 * Ressalva: sprite fonte tem 140 px de altura, entao o
 * lutador grande e upscale NEAREST de ~1,11x (pixel
 * definido, sem detalhe novo); no apice do pulo alto a
 * cabeca pode passar do topo/HUD (mecanica do pulo nao
 * mudou) e a hitbox real do treino continua menor que o
 * sprite. Vitoria com lutador maior (252 -> 300).
 * 0.3.18: VISUAL KOF 2002 arcade (arte nossa, sem asset/codigo
 * SNK) + ANIMACAO QUADRO A QUADRO. Personagens maiores em
 * proporcao alta consistente (escala comprimida, pes ancorados
 * no chao), contorno escuro estilo SNK desenhado por codigo
 * (silhueta offset atras do sprite, textura NEAREST), sombra
 * de contato curta e escura. Assombrado redesenhado magrinho
 * em proporcao KOF (cabeca pequena, pernas longas finas,
 * guarda, olho vermelho em fenda; retrato = busto). Cenarios
 * sem esticar (400x225 centrado, Usina 400x240), chao com
 * perspectiva, vinheta e faixa de HUD. HUD KOF 2002: retratos
 * nas pontas com moldura metalica, barras de vida inclinadas
 * rumo ao timer central, nomes/rounds sob as barras, energia
 * segmentada com stocks embaixo, texto com contorno. Menu/
 * selecao limpos (logo maior, sem zigzag, lutador inteiro).
 * ANIMACAO frame a frame por codigo a partir das poses do
 * atlas (sem desenho novo pixel a pixel): sequencias discretas
 * idle 6, andar 8, correr 6, pulo impulso/subida/apice/queda/
 * pouso, golpe antecipacao/ativo/recuperacao pelo frame data,
 * apanhar/defender/cair/levantar em degraus, squash/stretch,
 * bob e inclinacao quantizados, ritmo proprio por lutador
 * (tIdle/cicloAndar/cicloCorrida), facing sempre pro oponente,
 * leve pro Old 3DS (so transforms, nenhum asset novo).
 * Balanceamento/mecanicas/PvP/sons: inalterados.
 * Igual ao Mobile, comparando lado a lado: mesmas telas, layout,
 * cores e coordenadas (960x540 escalado p/ 400x240), logo, selecao,
 * luta/HUD, vitoria, pausa/comandos, opcoes e creditos. Personagens
 * de frente um pro outro na selecao e na luta.
 * Todos os modelos 3DS, 64MB, sem 3D. Texto sem acentos.
 * Controles: D-pad anda/pula/abaixa (tras defende), A soco,
 * B chute, X especial, Y taunt (so provoca), L/R troca skin na
 * selecao, baixo+X especial forte, cima+X golpe unico, START pausa.
 * 0.3.5: ritmo KOF rapido igual ao Mobile — andar/corrida/dash
 * +50% (corrida x2.0, dash x2.7), golpes 10/15/19 frames,
 * pulo agil (gravidade 1.05, impulso +25%: ~1/3 menos tempo
 * no ar), projeteis +50%, CPU reage/age mais e corre atras,
 * animacoes e transicoes mais rapidas. Dano/vida/energia e o
 * balanceamento relativo entre lutadores: inalterados.
 * 0.3.6: 6o lutador ALEX FREIRE (placeholder basico da folha de
 * 5 skins enquanto ele acha foto melhor; depois troca imagem/
 * movimentos). Impulsivo, estilo Balrog so no jeito de lutar
 * (socos rapidos, avanco, cabecada/dash punch; sem luvas, nao
 * parecido): vida 110, soco rapido e forte, chute fraco, X =
 * Dash Punch avancando SEM projetil, cima+X cabecada/upper,
 * frente+X soco avancando, tras+X recuo com guarda, Y taunt.
 * Arcade agora sao os outros 5. Fluidez: idle/andar com bob e
 * alternancia de quadros, startup/recuperacao mais curtos com
 * cancelamento em combo no acerto, hitstop curto (3 frames),
 * buffer de botao (8 frames) e CPU mais rapida. Frente a frente
 * auditado em todas as poses/skins (ver spriteM/recorteM).
 * 0.3.8: corrida+pulo de verdade (vx no ar: corrida/dash=pulo
 * longo, andar=pulo normal, parado=vertical; soltar cima cedo
 * pulo baixo, segurar pulo alto; pousar segurando frente retoma
 * a corrida; CPU tambem). CPU tatica por dificuldade: anti-aereo,
 * defende/dash tras contra ataque perto e projetil, pune erro de
 * perto, aproxima correndo/pulo baixo (facil continua acessivel).
 * OPCOES ganhou 'Hitbox no treino' (padrao desligada): so no
 * TREINO desenha hurtbox verde, pushbox amarela, caixa de ataque
 * vermelha nos frames ativos e caixa do projetil. Voltar das
 * opcoes vindas da pausa retorna a luta pausada.
 * 0.3.9: animacao/efeitos estilo KOF, sem mexer em dano/vida/
 * personagens/skins/hitbox/CPU/tela de baixo. Pulo em fases:
 * agachamento/impulso (squash 3 frames), subida rapida esticada,
 * arco parabolico com gravidade assimetrica (queda bem mais
 * rapida, sem flutuar), pose muda subida/apice/queda, sombra
 * encolhe/clareia com a altura, pouso com compressao breve +
 * poeira (segurando frente retoma a corrida). Corrida tipo KOF/
 * Iori: pernas alternando rapido, tronco inclinado pra frente,
 * bracos balancando (arcos de movimento), poeira nos pes e
 * rastro (afterimage). Andar/recuar/agachar fluidos (inclinacao,
 * bob e transicao suave do agachamento). Golpes com antecipacao,
 * arco de movimento, impacto com faisca/anel, hitstop por golpe
 * e recuo suave (pushback com easing, dos dois lados). Reacao
 * diferente ao tomar soco (cabeca pra tras), chute (corpo dobra),
 * poder (flash/anel/empurrao grande) e defesa (arco de guarda);
 * golpe pesado/no ar derruba: cai, fica no chao e levanta com
 * invulnerabilidade curta. K.O. cai no chao com poeira.
 * Cada personagem tem movimentacao propria estilo SNK/KOF
 * (perfil ANIMS): Darkness elegante/sombrio (suave, aura roxa),
 * Batuta pesado/tank (passo forte, muita poeira, apanha sem
 * recuar), Nuscas lento/de computador (micro travadinha de
 * glitch), Piu comico musical saltitante (quica, notas), Mushi
 * cibernetico (passo mecanico, faisca eletrica) e Alex
 * impulsivo boxeador (quica na guarda, tronco bem inclinado).
 * Vale em idle/andar/correr/pular/apanhar/cair. 
 * 0.3.10: mecanica inspirada no KOF 2002 com NOSSOS sprites e
 * regras proprias (sem assets/codigo da SNK). Frame data de
 * verdade na tabela FRAMES: startup/active/recovery, hitstun,
 * blockstun e pushback por golpe E por personagem (Darkness
 * elegante, Batuta pesado, Nuscas lento, Piu comico, Mushi
 * cibernetico, Alex impulsivo), mantendo dano/vida/velocidade
 * e o balanceamento relativo. Projetil e golpe unico so saem
 * no fim do startup (apanhar antes cancela o golpe). Corrida
 * frente frente+segurar (com derrapada ao soltar), dash tras
 * com invulnerabilidade curta e rabo vulneravel, pulo baixo/
 * alto e corrida+pulo com impulso/pouso por personagem
 * (landing recovery maior apos golpe aereo), pushback com
 * transferencia no canto, cancelamento de soco/chute que
 * ACERTOU pra chute/especial/direcional/unico, combo contando
 * so acerto de verdade (defesa nao conta), juggle leve no ar,
 * buffer de 8 frames (botoes e cima) e defesa baixo+tras.
 * 0.3.3: frente+X e tras+X = golpe direcional de cada personagem
 * (20 de energia cada; sem energia nao executa). Frente = direcao
 * do oponente (virado), tras = oposta. Prioridade no X: cima+X
 * unico > baixo+X forte > frente+X > tras+X > X normal.
 * 0.3.13: PvP 2 JOGADORES igual ao Mobile: LOCAL SEM INTERNET
 * (UDS local wireless, sem roteador) e ONLINE (sockets SOC,
 * porta 7777, IP do host). Host = PLAYER 1 esquerda e simula os
 * dois; convidado = PLAYER 2 direita, manda inputs e recebe
 * snapshots ~30x/s. Selecao com PRONTO dos dois, pausa
 * CONTINUAR/COMANDOS/SAIR, revanche so com os dois no A.
 * Personagens/skins/cenarios/balanceamento inalterados.
 * 0.3.14: AUDIO NDSP sintetizado por codigo (source/audio.c):
 * sons improvisados ORIGINAIS, sem assets de terceiros e sem voz
 * imitada, temporarios ate as gravacoes reais. Efeitos por
 * personagem (altura/timbre proprios): passos ao correr, pulo,
 * pouso/queda, dash, whoosh soco/chute, acerto, defesa, especial,
 * unico e taunt; sons de menu (mover/confirmar/voltar/erro) e
 * anuncio (pronto/lutem/KO/tempo); musicas em loop por cenario
 * (Usina riff metal, Terror drone menor tenso, Treino arpejo
 * synth) + tema de menu fora da luta. Opcoes Som/Musica valem na
 * hora. Canal 0 musica, canais 1-8 efeitos em rotacao, PCM16 mono
 * 22050 em linearAlloc; sem dspfirm.cdc abre mudo, nunca crasha.
 * RSF ganhou dsp::DSP + mapeamentos do DSP (licao dos outros
 * homebrews), UniqueId 0xFF406 e 64MB mantidos. Convidado do PvP
 * tambem ouve a luta (transicoes/impactos vindos do snapshot).
 * 0.3.15: MODO 3 CONTRA 3 (times estilo KOF, igual ao Mobile):
 * jogador escolhe 3 lutadores em ordem na selecao (L/R troca a
 * skin de cada escolha, sem repetir; B desfaz a ultima; X
 * sorteia outro time da CPU), CPU com time de 3 aleatorio.
 * Eliminacao sequencial em lutas de 1 round: o vencedor fica
 * com a vida restante (+15% do maximo entre lutas) e a energia,
 * o proximo do time perdedor entra cheio; vence quem eliminar
 * os 3 (empate duplo elimina os dois). HUD com os dois times
 * (atual destacado, caidos riscados), tela de vitoria do time
 * e tela de baixo com os golpes do lutador atual do jogador.
 * CHEFAO SILHUETA: lutador final do Arcade, depois dos outros
 * 5 (ARCADE x/6; selecao mostra ??? no fim da escada). Nao
 * selecionavel: sprite do estilo copiado renderizado como
 * silhueta preta solida (tint escuro) com olhos brilhantes
 * roxo/vermelho e aura escura, sem asset novo. Copia golpes/
 * comandos/poderes/frame data de qualquer personagem e TROCA
 * de moveset a cada ~8s ou ao perder 1/3 da vida (aviso na
 * tela "A SILHUETA COPIA: ..."), vida x1.6, dano +25% e CPU
 * no nivel dificil. Personagens/skins/cenarios/balanceamento
 * dos outros modos inalterados.
 * 0.3.16: ASSOMBRADO, O CHEFAO (antes "A Silhueta"): entra
 * na grade de selecao como 7o lutador jogavel, em todos os
 * modos (Arcade/Versus/3 Contra 3/Treino/PvP, CPU tambem
 * pode usar). Forma PADRAO = SOMBRA generica de olhos
 * vermelhos (0.3.17: silhueta de pessoa em guarda por codigo,
 * sem ser nenhum lutador): idle, andar, correr, pular,
 * defender, apanhar, taunt, intro, vitoria e retrato do
 * HUD. So DURANTE um golpe (soco, chute, especial, unico
 * ou direcional) ele VIRA a silhueta escura do personagem
 * dono do golpe; terminou o golpe, volta pra sombra. O
 * moveset copia um estilo ao entrar e TROCA a cada ~8s ou
 * ao perder 1/3 da vida (aviso "ASSOMBRADO COPIA: X!"),
 * jogavel igual ao chefao; tela de baixo mostra os golpes
 * do estilo atual. 5 skins de sombra por tint/efeito (cor
 * dos olhos/aura/manto), sem asset novo. Jogavel tem
 * balanceamento normal (vida do estilo inicial, sem
 * x1.6/+25%); so o chefao final do Arcade mantem vida
 * x1.6, dano +25% e CPU dificil. Arcade com Assombrado:
 * escada dos 6 estilos + chefao final forte (espelho).
 */
#include <3ds.h>
#include <citro2d.h>
#include <errno.h>
#include <fcntl.h>
#include <malloc.h>
#include <math.h>
#include <arpa/inet.h>
#include <netinet/in.h>
#include <sys/select.h>
#include <sys/socket.h>
#include <unistd.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "darkness_t3x.h"
#include "batuta_t3x.h"
#include "nuscas_t3x.h"
#include "piu_t3x.h"
#include "mushi_t3x.h"
#include "alex_t3x.h"
#include "fundos_t3x.h"
#include "darkness2_t3x.h"
#include "batuta2_t3x.h"
#include "nuscas2_t3x.h"
#include "piu2_t3x.h"
#include "mushi2_t3x.h"
#include "alex2_t3x.h"
#include "audio.h"

#define VERSAO_JOGO "0.21.0"
#define TOP_W 400
#define TOP_H 240
#define BOT_W 320
#define BOT_H 240
#define CHAO_Y 214.0f
/* 0.3.9 gravidade assimetrica do pulo: subida rapida, apice
 * curto e queda bem mais rapida (sem flutuar). Impulso x1.08
 * mantem a altura parecida com a 0.3.8 em menos tempo de ar. */
#define GRAV_SUBIDA 1.22f
#define GRAV_APICE 1.55f
#define GRAV_QUEDA 1.85f
#define PULO_IMPULSO 1.08f
#define QUEDA_MAX 19.5f /* velocidade terminal da queda */
#define COL_BG C2D_Color32(10,6,24,255)
#define COL_BG2 C2D_Color32(24,12,48,255)
#define COL_PANEL C2D_Color32(18,13,38,242)
#define COL_LINE C2D_Color32(91,55,160,255)
#define COL_PURPLE C2D_Color32(147,82,255,255)
#define COL_VIOLET C2D_Color32(196,132,255,255)
#define COL_WHITE C2D_Color32(248,246,255,255)
#define COL_GRAY C2D_Color32(190,181,220,255)
#define COL_GOLD C2D_Color32(255,196,48,255)
#define COL_RED C2D_Color32(235,60,60,255)
#define COL_GREEN C2D_Color32(82,230,142,255)
#define COL_DARK C2D_Color32(8,6,18,255)
#define COL_ORANGE C2D_Color32(255,130,30,255)

enum { POSE_IDLE,POSE_ANDAR,POSE_SOCO,POSE_CHUTE,POSE_ESPECIAL,
       POSE_TAUNT,POSE_AGACHAR,POSE_PULAR,POSE_HIT,POSE_VITORIA };
/* frames do atlas (30 por lutador; 0.7.0 = sprites do Mobile) */
enum { FR_IDLE=0,FR_ANDAR=3,FR_CORRER=7,FR_PULAR=11,
 FR_SOCO_ANT=14,FR_SOCO=15,FR_CHUTE_ANT=16,FR_CHUTE=17,
 FR_ESP_ANT=18,FR_ESP=19,FR_HIT=20,FR_HIT2=21,FR_BLOCK=22,
 FR_AGACHAR=23,FR_CAIR=24,FR_CHAO=25,FR_LEVANTAR=26,
 FR_TAUNT=27,FR_VITORIA=28,FR_RETRATO=29,
 /* 0.14.0 quadros desenhados novos (2o atlas f30-f45) */
 FR_IDLE2=30,FR_IDLE3=31,FR_ANDAR2=32,FR_ANDAR3=33,
 FR_CORRER2=34,FR_CORRER3=35,FR_PULAR2=36,FR_SOCO2=37,
 FR_CHUTE2=38,FR_ESP2=39,FR_HIT3=40,FR_BLOCK2=41,
 FR_AGACHAR2=42,FR_CAIR2=43,FR_TAUNT2=44,FR_VITORIA2=45 };
enum { TELA_TITULO,TELA_MENU,TELA_SELECAO,TELA_LUTA,TELA_OPCOES,TELA_CREDITOS,TELA_PVP,
       TELA_SPLASH,TELA_PONTOS,TELA_ENDING,TELA_INTRO,TELA_FORMATO };
/* 0.11.0: o formato (tamTime 1..3) vale pra Arcade/VS CPU/
 * VS Jogador; nao ha mais modo 3 contra 3 separado. */
enum { MODO_ARCADE,MODO_VERSUS,MODO_TREINO,MODO_PVP };
enum { FASE_INTRO,FASE_LUTANDO,FASE_FIM_ROUND,FASE_FIM_LUTA,FASE_VS }; /* 0.6.0 VS */
/* fundos: 0 logo, 1 bar(Usina), 2 terror, 3 treino.
 * 0.3.12: Usina em proporcao KOF igual ao Mobile (bar 88%,
 * letreiro fora do HUD); asset 400x240 sem esticar na vertical. */

/* cor em inicializador static: C2D_Color32 e funcao inline,
 * nao expressao constante, entao monta o ABGR na mao aqui */
#define COR_CONST(r,g,b) (((u32)255<<24)|((u32)(b)<<16)|((u32)(g)<<8)|(u32)(r))
typedef struct { const char *nome,*titulo,*apelido,*completo; int hpMax;
 float vel,pulo,escala; int dSoco,dChute,dEsp; float velProj; u32 corProj;
 const char *skins[5]; } Ficha;
#define N_LUTADORES 6 /* estilos copiaveis (com sprite) */
#define IDX_ASSOMBRADO 6 /* 7o da selecao: sombra, sem sprite */
#define N_SELECAO 7
static const Ficha FICHAS[N_SELECAO]={
 {"DARKNESS","Magia das Trevas","Of The Moon","DARKNESS OF THE MOON",100,3.9f,14.4f,1.02f,5,8,12,6.9f,COR_CONST(170,90,255),
  {"Trevas Profundas","Colete Metal","Camisa Roxa","Correntes","Aura Intensa"}},
 {"BATUTA","Death Metal Punk","O Barbudo","BATUTA, O BARBUDO",130,2.7f,11.3f,1.06f, /* 0.20.0 tamanho do Mushi (era 1.20), pes no chao */8,13,18,5.4f,COR_CONST(255,150,50),
  {"Classico","Rock","Metal","Rua","Bar da Praia"}},
 {"NUSCAS","Serio, Lerdo, Programador","Samambaia","NUSCAS SAMAMBAIA",115,3.3f,13.1f,1.0f,7,11,16,6.3f,COR_CONST(74,222,128),
  {"Camiseta Verde","Regata Preta","Xadrez","Computador","Aura Samambaia"}},
 {"PIU","Rap, Beat e Mordomia","Poi Pangua","PIU POI PANGUA",90,4.5f,15.6f,0.88f,4,6,10,7.4f,COR_CONST(56,189,248),
  {"Camiseta Azul","Bone Virado","Regata Azul","Moletom Azul","Aura Azul"}},
 /* Meio tank cibernetico: braco de metal, raio, escudo/overclock.
  * Diferente do Nuscas (computador/lag): aqui e hardware no corpo.
  * 0.4.2: fala muito, bom amigo, faz birra, demora a entender. */
 {"MUSHI","Talento, Drama e Bla-Bla","Sales Mushimba","MUSHI SALES MUSHIMBA",120,3.0f,12.5f,1.06f,7,11,17,7.2f,COR_CONST(255,220,60),
  {"Azul Cibernetico","Vermelho Plasma","Verde Neon","Roxo Violeta","Amarelo Solar"}},
 /* Impulsivo, socos rapidos e avanco (estilo Balrog so no jeito
  * de lutar, sem luvas): soco forte/rapido, chute fraco, X e
  * Dash Punch avancando sem projetil (velProj nao usado).
  * 0.4.2: estressa do nada com coisa boba (sem glorificar
  * agressao real: e so o jeito impulsivo dele no jogo). */
 {"ALEX","Dramatico, Estressa do Nada","Freire","ALEX FREIRE",110,4.2f,13.8f,1.04f,7,5,14,0.0f,COR_CONST(255,90,40),
  {"Jeans Azul","Chapeu de Mafia","Jaqueta de Couro","Cargo Verde","Jeans Claro"}},
 /* ASSOMBRADO: ficha so pra selecao/HUD/tela de baixo; na luta
  * quem/skin sao o estilo copiado (vida/golpes dele). Skins =
  * variacoes da sombra por tint/efeito, sem asset novo. */
 {"ASSOMBRADO","A Sombra que Copia","O Chefao","ASSOMBRADO, O CHEFAO",105,3.6f,13.5f,1.02f,6,9,13,6.5f,COR_CONST(235,60,60),
  {"Sombra Vermelha","Sombra Roxa","Sombra Azul","Sombra Verde","Sombra Dourada"}},
};
/* 0.3.16 skins da sombra: olho, brilho do olho, aura, borda do
 * manto e tint da silhueta no golpe (padrao = vermelha) */
typedef struct { u32 olho,brilho,aura,borda,tint; } SombraSkin;
static const SombraSkin SOMBRA_SKINS[5]={
 {COR_CONST(255,70,70),COR_CONST(235,60,60),COR_CONST(60,10,110),
  COR_CONST(96,32,150),COR_CONST(6,2,12)},
 {COR_CONST(216,140,255),COR_CONST(168,85,247),COR_CONST(70,16,130),
  COR_CONST(150,70,230),COR_CONST(14,4,26)},
 {COR_CONST(110,220,255),COR_CONST(56,160,248),COR_CONST(10,40,110),
  COR_CONST(60,140,220),COR_CONST(4,8,24)},
 {COR_CONST(120,255,150),COR_CONST(60,220,110),COR_CONST(8,70,40),
  COR_CONST(50,190,110),COR_CONST(4,18,10)},
 {COR_CONST(255,210,80),COR_CONST(250,170,40),COR_CONST(110,60,10),
  COR_CONST(220,160,60),COR_CONST(24,16,4)},
};
static const char *CENARIOS[4]={"Aleatorio","Usina do Metal","Corredor do Terror","Treino"};
/* 0.3.9 perfil de animacao por personagem (so visual: nao muda
 * velocidade/dano/vida de verdade). bobAmp/bobVel = quique do
 * corpo; lean = inclinacao do tronco; esmag = forca do squash
 * (impulso/pouso/apanhar/cair); recuoVisual = quanto o corpo
 * reage ao apanhar; poeiraEsc = poeira nos pes; ciclo = frames
 * por troca de perna; esticPulo = stretch no ar; bracoVel =
 * velocidade do balanco dos bracos. */
typedef struct { float bobAmp,bobVel,leanCorrida,leanAndar,esmag;
 float recuoVisual,poeiraEsc,esticPulo,bracoVel;
 int cicloCorrida,cicloAndar,tIdle; } AnimPerfil;
static const AnimPerfil ANIMS[N_LUTADORES]={
 /* DARKNESS elegante sombrio: suave, desliza, squash discreto */
 {2.6f,0.70f,13,6,0.80f,0.90f,0.70f,1.05f,0.85f,2,4,7},
 /* BATUTA pesado tank: passo forte, poeirao, apanha firme */
 {5.0f,0.55f,20,9,1.35f,0.62f,1.55f,0.75f,0.70f,3,5,9},
 /* NUSCAS lento computador: contido, perna lenta, glitch */
 {1.6f,0.42f,9,4,0.70f,0.85f,0.60f,0.85f,0.55f,3,6,10},
 /* PIU rap bobo saltitante: quica muito, exagera */
 {10.0f,1.25f,18,10,1.25f,1.28f,0.90f,1.30f,1.30f,2,3,5},
 /* MUSHI cibernetico: mecanico, preciso, faisca eletrica */
 {2.2f,0.90f,15,7,0.85f,0.80f,0.85f,0.95f,0.95f,2,4,6},
 /* ALEX impulsivo boxeador: quica na guarda, bem inclinado */
 {6.0f,1.15f,21,11,1.10f,1.02f,1.10f,1.10f,1.45f,2,3,5},
};

/* 0.3.18 ANIMACAO QUADRO A QUADRO: sequencias discretas de
 * poses do atlas + transformacoes em degraus (bob/escX/escY/
 * inclinacao quantizados, sem deslize suave). Cada quadro fica
 * 'ticks' frames na tela (ritmo por lutador no AnimPerfil:
 * idle 5-10, andar cicloAndar 3-6, correr cicloCorrida 2-3).
 * incl e em px do Mobile, multiplicada pela direcao. Golpe,
 * apanhar, pulo e queda usam os timers/frame data reais. */
typedef struct { int pose; float bob,escX,escY,incl; } Quadro;
static const Quadro Q_IDLE[8]={ /* 0.4.0: 8 quadros de guarda */
 {POSE_IDLE,0,1.00f,1.000f,0},{POSE_IDLE,2,0.99f,1.010f,1},
 {POSE_IDLE,4,0.98f,1.020f,2},{POSE_IDLE,5,0.98f,1.024f,2},
 {POSE_IDLE,4,0.99f,1.016f,1},{POSE_IDLE,3,1.00f,1.008f,0},
 {POSE_IDLE,1,1.01f,0.998f,-1},{POSE_IDLE,0,1.01f,0.994f,-1}};
static const Quadro Q_ANDAR[8]={
 {POSE_ANDAR,0,1.02f,0.985f,0},{POSE_ANDAR,3,1.00f,1.000f,1},
 {POSE_IDLE,5,0.99f,1.012f,2},{POSE_IDLE,3,1.00f,1.000f,1},
 {POSE_ANDAR,0,1.02f,0.985f,0},{POSE_ANDAR,3,1.00f,1.000f,1},
 {POSE_IDLE,5,0.99f,1.012f,2},{POSE_IDLE,3,1.00f,1.000f,1}};
static const Quadro Q_CORRER[8]={ /* 0.4.0: 8 quadros de corrida */
 {POSE_ANDAR,0,1.05f,0.960f,-3},{POSE_ANDAR,4,1.03f,0.975f,-1},
 {POSE_ANDAR,7,1.01f,0.995f,1},{POSE_IDLE,9,0.99f,1.012f,2},
 {POSE_ANDAR,5,1.02f,0.985f,0},{POSE_ANDAR,1,1.05f,0.958f,-3},
 {POSE_ANDAR,6,1.01f,0.990f,1},{POSE_IDLE,8,1.00f,1.006f,2}};
static const Quadro Q_TAUNT[6]={ /* 0.4.0: 6 quadros de taunt */
 {POSE_TAUNT,0,1.00f,1.000f,0},{POSE_TAUNT,3,0.99f,1.022f,1},
 {POSE_TAUNT,6,0.98f,1.042f,3},{POSE_TAUNT,8,0.98f,1.052f,3},
 {POSE_TAUNT,5,0.99f,1.034f,2},{POSE_TAUNT,2,1.00f,1.014f,1}};
/* 0.9.0 CLIPS MUGEN quadro a quadro: cada quadro tem frame do
 * atlas, ticks (timing DESIGUAL: antecipacao/ativo seguram
 * diferente da recuperacao), offset dx/dy (px da tela de cima,
 * dx pra frente, dy pra baixo; eixo sempre nos PES), escala
 * escX/escY (%), inclinacao (px virtuais do tronco, pe fixo),
 * smear (fantasma esticado) e as CAIXAS do quadro: hurtbox e
 * hitbox locais (x pra frente a partir do eixo dos pes, y =
 * altura sobre os pes, px da tela de cima). A colisao real e
 * o desenho de treino usam exatamente estas caixas. Alcances
 * preservados: soco hit ate 34 + hurt 14 = 48 de antes, chute
 * 42+14=56, projetil caixa 8x12 contra hurt = 22 de antes
 * (topo da hurtbox cobre o corpo inteiro, estilo MUGEN). */
enum { CLIP_IDLE,CLIP_ANDAR,CLIP_CORRER,CLIP_PULAR,CLIP_SOCO,
 CLIP_CHUTE,CLIP_ESPECIAL,CLIP_APANHAR,CLIP_BLOQUEAR,
 CLIP_AGACHAR,CLIP_CAIR,CLIP_LEVANTAR,CLIP_TAUNT,CLIP_VITORIA,
 N_CLIPS };
typedef struct { short x0,x1,y0,y1; } Caixa;
typedef struct { unsigned char frame,ticks; short dx,dy;
 unsigned char escX,escY; short incl; unsigned char smear;
 Caixa hurt,hit; } ClipQuadro;
#define CQ(f,t,dx,dy,ex,ey,inc,sm,hx0,hx1,hy0,hy1,tx0,tx1,ty0,ty1) \
 {f,t,dx,dy,ex,ey,inc,sm,{hx0,hx1,hy0,hy1},{tx0,tx1,ty0,ty1}}
#define HURT_PE -14,14,2,102
#define SEM_HIT 0,0,0,0
static const ClipQuadro CLIP_IDLE_Q[6]={
 CQ(FR_IDLE,7,0,0,100,100,0,0,-14,14,2,138,0,0,0,0),
 CQ(FR_IDLE2,5,1,-3,99,101,3,0,-14,14,2,140,0,0,0,0),
 CQ(FR_IDLE3,9,2,-5,98,102,5,0,-13,15,2,142,0,0,0,0),
 CQ(FR_IDLE2,5,1,-3,99,101,2,0,-14,14,2,140,0,0,0,0),
 CQ(FR_IDLE,7,0,-1,100,100,0,0,-14,14,2,138,0,0,0,0),
 CQ(FR_IDLE3,11,-1,1,101,99,-3,0,-15,13,2,136,0,0,0,0)};
/* 0.17.0 anti-deslize: dx=0 (eixo = pe de apoio) e timing
 * distinto -- andar segura contato/passagem (6/5t), correr
 * contato curto + voo segurado (3/4t); a fase vem da distancia
 * (fasePasso), os ticks so pesam cada quadro no ciclo. */
static const ClipQuadro CLIP_ANDAR_Q[8]={
 CQ(FR_ANDAR,6,0,0,102,98,4,0,-13,15,2,136,0,0,0,0),
 CQ(FR_ANDAR3,2,0,-2,100,100,6,0,-13,15,2,138,0,0,0,0),
 CQ(FR_ANDAR2,5,0,-4,99,101,7,0,-12,16,2,140,0,0,0,0),
 CQ(FR_ANDAR3,2,0,-1,100,100,5,0,-13,15,2,137,0,0,0,0),
 CQ(FR_ANDAR,6,0,0,102,98,4,0,-13,15,2,136,0,0,0,0),
 CQ(FR_ANDAR3,2,0,-2,100,100,6,0,-13,15,2,138,0,0,0,0),
 CQ(FR_ANDAR2,5,0,-4,99,101,7,0,-12,16,2,140,0,0,0,0),
 CQ(FR_ANDAR3,2,0,-1,100,100,5,0,-13,15,2,137,0,0,0,0)};
static const ClipQuadro CLIP_CORRER_Q[8]={
 CQ(FR_CORRER,3,0,1,105,96,11,0,-12,18,4,132,0,0,0,0),
 CQ(FR_CORRER3,1,0,-4,103,98,13,1,-11,19,4,134,0,0,0,0),
 CQ(FR_CORRER2,4,0,-7,101,100,14,0,-11,19,4,136,0,0,0,0),
 CQ(FR_CORRER3,1,0,-3,102,99,12,1,-12,18,4,134,0,0,0,0),
 CQ(FR_CORRER,3,0,1,105,96,11,0,-12,18,4,132,0,0,0,0),
 CQ(FR_CORRER3,1,0,-4,103,98,13,1,-11,19,4,134,0,0,0,0),
 CQ(FR_CORRER2,4,0,-7,101,100,14,0,-11,19,4,136,0,0,0,0),
 CQ(FR_CORRER3,1,0,-3,102,99,12,1,-12,18,4,134,0,0,0,0)};
static const ClipQuadro CLIP_PULAR_Q[5]={
 CQ(FR_AGACHAR2,3,0,2,108,90,6,0,-16,16,0,104,0,0,0,0),
 CQ(FR_PULAR2,4,3,-2,94,106,10,0,-13,13,8,138,0,0,0,0),
 CQ(FR_PULAR,5,2,0,98,102,6,0,-14,14,6,136,0,0,0,0),
 CQ(FR_PULAR2,4,4,2,95,105,12,1,-13,14,4,134,0,0,0,0),
 CQ(FR_AGACHAR,4,0,3,110,88,4,0,-17,17,0,100,0,0,0,0)};
static const ClipQuadro CLIP_SOCO_Q[5]={
 CQ(FR_SOCO2,2,-4,1,98,99,-8,0,-15,12,2,136,0,0,0,0),
 CQ(FR_SOCO2,2,-6,2,96,98,-11,0,-16,11,2,134,0,0,0,0),
 CQ(FR_SOCO,2,7,0,104,99,10,1,-12,16,2,136,16,52,86,114),
 CQ(FR_SOCO,1,9,0,106,98,12,1,-11,17,2,135,16,54,84,112),
 CQ(FR_IDLE2,3,2,0,100,100,3,0,-14,14,2,138,0,0,0,0)};
static const ClipQuadro CLIP_CHUTE_Q[5]={
 CQ(FR_CHUTE2,2,-4,2,98,98,-8,0,-15,12,2,135,0,0,0,0),
 CQ(FR_CHUTE2,3,-6,3,96,97,-12,0,-16,11,2,133,0,0,0,0),
 CQ(FR_CHUTE,2,8,0,105,98,13,1,-12,17,2,135,18,54,36,64),
 CQ(FR_CHUTE,2,10,1,107,97,15,1,-11,18,2,134,18,56,34,62),
 CQ(FR_IDLE2,4,2,1,100,99,4,0,-14,14,2,138,0,0,0,0)};
static const ClipQuadro CLIP_ESPECIAL_Q[5]={
 CQ(FR_ESP2,3,-5,1,97,99,-9,0,-15,12,2,136,0,0,0,0),
 CQ(FR_ESP2,3,-7,2,95,98,-12,0,-16,11,2,134,0,0,0,0),
 CQ(FR_ESP,2,8,0,105,99,11,1,-12,17,2,136,16,52,80,110),
 CQ(FR_ESP,2,10,0,107,98,13,1,-11,18,2,135,16,54,78,108),
 CQ(FR_IDLE2,4,2,0,100,100,3,0,-14,14,2,138,0,0,0,0)};
static const ClipQuadro CLIP_APANHAR_Q[4]={
 CQ(FR_HIT3,3,-7,1,97,101,-12,0,-15,11,2,134,0,0,0,0),
 CQ(FR_HIT,4,-11,3,95,102,-17,0,-16,10,2,132,0,0,0,0),
 CQ(FR_HIT3,3,-8,2,97,101,-13,0,-15,11,2,133,0,0,0,0),
 CQ(FR_IDLE2,4,-3,0,99,100,-5,0,-14,13,2,136,0,0,0,0)};
static const ClipQuadro CLIP_BLOQUEAR_Q[3]={
 CQ(FR_BLOCK2,3,-4,1,98,99,-7,0,-16,12,2,135,0,0,0,0),
 CQ(FR_BLOCK,4,-7,2,96,98,-10,0,-17,11,2,134,0,0,0,0),
 CQ(FR_BLOCK2,3,-3,0,99,100,-4,0,-15,13,2,136,0,0,0,0)};
static const ClipQuadro CLIP_AGACHAR_Q[3]={
 CQ(FR_AGACHAR2,3,0,2,103,94,3,0,-16,16,0,112,0,0,0,0),
 CQ(FR_AGACHAR,3,1,2,104,96,4,0,-17,17,0,96,0,0,0,0),
 CQ(FR_AGACHAR2,6,1,1,102,100,4,0,-17,17,0,88,0,0,0,0)};
static const ClipQuadro CLIP_CAIR_Q[6]={
 CQ(FR_HIT3,3,-8,-4,95,104,-18,1,-15,12,4,132,0,0,0,0),
 CQ(FR_CAIR2,4,-12,0,98,100,-14,1,-24,16,0,84,0,0,0,0),
 CQ(FR_CAIR2,4,-15,3,102,94,-8,0,-32,22,0,52,0,0,0,0),
 CQ(FR_CHAO,5,-16,4,104,92,0,0,-36,28,0,26,0,0,0,0),
 CQ(FR_CHAO,7,-16,4,102,95,0,0,-36,28,0,26,0,0,0,0),
 CQ(FR_CHAO,8,-15,4,100,98,0,0,-34,27,0,28,0,0,0,0)};
static const ClipQuadro CLIP_LEVANTAR_Q[5]={
 CQ(FR_CHAO,4,-14,4,102,94,0,0,-34,27,0,28,0,0,0,0),
 CQ(FR_LEVANTAR,4,-8,3,100,96,-6,0,-26,20,0,68,0,0,0,0),
 CQ(FR_LEVANTAR,3,-4,2,98,99,-4,0,-20,16,0,100,0,0,0,0),
 CQ(FR_AGACHAR2,3,-1,2,103,95,2,0,-17,17,0,92,0,0,0,0),
 CQ(FR_IDLE2,4,0,0,100,100,0,0,-14,14,2,138,0,0,0,0)};
static const ClipQuadro CLIP_TAUNT_Q[4]={
 CQ(FR_TAUNT2,6,0,0,100,100,2,0,-14,14,2,140,0,0,0,0),
 CQ(FR_TAUNT,5,1,-6,98,103,5,0,-13,15,2,144,0,0,0,0),
 CQ(FR_TAUNT2,8,2,-9,97,105,7,0,-12,16,2,146,0,0,0,0),
 CQ(FR_IDLE2,6,0,-3,99,101,3,0,-14,14,2,142,0,0,0,0)};
static const ClipQuadro CLIP_VITORIA_Q[4]={
 CQ(FR_VITORIA2,7,0,0,100,100,2,0,-14,14,2,142,0,0,0,0),
 CQ(FR_VITORIA,5,1,-8,98,103,5,0,-13,15,2,146,0,0,0,0),
 CQ(FR_VITORIA2,9,2,-12,97,105,7,0,-12,16,2,148,0,0,0,0),
 CQ(FR_IDLE3,6,0,-4,99,101,3,0,-14,14,2,144,0,0,0,0)};
typedef struct { const char*nome; const ClipQuadro*q;
 int n,loop; } Clip;
static const Clip CLIPS[N_CLIPS]={
 {"idle",CLIP_IDLE_Q,6,1},{"andar",CLIP_ANDAR_Q,8,1},
 {"correr",CLIP_CORRER_Q,8,1},{"pular",CLIP_PULAR_Q,5,0},
 {"soco",CLIP_SOCO_Q,5,0},{"chute",CLIP_CHUTE_Q,5,0},
 {"especial",CLIP_ESPECIAL_Q,5,0},{"apanhar",CLIP_APANHAR_Q,4,0},
 {"bloquear",CLIP_BLOQUEAR_Q,3,0},{"agachar",CLIP_AGACHAR_Q,3,0},
 {"cair",CLIP_CAIR_Q,6,0},{"levantar",CLIP_LEVANTAR_Q,5,0},
 {"taunt",CLIP_TAUNT_Q,4,1},{"vitoria",CLIP_VITORIA_Q,4,1}};
/* 0.3.19 altura de luta em px virtuais (960x540): base 350
 * (era 272), escala da ficha comprimida p/ ninguem ficar
 * gigante nem anao; pes no chao de sempre (452) */
static float alturaLutador(int quem){
 return 350.0f*(1.0f+(FICHAS[quem].escala-1.0f)*0.55f);}
/* 0.3.10 frame data (60 fps): startup = frames ate o golpe
 * ficar ativo, active = frames que acertam (especial de
 * projetil/unico sem corpo a corpo: 1 = frame em que sai),
 * recovery = frames vulneravel depois. hitstun/blockstun =
 * quanto quem tomou/defendeu fica preso; pushback = empurrao
 * base (px). Totais perto dos da 0.3.9; o estilo de cada um
 * troca velocidade por stun/pushback, sem mexer em dano/vida. */
enum { MOV_SOCO,MOV_CHUTE,MOV_ESPECIAL,MOV_UNICO,MOV_FRENTE,MOV_TRAS };
typedef struct { int startup,active,recovery,hitstun,blockstun;
 float pushback; } FrameData;
static const FrameData FRAMES[N_LUTADORES][6]={
 /* DARKNESS elegante: tempos limpos, ativo generoso */
 {{4,3,8,14,9,6},{7,4,13,17,11,11},{10,3,16,16,11,9},
  {6,1,10,0,0,0},{4,5,7,13,8,9},{3,1,12,0,0,0}},
 /* BATUTA pesado: comeca tarde, prende e empurra muito */
 {{6,4,12,17,11,10},{10,4,18,20,13,16},{13,3,20,19,13,13},
  {7,4,8,16,10,18},{6,5,7,16,10,20},{5,4,8,13,9,16}},
 /* NUSCAS lento (computador): startup longo, stun bom */
 {{6,3,11,15,10,7},{9,4,16,18,12,12},{12,3,18,17,12,10},
  {8,1,10,12,8,4},{5,5,7,13,8,8},{4,1,11,0,0,0}},
 /* PIU comico: tudo rapido e curto, pouco stun/pushback */
 {{3,3,7,12,8,4},{6,3,11,14,9,8},{9,3,14,14,9,8},
  {5,1,11,0,0,0},{3,4,6,11,7,7},{4,4,8,11,7,14}},
 /* MUSHI cibernetico: preciso, blockstun firme */
 {{5,3,9,14,10,7},{8,4,14,17,12,12},{11,3,17,17,12,11},
  {6,1,10,0,0,0},{4,5,7,14,9,11},{5,4,8,0,0,14}},
 /* ALEX impulsivo: soco/dash rapidissimos, chute comum */
 {{3,3,8,13,8,5},{7,3,13,15,10,9},{9,6,15,18,12,12},
  {5,5,7,15,10,16},{3,5,6,13,8,9},{3,1,11,0,0,0}},
};
/* 0.3.10 movimentacao por personagem: dash frente (arranque
 * da corrida), dash tras + invulnerabilidade (sempre menor
 * que o dash: o rabo e vulneravel), frames de impulso do
 * pulo, landing recovery do pouso, derrapada ao parar de
 * correr e corte do pulo baixo (fracao do impulso). */
typedef struct { int dashFrente,dashTras,invulnTras,puloImpulso,
 pouso,skid; float cortePulo; } Mecanica;
static const Mecanica MECANICAS[N_LUTADORES]={
 {11,10,8,3,3,4,0.32f}, /* DARKNESS elegante */
 {13,12,7,4,6,8,0.26f}, /* BATUTA pesado: pousa/para devagar */
 {12,11,7,4,5,7,0.28f}, /* NUSCAS lento */
 {10,9,9,2,3,3,0.38f},  /* PIU rap bobo saltitante: hop alto */
 {11,10,9,3,4,4,0.30f}, /* MUSHI cibernetico preciso */
 {10,9,8,2,3,5,0.34f},  /* ALEX impulsivo */
};

typedef struct { int quem,skin; /* quem/skin = estilo atual */
 int assombrado,skinSombra; /* identidade Assombrado + skin da sombra */
 float x,y,vx,vy; int hp,energia,virado,pose,poseTimer;
 int atkTimer,atkTipo,atkTotal,hitstun,blockstun,tauntTimer,agachado,andando;
 /* 0.3.10 frame data do golpe atual + cancelamento/buffer */
 int atkMov,atkStartup,atkActive,atkRecovery,atkHitstun,atkBlockstun;
 int atkTocou,atkConectou,atkForte,atkPendente,skidTimer,juggle;
 float atkPush;
 int vitorias,iaTimer,iaAcao,lagTimer,dashTimer,dashDir,correndo,invuln,cortePulo,segFrente;
 int escudoTimer,overclockTimer,iaReacao,iaPuloSegura; /* 0.3.8 CPU tatica/pulo */
 /* 0.3.9 animacao: fases do pulo, pouso, queda/levantar, reacao
  * por golpe, recuo suave e transicao do agachamento */
 int puloTimer,pousoTimer,quedaTimer,quedaPendente,reacaoTipo,movDir;
 float puloVy,recuoVel,agachaBlend;
 float fasePasso; int ultimoMeioPasso; /* 0.17.0 ciclo pela distancia */
 float velMov; /* 0.19.0 velocidade no chao (aceleracao) */
 int flashFrame; /* 0.19.0 flash de 1 frame no defensor */
 int atkAltura; /* 0.21.0 0 medio, 1 baixo, 2 alto (mixup) */
 int iaDefBaixo; /* 0.21.0 CPU: defende agachada ou em pe */
 /* golpe direcional frente+X/tras+X: tipo 0 nenhum, 1 frente, 2 tras */
 int dirTipo,dirDano,dirTotal,dirMov; float dirAlcance,dirEmpurrao,dirVel; } Lutador;
typedef struct { int ativo; float x,y,vx; int dono,dano,hitstun,blockstun;
 float empurrao; } Projetil;
/* tipo: 0 lasca triangular, 1 anel fino, 2 poeira,
 * 3 speedline curta, 4 nucleo alongado do impacto (0.19.0) */
typedef struct { float x,y,vx,vy; int vida,vidaMax,tipo; float tam; u32 cor; } Faisca;

static C3D_RenderTarget *topTarget,*botTarget;
static C2D_TextBuf textBuf;
static C2D_SpriteSheet sheets[N_SELECAO],sheets2[N_SELECAO],fundos;
 /* [6]=NULL: sombra; sheets2 = quadros desenhados 0.14.0 */
static int tela=TELA_SPLASH,modo=MODO_ARCADE,menuSel=0,frame=0; /* 0.6.0 splash */
static int selJogador=0,selCpu=1,skinJogador=0,skinCpu=0,roleta=0;
static int arcadeIdx=0,arcadeOrdem[6],arcadeTotal=5;
 /* oponentes da escada + chefao final; com Assombrado sao 6+1 */
/* 0.11.0 times de tamanho variavel (tamTime 1..3): na
 * selecao timeJog = seu time e timeCpu = time do oponente
 * (CPU ou amigo); na luta timeJog = lado esquerdo e
 * timeCpu = lado direito (no PvP, host e convidado).
 * selTimeEtapa = quantos voce ja confirmou; timeIdx* =
 * lutador atual de cada lado (= quantos ja cairam);
 * vida/energia guardadas do vencedor p/ a proxima luta. */
static int tamTime=1; /* 1 = 1 VS 1, 2 = 2 VS 2, 3 = 3 VS 3 */
static int formatoSel=0,formatoEtapa=0,formatoArcade=1;
static int vsContraJogador=0; /* VS: 0 = VS CPU, 1 = VS JOGADOR */
static int timeJog[3]={0,1,2},timeCpu[3]={3,4,5};
static int skinTimeJog[3]={0,0,0},skinTimeCpu[3]={0,0,0};
static int selTimeEtapa=0,timeIdxJog=0,timeIdxCpu=0,vencedorTime=-1;
static int timeHp[2]={-1,-1},timeEnergia[2]={30,30};
static int ehTime(void){return tamTime>1;}
static const char*formatoNome(void){
 return tamTime==1?"1 VS 1":tamTime==2?"2 VS 2":"3 VS 3";}
static const char*formatoApelido(void){
 return tamTime==1?"SOLO":tamTime==2?"DUPLA":"TEAM";}
/* 0.3.16 Assombrado (jogavel ou chefao): quem/skin = estilo
 * copiado; vida maxima fixa da luta (jogavel = ficha do estilo
 * inicial; chefao do Arcade = x1.6), troca de estilo por tempo
 * (~8s) ou por perder 1/3 da vida, aviso do estilo novo.
 * chefaoAtivo = so o boss final (lut[1]): buffs + CPU dificil. */
static int chefaoAtivo=0;
static int assombradoHpMax[2]={0,0},assombradoTimer[2]={480,480};
static int assombradoAviso[2]={0,0},assombradoTrocasHp[2]={0,0};
static int optSel=0,optCenario=0,optTempo=60,optDificuldade=1,optSom=1,optMusica=1;
static int optHitbox=0,optVeioDaPausa=0; /* 0.3.8 hitbox treino (padrao desligada) */
static int pausaSel=0,mostrandoComandos=0,comboHits=0,comboTimer=0,comboDono=0;
static float hpFantasma[2]={100,100}; /* 0.21.0 dano fantasma */
static int hpFantasmaFrame=-1;
/* 0.6.0 fluxo arcade: splash/attract/pontos/ending/VS.
 * attract = demonstracao CPU x CPU (mesma engine, sem PvP);
 * pontos so no Arcade de verdade (nunca no attract). */
static int splashTimer=170,tituloIdle=0,pontosTimer=0,pontosAuto=0;
static int introTimer=0; /* abertura animada igual Mobile */
static int attractAtivo=0,attractTimer=0,vsPendente=0;
static int attractSelSalvo=0,attractSkinSalvo=0,attractCpuSalvo=1;
static int pontosArcade=0,pontosRegistrado=0,pontosNovoIdx=-1;
static int endingQuem=0,endingSkin=0,endingTimer=0;
#define N_PONTOS 8
static int placarQuem[N_PONTOS]={0,1,4,5,2,3,6,0};
static int placarPontos[N_PONTOS]={50000,42000,35000,28000,
 22000,16000,10000,5000};
static void carregarPontos(void){ /* SD: falhou = placar padrao */
 FILE*f=fopen("sdmc:/real-fighters-pontos.txt","r");if(!f)return;
 char linha[64];
 if(!fgets(linha,sizeof(linha),f)||strncmp(linha,"RFPT1",5)!=0){
  fclose(f);return;}
 for(int i=0;i<N_PONTOS;i++){int q,pt;
  if(!fgets(linha,sizeof(linha),f))break;
  if(sscanf(linha,"%d %d",&q,&pt)!=2)break;
  if(q<0||q>=N_SELECAO||pt<0||pt>9999999)break;
  placarQuem[i]=q;placarPontos[i]=pt;}
 fclose(f);
 for(int i=0;i<N_PONTOS;i++)for(int j=i+1;j<N_PONTOS;j++)
  if(placarPontos[j]>placarPontos[i]){
   int tq=placarQuem[i],tp=placarPontos[i];
   placarQuem[i]=placarQuem[j];placarPontos[i]=placarPontos[j];
   placarQuem[j]=tq;placarPontos[j]=tp;}}
static void salvarPontos(void){ /* SD: falhou = segue o jogo */
 FILE*f=fopen("sdmc:/real-fighters-pontos.txt","w");if(!f)return;
 fprintf(f,"RFPT1\n");
 for(int i=0;i<N_PONTOS;i++)
  fprintf(f,"%d %d\n",placarQuem[i],placarPontos[i]);
 fclose(f);}
static void registrarPontos(void){ /* 1x por corrida do Arcade */
 pontosNovoIdx=-1;
 if(pontosRegistrado||pontosArcade<=0)return;
 pontosRegistrado=1;
 for(int i=0;i<N_PONTOS;i++)if(pontosArcade>placarPontos[i]){
  for(int j=N_PONTOS-1;j>i;j--){placarQuem[j]=placarQuem[j-1];
   placarPontos[j]=placarPontos[j-1];}
  placarQuem[i]=ehTime()?timeJog[0]:selJogador;
  placarPontos[i]=pontosArcade;
  pontosNovoIdx=i;salvarPontos();return;}}
static void somarPontos(int n){
 if(modo==MODO_ARCADE&&!attractAtivo)pontosArcade+=n;}
static int ultimoToqueDirF[2]={0,0},ultimoToqueFrameF[2]={-99,-99};
static Lutador lut[2]; static Projetil proj[2]; static Faisca faiscas[90];
static int hpMaxLut(int idx){return (lut[idx].assombrado&&
 assombradoHpMax[idx]>0)?assombradoHpMax[idx]:
 FICHAS[lut[idx].quem].hpMax;}
/* escolha da selecao (0..5 estilo, 6 Assombrado) -> lutador:
 * Assombrado entra copiando um estilo sorteado, com aviso */
static void definirLutador(int idx,int escolha,int skinEscolha){
 Lutador*l=&lut[idx];
 l->assombrado=(escolha==IDX_ASSOMBRADO);
 l->skinSombra=l->assombrado?((skinEscolha%5)+5)%5:0;
 assombradoTimer[idx]=480;assombradoTrocasHp[idx]=0;
 if(l->assombrado){l->quem=rand()%N_LUTADORES;l->skin=rand()%5;
  assombradoHpMax[idx]=FICHAS[l->quem].hpMax; /* normal, sem buff */
  assombradoAviso[idx]=170;}
 else{l->quem=escolha;l->skin=skinEscolha;
  assombradoHpMax[idx]=0;assombradoAviso[idx]=0;}}
static int fase=FASE_INTRO,faseTimer=0,roundAtual=1,tempoRound=3600,pausado=0;
static int vencedorRound=-1,cenarioAtual=1; static float shake=0;
static int hitstop=0; /* 0.3.6: congelamento curto no acerto */
static int impactoFlash=0; /* alfa do flash (proporcional ao dano) */
static int frameCena=0; /* relogio visual: congela no hitstop */
static float ultimoContatoX=200,ultimoContatoY=130; /* contato exato */
static int ultimoContatoDir=1;
/* 0.4.1 pato do Piu no idle: cooldown longo por lutador
 * (frames); so som, sem efeito mecanico. No PvP cada console
 * rola localmente (host na simulacao, convidado no snapshot),
 * sem mudar o protocolo. */
static int piuPatoCooldown[2]={900,1200};
static int prontoMudo=0; /* reset do treino nao toca o anuncio */
static u32 bufDownF[2]={0,0},bufHeldF[2]={0,0};
static int bufTimerF[2]={0,0}; /* buffer de botao por lutador */
static u32 entradaHeld[2]={0,0}; /* segurado de cada humano (defesa) */
/* 0.3.13 PvP: estado (implementacao apos os creditos) */
static int pvpAtivo=0,pvpHost=0,pvpOnline=0,pvpConectado=0;
static int pvpEtapa=0,pvpSel=0; /* 0 transporte 1 sala 2 ip 3 espera 4 erro */
static char pvpStatus[96]="",pvpDetalhe[160]="",pvpIpHost[32]="";
static int selRemoto=1,skinRemoto=0,prontoLocal=0,prontoRemoto=0;
static int selRemotoEtapa=0; /* picks confirmados do amigo */
static int pvpQuem[2]={0,1},pvpSkin[2]={0,0};
static u32 remotoDown=0,remotoHeld=0;
static int revancheLocal=0,revancheRemoto=0,pvpPedidoPausa=0;
static int pvpUltimoPacote=0,pvpEsperaInicio=0,pvpScanTimer=0;
static int pvpComecarPendente=0,pvpComecarTimer=0;
static int ipOct[4]={192,168,0,1},ipSel=0;
static void pvpReceberPacotes(void);
static void pvpEnviarSnapshot(void);
static void pvpSairDaLuta(void);
static void pvpIniciarPartidaHost(int revanche);
static int pvpVigiar(void);
static void pvpReenviarComecar(void);

static float larguraTexto(const char*s,float e){C2D_Text t;float w=0,h=0;
 C2D_TextBufClear(textBuf);C2D_TextParse(&t,textBuf,s);C2D_TextOptimize(&t);
 C2D_TextGetDimensions(&t,e,e,&w,&h);return w;}
static void texto(float x,float y,float e,u32 c,const char*s){C2D_Text t;
 C2D_TextBufClear(textBuf);C2D_TextParse(&t,textBuf,s);C2D_TextOptimize(&t);
 C2D_DrawText(&t,C2D_WithColor,x,y,0.9f,e,e,c);}
static void textoCentro(float cx,float y,float e,u32 c,const char*s){
 texto(cx-larguraTexto(s,e)/2,y,e,c,s);}
static C2D_Image imgLut(int quem,int frame){
 /* frame>=30 mora no 2o atlas (quadros desenhados 0.14.0) */
 if(frame>=30&&sheets2[quem])
  return C2D_SpriteSheetGetImage(sheets2[quem],frame-30);
 return C2D_SpriteSheetGetImage(sheets[quem],frame);}
/* 0.5.0 skins 2-5: variacao de cor arcade (palette swap) */
static const u32 SKIN_TINT[5]={0,COR_CONST(255,120,90),
 COR_CONST(110,200,255),COR_CONST(140,255,150),
 COR_CONST(255,215,90)};
static void desenharFundo(int idx,float x,float y,float w,float h){
 if(!fundos)return;
 C2D_Image img=C2D_SpriteSheetGetImage(fundos,idx);
 C2D_DrawImageAt(img,x,y,0.1f,NULL,w/img.subtex->width,h/img.subtex->height);}
static Faisca*novaParticula(float x,float y,int tipo,u32 cor){
 for(int i=0;i<90;i++)if(faiscas[i].vida<=0){Faisca*p=&faiscas[i];
  p->x=x;p->y=y;p->vx=p->vy=0;p->tipo=tipo;p->cor=cor;p->tam=3;
  p->vida=p->vidaMax=10;return p;}return NULL;}
static void soltarFaiscas(float x,float y,u32 cor){int s=0;
 for(int i=0;i<90&&s<10;i++){if(faiscas[i].vida>0)continue;
  faiscas[i].x=x;faiscas[i].y=y;faiscas[i].vx=(rand()%84-42)/10.0f;
  faiscas[i].vy=-(rand()%56)/10.0f;faiscas[i].vida=faiscas[i].vidaMax=9+rand()%7;
  faiscas[i].tipo=0;faiscas[i].tam=4;faiscas[i].cor=cor;s++;}}
/* poeira nos pes (corrida/pouso/queda): dir = pra onde ela voa */
static void soltarPoeira(float x,float dir,int qtd,float forca){
 for(int s=0;s<qtd;s++){Faisca*p=novaParticula(
   x+(rand()%25-12),CHAO_Y-2-(rand()%5),2,C2D_Color32(198,178,150,255));
  if(!p)return;p->vx=dir*(0.4f+(rand()%14)/10.0f)*forca;
  p->vy=-(0.25f+(rand()%9)/10.0f)*forca;
  p->vida=p->vidaMax=13+rand()%10;p->tam=(6+rand()%7)*forca;}}
/* impacto profissional KOF (0.19.0, pesado 0.21.0): nasce SO no contato
 * real hitbox x hurtbox (quem chama passa o centro da
 * sobreposicao). Nada de estrela/sol/alvo cartoon: nucleo
 * ALONGADO na direcao do golpe, lascas triangulares em cone
 * com gravidade, anel fino expandindo e speedlines curtas
 * atravessando o contato. tipo: 0 soco, 1 chute,
 * 2 poder/especial, 3 defesa (menor), 4 pesado (maior:
 * unico/agarrao/varrida; antes caia no 3 de defesa). */
static void soltarImpacto(float x,float y,float dir,int tipo,u32 cor,
 float forca){
 if(dir==0)dir=1;
 /* nucleo alongado (losango comprido na direcao do golpe) */
 Faisca*nuc=novaParticula(x,y,4,cor);
 if(nuc){nuc->vida=nuc->vidaMax=tipo==3?4:5;
  nuc->tam=forca*(tipo==3?0.62f:tipo==4?1.3f:1.0f);nuc->vx=dir;nuc->vy=0;}
 /* lascas triangulares em cone pra frente, com gravidade */
 int qtd=(int)(9+forca*9)+(tipo==4?6:0);if(qtd>26)qtd=26;
 if(tipo==3)qtd=qtd*2/3;
 for(int s2=0;s2<qtd;s2++){Faisca*p=novaParticula(x,y,0,
   s2%4==0?COL_WHITE:cor);if(!p)break;
  float ang=(rand()%110-55)/57.3f;
  float vel=(2.1f+(rand()%44)/10.0f)*forca;
  p->vx=dir*cosf(ang)*vel;p->vy=sinf(ang)*vel-0.7f;
  p->vida=p->vidaMax=10+rand()%8;
  p->tam=(2.0f+(rand()%26)/10.0f)*forca;}
 /* anel fino expandindo (linha, nao blocos) */
 Faisca*anel=novaParticula(x,y,1,cor);
 if(anel){anel->vida=anel->vidaMax=12;
  anel->tam=forca;anel->vx=dir*0.55f*forca;anel->vy=0;}
 /* speedlines curtas no sentido do golpe */
 int nLinhas=(int)(2+forca*3);if(nLinhas>6)nLinhas=6;
 for(int s2=0;s2<nLinhas;s2++){
  Faisca*p=novaParticula(x-dir*(4+rand()%10),
   y+(rand()%33-16)*forca,3,COL_WHITE);
  if(!p)break;
  p->vx=dir*(7.0f+(rand()%35)/10.0f)*forca;p->vy=0;
  p->vida=p->vidaMax=5;p->tam=(13+rand()%13)*forca;}}
/* particulas: lasca com gravidade/atrito e quique no chao;
 * congelam junto no hitstop (quem chama nao atualiza) */
static void atualizarParticulas(void){
 for(int i=0;i<90;i++){Faisca*pt=&faiscas[i];if(pt->vida<=0)continue;
  pt->vida--;pt->x+=pt->vx;pt->y+=pt->vy;
  if(pt->tipo==0){pt->vy+=0.38f;pt->vx*=0.94f;
   if(pt->y>CHAO_Y-2&&pt->vy>0){pt->y=CHAO_Y-2;pt->vy*=-0.35f;}}
  else if(pt->tipo==2){pt->vx*=0.88f;pt->vy=pt->vy*0.9f-0.03f;}
  else if(pt->tipo==1||pt->tipo==3)pt->vx*=0.86f;}}
/* risco de velocidade atras do corpo (corrida/dash/queda) */
static void soltarRisco(float x,float y,float dir,u32 cor){
 Faisca*p=novaParticula(x,y,3,cor);if(!p)return;
 p->vx=-dir*(2.5f+(rand()%20)/10.0f);p->vy=0;
 p->vida=p->vidaMax=6+rand()%4;p->tam=16+rand()%16;}

/* ---------- 0.9.0 clips: resolucao pelo estado ---------- */
static int clipQuadroCiclo(const Clip*c,int t,int velocidade){
 /* t = frames decorridos; velocidade % (100 = ticks da tabela) */
 int total=0;for(int i=0;i<c->n;i++){
  int tk=c->q[i].ticks*velocidade/100;total+=tk<1?1:tk;}
 int tt=((t%total)+total)%total;
 for(int i=0;i<c->n;i++){int tk=c->q[i].ticks*velocidade/100;
  if(tk<1)tk=1;if(tt<tk)return i;tt-=tk;}
 return c->n-1;}
static int clipQuadroProgresso(const Clip*c,float prog){
 if(prog<0)prog=0;if(prog>0.999f)prog=0.999f;
 int total=0;for(int i=0;i<c->n;i++)total+=c->q[i].ticks;
 float tt=prog*total;
 for(int i=0;i<c->n;i++){if(tt<c->q[i].ticks)return i;
  tt-=c->q[i].ticks;}
 return c->n-1;}
/* 0.17.0 anti-deslize: quadro do passo pela FASE (ciclos),
 * com os ticks desiguais como peso -- nao pelo relogio. */
static int clipQuadroFase(const Clip*c,float fase){
 int total=0;for(int i=0;i<c->n;i++)total+=c->q[i].ticks;
 float f=fase-floorf(fase);float pos=f*total;
 for(int i=0;i<c->n;i++){if(pos<c->q[i].ticks)return i;
  pos-=c->q[i].ticks;}
 return c->n-1;}
/* passada do ciclo completo (2 passos) em px da tela de cima,
 * proporcional a escala: andar ~88px/ciclo (Darkness a
 * 3,9px/f = ciclo de 23f; Batuta pesado demora, Piu voa),
 * correr ~138px/ciclo (passada longa de voo). Velocidade,
 * lag e overclock mudam a cadencia junto: pe nao desliza. */
static float passadaCiclo3ds(const Lutador*l,int correndo){
 return (correndo?138.0f:88.0f)*FICHAS[l->quem].escala;}
static void avancarPasso(int idx,float dx,int correndo,
 int emitirContato){
 Lutador*l=&lut[idx];if(dx==0)return;
 l->fasePasso+=dx*l->virado/passadaCiclo3ds(l,correndo);
 if(l->fasePasso>64||l->fasePasso<-64){
  float voltas=floorf(l->fasePasso);
  l->fasePasso-=voltas;l->ultimoMeioPasso-=(int)(voltas*2);}
 int meio=(int)floorf(l->fasePasso*2.0f);
 if(meio!=l->ultimoMeioPasso){l->ultimoMeioPasso=meio;
  if(emitirContato){ /* pe plantou: som + poeira no contato */
   somTocarPos(SOM_PASSO,l->quem,(l->x-200)/200.0f);
   soltarPoeira(l->x-l->movDir*11,-l->movDir,2,
    0.95f*ANIMS[l->quem].poeiraEsc);}}}
static int frameIdleClip(int quem,int desloc){
 return CLIPS[CLIP_IDLE].q[clipQuadroCiclo(&CLIPS[CLIP_IDLE],
  frameCena+desloc,ANIMS[quem].tIdle*100/7)].frame;}
/* quadro do golpe alinhado ao frame data: startup = quadros
 * 0-1 (antecipacao), ativo = 2-3 (hitbox), recovery = 4 */
static int clipGolpeQuadro(const Lutador*l){
 int dec=l->atkTotal-l->atkTimer;
 if(dec<l->atkStartup)
  return (l->atkStartup>1&&dec>=l->atkStartup/2)?1:0;
 if(dec<l->atkStartup+l->atkActive)
  return (l->atkActive>1&&
   dec-l->atkStartup>=l->atkActive/2)?3:2;
 return 4;}
/* clip + quadro atuais do lutador, derivados do estado (o
 * convidado do PvP recebe os mesmos campos no snapshot) */
static const ClipQuadro*quadroAtual(int idx,int*clipId,int*qi){
 Lutador*l=&lut[idx];const AnimPerfil*an=&ANIMS[l->quem];
 int fimRound=(fase==FASE_FIM_ROUND||fase==FASE_FIM_LUTA);
 int id=CLIP_IDLE,q=0;
 if(fimRound&&vencedorRound==idx){id=CLIP_VITORIA;
  q=clipQuadroCiclo(&CLIPS[id],frameCena+idx*7,100);}
 else if(fimRound&&vencedorRound==1-idx){id=CLIP_CAIR;
  float prog=fase==FASE_FIM_LUTA?1.0f:(100-faseTimer)/38.0f;
  q=clipQuadroProgresso(&CLIPS[id],prog);}
 else if(l->quedaTimer>14){id=CLIP_CAIR;
  q=2+clipQuadroProgresso(&CLIPS[id],(52-l->quedaTimer)/38.0f)*4/6;
  if(q>5)q=5;}
 else if(l->quedaTimer>0){id=CLIP_LEVANTAR;
  q=clipQuadroProgresso(&CLIPS[id],(14-l->quedaTimer)/14.0f);}
 else if(l->quedaPendente){id=CLIP_CAIR;q=l->vy>1?0:1;}
 else if(l->hitstun>0){id=CLIP_APANHAR;
  float prog=1.0f-l->hitstun/16.0f;
  q=clipQuadroProgresso(&CLIPS[id],prog);}
 else if(l->atkTimer>0&&l->atkTotal>0){
  id=l->pose==POSE_SOCO?CLIP_SOCO:l->pose==POSE_CHUTE?CLIP_CHUTE:
     CLIP_ESPECIAL;
  q=clipGolpeQuadro(l);}
 else if(l->puloTimer>0){id=CLIP_PULAR;q=0;}
 else if(l->pousoTimer>0){id=CLIP_PULAR;q=4;}
 else if(l->y>0){id=CLIP_PULAR;
  q=l->vy>2.6f?1:l->vy>-2.6f?2:3;}
 else if(l->blockstun>0){id=CLIP_BLOQUEAR;
  q=clipQuadroProgresso(&CLIPS[id],1.0f-l->blockstun/10.0f);}
 else if(l->tauntTimer>0){id=CLIP_TAUNT;
  q=clipQuadroProgresso(&CLIPS[id],(28-l->tauntTimer)/28.0f);}
 else if(l->andando&&l->y==0&&(l->correndo||l->dashTimer>0)){
  id=CLIP_CORRER;q=clipQuadroFase(&CLIPS[id],l->fasePasso);}
 else if(l->andando&&l->y==0){id=CLIP_ANDAR;
  q=clipQuadroFase(&CLIPS[id],l->fasePasso);}
 else if(l->agachado||l->agachaBlend>0.02f){id=CLIP_AGACHAR;
  q=l->agachaBlend<0.4f?0:l->agachaBlend<0.8f?1:2;}
 else{id=CLIP_IDLE;
  q=clipQuadroCiclo(&CLIPS[id],frameCena+idx*13,an->tIdle*100/7);}
 if(clipId)*clipId=id;if(qi)*qi=q;
 return &CLIPS[id].q[q];}
static void caixaMundo(int idx,Caixa c,float*x0,float*x1,
 float*y0,float*y1){
 Lutador*l=&lut[idx];
 if(l->virado>=0){*x0=l->x+c.x0;*x1=l->x+c.x1;}
 else{*x0=l->x-c.x1;*x1=l->x-c.x0;}
 *y0=l->y+c.y0;*y1=l->y+c.y1;}
static int caixasSobrepoem(float ax0,float ax1,float ay0,float ay1,
 float bx0,float bx1,float by0,float by1){
 return ax0<bx1&&bx0<ax1&&ay0<by1&&by0<ay1;}
static Caixa hurtboxAtual(int idx){
 /* 0.19.0 hurtbox coerente com o corpo do sprite grande:
  * +3px de cada lado sobre a caixa do quadro (treino,
  * colisao e pushbox leem daqui, sempre iguais) */
 Caixa h=quadroAtual(idx,NULL,NULL)->hurt;
 h.x0-=3;h.x1+=3;
 if(lut[idx].quem==1){ /* 0.20.0 Batuta menos musculoso: caixa
  * 10% mais estreita, acompanhando o sprite x0.88 */
  float c=(h.x0+h.x1)/2.0f,meia=(h.x1-h.x0)*0.45f;
  h.x0=(short)(c-meia);h.x1=(short)(c+meia);}
 return h;}
/* hitbox corpo a corpo do quadro ativo (0 = sem hitbox: fora
 * dos frames ativos, projetil, unico sem corpo, ja tocou) */
static int hitboxAtual(int idx,Caixa*out,int ignorarTocou){
 Lutador*l=&lut[idx];
 if(l->atkTimer<=0||l->atkTotal<=0)return 0;
 if(l->atkTocou&&!ignorarTocou)return 0;
 int dec=l->atkTotal-l->atkTimer;
 if(dec<l->atkStartup||dec>=l->atkStartup+l->atkActive)return 0;
 Caixa hit=quadroAtual(idx,NULL,NULL)->hit;
 if(l->dirTipo){ /* direcional/dash: alcance manda no x1 */
  if(l->dirAlcance<=14)return 0;
  hit.x1=(short)(l->dirAlcance-6);hit.x0=14;
  if(hit.x0>hit.x1-8)hit.x0=hit.x1-8;}
 else if(l->atkMov==MOV_UNICO){
  if(l->quem!=1)return 0; /* so o agarrao do Batuta tem corpo */
  hit=(Caixa){6,50,20,100};}
 else if(l->atkTipo==POSE_ESPECIAL)return 0; /* projetil */
 if(l->atkAltura==1&&!l->dirTipo){ /* 0.21.0 golpe baixo:
  * hitbox nas pernas (treino desenha igual) */
  hit.y0=6;hit.y1=l->atkTipo==POSE_CHUTE?38:44;}
 if(hit.x1<=hit.x0)return 0;
 *out=hit;return 1;}
static float pushMeiaLargura(int idx){
 Caixa h=hurtboxAtual(idx);
 float meia=(h.x1-h.x0)/2.0f+3;
 if(meia<15)meia=15;if(meia>20)meia=20;
 return meia;}

/* ---------- luta ---------- */
static void prepararRound(void){
 for(int i=0;i<2;i++){Lutador*l=&lut[i];l->hp=hpMaxLut(i);
  l->x=i==0?125:275; /* 300/660 no Mobile */
  l->y=0;l->vx=l->vy=0;l->virado=i==0?1:-1;l->pose=POSE_IDLE;
  l->poseTimer=l->atkTimer=l->atkTotal=l->hitstun=l->blockstun=l->tauntTimer=0;
  l->agachado=l->andando=l->iaTimer=l->iaAcao=l->lagTimer=0;proj[i].ativo=0;
  l->dashTimer=l->correndo=l->invuln=l->cortePulo=l->segFrente=0;
  l->escudoTimer=l->overclockTimer=l->iaReacao=l->iaPuloSegura=0;
  l->dirTipo=l->dirDano=l->dirTotal=l->dirMov=0;
  l->puloTimer=l->pousoTimer=l->quedaTimer=l->quedaPendente=0;
  l->atkMov=l->atkStartup=l->atkActive=l->atkRecovery=0;
  l->atkHitstun=l->atkBlockstun=l->atkTocou=l->atkConectou=0;
  l->atkForte=l->atkPendente=l->skidTimer=l->juggle=0;l->atkPush=0;
  l->reacaoTipo=l->movDir=0;l->puloVy=l->recuoVel=l->agachaBlend=0;
  l->fasePasso=0;l->ultimoMeioPasso=0;l->velMov=0;l->flashFrame=-9;
  l->atkAltura=0;l->iaDefBaixo=0;hpFantasma[i]=l->hp;
  l->dirAlcance=l->dirEmpurrao=l->dirVel=0;}
 if(ehTime())for(int i=0;i<2;i++)
  if(timeHp[i]>=0)lut[i].hp=timeHp[i]; /* vencedor fica com a vida */
 hpFantasma[0]=lut[0].hp;hpFantasma[1]=lut[1].hp;
 for(int i=0;i<2;i++)if(lut[i].assombrado){
  assombradoTimer[i]=480;assombradoTrocasHp[i]=0;}
 tempoRound=optTempo*60;vencedorRound=-1;
 if(vsPendente){vsPendente=0;fase=FASE_VS;faseTimer=110;} /* 0.6.0 */
 else{fase=FASE_INTRO;faseTimer=75;
  if(!prontoMudo)somTocar(SOM_PRONTO,-1);
  prontoMudo=0;}
 piuPatoCooldown[0]=720+rand()%720;piuPatoCooldown[1]=720+rand()%720;
 comboHits=comboTimer=0;hitstop=0;bufTimerF[0]=bufTimerF[1]=0;
 bufDownF[0]=bufDownF[1]=0;}
/* etapa final do Arcade (chefao no fim): 1 VS 1 e a luta
 * depois da escada; em time, a etapa depois das 3 comuns,
 * com o Assombrado como ultimo do time da CPU. */
static int arcadeEtapaFinal(void){
 return modo==MODO_ARCADE&&arcadeIdx>=arcadeTotal;}
static int ehChefaoAtual(void){ /* o lut[1] de agora e o chefao */
 if(!arcadeEtapaFinal())return 0;
 return ehTime()?timeIdxCpu>=tamTime-1:1;}
/* define o lutador do lado a partir do time; se for o
 * chefao final, aplica vida x1.6 (dano/IA leem chefaoAtivo) */
static void definirDoTime(int lado){
 int idx=lado==0?timeIdxJog:timeIdxCpu;
 if(idx<0)idx=0;if(idx>=tamTime)idx=tamTime-1;
 definirLutador(lado,lado==0?timeJog[idx]:timeCpu[idx],
  lado==0?skinTimeJog[idx]:skinTimeCpu[idx]);
 if(lado==1&&ehChefaoAtual()){
  chefaoAtivo=1;
  assombradoHpMax[1]=FICHAS[lut[1].quem].hpMax*8/5;}}
static void iniciarLuta(void){
 chefaoAtivo=0;
 if(ehTime()){definirDoTime(0);definirDoTime(1);}
 else if(modo==MODO_PVP){ /* host esquerda (P1), convidado direita (P2) */
  definirLutador(0,pvpQuem[0],pvpSkin[0]);
  definirLutador(1,pvpQuem[1],pvpSkin[1]);}
 else{
  definirLutador(0,selJogador,skinJogador);
  if(arcadeEtapaFinal()){
   /* chefao final: Assombrado forte (espelho se voce for ele) */
   chefaoAtivo=1;definirLutador(1,IDX_ASSOMBRADO,0);
   assombradoHpMax[1]=FICHAS[lut[1].quem].hpMax*8/5; /* vida x1.6 */}
  else definirLutador(1,modo==MODO_ARCADE?
   arcadeOrdem[arcadeIdx]:selCpu,skinCpu);}
 lut[0].vitorias=lut[1].vitorias=0;
 if(ehTime()){lut[0].energia=timeEnergia[0];
  lut[1].energia=timeEnergia[1];}
 else lut[0].energia=lut[1].energia=30;
 roundAtual=ehTime()?timeIdxJog+timeIdxCpu+1:1;pausado=0;
 cenarioAtual=optCenario==0?1+rand()%3:optCenario;
 prepararRound();tela=TELA_LUTA;}
/* time da CPU aleatorio de tamTime, sem repetir lutador;
 * semAssombrado reserva a sombra pro chefao do Arcade */
static void sortearTimeCpuEx(int semAssombrado){
 for(int i=0;i<tamTime;i++){int q,repete;
  do{q=rand()%(semAssombrado?N_LUTADORES:N_SELECAO);repete=0;
   for(int j=0;j<i;j++)if(timeCpu[j]==q)repete=1;}while(repete);
  timeCpu[i]=q;skinTimeCpu[i]=rand()%5;}}
static void sortearTimeCpu(void){sortearTimeCpuEx(0);}
/* time da etapa atual do Arcade em dupla/team: etapas
 * comuns so com os 6 estilos (espelho do seu time pode);
 * etapa final fecha com o Assombrado chefao. */
static void prepararEtapaArcade(void){
 if(!ehTime())return;
 if(arcadeIdx<arcadeTotal){sortearTimeCpuEx(1);return;}
 for(int i=0;i<tamTime-1;i++){int q,repete;
  do{q=rand()%N_LUTADORES;repete=0;
   for(int j=0;j<i;j++)if(timeCpu[j]==q)repete=1;}while(repete);
  timeCpu[i]=q;skinTimeCpu[i]=rand()%5;}
 timeCpu[tamTime-1]=IDX_ASSOMBRADO;skinTimeCpu[tamTime-1]=0;}
/* escada 1 VS 1: os outros estilos + chefao final (de
 * Assombrado sao os 6 estilos + espelho forte). Em dupla/
 * team: 3 etapas de times CPU + etapa final do chefao;
 * a 1a etapa ja e sorteada pra aparecer na selecao. */
static void prepararArcade(void){
 if(ehTime()){arcadeTotal=3;arcadeIdx=0;prepararEtapaArcade();return;}
 int k=0;
 for(int i=0;i<N_LUTADORES;i++)if(i!=selJogador)arcadeOrdem[k++]=i;
 arcadeTotal=k;arcadeIdx=0;}
static int jaNoTimeJog(int quem){
 for(int i=0;i<selTimeEtapa;i++)if(timeJog[i]==quem)return 1;return 0;}
/* selecao de time (Arcade/VS CPU): zera seus picks; no VS
 * CPU sorteia o time da CPU, no Arcade a etapa ja veio do
 * prepararArcade. No PvP quem zera e o pvpEntrarSelecao. */
static void prepararSelecaoTime(void){
 selTimeEtapa=0;
 if(modo==MODO_VERSUS)sortearTimeCpu();
 if(jaNoTimeJog(selJogador))selJogador=(selJogador+1)%N_SELECAO;}
static void iniciarPartidaTime(void){ /* nova / revanche / etapa */
 timeIdxJog=timeIdxCpu=0;vencedorTime=-1;
 timeHp[0]=timeHp[1]=-1;timeEnergia[0]=timeEnergia[1]=30;
 iniciarLuta();}
/* 0.6.0 ATTRACT: demonstracao CPU x CPU com a engine de
 * verdade (VS + luta), sem tocar na escolha do jogador
 * (guardada e restaurada) nem no placar. */
static void iniciarAttract(void){
 attractSelSalvo=selJogador;attractSkinSalvo=skinJogador;
 attractCpuSalvo=selCpu;modo=MODO_VERSUS;tamTime=1;
 selJogador=rand()%N_LUTADORES;
 do{selCpu=rand()%N_LUTADORES;}while(selCpu==selJogador);
 skinJogador=rand()%5;skinCpu=rand()%5;
 vsPendente=1;iniciarLuta();
 attractAtivo=1;attractTimer=1500;pausado=0;}
static void sairAttract(int destino){ /* 0 titulo 1 menu 2 placar */
 attractAtivo=0;pausado=0;tituloIdle=0;
 selJogador=attractSelSalvo;skinJogador=attractSkinSalvo;
 selCpu=attractCpuSalvo;modo=MODO_ARCADE;
 if(destino==1)tela=TELA_MENU;
 else if(destino==2){pontosAuto=1;pontosTimer=480;
  pontosNovoIdx=-1;tela=TELA_PONTOS;}
 else tela=TELA_TITULO;}
/* 0.3.14: musica do cenario na luta (e nas opcoes vindas da pausa),
 * tema de menu fora dela; Som/Musica das opcoes valem na hora. */
static void audioTick(void){
 audioAtualizar((tela==TELA_LUTA||optVeioDaPausa)?cenarioAtual:MUSICA_MENU,
                optSom,optMusica);}
/* 0.17.0: som/poeira do passo saem no CONTATO do ciclo
 * (avancarPasso), nao mais por timer -- somPassoSeCorrendo
 * aposentado, chamadas removidas. */
static int ocupado(const Lutador*l){return l->atkTimer>0||l->hitstun>0||
 l->blockstun>0||l->tauntTimer>0||l->puloTimer>0||l->pousoTimer>0||
 l->quedaTimer>0||l->quedaPendente;}
/* 0.4.1 PIU bobo: raramente, do nada, som de pato no idle da
 * luta, tipo espirro dele (mesmo sem ninguem conversando).
 * So quando livre/idle de verdade (chao, parado, sem golpe/
 * defesa/apanhando/taunt/pulo/queda), chance baixa apos um
 * cooldown longo, volume discreto (audio.c) e NENHUM efeito
 * mecanico: nao muda pose, timer, energia nem animacao.
 * passo = frames decorridos (1 na simulacao, ~2 por snapshot
 * do convidado PvP, que rola local sem mudar o protocolo). */
static void piuPatoIdle(int idx,int passo){
 Lutador*l=&lut[idx];
 if(l->quem!=3||fase!=FASE_LUTANDO||pausado)return;
 if(piuPatoCooldown[idx]>0){piuPatoCooldown[idx]-=passo;return;}
 if(l->hp<=0||l->y>0||l->andando||l->agachado||l->correndo||
    l->dashTimer>0||l->pose!=POSE_IDLE||ocupado(l)||
    l->blockstun>0||l->quedaTimer>0)return;
 if(rand()%240!=0)return; /* chance baixa: ~1 a cada 4s de idle */
 piuPatoCooldown[idx]=900+rand()%900; /* 15-30s ate o proximo */
 somTocarPos(SOM_PIU_PATO,3,(l->x-200)/200.0f);}
/* 0.3.10 cancelamento estilo KOF: soco/chute que ACERTOU
 * (defesa nao cancela) pode emendar outro golpe da janela do
 * primeiro frame ativo ate 3 frames da recovery. Buffer de 8
 * frames faz o comando sair sozinho nessa janela. */
static int podeCancelar(const Lutador*l){
 if(l->atkTimer<=0||!l->atkConectou)return 0;
 if(l->atkMov!=MOV_SOCO&&l->atkMov!=MOV_CHUTE)return 0;
 int dec=l->atkTotal-l->atkTimer;
 return dec>=l->atkStartup&&
  dec<=l->atkStartup+l->atkActive+3&&
  l->hitstun==0&&l->blockstun==0&&l->tauntTimer==0;}
static void iniciarGolpe(Lutador*l,int mov,int pose){
 const FrameData*fd=&FRAMES[l->quem][mov];
 l->atkMov=mov;l->atkStartup=fd->startup;l->atkActive=fd->active;
 l->atkRecovery=fd->recovery;l->atkHitstun=fd->hitstun;
 l->atkBlockstun=fd->blockstun;l->atkPush=fd->pushback;
 l->atkTotal=fd->startup+fd->active+fd->recovery;
 l->atkTimer=l->atkTotal;l->atkTocou=l->atkConectou=0;
 l->atkForte=l->atkPendente=0;l->skidTimer=0;l->dashTimer=0;
 l->velMov=0; /* golpe trava o embalo (slide e do recuoVel) */
 l->pose=pose;l->poseTimer=l->atkTotal;
 /* golpe saindo da corrida desliza um pouco pra frente */
 if(l->correndo&&l->y==0&&(mov==MOV_SOCO||mov==MOV_CHUTE||
    mov==MOV_FRENTE))l->recuoVel+=l->virado*1.15f;}

/* 0.3.17 ASSOMBRADO: o ESPECIAL (X, baixo+X, cima+X e
 * frente/tras+X) ALTERNA a silhueta pro proximo lutador da
 * lista, em ordem, e ja sai com o poder dele - mesmos
 * poderes/comandos/tempos do personagem da silhueta. */
static void alternarAssombrado(int idx){
 Lutador*l=&lut[idx];if(!l->assombrado)return;
 l->quem=(l->quem+1)%N_LUTADORES;l->skin=rand()%5;
 assombradoTimer[idx]=480;assombradoAviso[idx]=170;
 soltarFaiscas(l->x,CHAO_Y-70,SOMBRA_SKINS[l->skinSombra].brilho);
 soltarFaiscas(l->x,CHAO_Y-110,SOMBRA_SKINS[l->skinSombra].olho);}
static void atacar(Lutador*l,int tipo,int forte){
 if((ocupado(l)&&!podeCancelar(l))||fase!=FASE_LUTANDO)return;
 if(tipo==POSE_ESPECIAL)alternarAssombrado(l==&lut[0]?0:1);
 int mov=tipo==POSE_SOCO?MOV_SOCO:tipo==POSE_CHUTE?MOV_CHUTE:
  MOV_ESPECIAL;
 l->dirTipo=0;l->atkTipo=tipo;
 /* 0.21.0 mixup: agachado+A/B = baixo, chute em pe = alto,
  * soco/especial em pe = medio (projetil idem) */
 l->atkAltura=(tipo==POSE_ESPECIAL)?0:
  l->agachado?1:(tipo==POSE_CHUTE?2:0);
 iniciarGolpe(l,mov,tipo);l->atkForte=forte;
 if(tipo==POSE_SOCO)somTocar(SOM_SOCO,l->quem);
 else if(tipo==POSE_CHUTE)somTocar(SOM_CHUTE,l->quem);
 else if(l->quem==5)somTocar(SOM_ESPECIAL,l->quem); /* Dash Punch */
 if(tipo==POSE_ESPECIAL&&l->quem==5){ /* ALEX Dash Punch: avanca
   sem projetil; forte (baixo+X) mais rapido e mais dano */
  l->dirTipo=3;l->dirTotal=l->atkTotal;
  l->dirMov=l->atkStartup+l->atkActive;
  l->dirVel=l->virado*(forte?7.2f:6.2f);
  l->dirDano=(int)(FICHAS[5].dEsp*(forte?1.6f:1));
  l->dirAlcance=60;l->dirEmpurrao=forte?16:12;
  if(forte){l->atkHitstun+=3;l->atkBlockstun+=2;}}
 else if(tipo==POSE_ESPECIAL)
  l->atkPendente=1; /* projetil so sai no fim do startup */}
/* dispara o projetil do especial (frame ativo da tabela);
 * apanhar no startup cancela e ele nunca sai, igual KOF */
static void dispararProjetil(int idx){
 Lutador*l=&lut[idx];int forte=l->atkForte;
 if(proj[idx].ativo)return;
 proj[idx].ativo=1;proj[idx].dono=idx;
 proj[idx].x=l->x+l->virado*26;proj[idx].y=52+l->y;
 proj[idx].vx=l->virado*FICHAS[l->quem].velProj*(forte?1.35f:1);
 proj[idx].dano=(int)(FICHAS[l->quem].dEsp*(forte?1.6f:1))+
  (l->overclockTimer>0?3:0);
 proj[idx].hitstun=l->atkHitstun+(forte?3:0);
 proj[idx].blockstun=l->atkBlockstun+(forte?2:0);
 proj[idx].empurrao=l->atkPush+(forte?4:0);
 somTocarPos(SOM_ESPECIAL,l->quem,(l->x-200)/200.0f);}
/* tipo: 0 soco, 1 chute, 2 poder/especial, 3 unico/pesado.
 * hitstun/blockstun vem da tabela FRAMES do golpe. Retorna 0
 * sem efeito (invuln/derrubado), 1 defesa, 2 acertou, 3
 * derrubou, 4 escudo segurou. Dano/vida iguais aos de antes. */
static int receberGolpe(int idx,int dano,float emp,int tipo,
 int hitstun,int blockstun,float contatoX,float contatoY,
 int altura){ /* 0.21.0 0 medio 1 baixo 2 alto (projetil=0) */
 Lutador*l=&lut[idx],*o=&lut[1-idx];int def=0;
 if(l->invuln>0||l->quedaTimer>0||l->quedaPendente)return 0;
 if(idx==0&&chefaoAtivo&&dano>0)dano=(dano*5+3)/4; /* chefao: +25% */
 float dir=o->x<l->x?1:-1;
 /* contato EXATO hitbox x hurtbox (quem chama calcula o centro
  * da sobreposicao); sem caixa (lag/agarrao): borda da hurtbox
  * virada pro atacante, altura do peito */
 float ix=contatoX,iy=contatoY;
 if(ix<-900){Caixa hb=hurtboxAtual(idx);
  ix=l->x+(dir>0?(l->virado>0?hb.x0:-hb.x1)
                 :(l->virado>0?hb.x1:-hb.x0));
  iy=CHAO_Y-l->y-(hb.y0+hb.y1)/2.0f;}
 ultimoContatoX=ix;ultimoContatoY=iy;
 ultimoContatoDir=dir>0?1:-1;
 float forcaImp=0.72f+dano/17.0f;if(forcaImp>1.55f)forcaImp=1.55f;
 l->flashFrame=frame; /* 0.19.0 flash de 1 frame no defensor */
 if(l->escudoTimer>0){ /* escudo cibernetico: segura tudo, so empurra */
  l->blockstun=blockstun>5?blockstun-3:3;
  l->recuoVel=dir*emp*0.10f;l->reacaoTipo=3;
  soltarImpacto(ix,iy,dir,3,COL_GOLD,0.62f);somTocarPos(SOM_DEFESA,l->quem,(l->x-200)/200.0f);
  l->energia+=4;if(l->energia>100)l->energia=100;return 4;}
 int emCombo=l->hitstun>0||l->y>0; /* ja estava preso/no ar */
 /* 0.21.0 defesa de verdade: nao defende provocando nem no
  * pouso; baixo so defende baixo+tras, alto so em pe */
 if(l->y==0&&l->atkTimer==0&&l->hitstun==0&&l->puloTimer==0&&
    l->tauntTimer==0&&l->pousoTimer==0){
  if((idx==0&&!attractAtivo)||modo==MODO_PVP){u32 h=entradaHeld[idx];
   int tras=(l->virado>0?(h&KEY_LEFT):(h&KEY_RIGHT))!=0;
   int baixoDef=(h&KEY_DOWN)!=0;
   def=tras&&(altura==0||(altura==1)==baixoDef);}
  else def=l->iaAcao==2&&modo!=MODO_TREINO&&
   (altura==0||(altura==1)==l->iaDefBaixo);}
 l->reacaoTipo=tipo;
 if(def){if(idx==1)somarPontos(dano*2); /* 0.6.0 chip/defesa */
  l->hp-=dano>4?1:0;l->blockstun=blockstun;
  l->recuoVel=dir*emp*0.14f; /* recuo suave da defesa */
  if(hitstop<2)hitstop=2;impactoFlash=16;
  soltarImpacto(ix,iy,dir,3,COL_VIOLET,0.62f);somTocarPos(SOM_DEFESA,l->quem,(l->x-200)/200.0f);
  soltarPoeira(l->x,dir,3,0.7f);}
 else{/* 0.21.0 dano decrescente no combo: 100/90/80...50% */
  if(emCombo&&comboDono==1-idx&&comboHits>=1){
   int pct=100-comboHits*10;if(pct<50)pct=50;
   dano=dano*pct/100;if(dano<1)dano=1;}
  l->hp-=dano;l->hitstun=hitstun;
  l->atkTimer=l->tauntTimer=l->puloTimer=0;l->atkPendente=0;
  l->vx*=0.35f;
  l->pose=POSE_HIT;l->poseTimer=l->hitstun;
  /* 0.19.0 hitstop proporcional ao tipo E ao dano */
  {int hs=(tipo==0?3:tipo==1?4:tipo==2?5:7)+dano/(tipo>=2?4:6);
   if(hs>10)hs=10;if(hs>hitstop)hitstop=hs;}
  /* shake/flash proporcionais ao dano */
  shake=(tipo==0?1.5f:tipo==1?2.4f:tipo==2?3.2f:4.0f)+dano*0.16f;
  impactoFlash=26+dano*2;if(impactoFlash>64)impactoFlash=64;
  soltarImpacto(ix,iy,dir,tipo==3?4:tipo, /* pesado != defesa */
   tipo==2?FICHAS[o->quem].corProj:COL_GOLD,forcaImp);
  somTocarPos(tipo>=2||dano>=13?SOM_ACERTO_FORTE:SOM_ACERTO,o->quem,(l->x-200)/200.0f);
  /* golpe pesado, poder forte ou acerto no ar derruba (cai,
   * fica no chao e levanta); o resto e recuo suave com easing */
  /* 0.19.0 hit no chao: pes no chao; so lanca pesado/KO
   * (dano>=15 ou tipo pesado) ou acerto no ar */
  int derruba=(dano>=15||tipo==3||
   (altura==1&&o->atkTipo==POSE_CHUTE&&l->y==0)|| /* varrida */
   (l->y>6&&(dano>=8||l->juggle>=2)));
  if(!derruba&&l->y==0){l->vy=0;l->velMov=0;}
  if(derruba){l->quedaPendente=1;l->vy=tipo==2?6.4f:5.2f;
   l->vx=dir*(tipo==2?3.4f:2.6f);l->recuoVel=0;l->correndo=0;}
  else{l->recuoVel=dir*emp*(tipo==0?0.20f:tipo==1?0.23f:0.26f);
   /* juggle leve: acerto fraco no ar levanta um pouco e
    * mantem o combo; pesado derruba (acima) */
   if(l->y>0){l->juggle++;if(l->vy<4.2f)l->vy=4.2f;}}
  /* combo so conta acerto de verdade, e so emenda se ele ja
   * estava em hitstun/no ar (defesa e golpe solto nao contam) */
  /* 0.21.0 combo dos dois lados (CPU tambem, HUD idem) */
  comboHits=(emCombo&&comboDono==1-idx)?comboHits+1:1;
  comboTimer=hitstun+12;comboDono=1-idx;
  if(idx==1)somarPontos(dano*10+comboHits*25);} /* 0.6.0 pontos */
 /* pushback no canto: sem espaco pra recuar, quem bateu e
  * empurrado pra tras (senao o combo no canto nao acabava) */
 if(o->y==0&&((dir>0&&l->x>TOP_W-46)||(dir<0&&l->x<46)))
  o->recuoVel-=dir*emp*0.10f;
 l->energia+=6;if(l->energia>100)l->energia=100;
 if(l->hp<0)l->hp=0;
 return def?1:(l->quedaPendente?3:2);}
/* golpe unico (cima+X): energia sai na ativacao e o efeito so
 * acontece no fim do startup (tabela FRAMES); apanhar antes
 * cancela o efeito. Batuta tenta o agarrao nos frames ativos. */
static void golpeUnico(int idx){
 Lutador*l=&lut[idx];
 if((ocupado(l)&&!podeCancelar(l))||fase!=FASE_LUTANDO)return;
 alternarAssombrado(idx);
 l->dirTipo=0;l->atkTipo=POSE_ESPECIAL;l->atkAltura=0;
 iniciarGolpe(l,MOV_UNICO,POSE_ESPECIAL);somTocar(SOM_UNICO,l->quem);
 if(l->quem==0&&l->energia>=20){l->energia-=20;l->atkForte=1;}
 else if(l->quem==2&&l->energia>=25){l->energia-=25;l->atkForte=1;}
 else if(l->quem==4&&l->energia>=25){l->energia-=25;l->atkForte=1;}
 if(l->quem==5){ /* ALEX cabecada/upper: avanca de cabeca, 15 */
  l->dirTipo=3;l->dirTotal=l->atkTotal;
  l->dirMov=l->atkStartup+l->atkActive;
  l->dirVel=l->virado*5.4f;
  l->dirDano=15;l->dirAlcance=56;l->dirEmpurrao=16;
  if(l->y==0){l->vy=5.0f;l->vx=0;}} /* sobe um pouco no upper */
 else l->atkPendente=1;}
static void executarUnico(int idx){
 Lutador*l=&lut[idx],*o=&lut[1-idx];
 if((l->quem==0||l->quem==2||l->quem==4)&&!l->atkForte){
  l->atkPendente=0;return;} /* sem energia: so a animacao */
 if(l->quem==0){ /* teleporte (energia ja saiu na ativacao) */
  l->x=o->x+(o->virado>0?-44:44);soltarFaiscas(l->x,CHAO_Y-70,COL_PURPLE);
  l->atkPendente=0;}
 else if(l->quem==1){ /* agarrao/ombrada nos frames ativos */
  int res=0; /* 0.9.0 agarrao: hitbox x hurtbox (58/48 de antes) */
  {Caixa g={6,50,20,100};float ax0,ax1,ay0,ay1,bx0,bx1,by0,by1;
   caixaMundo(idx,g,&ax0,&ax1,&ay0,&ay1);
   caixaMundo(1-idx,hurtboxAtual(1-idx),&bx0,&bx1,&by0,&by1);
   if(caixasSobrepoem(ax0,ax1,ay0,ay1,bx0,bx1,by0,by1))
    res=receberGolpe(1-idx,16,18,3,l->atkHitstun,l->atkBlockstun,-999,-999,0);}
  if(!res&&l->atkTotal-l->atkTimer==l->atkStartup){
   l->x+=l->virado*46; /* ombrada avanca uma vez */
   Caixa g={6,44,20,100};float ax0,ax1,ay0,ay1,bx0,bx1,by0,by1;
   caixaMundo(idx,g,&ax0,&ax1,&ay0,&ay1);
   caixaMundo(1-idx,hurtboxAtual(1-idx),&bx0,&bx1,&by0,&by1);
   if(caixasSobrepoem(ax0,ax1,ay0,ay1,bx0,bx1,by0,by1))
    res=receberGolpe(1-idx,13,14,3,l->atkHitstun,l->atkBlockstun,-999,-999,0);}
  if(res>=1){l->atkTocou=1;l->atkPendente=0;
   if(res>=2)l->atkConectou=1;}}
 else if(l->quem==2){ /* lag: so pega se acertar de verdade */
  int res=receberGolpe(1-idx,4,4,2,l->atkHitstun,l->atkBlockstun,-999,-999,0);
  if(res>=2)o->lagTimer=156;
  l->atkPendente=0;}
 else if(l->quem==3){ /* rima no beat: +energia/vida */
  l->energia+=26;if(l->energia>100)l->energia=100;
  l->hp+=4;if(l->hp>hpMaxLut(idx))l->hp=hpMaxLut(idx);
  l->pose=POSE_TAUNT;l->atkPendente=0;} /* rima no beat */
 else if(l->quem==4){l->escudoTimer=180;l->overclockTimer=240;
  soltarFaiscas(l->x,CHAO_Y-80,COL_GOLD);l->atkPendente=0;}}
/* Frente+X (dir=1) e tras+X (dir=2), igual ao Mobile: 20 de energia
 * cada, sem energia nao executa (nem cai pro X normal). Frente e a
 * direcao do oponente (virado), tras e a oposta. O avanco/recuo
 * anda nos primeiros dirMov frames; o acerto (dano/alcance/
 * empurrao) e conferido no atualizarLutador. */
static void golpeDirecional(int idx,int dir){
 Lutador*l=&lut[idx];
 if((ocupado(l)&&!podeCancelar(l))||fase!=FASE_LUTANDO||l->y>0)return;
 if(l->energia<20){somTocar(SOM_MENU_ERRO,-1);return;}
 alternarAssombrado(idx);
 l->energia-=20;
 l->dirTipo=dir;l->atkTipo=POSE_ESPECIAL;l->atkAltura=0;
 iniciarGolpe(l,dir==1?MOV_FRENTE:MOV_TRAS,POSE_ESPECIAL);
 l->dashTimer=l->correndo=l->segFrente=0;
 if(dir==1){ /* frente+X: avanco com dano */
  if(l->quem==0){ /* Garra das Trevas: 11 */
   l->pose=POSE_SOCO;l->dirTotal=l->atkTotal;l->dirMov=9;l->dirVel=l->virado*5.0f;
   l->dirDano=11;l->dirAlcance=60;l->dirEmpurrao=9;}
  else if(l->quem==1){ /* Cabecada Punk: 14, avanco curto, empurrao grande */
   l->pose=POSE_ESPECIAL;l->dirTotal=l->atkTotal;l->dirMov=8;l->dirVel=l->virado*4.0f;
   l->dirDano=14;l->dirAlcance=56;l->dirEmpurrao=20;}
  else if(l->quem==2){ /* Teclado Voador: 10 + lag 72 se acertar */
   l->pose=POSE_ESPECIAL;l->dirTotal=l->atkTotal;l->dirMov=10;l->dirVel=l->virado*4.7f;
   l->dirDano=10;l->dirAlcance=58;l->dirEmpurrao=8;}
  else if(l->quem==3){ /* Pandeiro no Beat: 8, avanco rapido */
   l->pose=POSE_SOCO;l->dirTotal=l->atkTotal;l->dirMov=8;l->dirVel=l->virado*6.5f;
   l->dirDano=8;l->dirAlcance=56;l->dirEmpurrao=7;}
  else if(l->quem==4){ /* MUSHI Punho Voltaico: 13 */
   l->pose=POSE_SOCO;l->dirTotal=l->atkTotal;l->dirMov=9;l->dirVel=l->virado*5.0f;
   l->dirDano=13;l->dirAlcance=58;l->dirEmpurrao=11;}
  else{ /* ALEX Soco Avancando: 12, rapido */
   l->pose=POSE_SOCO;l->dirTotal=l->atkTotal;l->dirMov=8;l->dirVel=l->virado*6.2f;
   l->dirDano=12;l->dirAlcance=60;l->dirEmpurrao=9;}}
 else{ /* tras+X: recuo com efeito */
  if(l->quem==0){ /* Passo Sombrio: recuo invulneravel ~14, sem dano */
   l->pose=POSE_ESPECIAL;l->dirTotal=l->atkTotal;l->dirMov=9;l->dirVel=-l->virado*5.3f;
   l->dirDano=0;l->dirAlcance=0;l->dirEmpurrao=0;l->invuln=14;
   soltarFaiscas(l->x,CHAO_Y-70,COL_PURPLE);}
  else if(l->quem==1){ /* Rugido Gutural: recuo + empurra/6 se perto */
   l->pose=POSE_TAUNT;l->dirTotal=l->atkTotal;l->dirMov=7;l->dirVel=-l->virado*3.4f;
   l->dirDano=6;l->dirAlcance=66;l->dirEmpurrao=16;}
  else if(l->quem==2){ /* Backup: recuo +18 de energia */
   l->pose=POSE_ESPECIAL;l->dirTotal=l->atkTotal;l->dirMov=8;l->dirVel=-l->virado*4.3f;
   l->dirDano=0;l->dirAlcance=0;l->dirEmpurrao=0;
   l->energia+=18;if(l->energia>100)l->energia=100;
   soltarFaiscas(l->x,CHAO_Y-70,COL_GREEN);}
  else if(l->quem==3){ /* Trompete no Beat: recua + empurra/5 se perto */
   l->pose=POSE_ESPECIAL;l->dirTotal=l->atkTotal;l->dirMov=8;l->dirVel=-l->virado*4.7f;
   l->dirDano=5;l->dirAlcance=64;l->dirEmpurrao=14;}
  else if(l->quem==4){ /* MUSHI Campo Magnetico: recuo + escudo 72 */
   l->pose=POSE_ESPECIAL;l->dirTotal=l->atkTotal;l->dirMov=7;l->dirVel=-l->virado*3.7f;
   l->dirDano=0;l->dirAlcance=66;l->dirEmpurrao=14;
   l->escudoTimer=72;soltarFaiscas(l->x,CHAO_Y-80,COL_GOLD);}
  else{ /* ALEX Guarda Recuada: recua com guarda (escudo 45) */
   l->pose=POSE_AGACHAR;l->dirTotal=l->atkTotal;l->dirMov=7;l->dirVel=-l->virado*4.6f;
   l->dirDano=0;l->dirAlcance=0;l->dirEmpurrao=0;
   l->escudoTimer=45;soltarFaiscas(l->x,CHAO_Y-80,COL_ORANGE);}}
 l->poseTimer=l->atkTotal;
 somTocar(dir==1?SOM_DIRECIONAL_FRENTE:SOM_DIRECIONAL_TRAS,l->quem);}
static void atualizarLutador(int idx,u32 down,u32 held){
 Lutador*l=&lut[idx],*o=&lut[1-idx];const Ficha*f=&FICHAS[l->quem];
 /* humano: P1 sempre; no PvP o host tambem aplica os inputs
  * remotos no lut[1] com o mesmo dash/corrida/pulo/buffer */
 int humano=(idx==0&&!attractAtivo)||modo==MODO_PVP; /* 0.6.0 attract */
 l->andando=l->agachado=0;l->movDir=0;
 /* recuo suave (pushback com easing) no chao */
 if(l->recuoVel!=0&&l->y==0){l->x+=l->recuoVel;l->recuoVel*=0.78f;
  if(fabsf(l->recuoVel)<0.05f)l->recuoVel=0;}
 if(l->y==0)l->juggle=0;
 if(l->pousoTimer>0)l->pousoTimer--;
 if(l->skidTimer>0)l->skidTimer--;
 if(l->quedaTimer>0&&--l->quedaTimer==0&&l->invuln<8)l->invuln=8;
 /* 0.3.10 buffer de 8 frames: apertar A/B/X/Y ou cima durante
  * golpe, hitstun, pouso ou derrapada guarda o comando e ele
  * executa assim que liberar (ou na janela de cancelamento) */
 if(humano&&fase==FASE_LUTANDO){
  if(down&(KEY_A|KEY_B|KEY_X|KEY_Y|KEY_UP)){
   bufDownF[idx]=down;bufHeldF[idx]=held;bufTimerF[idx]=8; /* 0.16.0 buffer unico 8f = Mobile */}
  else if(bufTimerF[idx]>0)bufTimerF[idx]--;}
 if(fase==FASE_LUTANDO&&(!ocupado(l)||(podeCancelar(l)&&
    (!humano||bufTimerF[idx]>0||(down&(KEY_A|KEY_B|KEY_X)))))){
  int esq=0,dir=0,cima=0,baixo=0,soco=0,chute=0,esp=0,taunt=0,unico=0;
  int dirFrente=0,dirTras=0; /* CPU: golpe direcional as vezes */
  if(humano){u32 bd=down,bh=held;
   if(!(down&(KEY_A|KEY_B|KEY_X|KEY_Y|KEY_UP))&&bufTimerF[idx]>0&&bufDownF[idx]){
    bd=bufDownF[idx];bh=held|bufHeldF[idx];
    bufTimerF[idx]=0;bufDownF[idx]=0;} /* usa o buffer */
   esq=held&KEY_LEFT;dir=held&KEY_RIGHT;cima=bd&KEY_UP;
   baixo=bh&KEY_DOWN;soco=bd&KEY_A;chute=bd&KEY_B;
   esp=bd&KEY_X;taunt=bd&KEY_Y;unico=(bh&KEY_UP)&&(bd&KEY_X);
   if(soco||chute||esp||taunt||cima)bufDownF[idx]=0;}
  else if(modo!=MODO_TREINO){float dist=fabsf(o->x-l->x);
   /* 0.3.8 CPU tatica: reage a ameaca conforme a dificuldade
    * (facil reage pouco e devagar, dificil le o jogo). A chance
    * so e sorteada com iaReacao zerado; errar poe espera curta
    * (nao e reacao perfeita de frame), acertar poe espera longa. */
   static const int chAA[3]={15,45,75},chDef[3]={20,50,80},
    chPune[3]={25,55,85},chProj[3]={15,45,70};
   int dif=chefaoAtivo?2:optDificuldade,reagiu=0; /* chefao: dificil */
   if(l->y==0&&l->iaReacao==0&&!podeCancelar(l)){
    int ameaca=0,chance=0,acao=0; /* 1 anti-aereo 2 defende 3 pune 4 projetil */
    if(o->y>22&&(l->x-o->x)*o->vx>0&&dist<105){ameaca=1;chance=chAA[dif];
     acao=dist<42?2:1;} /* pulo vindo: anti-aereo, perto demais defende */
    else if(proj[1-idx].ativo&&(l->x-proj[1-idx].x)*proj[1-idx].vx>0&&
            fabsf(proj[1-idx].x-l->x)<95){ameaca=1;chance=chProj[dif];acao=4;}
    else if(o->atkTimer>0&&dist<78&&(o->y==0||dist<55)){
     ameaca=1;
     if(dist<60&&!o->atkConectou&&o->atkTotal-o->atkTimer>=
        o->atkStartup+o->atkActive){chance=chPune[dif];acao=3;}
     else{chance=chDef[dif];acao=2;}} /* ataque perto: defende/dash tras */
    else if(o->tauntTimer>0&&dist<72){ameaca=1;chance=chPune[dif];acao=3;}
    else if(o->dashTimer>0&&dist<85){ameaca=1;chance=chDef[dif];acao=2;}
    if(ameaca){if(rand()%100<chance){reagiu=1;
       l->iaReacao=dif==0?70:dif==1?55:42;
       if(acao==1){if(dist>48)chute=1;else soco=1;l->iaAcao=0;}
       else if(acao==3){if(dist<50)soco=1;else chute=1;l->iaAcao=0;}
       else if(acao==4&&rand()%100<(dif==0?25:50)){
        /* pula por cima do projetil: alto e longo */
        l->iaAcao=1;cima=1;l->iaPuloSegura=99;l->correndo=1;}
       else if(rand()%100<(dif==2?45:dif==1?30:15)){
        /* dash pra tras invulneravel, igual ao jogador */
        l->dashTimer=MECANICAS[l->quem].dashTras;
        l->dashDir=o->x>l->x?-1:1;
        l->invuln=MECANICAS[l->quem].invulnTras;
        l->correndo=0;l->iaAcao=0;somTocar(SOM_DASH,l->quem);}
       else{l->iaAcao=2;l->iaDefBaixo=(o->atkAltura==1);
        if(l->iaTimer<12)l->iaTimer=12;}}
      else l->iaReacao=dif==0?16:dif==1?12:8;}}
   if(!reagiu&&--l->iaTimer<=0){l->iaTimer=(8+rand()%12)/(dif+1)+4; /* 0.3.6 CPU rapida */
    int r=rand()%100;
    if(dist>120)l->iaAcao=r<90?1:0;
    else if(dist>52)l->iaAcao=r<78?1:(r<88?2:0);
    else l->iaAcao=r<70?3:(r<84?2:1);
    if(l->iaAcao==2)l->iaDefBaixo=0; /* recuando: guarda em pe */
    /* aproximacao tatica: de longe corre e as vezes entra de
     * pulo baixo (hop) ou pulo alto por cima de projetil/zone */
    if(dist>105&&dist<215&&r<(dif==0?10:dif==1?22:32)){
     l->iaAcao=1;cima=1;l->iaPuloSegura=2;l->correndo=1;}
    else if(dist>=215&&r<(dif==0?6:14)){
     l->iaAcao=1;cima=1;l->iaPuloSegura=99;l->correndo=1;}
    /* Alex CPU: Dash Punch de longe pra encurtar (sem projetil) */
    if(!cima&&dist>90&&dist<240&&r<(l->quem==5?42:32)){
     /* 0.21.0 CPU usa o forte (50) as vezes, igual ao jogador */
     int forteCpu=l->energia>=50&&rand()%100<35;
     if(forteCpu)l->energia-=50;
     atacar(l,POSE_ESPECIAL,forteCpu);}
    /* 0.21.0 unico de TODOS na situacao certa (era so Alex/Mushi) */
    if(l->quem==5&&dist>40&&dist<110&&r>=84&&r<92)golpeUnico(idx);
    if(l->quem==4&&l->energia>=25&&l->overclockTimer==0&&r>=70&&r<82)
     golpeUnico(idx);
    if(l->quem==1&&dist<54&&r>=70&&r<80)golpeUnico(idx); /* agarrao */
    if(l->quem==0&&l->energia>=20&&dist>150&&r>=70&&r<77)
     golpeUnico(idx); /* teleporte pra tras do rival */
    if(l->quem==2&&l->energia>=25&&dist<125&&r>=70&&r<78)
     golpeUnico(idx); /* lag */
    if(l->quem==3&&l->hp*2<hpMaxLut(idx)&&r>=70&&r<80)
     golpeUnico(idx); /* rima: recupera */
    /* 0.21.0 provocacao rara de longe (personalidade, +energia) */
    if(!cima&&dist>200&&l->atkTimer==0&&l->energia<70&&
     rand()%100<1+dif){
     l->dashTimer=l->correndo=0;l->tauntTimer=28;l->pose=POSE_TAUNT;
     somTocar(SOM_TAUNT,l->quem);l->poseTimer=28;
     l->energia+=12;if(l->energia>100)l->energia=100;}
    /* direcional da CPU: frente+X de media distancia, tras+X de perto */
    if(l->energia>=20&&dist>52&&dist<150&&r>=80&&r<90)dirFrente=1;
    if(l->energia>=20&&dist<70&&r>=90&&r<96)dirTras=1;
    if(r>=96&&!dirTras&&!cima){cima=1; /* pulo surpresa baixo ou alto */
     l->iaPuloSegura=rand()%2?2:99;}}
   if(l->iaAcao==1){if(o->x>l->x)dir=1;else esq=1;}
   /* CPU corre atras (KOF); facil so de bem longe, e pousando de
    * pulo avancando retoma a corrida ate chegar perto */
   if(l->y==0){int corria=l->correndo;
    l->correndo=(l->iaAcao==1&&
     (dist>(dif==0?130:dif==1?85:70)||(l->correndo&&dist>42)));
    if(corria&&!l->correndo&&l->atkTimer==0)
     l->skidTimer=MECANICAS[l->quem].skid;}
   if(l->iaAcao==2){if(o->x>l->x)esq=1;else dir=1;}
   if(l->iaAcao==3&&dist<58){
    /* 0.21.0 CPU mistura baixo (soco/varrida) com medio/alto */
    if(rand()%100<32){l->agachado=1;if(rand()%2)soco=1;else chute=1;}
    else if(rand()%2)soco=1;else chute=1;
    l->iaAcao=0;}
   /* CPU emenda combo no cancelamento (0.3.6, por dificuldade) */
   if(podeCancelar(l)&&dist<60&&rand()%100<(dif==0?30:dif==1?60:85)){
    if(rand()%100<35){chute=1;soco=0;}else{soco=1;chute=0;}}}
  float vel=f->vel*(l->lagTimer>0?0.4f:1)*(l->overclockTimer>0?1.35f:1);
  int cancelando=l->atkTimer>0; /* so entrou pra emendar golpe */
  /* 0.19.0 facing lock: nao vira durante golpe (nem na
   * janela de cancelamento), hitstun, blockstun ou queda */
  if(l->y==0&&l->atkTimer==0&&l->hitstun==0&&l->blockstun==0&&
     l->quedaTimer==0&&!l->quedaPendente)
   l->virado=o->x>=l->x?1:-1;
  if(baixo&&l->y==0)l->agachado=1;
  /* KOF: toque duplo frente+segurar=corrida, tras tras=dash tras,
   * segurar frente longe tambem corre (igual ao Mobile 0.9.15) */
  if(humano&&l->y==0&&!l->agachado&&!cancelando){
   int tocou=(down&KEY_RIGHT)?1:(down&KEY_LEFT)?-1:0;
   if(tocou){if(tocou==ultimoToqueDirF[idx]&&frame-ultimoToqueFrameF[idx]<=19){
      if(tocou==l->virado){l->dashTimer=MECANICAS[l->quem].dashFrente;
       l->dashDir=tocou;l->correndo=1;l->skidTimer=0;}
      else{l->dashTimer=MECANICAS[l->quem].dashTras;l->dashDir=tocou;
       l->invuln=MECANICAS[l->quem].invulnTras;l->correndo=0;
       l->skidTimer=0;}
      somTocar(SOM_DASH,l->quem);ultimoToqueDirF[idx]=0;}
     else{ultimoToqueDirF[idx]=tocou;ultimoToqueFrameF[idx]=frame;}}
   int frente=l->virado>0?dir:esq;
   if(frente&&fabsf(o->x-l->x)>90){if(++l->segFrente>18)l->correndo=1;}
   else l->segFrente=0;
   /* soltou a frente correndo: derrapada (skid) por personagem;
    * golpe, pulo e dash cancelam a derrapada */
   if(!frente&&l->correndo&&l->dashTimer==0){
    l->skidTimer=MECANICAS[l->quem].skid;
    soltarPoeira(l->x+l->virado*10,l->virado,4,
                 ANIMS[l->quem].poeiraEsc);}
   if(!frente)l->correndo=0;}
  /* 0.3.8: andar/corrida/dash so no chao; no ar vale o vx do
   * impulso (sem controle aereo, igual KOF/SF) */
  if(!cancelando&&l->y==0&&l->dashTimer>0){
   float dxDash=l->dashDir*vel*2.7f;l->x+=dxDash;l->andando=1;
   l->movDir=l->dashDir;avancarPasso(idx,dxDash,1,0);
   l->dashTimer--;
   if(frame%2==0)soltarPoeira(l->x-l->dashDir*10,-l->dashDir,2,ANIMS[l->quem].poeiraEsc);}
  else if(!cancelando&&l->y==0&&l->skidTimer>0&&
          fabsf(l->velMov)>0.25f){
   /* 0.19.0 derrapada desliza com atrito (nao para seco) */
   l->x+=l->velMov;l->velMov*=0.80f;l->andando=1;
   l->movDir=l->velMov>0?1:-1;
   avancarPasso(idx,l->velMov,1,0);
   soltarPoeira(l->x+l->movDir*10,l->movDir,2,
                ANIMS[l->quem].poeiraEsc);}
  else if(!cancelando&&l->y==0&&!l->agachado&&!unico&&l->skidTimer==0){
   float v=l->correndo?vel*2.0f:vel;
   float alvo=0;
   if(esq)alvo-=v;
   if(dir)alvo+=v;
   if(esq&&dir)alvo=0;
   /* recuar e mais lento que avancar (KOF) */
   if(alvo!=0&&(alvo>0?1:-1)!=l->virado)alvo*=0.85f;
   /* 0.19.0 aceleracao: andar responde rapido, corrida
    * embala em ~7 frames; trocar de lado freia mais forte */
   float taxa=l->correndo?0.55f+vel*0.07f:1.5f;
   if(alvo!=0&&l->velMov!=0&&(alvo>0)!=(l->velMov>0))taxa*=1.9f;
   if(alvo==0)taxa=2.2f; /* soltar: freia firme, sem deslize */
   if(l->velMov<alvo){l->velMov+=taxa;if(l->velMov>alvo)l->velMov=alvo;}
   else if(l->velMov>alvo){l->velMov-=taxa;if(l->velMov<alvo)l->velMov=alvo;}
   float dxPasso=l->velMov;
   if(alvo!=0||fabsf(dxPasso)>0.3f){l->andando=1;
    l->movDir=dxPasso>0.1f?1:dxPasso<-0.1f?-1:(alvo>0?1:-1);}
   l->x+=dxPasso;
   /* fase pela distancia; som/poeira so no contato do ciclo */
   avancarPasso(idx,dxPasso,l->correndo&&l->movDir==l->virado,
    l->correndo&&l->movDir==l->virado);
   if(l->andando&&l->movDir!=0){
    if(l->correndo){if((frame+idx*3)%6==0)
      soltarRisco(l->x-l->movDir*16,CHAO_Y-46-(rand()%36),l->movDir,
                  FICHAS[l->quem].corProj);}
    else if((frame+idx*4)%9==0)
     soltarPoeira(l->x-l->movDir*9,-l->movDir,1,0.5f*ANIMS[l->quem].poeiraEsc);}}
  if(cima&&!cancelando&&l->y==0&&!l->agachado&&!unico){
   /* impulso do pulo (squash) por personagem antes de sair do
    * chao; pulo cancela a derrapada da corrida */
   l->skidTimer=0;l->velMov=0;
   l->puloTimer=MECANICAS[l->quem].puloImpulso;
   l->puloVy=f->pulo*PULO_IMPULSO;l->cortePulo=1;
   l->pose=POSE_AGACHAR;soltarPoeira(l->x,l->virado,3,0.6f*ANIMS[l->quem].poeiraEsc);
   /* corrida/dash = pulo longo pra frente (dash tras = longo pra
    * tras), andando = pulo normal na direcao, parado = vertical */
   if(l->dashTimer>0){l->vx=l->dashDir*vel*2.3f;
    if(l->vx>8.2f)l->vx=8.2f;if(l->vx<-8.2f)l->vx=-8.2f;l->dashTimer=0;}
   else if(l->correndo){l->vx=l->virado*vel*1.9f;
    if(l->vx>7.4f)l->vx=7.4f;if(l->vx<-7.4f)l->vx=-7.4f;}
   else l->vx=(dir?vel:0)-(esq?vel:0);
   if(idx==1&&l->iaPuloSegura==0)l->iaPuloSegura=99;}
  /* prioridade do X: cima+X unico > baixo+X forte > frente+X >
   * tras+X > X normal. Frente = direcao do oponente (virado),
   * tras = oposta; direcional so no chao e custa 20 (sem energia
   * nao executa). Y taunt so provoca. */
  int frenteX=dirFrente||(esp&&l->y==0&&(l->virado>0?dir:esq));
  int trasX=dirTras||(esp&&l->y==0&&(l->virado>0?esq:dir));
  if(unico)golpeUnico(idx);
  else if(soco)atacar(l,POSE_SOCO,0);
  else if(chute)atacar(l,POSE_CHUTE,0);
  else if(esp&&baixo){int forte=l->energia>=50;
   if(forte)l->energia-=50;atacar(l,POSE_ESPECIAL,forte);}
  else if(frenteX)golpeDirecional(idx,1);
  else if(trasX)golpeDirecional(idx,2);
  else if(esp)atacar(l,POSE_ESPECIAL,0);
  else if(taunt&&!cancelando&&l->y==0){l->dashTimer=l->correndo=0;
   l->tauntTimer=28;l->pose=POSE_TAUNT;somTocar(SOM_TAUNT,l->quem);
   l->poseTimer=28;l->energia+=12;if(l->energia>100)l->energia=100;}}
 /* 0.3.10: projetil/golpe unico so saem no fim do startup;
  * o agarrao do Batuta tenta durante os frames ativos */
 if(l->atkTimer>0&&l->atkPendente){
  int dec=l->atkTotal-l->atkTimer;
  if(dec>=l->atkStartup){
   if(l->atkMov==MOV_ESPECIAL){dispararProjetil(idx);l->atkPendente=0;}
   else if(l->atkMov==MOV_UNICO){
    if(dec<l->atkStartup+l->atkActive)executarUnico(idx);
    else l->atkPendente=0;}}}
 /* avanco/recuo do golpe direcional nos primeiros dirMov frames */
 if(l->atkTimer>0&&l->dirTipo&&l->atkTimer>l->dirTotal-l->dirMov){
  l->x+=l->dirVel;l->andando=1;l->movDir=l->dirVel>0?1:-1;
  if(frame%3==0)soltarPoeira(l->x-l->movDir*10,-l->movDir,1,0.8f);}
 /* pulo baixo x alto: soltar cima cedo (no impulso ou logo na
  * subida) corta o impulso p/ 30% = hop; segurar = pulo alto.
  * CPU segura cima iaPuloSegura frames (2=baixo, 99=alto). */
 if(l->puloTimer>0){
  if(l->cortePulo){
   int soltou=humano?!(held&KEY_UP):(l->iaPuloSegura>0?--l->iaPuloSegura==0:1);
   if(soltou){l->puloVy=f->pulo*PULO_IMPULSO*MECANICAS[l->quem].cortePulo;
    l->cortePulo=0;}}
  l->x+=l->vx*0.30f; /* desliza um pouco no agachamento */
  if(--l->puloTimer==0){l->vy=l->puloVy;l->pose=POSE_PULAR;
   somTocar(SOM_PULO,l->quem);
   soltarPoeira(l->x,l->vx>0.5f?-1:l->vx<-0.5f?1:0,7,ANIMS[l->quem].poeiraEsc);
   if(fabsf(l->vx)>3)soltarRisco(l->x,CHAO_Y-30,l->vx>0?1:-1,
                                 FICHAS[l->quem].corProj);}}
 else if(l->cortePulo&&
  l->vy>f->pulo*PULO_IMPULSO*MECANICAS[l->quem].cortePulo){
  int soltou=humano?!(held&KEY_UP):(l->iaPuloSegura>0?--l->iaPuloSegura==0:1);
  if(soltou){l->vy=f->pulo*PULO_IMPULSO*MECANICAS[l->quem].cortePulo;
   l->cortePulo=0;}}
 else l->cortePulo=0;
 /* arco parabolico com gravidade assimetrica: subida rapida,
  * apice curto, queda bem mais rapida (sem flutuar) */
 if(l->vy!=0||l->y>0){float vyAntes=l->vy;
  l->x+=l->vx;l->y+=l->vy;
  float grav=l->vy>2.6f?GRAV_SUBIDA:l->vy>-2.6f?GRAV_APICE:GRAV_QUEDA;
  l->vy-=grav;if(l->vy<-QUEDA_MAX)l->vy=-QUEDA_MAX;
  if(l->y<=0){l->y=0;l->vy=0;l->vx=0;l->cortePulo=0;
   if(l->quedaPendente){ /* caiu de golpe pesado/no ar */
    l->quedaPendente=0;l->quedaTimer=52;l->hitstun=0;l->correndo=0;
    if(shake<3)shake=3;soltarPoeira(l->x,0,14,1.5f*ANIMS[l->quem].poeiraEsc);
    soltarImpacto(l->x,CHAO_Y-8,0,1,C2D_Color32(198,178,150,255),0.8f);
    somTocar(SOM_QUEDA,l->quem);}
   else{ /* pouso: landing recovery por personagem (queda
     * forte +2; golpe aereo que ainda estava ativo +4 e o
     * golpe acaba no pouso, igual KOF) */
    int forte=vyAntes<-10.0f;
    if(l->hitstun==0){
     l->pousoTimer=MECANICAS[l->quem].pouso+(forte?2:0)+
      (l->atkTimer>0?4:0);
     if(l->atkTimer>0){l->atkTimer=0;l->dirTipo=0;l->atkPendente=0;}}
    soltarPoeira(l->x,0,forte?10:6,(forte?1.25f:0.9f)*ANIMS[l->quem].poeiraEsc);
    somTocar(SOM_POUSO,l->quem);}
   /* pousou segurando frente: retoma a corrida; soltou, para */
   if(humano&&!(l->virado>0?(held&KEY_RIGHT):(held&KEY_LEFT)))
    l->correndo=0;}
  else if(l->vy<-11.0f&&(frame+idx)%3==0) /* queda rapida: riscos */
   soltarRisco(l->x+(rand()%25-12),CHAO_Y-60-l->y,
               l->vx>=0?1:-1,C2D_Color32(220,225,255,255));}
 /* transicao suave do agachamento (entra e sai sem tranco) */
 l->agachaBlend+=( (l->agachado?1.0f:0.0f)-l->agachaBlend)*0.45f;
 if(l->agachaBlend<0.02f)l->agachaBlend=0;
 if(l->agachaBlend>0.98f)l->agachaBlend=1;
 if(l->x<28)l->x=28;if(l->x>TOP_W-28)l->x=TOP_W-28;
 /* 0.19.0 pushbox sem atravessar: resolve dos DOIS lados,
  * respeita a parede (quem esta no canto nao e empurrado
  * pra fora; o outro recua o resto) e vale no ar baixo
  * (pulo alto, dy>=78, ainda cruza por cima igual KOF) */
 if(fabsf(l->y-o->y)<78){
  float sep=pushMeiaLargura(idx)+pushMeiaLargura(1-idx);
  float dxp=l->x-o->x;
  if(fabsf(dxp)<sep){
   int sinal=dxp>0?1:dxp<0?-1:l->virado;
   float falta=sep-fabsf(dxp);
   l->x+=sinal*falta/2;o->x-=sinal*falta/2;
   if(l->x<28)l->x=28;if(l->x>TOP_W-28)l->x=TOP_W-28;
   if(o->x<28)o->x=28;if(o->x>TOP_W-28)o->x=TOP_W-28;
   dxp=l->x-o->x;
   if(fabsf(dxp)<sep){ /* um encostou na parede: outro cede */
    if((sinal>0&&o->x<=28)||(sinal<0&&o->x>=TOP_W-28))
     l->x=o->x+sinal*sep;
    else o->x=l->x-sinal*sep;
    if(l->x<28)l->x=28;if(l->x>TOP_W-28)l->x=TOP_W-28;
    if(o->x<28)o->x=28;if(o->x>TOP_W-28)o->x=TOP_W-28;}}}
 /* acerto corpo a corpo nos frames ATIVOS da tabela FRAMES:
  * soco/chute, direcional frente/tras e avanco do Alex
  * (dirDano/dirAlcance/dirEmpurrao; dano 0 = so empurra).
  * Invulneravel nao consome o golpe: os frames ativos seguem
  * valendo; defesa/escudo consomem, mas nao abrem cancelamento. */
 {Caixa hitCx; /* 0.9.0 colisao: hitbox do quadro x hurtbox */
  if(hitboxAtual(idx,&hitCx,0)){
   float ax0,ax1,ay0,ay1,bx0,bx1,by0,by1;
   caixaMundo(idx,hitCx,&ax0,&ax1,&ay0,&ay1);
   caixaMundo(1-idx,hurtboxAtual(1-idx),&bx0,&bx1,&by0,&by1);
   if(caixasSobrepoem(ax0,ax1,ay0,ay1,bx0,bx1,by0,by1)&&
      (o->x-l->x)*l->virado>0){
   int dano=l->dirTipo?l->dirDano:
    (l->atkTipo==POSE_SOCO?f->dSoco:f->dChute);
   if(dano>0&&l->overclockTimer>0)dano+=2;
   float emp=l->dirTipo?l->dirEmpurrao:l->atkPush;
   if(dano>0){
    int tipo=l->dirTipo==3?2:l->dirTipo?1:
             (l->atkTipo==POSE_SOCO?0:1);
    float cxImp=((ax0>bx0?ax0:bx0)+(ax1<bx1?ax1:bx1))/2.0f;
    float cyImp=CHAO_Y-(((ay0>by0?ay0:by0)+(ay1<by1?ay1:by1))/2.0f);
    int res=receberGolpe(1-idx,dano,emp,tipo,
                         l->atkHitstun,l->atkBlockstun,cxImp,cyImp,
                         l->dirTipo?0:l->atkAltura);
    if(res>=1){l->atkTocou=1;
     if(res>=2)l->atkConectou=1; /* so acerto cancela/emenda */
     l->energia+=res>=2?8:4;if(l->energia>100)l->energia=100;
     /* recuo suave de quem bateu (mais na defesa, igual KOF) */
     if(l->y==0&&!l->dirTipo)
      l->recuoVel-=l->virado*(res==1?1.05f:0.5f);
     /* Nuscas frente+X: lag de 72 frames so se acertar */
     if(l->dirTipo==1&&l->quem==2&&res>=2)o->lagTimer=72;}}
   else{ /* Campo Magnetico: so empurra, sem dano */
    l->atkTocou=1;
    o->x+=(o->x<l->x?-1:1)*emp;
    if(o->x<28)o->x=28;if(o->x>TOP_W-28)o->x=TOP_W-28;
    soltarFaiscas(o->x-(o->x<l->x?-16:16),CHAO_Y-80-o->y,COL_GOLD);}}}}
 /* 0.4.0 tensao: coracao audivel com vida baixa (so P1/CPU,
  * nao no treino; pan acompanha o lutador) */
 if(modo!=MODO_TREINO&&fase==FASE_LUTANDO&&l->hp>0&&
    l->hp*4<=hpMaxLut(idx)&&(frame+idx*23)%52==0)
  somTocarPos(SOM_CORACAO,-1,(l->x-200)/200.0f);
 if(l->atkTimer>0&&--l->atkTimer==0)l->dirTipo=0;
 if(l->hitstun>0)l->hitstun--;if(l->invuln>0)l->invuln--;
 if(l->blockstun>0)l->blockstun--;if(l->tauntTimer>0)l->tauntTimer--;
 if(l->poseTimer>0)l->poseTimer--;if(l->lagTimer>0)l->lagTimer--;
 if(l->escudoTimer>0)l->escudoTimer--;if(l->overclockTimer>0)l->overclockTimer--;
 if(l->iaReacao>0)l->iaReacao--;
 if(l->quedaTimer>0)l->pose=l->quedaTimer>14?POSE_HIT:POSE_AGACHAR;
 else if(l->quedaPendente)l->pose=POSE_HIT;
 else if(l->puloTimer>0||l->pousoTimer>0)l->pose=POSE_AGACHAR;
 else if(l->blockstun>0)l->pose=POSE_IDLE; /* guarda */
 else if(!ocupado(l)){if(l->y>0)l->pose=POSE_PULAR;
  else if(l->agachado||l->agachaBlend>0.45f)l->pose=POSE_AGACHAR;
  else if(l->andando) /* pernas: corrida alterna rapido (2 frames),
   * andar/recuar mais devagar (4 frames) */
   l->pose=((frame/((l->correndo||l->dashTimer>0)?
     ANIMS[l->quem].cicloCorrida:ANIMS[l->quem].cicloAndar))+idx)%2?
    POSE_ANDAR:POSE_IDLE;
  else l->pose=POSE_IDLE;}
 piuPatoIdle(idx,1);}
/* 0.3.16 ASSOMBRADO (jogavel, CPU ou chefao): copia outro
 * personagem a cada ~8s (480 frames) ou ao perder 1/3 da
 * vida; espera estar livre (nao troca no meio de golpe/
 * apanhando) e avisa na tela. Vida absoluta e energia
 * ficam; so quem/skin do estilo (golpes, comandos, poderes,
 * frame data, sprite do golpe) mudam, com taunt curto. */
static void atualizarAssombrados(void){
 if(fase!=FASE_LUTANDO)return;
 for(int i=0;i<2;i++){Lutador*l=&lut[i];
  if(!l->assombrado)continue;
  if(assombradoAviso[i]>0)assombradoAviso[i]--;
  if(l->hp<=0)continue;
  int mx=hpMaxLut(i);
  int porVida=(assombradoTrocasHp[i]<1&&l->hp<=mx*2/3)||
              (assombradoTrocasHp[i]<2&&l->hp<=mx/3);
  if(--assombradoTimer[i]>0&&!porVida)continue;
  if(ocupado(l)||l->y>0)continue; /* troca assim que liberar */
  int novo;do{novo=rand()%N_LUTADORES;}while(novo==l->quem);
  l->quem=novo;l->skin=rand()%5;
  l->atkTimer=l->dirTipo=l->atkPendente=0;l->correndo=l->dashTimer=0;
  l->tauntTimer=22;l->pose=POSE_TAUNT;l->poseTimer=22;
  assombradoTimer[i]=480;assombradoAviso[i]=170;
  if(porVida)assombradoTrocasHp[i]=l->hp<=mx/3?2:1;
  soltarFaiscas(l->x,CHAO_Y-70,SOMBRA_SKINS[l->skinSombra].brilho);
  soltarFaiscas(l->x,CHAO_Y-110,SOMBRA_SKINS[l->skinSombra].olho);
  somTocar(SOM_UNICO,l->quem);}}
static void sairAttract(int destino);
static void atualizarLutaInterna(u32 down,u32 held){
 if(attractAtivo){ /* 0.6.0 demonstracao: botao sai, tempo acaba */
  if(down&(KEY_A|KEY_START)){somTocar(SOM_MENU_CONFIRMAR,-1);
   sairAttract(1);return;}
  if(down){somTocar(SOM_MENU_VOLTAR,-1);sairAttract(0);return;}
  if(--attractTimer<=0){sairAttract(2);return;}} /* 2 = placar */
 if(down&KEY_START&&fase!=FASE_FIM_LUTA){pausado=!pausado;pausaSel=0;mostrandoComandos=0;
  somTocar(pausado?SOM_MENU_CONFIRMAR:SOM_MENU_VOLTAR,-1);}
 if(pausado){
  if(mostrandoComandos){if(down&(KEY_B|KEY_A)){mostrandoComandos=0;somTocar(SOM_MENU_VOLTAR,-1);}return;}
  int nPausa=modo==MODO_PVP?3:5; /* PvP: CONTINUAR/COMANDOS/SAIR */
  if(down&KEY_UP){pausaSel=(pausaSel+nPausa-1)%nPausa;somTocar(SOM_MENU_MOVER,-1);}
  if(down&KEY_DOWN){pausaSel=(pausaSel+1)%nPausa;somTocar(SOM_MENU_MOVER,-1);}
  if(down&KEY_B){pausado=0;somTocar(SOM_MENU_VOLTAR,-1);}
  if(down&KEY_A){somTocar(SOM_MENU_CONFIRMAR,-1);
   if(modo==MODO_PVP){if(pausaSel==0)pausado=0;
    else if(pausaSel==1)mostrandoComandos=1;
    else pvpSairDaLuta();}
   else if(pausaSel==0)pausado=0;
   else if(pausaSel==1)mostrandoComandos=1;
   else if(pausaSel==2){pausado=0;
    if(ehTime())iniciarPartidaTime();else iniciarLuta();}
   else if(pausaSel==3){optVeioDaPausa=1;optSel=5;tela=TELA_OPCOES;}
   else{pausado=0;tela=TELA_MENU;}}
  return;}
 if(fase==FASE_VS){ /* 0.6.0 tela VS (A pula; attract so assiste) */
  if((!attractAtivo&&(down&(KEY_A|KEY_START)))||--faseTimer<=0){
   fase=FASE_INTRO;faseTimer=75;
   if(!prontoMudo)somTocar(SOM_PRONTO,-1);prontoMudo=0;}
  return;}
 if(fase==FASE_INTRO){if(--faseTimer<=0){fase=FASE_LUTANDO;
   somTocar(SOM_LUTEM,-1);}return;}
 if(fase==FASE_FIM_ROUND){
  if(hitstop>0){hitstop--; /* 0.19.0 K.O.: congela TUDO */
   return;}
  if(--faseTimer<=0){
   if(ehTime()){int v=vencedorRound;
    /* perdedor sai (empate: os dois saem), vencedor fica */
    if(v==0||v==2)timeIdxCpu++;
    if(v==1||v==2)timeIdxJog++;
    if(timeIdxJog>=tamTime||timeIdxCpu>=tamTime){
     vencedorTime=(timeIdxJog>=tamTime&&timeIdxCpu>=tamTime)?2:
      (timeIdxCpu>=tamTime?0:1);
     fase=FASE_FIM_LUTA;somTocar(SOM_PRONTO,-1);}
    else{
     /* vencedor: vida restante +15% do maximo, energia fica;
      * quem entra: vida cheia e 30 de energia */
     for(int i=0;i<2;i++){
      if(v==i){int mx=hpMaxLut(i);
       timeHp[i]=lut[i].hp+mx*15/100;
       if(timeHp[i]>mx)timeHp[i]=mx;
       timeEnergia[i]=lut[i].energia;}
      else{timeHp[i]=-1;timeEnergia[i]=30;}}
     /* vencedor fica como esta (Assombrado mantem o estilo,
      * chefao mantem os buffs); so quem entra e definido de
      * novo (estilo novo se sombra; buff se for o chefao) */
     if(v!=1)chefaoAtivo=0;
     if(v!=0)definirDoTime(0);
     if(v!=1)definirDoTime(1);
     roundAtual=timeIdxJog+timeIdxCpu+1;
     prepararRound(); /* aplica timeHp; intro LUTA n */
     lut[0].energia=timeEnergia[0];
     lut[1].energia=timeEnergia[1];}}
   else if(lut[0].vitorias>=2||lut[1].vitorias>=2){fase=FASE_FIM_LUTA;
    somTocar(SOM_PRONTO,-1);} /* vitoria */
   else{roundAtual++;prepararRound();}}return;}
 if(fase==FASE_FIM_LUTA){
  if(modo==MODO_PVP){ /* revanche so com os dois apertando A */
   if(down&KEY_A&&!revancheLocal){revancheLocal=1;somTocar(SOM_MENU_CONFIRMAR,-1);}
   if(down&KEY_B){somTocar(SOM_MENU_VOLTAR,-1);pvpSairDaLuta();}
   return;}
  if(down&KEY_A){somTocar(SOM_MENU_CONFIRMAR,-1);
    int venceuArcade=modo==MODO_ARCADE&&
     (ehTime()?vencedorTime==0:lut[0].vitorias>=2);
    if(venceuArcade&&arcadeIdx<arcadeTotal){
     arcadeIdx++;vsPendente=1;
     if(ehTime()){prepararEtapaArcade();iniciarPartidaTime();}
     else iniciarLuta();} /* proxima etapa / chefao */
    else if(venceuArcade){
     /* campeao: ending do lider, depois o placar */
     endingQuem=ehTime()?timeJog[0]:selJogador;
     endingSkin=ehTime()?skinTimeJog[0]:skinJogador;
     endingTimer=0;registrarPontos();tela=TELA_ENDING;}
    else if(ehTime())iniciarPartidaTime();
     /* revanche / tentar a etapa de novo, mesmos times */
    else iniciarLuta();}
  if(down&KEY_B){somTocar(SOM_MENU_VOLTAR,-1);
   int perdeuArcade=modo==MODO_ARCADE&&
    (ehTime()?vencedorTime!=0:lut[0].vitorias<2);
   if(perdeuArcade&&pontosArcade>0){
    registrarPontos();pontosAuto=0;tela=TELA_PONTOS;} /* game over */
   else tela=TELA_MENU;}return;}
 if(impactoFlash>0)impactoFlash-=9;
 if(hitstop>0){hitstop--;
  /* 0.19.0 hitstop congela TUDO: lutadores, projeteis,
   * particulas, shake (frameCena) e flash; so o contador
   * do hitstop anda. O impacto segura o 1o quadro e depois
   * anima, igual arcade. */
  return;}
 if(comboTimer>0&&--comboTimer==0)comboHits=0;
 entradaHeld[0]=held;
 entradaHeld[1]=modo==MODO_PVP?remotoHeld:held;
 atualizarLutador(0,down,held);
 /* acertou neste frame: o outro nao anda mais neste frame
  * (hitstop comeca ja, sem um lado avancar sozinho) */
 if(hitstop<=0){
  if(modo==MODO_PVP){atualizarLutador(1,remotoDown,remotoHeld);
   remotoDown=0;}
  else atualizarLutador(1,down,held);}
 if(hitstop>0)return; /* congelou: projetil/particula/relogio param */
 atualizarAssombrados(); /* 0.3.16: troca de estilo */
 for(int i=0;i<2;i++){if(!proj[i].ativo)continue;proj[i].x+=proj[i].vx;
  Lutador*alvo=&lut[1-proj[i].dono];
  if(proj[i].x<-20||proj[i].x>TOP_W+20)proj[i].ativo=0;
  else{float hx0=alvo->x+(alvo->virado>=0?
     hurtboxAtual(1-proj[i].dono).x0:-hurtboxAtual(1-proj[i].dono).x1);
   float hx1=alvo->x+(alvo->virado>=0?
     hurtboxAtual(1-proj[i].dono).x1:-hurtboxAtual(1-proj[i].dono).x0);
   float hy0=alvo->y+hurtboxAtual(1-proj[i].dono).y0;
   float hy1=alvo->y+hurtboxAtual(1-proj[i].dono).y1;
   if(caixasSobrepoem(proj[i].x-13,proj[i].x+13,
     proj[i].y-13,proj[i].y+13,hx0,hx1,hy0,hy1)){
    float cxImp=((proj[i].x-13>hx0?proj[i].x-13:hx0)+
     (proj[i].x+13<hx1?proj[i].x+13:hx1))/2.0f;
    float cyImp=CHAO_Y-(((proj[i].y-13>hy0?proj[i].y-13:hy0)+
     (proj[i].y+13<hy1?proj[i].y+13:hy1))/2.0f);
    int res=receberGolpe(1-proj[i].dono,proj[i].dano,
     proj[i].empurrao,2,proj[i].hitstun,proj[i].blockstun,
     cxImp,cyImp,0); /* projetil sempre medio */
    if(res!=0)proj[i].ativo=0;}} /* dash invuln atravessa */
  if(proj[0].ativo&&proj[1].ativo&&fabsf(proj[0].x-proj[1].x)<18){
   proj[0].ativo=proj[1].ativo=0;
   soltarFaiscas(proj[0].x,CHAO_Y-proj[0].y,COL_WHITE);
   somTocar(SOM_DEFESA,lut[proj[0].dono].quem);}}
 atualizarParticulas();
 if(shake>0)shake-=0.45f;
 if(modo!=MODO_TREINO&&--tempoRound<=0)tempoRound=0;
 if(modo==MODO_TREINO&&lut[1].hp<hpMaxLut(1)&&frame%20==0)lut[1].hp++;
 int fim=-1;
 if(lut[0].hp<=0&&lut[1].hp<=0)fim=2;else if(lut[1].hp<=0)fim=0;
 else if(lut[0].hp<=0)fim=1;
 else if(modo!=MODO_TREINO&&tempoRound==0){
  if(ehTime()||lut[0].assombrado||lut[1].assombrado){
   float f0=(float)lut[0].hp/hpMaxLut(0);
   float f1=(float)lut[1].hp/hpMaxLut(1);
   fim=f0==f1?2:(f0>f1?0:1);}
  else fim=lut[0].hp==lut[1].hp?2:(lut[0].hp>lut[1].hp?0:1);}
 if(fim>=0&&modo!=MODO_TREINO){vencedorRound=fim;
  if(lut[0].hp<=0||lut[1].hp<=0){ /* K.O. 0.17.0 */
   if(hitstop<10)hitstop=10;
   soltarImpacto(ultimoContatoX,ultimoContatoY,ultimoContatoDir,
    2,COL_GOLD,1.75f);
   soltarFaiscas(ultimoContatoX,ultimoContatoY,COL_WHITE);
   shake=6.5f;impactoFlash=90;}
  if(fim==0){int bonus=1000+lut[0].hp*10+(tempoRound/60)*5;
   if(lut[0].hp>=hpMaxLut(0))bonus+=2000; /* perfect */
   somarPontos(bonus);} /* 0.6.0 bonus de round */
  if(fim<2&&!ehTime())lut[fim].vitorias++;
  fase=FASE_FIM_ROUND;faseTimer=100;
  somTocar(lut[0].hp<=0||lut[1].hp<=0?SOM_KO:SOM_TEMPO,-1);}
 else if(fim>=0){prontoMudo=1;prepararRound();fase=FASE_LUTANDO;}}
static void atualizarLuta(u32 down,u32 held){
 if(modo==MODO_PVP&&pvpHost){ /* host autoritativo */
  pvpReceberPacotes();
  if(tela!=TELA_LUTA)return; /* caiu/erro */
  if(!pvpVigiar())return;
  if(pvpPedidoPausa){pvpPedidoPausa=0;
   if(fase!=FASE_FIM_LUTA){pausado=!pausado;pausaSel=0;
    mostrandoComandos=0;}}
  if(pausado||fase==FASE_FIM_LUTA)remotoDown=0;
  atualizarLutaInterna(down,held);
  if(tela!=TELA_LUTA)return; /* saiu pela pausa/fim */
  if(fase==FASE_FIM_LUTA&&revancheLocal&&revancheRemoto)
   pvpIniciarPartidaHost(1);
  if(pvpComecarPendente&&frame-pvpComecarTimer>20){
   /* COMECAR pode se perder no UDS: reenvia ate o ACK */
   pvpReenviarComecar();}
  if((frame%2)==0)pvpEnviarSnapshot(); /* ~30x/s */
  return;}
 atualizarLutaInterna(down,held);}

/* ---------- desenho: mesmas coordenadas do Mobile (960x540)
 * escaladas p/ a tela de cima do 3DS (400x240) ---------- */
/* 0.4.0 CAMERA de luta: zoom/offset so do MUNDO (cenario,
 * lutadores, projeteis, particulas); HUD desenha com a camera
 * zerada. SX/SY = posicao, SW/SH = tamanho (sem offset). */
static float camZoom=1.0f,camOffX=0,camOffY=0;
static float camZoomSuave=1.0f,camOffXSuave=0;
#define SX(v) ((((v)+camOffX)*400.0f/960.0f-200.0f)*camZoom+200.0f)
#define SY(v) ((((v)+camOffY)*240.0f/540.0f-120.0f)*camZoom+120.0f)
#define SW(v) ((v)*400.0f/960.0f*camZoom)
#define SH(v) ((v)*240.0f/540.0f*camZoom)
#define COR(r,g,b) C2D_Color32(r,g,b,255)
#define CORA(r,g,b,a) C2D_Color32(r,g,b,a)
static void rectM(float x,float y,float w,float h,u32 c){
 C2D_DrawRectSolid(SX(x),SY(y),0.5f,SW(w),SH(h),c);}
static void caixaM(float x,float y,float w,float h,u32 fundo,u32 borda){
 rectM(x,y,w,h,fundo);
 C2D_DrawRectSolid(SX(x),SY(y),0.55f,SW(w),1.5f,borda);
 C2D_DrawRectSolid(SX(x),SY(y+h)-1.5f,0.55f,SW(w),1.5f,borda);
 C2D_DrawRectSolid(SX(x),SY(y),0.55f,1.5f,SH(h),borda);
 C2D_DrawRectSolid(SX(x+w)-1.5f,SY(y),0.55f,1.5f,SH(h),borda);}
static void linhaM(float x1,float y1,float x2,float y2,u32 c){
 C2D_DrawLine(SX(x1),SY(y1),c,SX(x2),SY(y2),c,1,0.4f);}
static void elipseM(float x,float y,float w,float h,u32 c){
 C2D_DrawEllipseSolid(SX(x),SY(y),0.35f,SW(w),SH(h),c);}
static void circuloM(float cx,float cy,float r,u32 c){
 C2D_DrawCircleSolid(SX(cx),SY(cy),0.45f,SW(r),c);}
static void triM(float x1,float y1,float x2,float y2,float x3,float y3,u32 c){
 C2D_DrawTriangle(SX(x1),SY(y1),c,SX(x2),SY(y2),c,SX(x3),SY(y3),c,0.4f);}
/* texto nas coordenadas do Mobile: y e a linha de base, tam em px */
static void textoM(const char*s,float x,float y,float tam,u32 c,int align){
 /* 0.21.0 leve no Old 3DS: 1 parse so (largura, sombra e
  * texto do mesmo C2D_Text; antes eram 3 parses por texto) */
 float e=tam/54.0f*camZoom;
 C2D_Text t;float w=0,h=0;
 C2D_TextBufClear(textBuf);C2D_TextParse(&t,textBuf,s);
 C2D_TextOptimize(&t);
 if(align>=0)C2D_TextGetDimensions(&t,e,e,&w,&h);
 float px=SX(x)-(align==0?w/2:align>0?w:0);
 float py=SY(y)-tam*(240.0f/540.0f)*camZoom*0.8f;
 C2D_DrawText(&t,C2D_WithColor,px+1,py+1,0.9f,e,e,COR(0,0,0));
 C2D_DrawText(&t,C2D_WithColor,px,py,0.9f,e,e,c);}
static void textoContornoM(const char*s,float x,float y,float tam,u32 c,u32 cont){
 textoM(s,x-2,y,tam,cont,0);textoM(s,x+2,y,tam,cont,0);
 textoM(s,x,y-2,tam,cont,0);textoM(s,x,y+2,tam,cont,0);
 textoM(s,x,y,tam,c,0);}
/* 0.12.0 FUNDO DOS MENUS combinando com a logo opcao 1:
 * luar escuro roxo/vermelho, lua roxa a esquerda, estrelas,
 * skyline/ruinas em silhueta, riscos diagonais limpos de
 * pincel (sem lavaredas nas pontas), chao com brilho
 * vermelho e brasas discretas subindo. Poucas primitivas,
 * leve no Old 3DS; nenhum asset novo. */
static void fundoMenuM(void){
 for(int yy=0;yy<540;yy+=20){float t=yy/540.0f;
  rectM(0,yy,960,21,COR(10+(int)(30*t*t),6+(int)(5*t),
   36-(int)(14*t)));}
 for(int i=0;i<64;i++){float sx=fmodf(i*173.3f,960);
  float sy=fmodf(i*97.7f,340);
  int tw=70+(int)(70*sinf(frame/28.0f+i*1.3f));
  circuloM(sx,sy,i%8==0?2.0f:1.2f,CORA(225,220,255,tw));}
 /* lua roxa (opcao 1) com halo e nuvens em risco */
 circuloM(150,112,96,CORA(139,92,246,20));
 circuloM(150,112,68,CORA(168,85,247,26));
 circuloM(150,112,46,COR(196,164,250));
 circuloM(136,100,9,CORA(150,110,220,140));
 circuloM(164,126,7,CORA(150,110,220,120));
 elipseM(66,128,180,12,CORA(12,6,30,96));
 elipseM(96,144,150,9,CORA(12,6,30,72));
 /* riscos diagonais limpos (pincel roxo/vermelho) */
 triM(560,0,960,0,960,54,CORA(88,36,150,34));
 triM(700,0,960,0,960,118,CORA(185,28,28,22));
 triM(0,540,300,540,0,452,CORA(88,36,150,40));
 linhaM(618,150,900,64,CORA(220,38,38,90));
 linhaM(646,168,880,96,CORA(168,85,247,80));
 /* skyline/ruinas em silhueta no horizonte */
 {static const float alt[14]={86,140,64,112,52,150,74,96,58,
   128,68,104,80,146};
  for(int i=0;i<14;i++){float x=i*72-14;
   rectM(x,452-alt[i]*0.8f,52,alt[i]*0.8f,CORA(8,5,20,205));}}
 elipseM(430,410,560,72,CORA(220,38,38,18)); /* brilho chao */
 rectM(0,452,960,88,CORA(9,5,20,238));
 linhaM(0,452,960,452,CORA(220,38,38,150));
 linhaM(0,453,960,453,CORA(168,85,247,90));
 for(int i=0;i<7;i++) /* rachaduras com brasa no chao */
  linhaM(90+i*128,540,190+i*108,470,CORA(220,70,40,64));
 /* brasas discretas subindo (nao sao chamas) */
 for(int i=0;i<20;i++){float sd=i*137.5f;
  float y=540-fmodf(frame*(0.35f+(i%5)*0.09f)+sd,500);
  float x=fmodf(sd*7.3f,960)+sinf(frame/42.0f+i)*12;
  circuloM(x,y,1.6f+(i%3)*0.7f,i%4==0?CORA(250,204,21,105):
   i%2?CORA(248,113,113,95):CORA(196,132,255,95));}
 for(int i=0;i<5;i++){int a=84-i*16; /* vinheta lateral */
  rectM(i*9,0,9,540,CORA(0,0,0,a));
  rectM(960-(i+1)*9,0,9,540,CORA(0,0,0,a));}}
/* 0.12.0 placa inclinada limpa dos menus: sombra, corpo
 * roxo->vermelho quando selecionada, brilho no topo, borda
 * pulsante e losango; pontas retas, sem lavaredas. */
static void placaMenuM(float x,float y,float w,float h,int sel){
 float incl=h*0.42f;if(incl>26)incl=26;
 float corte=x+w*0.62f;
 triM(x+incl+5,y+6,x+w+5,y+6,x+w-incl+5,y+h+6,CORA(0,0,0,125));
 triM(x+incl+5,y+6,x+w-incl+5,y+h+6,x+5,y+h+6,CORA(0,0,0,125));
 triM(x+incl,y,corte,y,corte-incl*0.4f,y+h,
  sel?CORA(109,40,217,244):CORA(17,11,36,224));
 triM(x+incl,y,corte-incl*0.4f,y+h,x,y+h,
  sel?CORA(109,40,217,244):CORA(17,11,36,224));
 triM(corte,y,x+w,y,x+w-incl,y+h,
  sel?CORA(185,28,28,244):CORA(30,13,38,224));
 triM(corte,y,x+w-incl,y+h,corte-incl*0.4f,y+h,
  sel?CORA(185,28,28,244):CORA(30,13,38,224));
 triM(x+incl,y,x+w,y,x+w-incl*0.2f,y+5,
  CORA(255,255,255,sel?64:22)); /* brilho do topo */
 int pulso=sel?170+(int)(70*sinf(frame/8.0f)):255;
 u32 borda=sel?CORA(250,204,21,pulso):CORA(120,84,190,190);
 linhaM(x+incl,y,x+w,y,borda);
 linhaM(x,y+h,x+w-incl,y+h,borda);
 linhaM(x+incl,y,x,y+h,sel?COR(250,204,21):CORA(139,92,246,170));
 linhaM(x+w,y,x+w-incl,y+h,sel?COR(248,113,113):CORA(139,92,246,170));
 /* faixa de acento inclinada na esquerda */
 triM(x+incl*0.55f,y+4,x+incl*0.55f+7,y+4,x+7,y+h-4,
  sel?COR(250,204,21):CORA(109,40,217,200));
 triM(x+incl*0.55f,y+4,x+7,y+h-4,x,y+h-4,
  sel?COR(250,204,21):CORA(109,40,217,200));
 if(sel){float dx=x+30+((frame/10)%2)*3,dy=y+h/2;
  triM(dx,dy-8,dx+7,dy,dx,dy+8,COR(255,255,255));
  triM(dx,dy-8,dx,dy+8,dx-7,dy,COR(250,204,21));}}
/* logo da Opcao 1 aprovada (gfx/logo.png 512x225 transparente,
 * AQUELA branco brush, GALERA roxo grande, THE FIGHTING GAME
 * branco, corte vermelho/roxo): halo roxo suave atras, sem
 * moldura/poster e sem lavaredas de codigo em volta. Largura
 * com teto de 880 pra intro/splash nunca sairem da tela. */
static void logoEmM(float cx,float centroY,float altura){
 float larg=altura*512.0f/225.0f;
 if(larg>880){larg=880;altura=larg*225.0f/512.0f;}
 elipseM(cx-larg/2,centroY-altura/2,larg,altura,
  CORA(139,92,246,34));
 desenharFundo(0,SX(cx-larg/2),SY(centroY-altura/2),
  SW(larg),SH(altura));}
static void logoM(float centroY,float altura){
 logoEmM(480,centroY,altura);}
/* sprite nas coordenadas do Mobile; virado = direcao que ele olha.
 * Frente a frente sempre (selecao, luta e vitoria, igual ao Mobile).
 * Auditoria 0.3.6 (todas poses/skins dos 6): sprites de perfil
 * nascem olhando p/ direita e os de frente encaram a camera
 * (nunca de costas), EXCETO o idle do Darkness skin 1, que nasce
 * olhando p/ esquerda — sem a correcao abaixo ele ficava de
 * costas pro oponente (inclusive especial/magia: de frente). */
static int desenhandoContorno=0;
/* INICIO TABELA FRAMES 0.7.0 (gerar_frames_mobile.py) */
static const float FR_FRAC[6][30]={
 {1.0000f,0.9856f,1.0000f,0.9904f,0.9904f,0.9760f,1.0000f,0.9423f,0.9135f,0.9808f,0.9375f,0.8365f,0.8221f,0.8125f,0.9808f,0.9183f,0.9423f,0.9615f,0.9519f,0.9712f,0.9375f,0.9183f,0.9712f,0.7212f,0.7067f,0.3413f,0.6394f,0.9808f,1.0000f,1.0000f},
 {1.0000f,0.9856f,1.0000f,0.9904f,0.9904f,0.9760f,1.0000f,0.9423f,0.9135f,0.9808f,0.9375f,0.8365f,0.8221f,0.8125f,0.9808f,0.9183f,0.9423f,0.9615f,0.9519f,0.9712f,0.9375f,0.9183f,0.9712f,0.7212f,0.4615f,0.3413f,0.6394f,0.9808f,1.0000f,1.0000f},
 {1.0000f,0.9856f,1.0000f,0.9904f,0.9904f,0.9760f,1.0000f,0.9423f,0.9135f,0.9808f,0.9375f,0.8365f,0.8221f,0.8125f,0.9808f,0.9183f,0.9423f,0.9615f,0.9519f,0.9712f,0.9423f,0.9231f,0.9712f,0.7212f,0.7788f,0.3413f,0.6394f,0.9808f,1.0000f,1.0000f},
 {1.0000f,0.9856f,1.0000f,0.9904f,0.9904f,0.9760f,1.0000f,0.9423f,0.9135f,0.9808f,0.9375f,0.8365f,0.8221f,0.8125f,0.9808f,0.9183f,0.9423f,0.9615f,0.9519f,0.9712f,0.9375f,0.9183f,0.9712f,0.7212f,0.5000f,0.3413f,0.6394f,0.9808f,1.0000f,1.0000f},
 {1.0000f,0.9856f,1.0000f,0.9904f,0.9904f,0.9760f,1.0000f,0.9423f,0.9135f,0.9808f,0.9375f,0.8365f,0.8221f,0.8125f,0.9808f,0.9183f,0.9423f,0.9615f,0.9519f,0.9712f,0.9423f,0.9231f,0.9712f,0.7212f,0.6587f,0.3413f,0.6394f,0.9808f,1.0000f,1.0000f},
 {1.0000f,0.9856f,1.0000f,0.9904f,0.9904f,0.9760f,1.0000f,0.9423f,0.9135f,0.9808f,0.9375f,0.8365f,0.8221f,0.8125f,0.9808f,0.9183f,0.9423f,0.9615f,0.9519f,0.9712f,0.9423f,0.9231f,0.9712f,0.7212f,0.5000f,0.3413f,0.6394f,0.9808f,1.0000f,1.0000f},
};
static const float FR_DY[6][30]={
 {0.0000f,0.0096f,0.0000f,0.0000f,0.0096f,0.0096f,0.0000f,0.0000f,0.0144f,0.0096f,0.0000f,0.0000f,0.0000f,0.0096f,0.0048f,0.0000f,0.0192f,0.0000f,0.0048f,0.0000f,0.0000f,0.0096f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f},
 {0.0000f,0.0096f,0.0000f,0.0000f,0.0096f,0.0096f,0.0000f,0.0000f,0.0144f,0.0096f,0.0000f,0.0000f,0.0000f,0.0096f,0.0048f,0.0000f,0.0192f,0.0000f,0.0048f,0.0000f,0.0048f,0.0144f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f},
 {0.0000f,0.0096f,0.0000f,0.0000f,0.0096f,0.0096f,0.0000f,0.0000f,0.0144f,0.0096f,0.0000f,0.0000f,0.0000f,0.0096f,0.0048f,0.0000f,0.0192f,0.0000f,0.0048f,0.0000f,0.0000f,0.0096f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f},
 {0.0000f,0.0096f,0.0000f,0.0000f,0.0096f,0.0096f,0.0000f,0.0000f,0.0144f,0.0096f,0.0000f,0.0000f,0.0000f,0.0096f,0.0048f,0.0000f,0.0192f,0.0000f,0.0048f,0.0000f,0.0048f,0.0144f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f},
 {0.0000f,0.0096f,0.0000f,0.0000f,0.0096f,0.0096f,0.0000f,0.0000f,0.0144f,0.0096f,0.0000f,0.0000f,0.0000f,0.0096f,0.0048f,0.0000f,0.0192f,0.0000f,0.0048f,0.0000f,0.0000f,0.0096f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f},
 {0.0000f,0.0096f,0.0000f,0.0000f,0.0096f,0.0096f,0.0000f,0.0000f,0.0144f,0.0096f,0.0000f,0.0000f,0.0000f,0.0096f,0.0048f,0.0000f,0.0192f,0.0000f,0.0048f,0.0000f,0.0000f,0.0096f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f,0.0000f},
};
/* FIM TABELA FRAMES 0.7.0 */
static void spriteT(int quem,int skin,int pose,float cx,float pes,
 float altura,int virado,int flash,float escX,float escY,
 u32 tintCor,float tintForca,float inclinacao){
 if(!sheets[quem])return;
 /* 0.20.0 Batuta menos musculoso: 12% mais estreito (so na
  * chamada de fora; o contorno recursivo ja recebe o escX
  * ajustado, nao dobra) */
 if(quem==1&&!desenhandoContorno)escX*=0.88f;
 /* 0.7.0 frames recortados: altura real do frame e pes no
  * chao pela tabela (so na chamada de fora; o contorno
  * recursivo ja recebe altura/pes ajustados) */
 if(!desenhandoContorno&&quem>=0&&quem<6&&pose>=0&&pose<30){
  pes-=altura*FR_DY[quem][pose];
  altura*=FR_FRAC[quem][pose];}
 /* 0.3.18 contorno escuro estilo SNK: silhueta do proprio
  * sprite deslocada 1px da tela atras (4 lados). Rastro,
  * flash e silhueta do Assombrado nao ganham contorno. */
 if(!desenhandoContorno&&!flash&&tintForca<0.2f){
  desenhandoContorno=1;
  const float off[4][2]={{-3,0},{3,0},{0,-3},{0,3}};
  for(int k=0;k<4;k++)
   spriteT(quem,skin,pose,cx+off[k][0],pes+off[k][1],altura,
    virado,0,escX,escY,COR(6,3,12),1.0f,inclinacao);
  desenhandoContorno=0;}
 C2D_Image img=imgLut(quem,pose);
 if(tintForca<0.2f&&skin>0&&skin<5){tintCor=SKIN_TINT[skin];
  tintForca=0.30f;} /* palette swap da skin */
 float h=SH(altura)*escY,sc=h/img.subtex->height;
 float w=img.subtex->width*sc*escX,scx=sc*escX;
 C2D_ImageTint tint;
 if(flash)C2D_PlainImageTint(&tint,COL_WHITE,0.75f);
 else C2D_PlainImageTint(&tint,tintCor,tintForca);
 if(inclinacao==0){
  if(virado>=0)C2D_DrawImageAt(img,SX(cx)-w/2,SY(pes)-h,0.6f,&tint,scx,sc);
  else C2D_DrawImageAt(img,SX(cx)+w/2,SY(pes)-h,0.6f,&tint,-scx,sc);
  return;}
 /* tronco inclinado de verdade: 6 fatias horizontais, o topo
  * desloca 'inclinacao' (px do Mobile) e o pe fica no lugar */
 float tp=img.subtex->top,bt=img.subtex->bottom;
 for(int k=0;k<6;k++){float fy0=k/6.0f,fy1=(k+1)/6.0f;
  Tex3DS_SubTexture sub=*img.subtex;C2D_Image fatia=img;
  sub.top=tp+(bt-tp)*fy0;sub.bottom=tp+(bt-tp)*fy1;
  sub.height=(u16)(img.subtex->height/6);fatia.subtex=&sub;
  float desl=inclinacao*(1-(k+0.5f)/6.0f);
  float y=SY(pes)-h+h*fy0;
  if(virado>=0)C2D_DrawImageAt(fatia,SX(cx+desl)-w/2,y,0.6f,&tint,scx,sc);
  else C2D_DrawImageAt(fatia,SX(cx+desl)+w/2,y,0.6f,&tint,-scx,sc);}}
static void spriteM(int quem,int skin,int pose,float cx,float pes,
 float altura,int virado,int flash){
 spriteT(quem,skin,pose,cx,pes,altura,virado,flash,1,1,COL_WHITE,0,0);}
static u32 corAlpha(u32 c,int a){if(a<0)a=0;if(a>255)a=255;
 return (c&0x00FFFFFF)|((u32)a<<24);}
/* 0.3.17 ASSOMBRADO: olho em fenda inclinada brilhando na
 * cor da skin, nas duas formas (silhueta de pessoa em guarda
 * e silhueta do dono do golpe) */
static void olhosSombraM(float cx,float ey,int virado,float esc,
 int skin){
 const SombraSkin*sk=&SOMBRA_SKINS[skin%5];
 float ex=cx+virado*14*esc;
 elipseM(ex-10*esc,ey-6*esc,20*esc,12*esc,
         corAlpha(sk->brilho,110));
 for(int i=0;i<=6;i++){float t=i/6.0f;
  circuloM(ex+virado*(-7+15*t)*esc,ey+(3-5*t)*esc,2.2f*esc,
           sk->olho);}
 circuloM(ex,ey,2.2f*esc,COR(255,225,225));}
/* forma PADRAO do chefao (0.3.17): SILHUETA DE UMA PESSOA
 * lutando, de perfil em guarda estilo KOF (cabeca pequena,
 * tronco longo inclinado, pernas em base, punhos de guarda
 * com garras, casaco rasgado atras) - nao e mais um vulto
 * generico. Coordenadas locais: origem nos pes, +x pra
 * frente, altura de referencia 262. escX/escY/inclinacao
 * vem do estado (andar/correr/pular/defender/apanhar/cair),
 * igual ao sprite; alfa menor = rastro. */
static float sTrCx,sTrPes,sTrKx,sTrKy,sTrVir,sTrIncl;
static float sX(float x,float y){
 return sTrCx+sTrVir*x*sTrKx+sTrIncl*y/262.0f;}
static float sY(float y){return sTrPes-y*sTrKy;}
static void sPoly(const float*p,int n,u32 c){
 for(int i=1;i+1<n;i++)
  triM(sX(p[0],p[1]),sY(p[1]),sX(p[2*i],p[2*i+1]),
       sY(p[2*i+1]),sX(p[2*i+2],p[2*i+3]),sY(p[2*i+3]),c);}
static void sMembro(const float*p,int n,float w,u32 c){
 for(int i=0;i+1<n;i++){
  float x1=sX(p[2*i],p[2*i+1]),y1=sY(p[2*i+1]);
  float x2=sX(p[2*i+2],p[2*i+3]),y2=sY(p[2*i+3]);
  float dx=x2-x1,dy=y2-y1;
  int passos=(int)(sqrtf(dx*dx+dy*dy)/3.0f)+1;
  for(int j=0;j<=passos;j++){float q=(float)j/passos;
   /* afunila ate a ponta: membro fino, nao salsicha */
   circuloM(x1+dx*q,y1+dy*q,w*sTrKx/2.0f*(1.0f-0.30f*q),c);}}}
static void sCirculo(float x,float y,float r,u32 c){
 circuloM(sX(x,y),sY(y),r*sTrKx,c);}
static void sombraChefaoAuraM(float cx,float pes,float altura,
 int virado,float escX,float escY,float inclinacao,int flash,
 int skin,int alfa,int aura){
 const SombraSkin*sk=&SOMBRA_SKINS[skin%5];
 float k=altura/262.0f;
 sTrCx=cx;sTrPes=pes;sTrKx=k*escX;sTrKy=k*escY;
 sTrVir=virado>=0?1:-1;sTrIncl=inclinacao;
 float balanco=((frame/8)%4==1||(frame/8)%4==3)?3.0f:
  ((frame/8)%4==2?5.0f:0); /* casaco em degraus */
 u32 escuro=flash?CORA(96,34,72,alfa):CORA(7,4,14,alfa);
 u32 longe=flash?CORA(72,24,56,alfa):CORA(15,9,28,alfa);
 u32 meio=CORA(34,20,58,alfa);
 u32 claro=corAlpha(sk->borda,130*alfa/255);
 u32 borda=corAlpha(sk->borda,alfa);
 if(aura&&escY>0)elipseM(cx-60*k*escX,pes-268*k*escY,120*k*escX,
          272*k*escY,corAlpha(sk->aura,42*alfa/255));
 /* rabos finos do casaco rasgado atras das pernas */
 {const float p[]={-13,142,-42,100,-52-balanco,46,-34,60,
   -40-balanco,30,-19,76,-9,114};sPoly(p,7,longe);}
 {const float p[]={-5,134,-28,98,-36-balanco,54,-22,66,
   -26-balanco,38,-9,78};sPoly(p,6,meio);}
 /* perna de tras longa e fina + bota */
 {const float p[]={-4,128,-26,74,-40,16};sMembro(p,3,17,longe);}
 {const float p[]={-55,14,-30,14,-26,2,-57,1};sPoly(p,4,escuro);}
 /* perna da frente dobrada, joelho pra frente + bota */
 {const float p[]={10,128,34,78,30,16};sMembro(p,3,18,escuro);}
 {const float p[]={15,124,36,80,33,24};sMembro(p,3,5,meio);}
 {const float p[]={20,15,42,13,62,3,58,0,20,1};sPoly(p,5,escuro);}
 /* tronco magro inclinado, cintura fina, peito em guarda */
 {const float p[]={-22,208,14,216,26,198,20,160,13,128,-16,128,
   -24,162};sPoly(p,7,escuro);}
 {const float p[]={14,216,26,198,20,160,8,134,4,186,2,212};
  sPoly(p,6,meio);}
 {const float p[]={-21,196,23,166,25,176,-17,206};
  sPoly(p,4,claro);} /* faixa diagonal no peito */
 {const float p[]={-16,132,13,130,12,121,-15,121};
  sPoly(p,4,claro);} /* cinto fino */
 {const float p[]={14,216,26,198,20,160,13,128};
  sMembro(p,4,3,borda);} /* luz de borda da frente */
 /* ombreira pequena */
 {const float p[]={0,220,27,213,31,199,7,196};sPoly(p,4,meio);}
 {const float p[]={0,220,27,213,31,199};sMembro(p,3,3,borda);}
 /* braco de tras fino: punho de guarda junto ao peito */
 {const float p[]={-15,204,-34,168,-11,178};sMembro(p,3,15,longe);}
 sCirculo(-6,180,9,longe);
 /* braco da frente fino: punho no queixo, garras curtas */
 {const float p[]={16,206,38,172,46,196};sMembro(p,3,16,escuro);}
 {const float p[]={20,202,39,176,46,194};sMembro(p,3,5,meio);}
 sCirculo(49,199,10,escuro);
 for(int i=0;i<3;i++){float a=-0.5f+i*0.5f;
  const float p[]={57,199-a*10,69,202-a*14};sMembro(p,2,4,escuro);}
 {const float p[]={54,207,60,199,54,191};sMembro(p,3,3,borda);}
 /* cabeca pequena arredondada de perfil + cabelo espetado */
 {const float p[]={-11,254,-30,248,-14,242};sPoly(p,3,escuro);}
 {const float p[]={-13,244,-31,234,-13,231};sPoly(p,3,escuro);}
 {const float p[]={-11,232,-25,220,-7,224};sPoly(p,3,escuro);}
 {const float p[]={-12,252,-2,260,12,258,20,248,21,236,16,226,
   4,222,-8,226,-14,236};sPoly(p,9,escuro);}
 {const float p[]={12,258,20,248,21,236,14,228,10,244};
  sPoly(p,5,meio);}
 {const float p[]={12,258,20,248,21,236};sMembro(p,3,3,borda);}
 /* gola/cachecol com ponta voando pra tras */
 {const float p[]={-16,218,17,216,21,205,-10,203};sPoly(p,4,claro);}
 {const float p[]={-12,207,-38-balanco,197,-46-balanco,183,
   -20,191};sPoly(p,4,meio);}
 if(alfa>200)olhosSombraM(cx+inclinacao*240.0f/262.0f,
   pes-240*k*escY,virado,k*escX,skin);}
static void sombraChefaoM(float cx,float pes,float altura,int virado,
 float escX,float escY,float inclinacao,int flash,int skin,int alfa){
 sombraChefaoAuraM(cx,pes,altura,virado,escX,escY,inclinacao,
  flash,skin,alfa,1);}
/* arco de movimento (golpe, braco balancando, guarda) */
static void arcoM(float cx,float cy,float raio,float a0,float a1,u32 c,float esp){
 int seg=12;float px=0,py=0;
 for(int i=0;i<=seg;i++){float a=a0+(a1-a0)*i/seg;
  float x=cx+cosf(a)*raio,y=cy+sinf(a)*raio*0.92f;
  if(i>0)C2D_DrawLine(SX(px),SY(py),c,SX(x),SY(y),c,esp,0.68f);
  px=x;py=y;}}
/* retrato/celula: recorte rosto/ombros igual ao Mobile */
static void recorteM(int quem,int skin,float x,float y,float w,float h,
 float fx0,float fx1,float fy1,int esp){
 if(!sheets[quem])return;
 /* idle Darkness skin1 nasce olhando p/ esquerda (auditoria
  * 0.3.6): inverte o espelho p/ retrato nunca ficar de costas */
 C2D_Image img=imgLut(quem,FR_RETRATO);
 Tex3DS_SubTexture sub=*img.subtex;
 float l=img.subtex->left,r=img.subtex->right;
 float tp=img.subtex->top,bt=img.subtex->bottom;
 sub.left=l+(r-l)*fx0;sub.right=l+(r-l)*fx1;
 sub.bottom=tp+(bt-tp)*fy1;
 sub.width=(u16)(img.subtex->width*(fx1-fx0));
 sub.height=(u16)(img.subtex->height*fy1);
 img.subtex=&sub;
 float scx=SW(w)/sub.width,scy=SH(h)/sub.height;
 C2D_ImageTint tint;C2D_ImageTint*pt=NULL;
 if(skin>0&&skin<5){C2D_PlainImageTint(&tint,SKIN_TINT[skin],0.30f);
  pt=&tint;}
 if(!esp)C2D_DrawImageAt(img,SX(x),SY(y),0.65f,pt,scx,scy);
 else C2D_DrawImageAt(img,SX(x+w),SY(y),0.65f,pt,-scx,scy);}
static void retratoM(int quem,int skin,float x,float y,float w,float h,int esp){
 /* moldura metalica arcade: prata fora, roxo dentro */
 rectM(x-3,y-3,w+6,h+6,COR(178,186,205));
 rectM(x-1,y-1,w+2,h+2,COR(52,40,84));
 caixaM(x,y,w,h,CORA(18,10,38,240),COR(139,92,246));
 recorteM(quem,skin,x+3,y+3,w-6,h-6,0.12f,0.88f,0.36f,esp);
 rectM(x,y,w,4,CORA(255,255,255,70));}
/* retrato/celula/times: a mesma silhueta de pessoa em
 * guarda, corpo inteiro, olhando pro centro da tela */
static void retratoSombraM(float x,float y,float w,float h,int skin){
 const SombraSkin*sk=&SOMBRA_SKINS[skin%5];
 int vir=(x+w/2)>480?-1:1;float cx=x+w/2;
 caixaM(x,y,w,h,CORA(3,1,10,245),sk->borda);
 elipseM(cx-w*0.34f,y+h*0.06f,w*0.68f,h*0.9f,corAlpha(sk->aura,70));
 /* ombros/trono do busto */
 triM(cx-w*0.40f,y+h,cx-w*0.16f,y+h*0.60f,cx+w*0.16f,y+h*0.60f,
      COR(10,6,22));
 triM(cx-w*0.40f,y+h,cx+w*0.16f,y+h*0.60f,cx+w*0.40f,y+h,
      COR(10,6,22));
 triM(cx-w*0.16f,y+h*0.60f,cx+w*0.16f,y+h*0.60f,cx,y+h*0.80f,
      corAlpha(sk->borda,120)); /* gola */
 /* cabeca pequena de perfil + cabelo espetado pra tras */
 triM(cx-vir*w*0.10f,y+h*0.20f,cx-vir*w*0.34f,y+h*0.26f,
      cx-vir*w*0.12f,y+h*0.34f,COR(7,4,14));
 triM(cx-vir*w*0.12f,y+h*0.34f,cx-vir*w*0.32f,y+h*0.44f,
      cx-vir*w*0.10f,y+h*0.48f,COR(7,4,14));
 elipseM(cx-w*0.17f,y+h*0.10f,w*0.34f,h*0.46f,COR(7,4,14));
 triM(cx+vir*w*0.10f,y+h*0.14f,cx+vir*w*0.20f,y+h*0.34f,
      cx+vir*w*0.06f,y+h*0.54f,COR(34,20,58));
 olhosSombraM(cx,y+h*0.34f,vir,w/64.0f,skin);}

/* Praca a noite com show de metal (0.10.0, igual Mobile):
 * ceu, estrelas, lua cheia, palco SHOW DE METAL com truss,
 * refletores e caixas, arvores, postes, chao de praca.
 * camY>0 = camera subindo: praca desce, ceu/lua tomam a tela. */
static void pracaNoiteM(float camY){
 float oy=camY;
 for(int i=0;i<18;i++){float f=i/18.0f;
  rectM(0,i*30,960,31,COR(6+(int)(14*f),8+(int)(10*f),34-(int)(16*f)));}
 for(int i=0;i<90;i++){float sx=fmodf(i*173.3f,960);
  float sy=fmodf(i*97.7f,330)-oy*0.25f;if(sy<-4)continue;
  int tw=120+(int)(90*sinf(frame/25.0f+i));if(tw<30)tw=30;if(tw>230)tw=230;
  circuloM(sx,sy,i%7==0?2.2f:1.3f,CORA(230,235,255,tw));}
 circuloM(748,118,92,CORA(220,230,255,46));
 circuloM(748,118,64,CORA(230,238,255,70));
 circuloM(748,118,46,COR(238,242,250));
 circuloM(732,108,9,COR(205,214,230));
 circuloM(762,134,7,COR(205,214,230));
 circuloM(770,98,5,COR(205,214,230));
 float palcoY=150+oy;
 if(palcoY<620){
  caixaM(300,palcoY,360,62,CORA(16,8,34,235),COR(239,68,68));
  textoM("SHOW DE METAL",480,palcoY+44,36,COR(250,204,21),0);
  for(int i=0;i<=10;i++)linhaM(220+i*52,palcoY-16,246+i*52,palcoY+2,
   COR(90,95,115));
  linhaM(220,palcoY-16,740,palcoY-16,COR(90,95,115));
  for(int i=0;i<5;i++){float fx=290+i*95;
   float varre=sinf(frame/46.0f+i*1.7f)*90;
   triM(fx-12,palcoY-12,fx+12,palcoY-12,fx+varre+80,468+oy,
    CORA(255,220,160,12));
   triM(fx-12,palcoY-12,fx+varre+80,468+oy,fx+varre-80,468+oy,
    CORA(255,220,160,12));
   circuloM(fx,palcoY-14,8,COR(255,235,190));}
  for(int lado=0;lado<2;lado++){float bx=lado?742:150;
   for(int j=0;j<3;j++){float by=palcoY+66+j*62;
    caixaM(bx,by,68,56,COR(18,18,26),COR(70,70,90));
    circuloM(bx+34,by+28,17,COR(52,52,68));
    circuloM(bx+34,by+28,9,COR(28,28,38));}}
  rectM(300,palcoY+62,360,88,CORA(5,3,12,120));}
 for(int lado=0;lado<2;lado++){float tx=lado?898:62;
  rectM(tx-7,300+oy,14,168,COR(16,26,20));
  circuloM(tx,262+oy,58,COR(16,26,20));
  circuloM(tx-40,292+oy,40,COR(16,26,20));
  circuloM(tx+40,292+oy,40,COR(16,26,20));
  float px=lado?832:128;
  rectM(px-3,252+oy,6,216,COR(40,42,54));
  circuloM(px,244+oy,22,CORA(255,220,150,44));
  circuloM(px,244+oy,10,COR(255,226,160));}
 rectM(0,468+oy,960,72,COR(30,32,46));
 for(int gx=-7;gx<=7;gx++)linhaM(480+gx*64,468+oy,480+gx*160,540+oy,
  CORA(170,185,220,70));
 linhaM(0,482+oy,960,482+oy,CORA(170,185,220,70));
 linhaM(0,502+oy,960,502+oy,CORA(170,185,220,70));
 linhaM(0,526+oy,960,526+oy,CORA(170,185,220,70));
 elipseM(300,460+oy,360,52,CORA(220,232,255,36));}
static void balaoM(float x,float y,const char*fala){
 float bx=x<80?80:x>880?880:x; /* balao nunca sai/encosta */
 caixaM(bx-70,y-26,140,34,CORA(245,245,250,235),COR(30,27,45));
 triM(x-8,y+8,x+10,y+8,x,y+24,CORA(245,245,250,235));
 textoM(fala,bx,y-2,15,COR(30,27,45),0);}
static void desenharTituloTopo(void){
 C2D_SceneBegin(topTarget);pracaNoiteM(360);
 rectM(0,452,960,88,CORA(4,2,12,60));
 for(int i=0;i<6;i++){float ax=118+i*145;
  elipseM(ax-46,536,92,13,CORA(0,0,0,140));
  spriteT(i,0,frameIdleClip(i,i*11),ax,542,142,ax<480?1:-1,0,1,1,
   COL_WHITE,0,0);}
 logoM(178,300);
 textoM("By DarknessMetal7",480,366,21,COR(216,180,254),0);
 if((frame/26)%2==0){
  placaMenuM(340,392,280,54,1);
  textoContornoM("APERTE START",480,430,32,COR(255,255,255),
   COR(90,40,0));}
 textoM("SELECT pontuacoes - parado entra a demonstracao",480,488,16,
  COR(205,190,230),0);
 textoM("versao " VERSAO_JOGO,480,514,15,COR(170,155,205),0);}
static void desenharMenuTopo(void){
 C2D_SceneBegin(topTarget);fundoMenuM();
 /* 0.13.0 menu igual ao Mobile: logo Opcao 1 larga no topo a
  * esquerda, opcoes em paineis inclinados embaixo, amigos
  * fieis grandes a direita (Batuta, Darkness magrinho de
  * cabelao roxo e Alex); so muda o controle (D-pad + A). */
 elipseM(618-46,530-8,92,15,CORA(0,0,0,140));
 elipseM(884-46,530-8,92,15,CORA(0,0,0,140));
 elipseM(752-52,540-9,104,16,CORA(0,0,0,140));
 spriteT(1,0,frameIdleClip(1,11),618,530,273,1,0,1,1,COL_WHITE,0,0);
 spriteT(5,0,frameIdleClip(5,55),884,530,268,-1,0,1,1,COL_WHITE,0,0);
 spriteT(0,0,frameIdleClip(0,0),752,540,330,1,0,1,1,COL_WHITE,0,0);
 logoEmM(288,104,196);
 const char*itens[6]={"ARCADE","VS","TREINO",
  "PONTUACOES","OPCOES","CREDITOS"};
 const char*desc[6]={"1v1 - 2v2 - 3v3 + chefao",
  "CPU ou jogador","aprenda os golpes",
  "recordes","tempo, som e cenario","quem fez o jogo"};
 for(int i=0;i<6;i++){float y=214+i*50;int sel=i==menuSel;
  placaMenuM(48,y,480,43,sel);
  textoM(itens[i],128,y+31,27,
   sel?COR(255,255,255):COR(226,216,248),-1);
  textoM(desc[i],488,y+28,14,
   sel?COR(255,238,238):COR(172,158,206),1);}
 textoM("versao " VERSAO_JOGO " - D-pad escolhe, A confirma",52,532,14,
  COR(200,180,230),-1);}
/* placa inclinada grande das telas de formato/VS */
static void placaFormato(float y,const char*nome,const char*desc,int sel){
 placaMenuM(sel?186:196,y,sel?588:568,64,sel);
 textoM(nome,sel?282:292,y+44,32,sel?COR(255,255,255):
  COR(226,216,248),-1);
 textoM(desc,748,y+44,16,sel?COR(255,238,238):
  COR(172,158,206),1);
 if(nome[0]>='1'&&nome[0]<='3'){ /* bolinhas do tamanho do time */
  int n=nome[0]-'0';
  for(int k=0;k<n;k++)circuloM(700+k*24,y+18,7,
   sel?COR(250,204,21):CORA(139,92,246,200));}}
/* 0.11.0 ARCADE/VS: etapa 0 escolhe 1 VS 1 / 2 VS 2 /
 * 3 VS 3; no VS, etapa 1 e VS CPU e o D-pad esquerda/
 * direita muda pra VS JOGADOR (A confirma, B volta). */
static void desenharFormatoTopo(void){
 C2D_SceneBegin(topTarget);fundoMenuM();logoM(62,110);
 textoM("By DarknessMetal7",480,132,16,COR(216,180,254),0);
 char buf[96];
 if(formatoEtapa==0){
  textoContornoM(formatoArcade?"ARCADE":"VS",480,196,44,
   COR(250,204,21),COR(90,40,0));
  const char*nomes[3]={"1 VS 1  SOLO","2 VS 2  DUPLA","3 VS 3  TEAM"};
  const char*descA[3]={"escada + chefao","time de 2 + chefao",
   "time de 3 + chefao"};
  const char*descV[3]={"um contra um","dupla contra dupla",
   "time contra time"};
  for(int i=0;i<3;i++)
   placaFormato(216+i*80,nomes[i],
    formatoArcade?descA[i]:descV[i],i==formatoSel);
  textoM(formatoArcade?
   "Vencedor fica com a vida +15% entre lutas":
   "Eliminacao: vencedor fica, proximo entra",
   480,478,17,COR(200,180,230),0);
  textoM("D-pad escolhe - A confirma - B volta",480,506,16,
   COR(190,170,225),0);}
 else{ /* VS: contra quem */
  snprintf(buf,sizeof(buf),"%d VS %d",formatoSel+1,formatoSel+1);
  textoContornoM(buf,480,196,44,COR(250,204,21),COR(90,40,0));
  placaFormato(232,vsContraJogador?"<  VS JOGADOR  >":"<  VS CPU  >",
   "",1); /* descricao vai embaixo, sem encostar no nome */
  textoM(vsContraJogador?
   "Wireless local sem internet ou Wi-Fi com internet":
   formatoSel==0?"Escolha voce e o oponente da CPU":
   "Escolha seu time; X sorteia outro time da CPU",
   480,348,19,COR(255,255,255),0);
  if(vsContraJogador)
   textoM("Bluetooth/Wi-Fi Direct: so no celular",480,382,16,
    COR(170,155,205),0);
  placaMenuM(330,408,300,56,1);
  textoM("CONFIRMAR (A)",480,444,26,COR(255,255,255),0);
  textoM("Esquerda/direita muda - B volta",480,502,16,
   COR(190,170,225),0);}
 textoM("versao " VERSAO_JOGO,480,530,14,COR(150,130,185),0);}
static void desenharSelecaoTopo(void){
 C2D_SceneBegin(topTarget);fundoMenuM();
 rectM(240,0,480,452,CORA(6,3,16,96)); /* centro legivel */
 elipseM(225,35,510,440,CORA(88,28,135,40));
 float hxs[3]={300,480,660};
 for(int i=0;i<3;i++){float hx=hxs[i];
  triM(hx,66,hx-115,435,hx+115,435,CORA(196,164,250,13));
  elipseM(hx-24,54,48,48,CORA(196,164,250,42));
  elipseM(hx-12,66,24,24,CORA(238,230,255,160));}
 rectM(0,452,960,88,CORA(10,5,26,130));
 rectM(0,452,960,3,CORA(168,85,247,200));
 int cpu=modo==MODO_PVP?selRemoto:
  ehTime()?timeCpu[0]:
  modo==MODO_ARCADE?(arcadeIdx<arcadeTotal?arcadeOrdem[arcadeIdx]:selCpu):
  selCpu;
 int skinCpuDraw=modo==MODO_PVP?skinRemoto:
  ehTime()?skinTimeCpu[0]:skinCpu;
 elipseM(16,80,244,430,CORA(168,85,247,30));
 elipseM(700,80,244,430,CORA(239,68,68,24));
 elipseM(48,482,180,20,CORA(0,0,0,175));
 elipseM(732,482,180,20,CORA(0,0,0,175));
 /* grandes de frente um pro outro, se olhando; Assombrado
  * aparece na forma padrao: sombra de olhos brilhantes */
 /* lutador inteiro em proporcao KOF, idle quadro a quadro */
 {static const float bobSel[6]={0,2,4,5,3,1};
  float b0=bobSel[(frame/7)%6],b1=bobSel[((frame/7)+3)%6];
  float e0=1.0f+b0*0.004f,e1=1.0f+b1*0.004f;
  if(selJogador==IDX_ASSOMBRADO)
   sombraChefaoM(138,492-b0,392,1,1,e0,0,0,skinJogador,255);
  else spriteT(selJogador,skinJogador,frameIdleClip(selJogador,0),138,
   492-b0,392,1,0,1,e0,COL_WHITE,0,0);
  if(cpu==IDX_ASSOMBRADO)
   sombraChefaoM(822,492-b1,392,-1,1,e1,0,0,skinCpuDraw,255);
  else spriteT(cpu,skinCpuDraw,frameIdleClip(cpu,17),822,
   492-b1,392,-1,0,1,e1,COL_WHITE,0,0);}
 caixaM(424,8,112,30,CORA(12,6,28,220),COR(139,92,246));
 textoM("= VOLTAR",480,29,17,COR(255,255,255),0);
 C2D_DrawEllipseSolid(SX(456),SY(56),0.5f,SX(24),SY(20),CORA(165,220,255,0));
 linhaM(456,66,480,56,COR(165,220,255));linhaM(480,56,504,66,COR(165,220,255));
 linhaM(456,66,480,76,COR(165,220,255));linhaM(480,76,504,66,COR(165,220,255));
 char buf[96];
 if(modo==MODO_TREINO)snprintf(buf,sizeof(buf),"MODO TREINO");
 else if(modo==MODO_ARCADE)
  snprintf(buf,sizeof(buf),"ARCADE %s %s",formatoNome(),formatoApelido());
 else if(modo==MODO_VERSUS)
  snprintf(buf,sizeof(buf),"VS CPU %s",formatoNome());
 else snprintf(buf,sizeof(buf),"VS JOGADOR %s %s",
  pvpOnline?"ONLINE":"LOCAL",formatoNome());
 textoM(buf,480,102,15,COR(216,180,254),0);
 textoM("ROUPA",14,24,15,COR(250,204,21),-1);
 textoM(FICHAS[selJogador].skins[skinJogador],14,72,15,COR(216,180,254),-1);
 rectM(14,30,236,22,COR(250,204,21));
 rectM(14,30,38,22,COR(109,40,217));rectM(212,30,38,22,COR(109,40,217));
 textoM("<",33,47,18,COR(255,255,255),0);textoM(">",231,47,18,COR(255,255,255),0);
 snprintf(buf,sizeof(buf),"%02d / 05",skinJogador+1);
 textoM(buf,132,47,18,COR(30,16,8),0);
 textoM(FICHAS[cpu].skins[skinCpuDraw],946,72,15,COR(216,180,254),1);
 textoM(modo==MODO_PVP?"ROUPA AMIGO":"ROUPA CPU",946,24,15,COR(248,113,113),1);
 rectM(710,30,236,22,COR(220,38,38));
 rectM(710,30,38,22,COR(60,16,30));rectM(908,30,38,22,COR(60,16,30));
 snprintf(buf,sizeof(buf),"%dP",modo==MODO_PVP?(pvpHost?2:1):2);
 textoM(buf,729,47,14,COR(255,255,255),0);textoM(buf,927,47,14,COR(255,255,255),0);
 snprintf(buf,sizeof(buf),"%02d / 05",skinCpuDraw+1);
 textoM(buf,828,47,18,COR(255,255,255),0);
 /* nomes grandes na canela */
 rectM(6,428,264,44,CORA(8,4,24,195));
 rectM(6,428,264,3,COR(250,204,21));rectM(6,469,264,3,COR(250,204,21));
 rectM(690,428,264,44,CORA(8,4,24,195));
 rectM(690,428,264,3,COR(248,113,113));rectM(690,469,264,3,COR(248,113,113));
 textoContornoM(FICHAS[selJogador].nome,138,462,38,COR(255,255,255),COR(109,40,217));
 textoContornoM(FICHAS[cpu].nome,822,462,38,COR(255,255,255),COR(185,28,28));
 snprintf(buf,sizeof(buf),"%s - %s",FICHAS[selJogador].apelido,FICHAS[selJogador].titulo);
 textoM(buf,138,488,13,COR(216,180,254),0);
 snprintf(buf,sizeof(buf),"%s - %s",FICHAS[cpu].apelido,FICHAS[cpu].titulo);
 textoM(buf,822,488,13,COR(216,180,254),0);
 /* grade 6+10+10+6: 7 lutadores (Assombrado e o 7o), resto ? */
 int linhas[4]={6,10,10,6};int idx=0;
 for(int r=0;r<4;r++){int n=linhas[r];
  float larg=n*38+(n-1)*2,x0=480-larg/2,y0=150+r*66;
  for(int c=0;c<n;c++,idx++){float x=x0+c*40;
   if(idx<N_SELECAO){rectM(x,y0,38,64,COR(24,10,46));
    if(idx==IDX_ASSOMBRADO)
     retratoSombraM(x+1,y0+1,36,62,
      idx==selJogador?skinJogador:idx==cpu?skinCpuDraw:0);
    else recorteM(idx,idx==selJogador?skinJogador:idx==cpu?skinCpuDraw:0,
             x+1,y0+1,36,62,0.14f,0.86f,0.44f,0);
    caixaM(x,y0,38,64,CORA(0,0,0,0),CORA(190,198,220,200));
    if(idx==selJogador){caixaM(x-2,y0-2,42,68,CORA(0,0,0,0),COR(250,204,21));
     rectM(x,y0,20,16,COR(250,204,21));
     snprintf(buf,sizeof(buf),"%dP",modo==MODO_PVP?(pvpHost?1:2):1);
     textoM(buf,x+10,y0+13,11,COR(30,16,8),0);}
    if(idx==cpu){caixaM(x-2,y0-2,42,68,CORA(0,0,0,0),COR(248,113,113));
     rectM(x+18,y0,20,16,COR(220,38,38));
     snprintf(buf,sizeof(buf),"%dP",modo==MODO_PVP?(pvpHost?2:1):2);
     textoM(buf,x+28,y0+13,11,COR(255,255,255),0);}
    if(ehTime())for(int k=0;k<selTimeEtapa;k++)
     if(timeJog[k]==idx){rectM(x,y0,38,64,CORA(0,0,0,95));
      rectM(x,y0+48,16,16,COR(250,204,21));
      snprintf(buf,sizeof(buf),"%d",k+1);
      textoM(buf,x+8,y0+61,12,COR(30,16,8),0);}
    if(ehTime()){int nOpo=modo==MODO_PVP?selRemotoEtapa:tamTime;
     for(int k=0;k<nOpo;k++)if(timeCpu[k]==idx){
      rectM(x+22,y0+48,16,16,COR(220,38,38));
      snprintf(buf,sizeof(buf),"%d",k+1);
      textoM(buf,x+30,y0+61,12,COR(255,255,255),0);}}}
   else{rectM(x,y0,38,64,CORA(10,8,30,205));
    caixaM(x,y0,38,64,CORA(0,0,0,0),CORA(180,190,255,140));
    caixaM(x+4,y0+4,30,56,CORA(0,0,0,0),CORA(139,92,246,90));
    textoM("?",x+19,y0+43,30,CORA(167,139,250,200),0);}}}
 /* ? do aleatorio 2x2: placa limpa roxo/vermelho, sem chamas */
 elipseM(427,202,106,158,CORA(185,28,28,70));
 caixaM(441,216,78,130,CORA(14,7,30,246),
  roleta>0?COR(250,204,21):COR(220,38,38));
 triM(441,346,519,216,519,252,CORA(109,40,217,90));
 triM(441,346,441,310,519,216,CORA(109,40,217,90));
 linhaM(449,338,511,224,CORA(248,113,113,150));
 {int pulso=120+(int)(80*sinf(frame/8.0f));
  caixaM(437,212,86,138,CORA(0,0,0,0),
   CORA(250,204,21,roleta>0?pulso:70));}
 textoContornoM("?",480,299,72,COR(255,255,255),COR(185,28,28));
 textoM(roleta>0?"ROLETA...":"ALEATORIO",480,338,12,COR(255,255,255),0);
 if(ehTime()){
  caixaM(245,348,116,64,CORA(12,6,28,235),COR(250,204,21));
  textoM("SEU TIME",303,364,12,COR(250,204,21),0);
  for(int k=0;k<tamTime;k++){
   if(k==selTimeEtapa)rectM(248,366+k*14,110,14,
    CORA(250,204,21,52));
   if(k<selTimeEtapa)snprintf(buf,sizeof(buf),"%d %s",k+1,
    FICHAS[timeJog[k]].nome);
   else snprintf(buf,sizeof(buf),"%d ?",k+1);
   textoM(buf,303,380+k*14,12,k==selTimeEtapa?
    COR(255,255,255):COR(200,180,230),0);}
  caixaM(599,348,116,64,CORA(12,6,28,235),COR(248,113,113));
  textoM(modo==MODO_PVP?"TIME AMIGO":"TIME CPU",657,364,12,
   COR(248,113,113),0);
  int nOpo=modo==MODO_PVP?selRemotoEtapa:tamTime;
  for(int k=0;k<tamTime;k++){
   if(k<nOpo)snprintf(buf,sizeof(buf),"%d %s",k+1,
    FICHAS[timeCpu[k]].nome);
   else snprintf(buf,sizeof(buf),"%d ?",k+1);
   textoM(buf,657,380+k*14,12,COR(200,180,230),0);}
  if(modo==MODO_VERSUS)textoM("X OUTRO TIME",657,424,11,
   COR(216,180,254),0);
  else if(modo==MODO_ARCADE){
   snprintf(buf,sizeof(buf),"ETAPA 1/%d + CHEFAO",arcadeTotal+1);
   textoM(buf,657,424,11,COR(216,180,254),0);}}
 else if(modo!=MODO_ARCADE&&modo!=MODO_PVP){caixaM(281,348,72,64,CORA(12,6,28,235),COR(139,92,246));
  textoM("OPONENTE",317,368,12,COR(248,113,113),0);
  textoM(FICHAS[cpu].nome,317,388,14,COR(255,255,255),0);
  textoM("X TROCAR",317,405,11,COR(216,180,254),0);}
 textoContornoM("VS",480,442,36,COR(250,204,21),COR(109,40,217));
 if(roleta>0)textoM("ROLETA GIRANDO...",480,460,15,COR(200,180,230),0);
 else if(ehTime()&&modo==MODO_PVP)
  textoM(prontoLocal&&prontoRemoto?"Os dois prontos!":
         prontoLocal?"Esperando o amigo ficar PRONTO...":
         prontoRemoto?"Amigo PRONTO! Complete seu time":
         "Monte seu time em ordem - B desfaz",480,460,15,
         COR(200,180,230),0);
 else if(ehTime()){
  snprintf(buf,sizeof(buf),
   "Lutador %d/%d - L/R roupa - B desfaz",
   selTimeEtapa<tamTime?selTimeEtapa+1:tamTime,tamTime);
  textoM(buf,480,460,15,COR(200,180,230),0);}
 else if(modo==MODO_ARCADE){
  if(arcadeTotal>=6) /* de Assombrado: 6 estilos + espelho */
   snprintf(buf,sizeof(buf),
    "%s -> %s -> %s -> %s -> %s -> %s -> ASSOMBRADO",
    FICHAS[arcadeOrdem[0]].nome,FICHAS[arcadeOrdem[1]].nome,
    FICHAS[arcadeOrdem[2]].nome,FICHAS[arcadeOrdem[3]].nome,
    FICHAS[arcadeOrdem[4]].nome,FICHAS[arcadeOrdem[5]].nome);
  else snprintf(buf,sizeof(buf),
   "%s -> %s -> %s -> %s -> %s -> ASSOMBRADO",
   FICHAS[arcadeOrdem[0]].nome,FICHAS[arcadeOrdem[1]].nome,
   FICHAS[arcadeOrdem[2]].nome,FICHAS[arcadeOrdem[3]].nome,
   FICHAS[arcadeOrdem[4]].nome);
  textoM(buf,480,460,11,COR(200,180,230),0);}
 else if(modo==MODO_PVP)
  textoM(prontoLocal&&prontoRemoto?"Os dois prontos!":
         prontoLocal?"Esperando o amigo ficar PRONTO...":
         prontoRemoto?"Amigo PRONTO! Escolha e aperte A":
         "Escolha lutador e roupa, A = PRONTO",480,460,15,
         COR(200,180,230),0);
 else textoM(modo==MODO_VERSUS?"D-pad num retrato ou cima no ? de chamas":
             "oponente parado, aprenda os golpes",480,460,15,COR(200,180,230),0);
 if(modo==MODO_PVP&&prontoLocal)
  textoM("PRONTO",138,392,24,COR(74,222,128),0);
 if(modo==MODO_PVP&&prontoRemoto)
  textoM("PRONTO",822,392,24,COR(74,222,128),0);
 placaMenuM(350,468,260,52,1);
 if(ehTime()&&modo==MODO_PVP){
  if(selTimeEtapa<tamTime)snprintf(buf,sizeof(buf),
   "CONFIRMAR %d/%d (A)",selTimeEtapa+1,tamTime);
  else snprintf(buf,sizeof(buf),"%s",
   prontoLocal&&prontoRemoto?"COMECANDO...":
   prontoLocal?"AGUARDANDO AMIGO":"PRONTO (A)");
  textoM(buf,480,503,selTimeEtapa<tamTime?24:22,
   COR(255,255,255),0);}
 else if(ehTime()){snprintf(buf,sizeof(buf),
   selTimeEtapa<tamTime-1?"CONFIRMAR %d/%d (A)":"LUTAR! >",
   selTimeEtapa+1,tamTime);
  textoM(buf,480,503,26,COR(255,255,255),0);}
 else textoM(modo==MODO_PVP?(prontoLocal&&prontoRemoto?"COMECANDO...":
        prontoLocal?"AGUARDANDO AMIGO":"PRONTO (A)"):"LUTAR! >",
        480,503,modo==MODO_PVP&&prontoLocal?22:26,COR(255,255,255),0);
 textoM("versao " VERSAO_JOGO,480,533,12,COR(150,130,185),0);
 caixaM(10,496,186,40,CORA(12,6,28,240),COR(250,204,21));
 caixaM(764,496,186,40,CORA(12,6,28,240),COR(248,113,113));
 textoM("JOGADOR",20,512,13,COR(255,255,255),-1);
 textoM(modo==MODO_PVP&&!pvpHost?"2":"1",30,533,28,COR(250,204,21),-1);
 if(selJogador==IDX_ASSOMBRADO)
  retratoSombraM(78,499,40,32,skinJogador);
 else retratoM(selJogador,skinJogador,78,499,40,32,0);
 textoM("VOCE",126,526,15,COR(250,204,21),-1);
 textoM("JOGADOR",940,512,13,COR(255,255,255),1);
 textoM(modo==MODO_PVP&&!pvpHost?"1":"2",930,533,28,COR(248,113,113),1);
 if(cpu==IDX_ASSOMBRADO)retratoSombraM(842,499,40,32,skinCpuDraw);
 else retratoM(cpu,skinCpuDraw,842,499,40,32,1);
 textoM(modo==MODO_TREINO?"OPONENTE":modo==MODO_PVP?"AMIGO":"CPU",834,526,15,COR(248,113,113),1);}
/* paralelogramo inclinado (barras/placas arcade) */
static void paralelogramoM(float x,float y,float w,float h,float incl,u32 c){
 triM(x,y+h,x+incl,y,x+w,y,c);
 triM(x,y+h,x+w,y,x+w-incl,y+h,c);}
/* 0.3.19 cenario com zoom/profundidade/luz, sem esticar e
 * sem asset novo: imagem 16% maior que a tela (corta as
 * bordas), parallax leve contra o ponto medio dos lutadores
 * (1 imagem so, leve pro Old 3DS), halo/cones de luz do
 * palco, piso com perspectiva e brilho, colunas escuras de
 * primeiro plano nas bordas e vinheta */
static void desenharCenarioM(int idx,float shakeX){
 rectM(-180,-100,1320,740,COR(4,3,10)); /* cobre a camera */
 float meio=(lut[0].x+lut[1].x)*0.5f;
 float par=-(meio-200.0f)*0.055f;
 if(par>13)par=13;if(par<-13)par=-13;
 if(fundos){C2D_Image img=C2D_SpriteSheetGetImage(fundos,idx);
  float iw=img.subtex->width,ih=img.subtex->height;
  float dw=TOP_W*1.16f*camZoom,dh=dw*ih/iw;
  desenharFundo(idx,shakeX+par-(dw-TOP_W)/2+camOffX*0.18f,
   -(dh-TOP_H)*0.62f+camOffY*0.10f,dw,dh);}
 /* 0.15.0 palco legivel escuro: veu sobre o cenario inteiro
  * (o desenho do fundo continua la, so recua) */
 rectM(-180,-100,1320,740,CORA(4,2,12,52)); /* veu leve: pixel aparece */
 rectM(-180,330,1320,310,CORA(2,1,8,36)); /* chao mais fundo */
 /* luz do palco: halo central quente + cones laterais */
 elipseM(480-330,66,660,360,CORA(255,205,130,13));
 elipseM(480-230,96,460,300,CORA(255,225,170,10));
 triM(120,0,300,452,20,452,CORA(255,220,160,7));
 triM(840,0,940,452,660,452,CORA(255,220,160,7));
 /* piso: faixa escura + perspectiva convergindo no centro */
 for(int i=0;i<8;i++)rectM(0,452+i*11,960,11,CORA(0,0,0,8+i*5));
 rectM(0,450,960,4,CORA(255,220,150,110));
 elipseM(480-360,438,720,54,CORA(255,214,150,20));
 for(int i=-6;i<=6;i++)
  linhaM(480+i*70,452,480+i*165,540,CORA(255,255,255,20));
 linhaM(0,486,960,486,CORA(255,255,255,28));
 linhaM(0,516,960,516,CORA(255,255,255,20));
 /* 0.4.0 AMBIENTACAO viva por cenario (deterministica pelo
  * frameCena, sem rand no desenho, ~40 primitivas leves) */
 if(idx==1){ /* 0.17.0 Usina VIVA PIXEL: camadas de parallax
   * (feixes par*2 < letreiro par*4 < tubos par*6 < placas
   * par*8 < plateia fundo par*9 < frente par*12 < piso
   * par*15), tudo em blocos quantizados, relogio frameCena
   * (congela no hitstop), excitacao no combo/K.O./impacto */
  float excit=1.0f+(comboHits>=2?0.9f:0)+
   (fase==FASE_FIM_ROUND||fase==FASE_FIM_LUTA?1.2f:0)+
   (hitstop>0?0.7f:0);
  /* feixes varrendo + lampadas em bloco */
  for(int k=0;k<4;k++){float bx=150+k*220+par*2.0f;
   float varre=sinf(frameCena/(90.0f+k*23)+k*1.7f)*120;
   int alfa=hitstop>0?22:8+(k%2)*4;
   triM(bx-16,0,bx+16,0,bx+varre+90,452,CORA(255,220,160,alfa));
   triM(bx-16,0,bx+varre+90,452,bx+varre-90,452,
        CORA(255,220,160,alfa*2/3));
   rectM(bx-14,0,28,12,CORA(255,235,190,hitstop>0?230:150));}
  /* letreiro neon USINA em blocos 3x5 (codigo nosso), com
   * falha deterministica numa letra e moldura segmentada */
  {static const char *letras[5][5]={
    {"101","101","101","101","111"},{"111","100","111","001","111"},
    {"111","010","010","010","111"},{"101","111","111","101","101"},
    {"010","101","111","101","101"}};
   float bloco=18,largT=5*4*bloco-bloco;
   float x0=480-largT/2+par*4.0f,y0=58;
   int falha=(frameCena/26)%23==0;
   for(float sx=x0-54;sx<x0+largT+36;sx+=54){
    if(((int)(sx/54)+frameCena/20)%7==0)continue;
    rectM(sx,y0-36,36,12,CORA(255,45,149,150));
    rectM(sx,y0+5*bloco+12,36,12,CORA(255,45,149,150));}
   for(int li=0;li<5;li++)
    for(int ln=0;ln<5;ln++)for(int col=0;col<3;col++)
     if(letras[li][ln][col]=='1')
      rectM(x0+(li*4+col)*bloco,y0+ln*bloco,bloco-4,bloco-4,
       CORA(255,90,180,(falha&&li==1)?40:215));
   int neon=90+(int)(55*sinf(frameCena/9.0f));
   rectM(x0-90,y0-54,largT+180,5*bloco+108,
    CORA(255,90,40,neon/10));}
  /* tubos neon laterais segmentados com falha + placas de
   * radiacao pixel girando em degraus */
  for(int lado=0;lado<2;lado++){
   float xBase=(lado?906:54)+par*6.0f;
   for(int i=0;i<3;i++){
    u32 cor=i==0?COR(255,45,149):i==1?COR(34,211,238):
     COR(250,204,21);
    if(lado)cor=i==0?COR(34,211,238):i==1?COR(250,204,21):
     COR(255,45,149);
    for(int seg=0;seg<4;seg++){
     int falha=((frameCena/8+lado*3+i*2+seg)%29)==0;
     int alfa=falha?26:130+(int)(55*sinf(
      frameCena/11.0f+i*2.1f+seg+lado));
     rectM(xBase-6,150+i*54+seg*12,12,9,corAlpha(cor,alfa));}}
   float cx=xBase+par*2.0f,cy=356;
   float pulso=0.5f+0.5f*sinf(frameCena/16.0f+lado*1.7f);
   rectM(cx-33,cy-33,66,66,CORA(74,222,128,(int)(14+pulso*20)));
   rectM(cx-24,cy-24,48,48,CORA(16,34,20,220));
   rectM(cx-24,cy-24,48,3,COR(74,222,128));
   rectM(cx-24,cy+21,48,3,COR(74,222,128));
   rectM(cx-24,cy-24,3,48,COR(74,222,128));
   rectM(cx+21,cy-24,3,48,COR(74,222,128));
   int giro=frameCena/14+lado*2;
   for(int i=0;i<3;i++){float a=(giro+i*2.67f)*0.785f;
    float px=cx+cosf(a)*12,py=cy+sinf(a)*12;
    px=(float)((int)(px/3.0f)*3);py=(float)((int)(py/3.0f)*3);
    rectM(px-6,py-6,12,12,
     CORA(74,222,128,(int)(185+pulso*70)));}
   rectM(cx-3,cy-3,6,6,COR(220,252,231));}
  /* plateia 2 fileiras: sprites do jogo, bob quantizado,
   * bracos pra cima em alguns, veu leve entre fileiras */
  for(int fileira=0;fileira<2;fileira++){
   int n=fileira?11:13;
   float altura=fileira?128:96;
   float pes=fileira?586:560;
   float parP=fileira?12.0f:9.0f;
   for(int i=0;i<n;i++){
    float px=(fileira?54+i*86:34+i*74)+par*parP;
    float pulo=fabsf(sinf(frameCena/(17.0f-(i%4)*2)+
     i*1.37f+fileira*0.8f))*(fileira?10:7)*excit;
    pulo=(float)((int)(pulo/3.0f)*3);
    spriteT(i%6,1+(i%5),
     (i+fileira)%5==1?FR_TAUNT:frameIdleClip(i%6,i*11),
     px,pes-pulo,altura,px<480?1:-1,0,1,1,
     COR(24,18,44),fileira?0.45f:0.62f,0);}
   rectM(0,fileira?424:408,960,140,
    CORA(6,4,16,fileira?122:100));}
  /* faixa neon do piso: segmentos no parallax maximo */
  for(float fx=-72+fmodf(par*15.0f,72);fx<1032;fx+=72){
   int aceso=((int)(fx/72)+frameCena/30)%3;
   rectM(fx,482,42,6,aceso==0?CORA(255,45,149,120):
    aceso==1?CORA(34,211,238,90):CORA(250,204,21,70));}}
 else if(idx==2){ /* Corredor do Terror: flicker+poeira+nevoa */
  int fl=(frameCena%97<3||frameCena%61<2)?70:0;
  if(fl)rectM(0,0,960,540,CORA(0,0,0,fl));
  for(int i=0;i<26;i++){float sd=i*149.3f;
   float y=fmodf(frameCena*(0.22f+(i%4)*0.07f)+sd,440);
   float x=fmodf(sd*5.1f,960)+sinf(frameCena/30.0f+i*1.3f)*12;
   circuloM(x,y,1.6f+(i%3)*0.7f,CORA(210,200,220,70));}
  for(int i=0;i<4;i++){float nx=fmodf(frameCena*(0.5f+i*0.17f)+i*270,1250)-180;
   elipseM(nx,404+i*16,340,44,CORA(170,160,200,20));}}
 else{ /* Pratica: scanline + aneis holograficos */
  float sy2=fmodf(frameCena*1.6f,540);
  rectM(0,sy2,960,3,CORA(56,189,248,60));
  rectM(0,sy2+3,960,10,CORA(56,189,248,18));
  for(int i=0;i<3;i++){float r=fmodf(frameCena*0.9f+i*90,270);
   int a=(int)(70*(1-r/270));if(a<0)a=0;
   for(int k=0;k<20;k++){float a1=k*6.2832f/20,a2=(k+1)*6.2832f/20;
    linhaM(480+cosf(a1)*r*1.7f,452+sinf(a1)*r*0.24f,
           480+cosf(a2)*r*1.7f,452+sinf(a2)*r*0.24f,
           CORA(139,92,246,a));}}}
 /* primeiro plano: colunas escuras nas bordas (na frente
  * do lutador no canto, atras do HUD que vem depois) */
 C2D_DrawRectSolid(0,0,0.65f,11,TOP_H,CORA(2,1,8,110));
 C2D_DrawRectSolid(TOP_W-11,0,0.65f,11,TOP_H,CORA(2,1,8,110));
 C2D_DrawRectSolid(11,0,0.65f,4,TOP_H,CORA(2,1,8,55));
 C2D_DrawRectSolid(TOP_W-15,0,0.65f,4,TOP_H,CORA(2,1,8,55));
 /* vinheta lateral */
 for(int i=0;i<6;i++){int a=86-i*14;
  rectM(i*10,0,10,540,CORA(0,0,0,a));
  rectM(960-(i+1)*10,0,10,540,CORA(0,0,0,a));}}
/* faixa de HUD: gradiente escuro no topo e no rodape p/ o
 * HUD ler por cima de qualquer cenario (letreiro incluso) */
static void faixaHudM(void){ /* 0.3.19: mais fina, lutador
 * grande aparece; ainda le por cima de qualquer cenario */
 for(int i=0;i<7;i++)rectM(0,i*10,960,10,CORA(3,2,12,192-i*22));
 for(int i=0;i<5;i++)rectM(0,540-(i+1)*9,960,9,CORA(3,2,12,132-i*20));}
static void barraVidaM(int idx){
 Lutador*l=&lut[idx];
 float frac=(float)l->hp/hpMaxLut(idx);
 if(frac<0)frac=0;if(frac>1)frac=1;
 /* barra inclinada rumo ao timer, moldura metalica */
 float x=idx==0?28:532,w=400,y=16,h=40,incl=idx==0?24:-24;
 paralelogramoM(x-4,y-4,w+8,h+8,incl,COR(178,186,205));
 paralelogramoM(x-2,y-2,w+4,h+4,incl,COR(40,34,58));
 paralelogramoM(x,y,w,h,incl,COR(74,12,16)); /* fundo/dano */
 float fw=w*frac,fx=idx==0?x:x+w-fw;
 u32 cTop=frac>0.5f?COR(150,245,170):frac>0.25f?COR(255,225,110):
          COR(255,120,110);
 u32 cMeio=frac>0.5f?COR(62,205,105):frac>0.25f?COR(245,190,32):
           COR(232,52,52);
 u32 cBase=frac>0.5f?COR(24,130,62):frac>0.25f?COR(170,110,10):
           COR(140,22,28);
 /* 0.21.0 dano fantasma: faixa clara escorrendo ate a vida */
 {float gf=hpFantasma[idx]/hpMaxLut(idx);
  if(gf>frac){float gw=w*gf,gx=idx==0?x:x+w-gw;
   paralelogramoM(gx,y,gw,h,incl,CORA(255,240,210,150));}}
 if(fw>2){paralelogramoM(fx,y,fw,h*0.38f,incl*0.38f,cTop);
  paralelogramoM(fx,y+h*0.38f,fw,h*0.34f,incl*0.34f,cMeio);
  paralelogramoM(fx,y+h*0.72f,fw,h*0.28f,incl*0.28f,cBase);}
 for(int i=1;i<10;i++) /* segmentos da barra */
  rectM(x+w*i/10.0f-1,y,2,h,CORA(0,0,0,80));
 rectM(x,y,w,3,CORA(255,255,255,90)); /* brilho metalico */
 /* energia segmentada embaixo, com stocks (3 segmentos) */
 float ex=idx==0?24:624,ew=312,ey=498,eh=28,ef=l->energia/100.0f;
 if(ef<0)ef=0;if(ef>1)ef=1;
 paralelogramoM(ex-4,ey-4,ew+8,eh+8,idx==0?14:-14,COR(150,162,190));
 paralelogramoM(ex-2,ey-2,ew+4,eh+4,idx==0?14:-14,COR(28,30,52));
 paralelogramoM(ex,ey,ew,eh,idx==0?14:-14,COR(8,16,34));
 for(int seg=0;seg<3;seg++){ /* cada segmento = 1 stock */
  float sx=ex+4+seg*(ew-8)/3.0f,sw=(ew-8)/3.0f-5;
  float sf=ef*3-seg;if(sf<0)sf=0;if(sf>1)sf=1;
  float fillW=sw*sf,fillX=idx==0?sx:sx+sw-fillW;
  if(fillW>2){
   u32 ce=l->energia>=50?COR(255,196,48):COR(56,189,248);
   paralelogramoM(fillX,ey+4,fillW,eh-8,8,ce);
   paralelogramoM(fillX,ey+4,fillW,7,3,CORA(255,255,255,110));}
  /* stock aceso sobre o segmento cheio */
  float cxd=sx+sw/2;
  triM(cxd,ey-16,cxd+9,ey-7,cxd,ey+2,
       sf>=1?COR(255,196,48):CORA(255,255,255,70));
  triM(cxd,ey-16,cxd-9,ey-7,cxd,ey+2,
       sf>=1?COR(220,150,20):CORA(255,255,255,45));}
 char buf[32];snprintf(buf,sizeof(buf),"ENERGIA %d",l->energia);
 rectM(idx==0?ex+6:ex+ew-156,ey+4,150,22,CORA(3,2,12,175));
 textoM(buf,idx==0?ex+14:ex+ew-14,ey+22,17,
        l->energia>=50?COR(255,230,160):COR(190,230,255),idx==0?-1:1);}
static void desenharComandosTopo(void){
 rectM(0,0,960,540,CORA(0,0,0,170));
 caixaM(90,54,780,432,CORA(14,7,30,238),COR(250,204,21));
 textoM("COMANDOS",480,102,42,COR(250,204,21),0);
 const char*linhas[18]={
  "Tras defende alto/medio - baixo+tras defende baixo",
  "Frente frente + segurar = corrida - soltar derrapa",
  "Corrida+cima pulo longo - cima rapido baixo - segurar alto",
  "Tras tras = dash pra tras invulneravel curto - pouso recupera",
  "A soco - B chute - X esp. - Y provocacao (pato/bla-bla)",
  "Agachado+A/B baixo - chute em pe alto - buffer 8f",
  "Baixo+X = golpe forte (50) - CIMA+X = golpe unico:",
  "DARKNESS Teleporte (20) - BATUTA Agarrao/Ombrada punk",
  "NUSCAS Lag programador (25) - PIU Rima - MUSHI Escudo (25)",
  "ALEX dramatico: Cabecada / Upper (cima+X)",
  "FRENTE+X / TRAS+X = golpe direcional (20 cada):",
  "DARKNESS Garra das Trevas / Passo Sombrio",
  "BATUTA Cabecada punk / Rugido gutural",
  "NUSCAS lerdo: Teclado Voador / Backup (+energia)",
  "PIU Pandeiro no beat / Trompete no beat",
  "MUSHI talento/programacao: Punho Voltaico",
  "ALEX dramatico: Soco Avancando / Guarda Recuada",
  "ASSOMBRADO: X alterna a silhueta e usa o poder dela",
  };
 for(int i=0;i<18;i++)
  textoM(linhas[i],480,120+i*17,(i==6||i==10)?21:19,
         (i==6||i==10)?COR(250,204,21):
         (i>=7)?COR(216,180,254):COR(255,255,255),0);
 placaMenuM(380,428,200,48,1);
 textoM("VOLTAR (B)",480,461,26,COR(255,255,255),0);}

/* 0.3.8 hitbox do treino (so MODO_TREINO + opcao ligada).
 * Caixas derivadas das regras reais de acerto, em px da tela de
 * cima convertidos p/ coordenadas do Mobile (x*2.4, y*2.25):
 * hurtbox verde meia-largura 14 e altura 100 (centro a 52 do pe);
 * pushbox amarela meia-largura 17 (separacao de 34 no chao);
 * ataque vermelho: borda em alcance-14 (encosta na hurtbox bem
 * quando |dist|<alcance, como no acerto) e meia-altura 10 no
 * centro 52 (sobrepoe quando |dy|<60); projetil meia 8x12
 * (sobrepoe quando |dx|<22 e |dy|<62, como no acerto). */
static void caixaHitM(float cx,float pe,float meiaL,float base,float alt,
 u32 fundo,u32 borda){
 float x=(cx-meiaL)*2.4f,y=452-(pe+base+alt)*2.25f;
 caixaM(x,y,meiaL*4.8f,alt*2.25f,fundo,borda);}
static void desenharHitboxes(void){
 if(modo!=MODO_TREINO||!optHitbox)return;
 /* 0.9.0: as caixas DESENHADAS sao as da colisao (clip atual):
  * verde = hurtbox, azul = pushbox, vermelho =
  * hitbox do quadro ativo / projetil; rotulo = clip e quadro */
 for(int i=0;i<2;i++){Lutador*l=&lut[i];int clipId,qi;
  const ClipQuadro*cq=quadroAtual(i,&clipId,&qi);
  float pm=pushMeiaLargura(i);
  caixaHitM(l->x,l->y,pm,0,100,CORA(80,160,255,26),CORA(80,160,255,190));
  Caixa h=hurtboxAtual(i); (void)cq;
  float cxh=l->x+(l->virado>=0?(h.x0+h.x1)/2.0f:-(h.x0+h.x1)/2.0f);
  caixaHitM(cxh,l->y,(h.x1-h.x0)/2.0f,h.y0,h.y1-h.y0,
            CORA(74,222,128,70),COR(74,222,128));
  char buf[48];snprintf(buf,sizeof(buf),"%s %d/%d",
   CLIPS[clipId].nome,qi+1,CLIPS[clipId].n);
  textoM(buf,l->x*2.4f,452-(l->y+h.y1+8)*2.25f,15,
         COR(134,239,172),0);}
 for(int i=0;i<2;i++){Lutador*l=&lut[i];Caixa hit;
  if(!hitboxAtual(i,&hit,1))continue;
  float cxh=l->x+(l->virado>=0?(hit.x0+hit.x1)/2.0f:
                  -(hit.x0+hit.x1)/2.0f);
  caixaHitM(cxh,l->y,(hit.x1-hit.x0)/2.0f,hit.y0,hit.y1-hit.y0,
            CORA(235,60,60,l->atkTocou?50:110),COR(235,60,60));}
 for(int i=0;i<2;i++)if(proj[i].ativo)
  caixaHitM(proj[i].x,proj[i].y-52,13,39,26,
            CORA(235,60,60,110),COR(235,60,60));
 caixaM(255,476,450,28,CORA(10,5,24,200),COR(139,92,246));
 textoM("verde corpo - azul empurrao - vermelho ataque",
        480,496,16,COR(255,255,255),0);}
/* HUD de time (2 VS 2 / 3 VS 3): os dois times em mini
 * retratos sob os nomes; atual com borda dourada/vermelha,
 * quem ja caiu escuro e riscado */
static void desenharTimesHud(void){
 if(!ehTime())return;
 char buf[64];
 if(modo==MODO_ARCADE)snprintf(buf,sizeof(buf),
  "ARCADE %s - ETAPA %d/%d",formatoNome(),
  arcadeIdx+1,arcadeTotal+1);
 else snprintf(buf,sizeof(buf),"%s %s",
  modo==MODO_PVP?"VS JOGADOR":"VS CPU",formatoNome());
 textoM(buf,480,96,17,COR(250,204,21),0);
 float largChip=(324.0f-(tamTime-1)*4)/tamTime;
 for(int lado=0;lado<2;lado++){
  const int*time=lado==0?timeJog:timeCpu;
  const int*skins=lado==0?skinTimeJog:skinTimeCpu;
  int idxAtual=lado==0?timeIdxJog:timeIdxCpu;
  for(int k=0;k<tamTime;k++){
   float x=(lado==0?28:608)+k*(largChip+4);
   caixaM(x,130,largChip,42,CORA(12,6,28,205),
    k==idxAtual?(lado==0?COR(250,204,21):COR(248,113,113)):
    COR(90,70,130));
   if(k==idxAtual){int pulso=90+(int)(70*sinf(frame/8.0f));
    caixaM(x-2,128,largChip+4,46,CORA(0,0,0,0),
     corAlpha(lado==0?COR(250,204,21):COR(248,113,113),pulso));}
   if(time[k]==IDX_ASSOMBRADO)retratoSombraM(x+3,133,34,36,skins[k]);
   else retratoM(time[k],skins[k],x+3,133,34,36,lado);
   textoM(FICHAS[time[k]].nome,x+40,156,
    strlen(FICHAS[time[k]].nome)>8?11:13,
    k<idxAtual?COR(170,160,180):COR(255,255,255),-1);
   if(k<idxAtual){rectM(x,130,largChip,42,CORA(0,0,0,150));
    linhaM(x+39,151,x+largChip-3,151,COR(235,60,60));
    textoM("X",x+20,160,26,COR(235,60,60),0);}}}}
/* 0.6.0 TELA VS cheia (960x540 virtual = 400x240 sem faixa):
 * os dois frente a frente, cenario e pontos do Arcade. */
static void desenharVsTopo(void){
 char buf[96];float entra=(110-faseTimer)/22.0f;
 if(entra>1)entra=1;if(entra<0)entra=0;
 fundoMenuM();
 triM(0,0,560,0,400,540,CORA(88,36,150,120)); /* metade roxa */
 triM(560,0,960,0,960,540,CORA(120,20,30,110)); /* metade vermelha */
 linhaM(560,0,400,540,COR(250,204,21));
 for(int i=0;i<2;i++){Lutador*l=&lut[i];
  float cx=i==0?250-(1-entra)*260:710+(1-entra)*260;
  int vir=i==0?1:-1;
  elipseM(cx-130,84,260,368,corAlpha(
   l->assombrado?SOMBRA_SKINS[l->skinSombra].brilho:
   FICHAS[l->quem].corProj,44));
  if(l->assombrado)sombraChefaoM(cx,452,370,vir,1,1,0,0,
   l->skinSombra,255);
  else spriteT(l->quem,l->skin,frameIdleClip(l->quem,i*17),cx,452,370,
   vir,0,1,1,COL_WHITE,0,0);
  rectM(cx-190,452,380,58,CORA(5,3,16,205));
  {const char*nomeVs=l->assombrado?"ASSOMBRADO":
    FICHAS[l->quem].completo;
   textoM(nomeVs,cx,486,strlen(nomeVs)>18?23:27,
    COR(255,255,255),0);}
  textoM(l->assombrado?"O CHEFAO":FICHAS[l->quem].titulo,
   cx,506,16,COR(216,180,254),0);
  if(ehTime()){const int*time=i==0?timeJog:timeCpu;
   if(tamTime==2)snprintf(buf,sizeof(buf),"%s + %s",
    FICHAS[time[0]].nome,FICHAS[time[1]].nome);
   else snprintf(buf,sizeof(buf),"%s + %s + %s",
    FICHAS[time[0]].nome,FICHAS[time[1]].nome,
    FICHAS[time[2]].nome);
   rectM(cx-190,420,380,26,CORA(5,3,16,190));
   textoM(buf,cx,438,16,i==0?COR(250,204,21):COR(248,113,113),0);}}
 textoContornoM("VS",480,292,110,COR(250,204,21),COR(90,40,0));
 if(arcadeEtapaFinal()&&ehTime())
  textoM("ETAPA FINAL - CHEFAO NO FIM",480,84,34,COR(235,60,60),0);
 else if(chefaoAtivo)textoM("CHEFAO FINAL",480,84,40,COR(235,60,60),0);
 else if(modo==MODO_ARCADE){snprintf(buf,sizeof(buf),
   "ARCADE %s - ETAPA %d/%d",formatoNome(),
   arcadeIdx+1,arcadeTotal+1);
  textoM(buf,480,70,30,COR(250,204,21),0);}
 else if(ehTime()){snprintf(buf,sizeof(buf),"VS CPU %s",
   formatoNome());
  textoM(buf,480,70,34,COR(250,204,21),0);}
 else textoM(attractAtivo?"DEMONSTRACAO":
  modo==MODO_TREINO?"TREINO":"VS CPU 1 VS 1",480,70,34,
  COR(250,204,21),0);
 textoM(cenarioAtual==1?"USINA DO METAL":cenarioAtual==2?
  "CORREDOR DO TERROR":"PRATICA",480,104,20,COR(216,180,254),0);
 if(modo==MODO_ARCADE&&!attractAtivo){
  snprintf(buf,sizeof(buf),"PONTOS %06d",pontosArcade);
  textoM(buf,480,140,22,COR(250,204,21),0);}
 if(!attractAtivo)textoM("A pula",480,532,15,COR(170,155,205),0);}
static void desenharLutaTopo(void){
 /* 0.17.0 camera SO frente/tras: zoom fixo 1 (sem aproximar/
  * afastar), sem subir no pulo, segue o ponto medio na
  * horizontal com zona morta e offset quantizado (pixel
  * firme); shake deterministico proporcional ao dano, no
  * sentido do golpe, oscilando em tempo real (frame). */
 float sx=shake>0?sinf(frameCena*1.9f)*shake*0.55f:0;
 float sy=shake>0?cosf(frameCena*2.3f)*shake*0.30f:0;
 {float meioV=(lut[0].x+lut[1].x)*1.2f; /* virtual 960 */
  float offAlvo=-(meioV-480.0f)*0.42f;
  if(offAlvo>64)offAlvo=64;if(offAlvo<-64)offAlvo=-64;
  float erro=offAlvo-camOffXSuave;
  if(erro>7||erro<-7)camOffXSuave+=erro*0.07f;
  camZoom=1.0f;camZoomSuave=1.0f;
  camOffX=(float)((int)((camOffXSuave+sx*2.4f)/3.0f)*3);
  camOffY=9.0f+(float)((int)(sy*2.25f/3.0f)*3);}
 C2D_SceneBegin(topTarget);
 desenharCenarioM(cenarioAtual,sx);
 /* sombra de contato estilo SNK: curta, escura, colada nos
  * pes; encolhe/clareia com a altura, alarga no pouso/queda.
  * 0.3.19: maior (lutador grande) + brilho da cor dele no
  * piso, como luz do palco refletindo */
 for(int i=0;i<2;i++){Lutador*l=&lut[i];
  float cx=l->x*2.4f,alt=l->y/112.0f;if(alt>1)alt=1;
  /* 0.19.0 sombra suave em camadas de alfa, encolhe/clareia
   * com a altura do pulo (referencia de onde vai pousar) */
  float larg=(76-alt*46)*(alturaLutador(l->quem)/350.0f)*
   (l->quem==3?0.86f:1.0f); /* 0.20.0 Batuta sem bonus */
  int aBase=132-(int)(alt*78);
  if(l->puloTimer>0||l->pousoTimer>0){larg*=1.12f;aBase+=16;}
  if(l->quedaTimer>0)larg*=1.32f;
  if(aBase>172)aBase=172;
  elipseM(cx-larg*1.15f,440,2.3f*larg,24,
   corAlpha(l->assombrado?SOMBRA_SKINS[l->skinSombra].brilho:
            FICHAS[l->quem].corProj,16));
  elipseM(cx-larg*1.18f,441,2.36f*larg,23,CORA(0,0,0,aBase/7));
  elipseM(cx-larg,442,2*larg,21,CORA(0,0,0,aBase/4));
  elipseM(cx-larg*0.66f,445,2*larg*0.66f,16,CORA(0,0,0,aBase/2));
  elipseM(cx-larg*0.40f,448,2*larg*0.40f,11,CORA(0,0,0,aBase));}
 for(int i=1;i>=0;i--){Lutador*l=&lut[i];int pose=l->pose;
  int fimRound=(fase==FASE_FIM_ROUND||fase==FASE_FIM_LUTA);
  if(fimRound){
   if(vencedorRound==i)pose=POSE_VITORIA;
   else if(vencedorRound==1-i)pose=POSE_HIT;}
  /* de frente um pro outro: virado aponta pro oponente (no fim
   * do round/luta, sempre olhando pro outro, mesmo se cruzou) */
  int viradoDraw=fimRound?(lut[1-i].x>=l->x?1:-1):l->virado;
  float altura=alturaLutador(l->quem);
  float cx=l->x*2.4f,pes=452-l->y*2.25f;
  float escX=1,escY=1,deslX=0,bob=0,inclinacao=0;int flash=0;
  const AnimPerfil*an=&ANIMS[l->quem]; /* movimentacao propria */
  u32 tintCor=COL_WHITE;float tintForca=0;
  int dirMov=l->movDir?l->movDir:(l->vx>0.5f?1:l->vx<-0.5f?-1:viradoDraw);
  if(fimRound&&vencedorRound==1-i){ /* K.O.: cai e fica no chao */
   float prog=fase==FASE_FIM_LUTA?1.0f:(100-faseTimer)/38.0f;
   if(prog<0)prog=0;if(prog>1)prog=1;
   escY=1;escX=1;deslX=-viradoDraw*30*prog;
   pes=452-(l->y*2.25f)*(1-prog);
   if(prog>0.72f){float a=(prog-0.72f)/0.28f; /* poeira do impacto */
    elipseM(cx-70,438,52,16,CORA(198,178,150,(int)(110*a)));
    elipseM(cx+22,440,58,14,CORA(198,178,150,(int)(90*a)));}}
  else if(fimRound&&vencedorRound==i)
   bob=fabsf(sinf(frame/7.0f))*7.0f; /* vitoria pulando */
  else if(l->puloTimer>0){ /* impulso: squash agachando */
   float q=(float)(MECANICAS[l->quem].puloImpulso-l->puloTimer)/
    MECANICAS[l->quem].puloImpulso;
   escY=1-(0.08f+0.09f*q)*an->esmag;escX=1+(1-escY)*0.95f;
   deslX=dirMov*4*q;inclinacao=dirMov*an->leanAndar*1.3f*q;}
  else if(l->pousoTimer>0){ /* pouso: compressao breve */
   float q=l->pousoTimer/5.0f;escY=1-0.15f*q*an->esmag;
   escX=1+0.13f*q*an->esmag;}
  else if(l->quedaTimer>0){ /* caiu: desliza, chao, levanta */
   if(l->quedaTimer>36){escY=1-0.38f*an->esmag;escX=1+0.18f*an->esmag;
    deslX=-viradoDraw*18*an->recuoVisual;}
   else if(l->quedaTimer>14){escY=1-0.58f*an->esmag;
    if(escY<0.30f)escY=0.30f;escX=1+0.28f*an->esmag;
    deslX=-viradoDraw*26*an->recuoVisual;}
   else{float r=1-l->quedaTimer/14.0f;
    escY=1-(0.55f-0.55f*r)*an->esmag;escX=1+(0.25f-0.25f*r)*an->esmag;
    deslX=-viradoDraw*26*(1-r)*an->recuoVisual;}}
  else if(l->quedaPendente){inclinacao=-viradoDraw*16;
   escY=1.06f;escX=0.94f;deslX=-viradoDraw*10;
   flash=l->hitstun>7;}
  else if(l->hitstun>0){ /* reacao diferente por golpe */
   float k=l->hitstun/13.0f;if(k>1)k=1;
   deslX=-viradoDraw*(l->reacaoTipo==0?6:l->reacaoTipo==1?11:14)*k
         *an->recuoVisual+sinf(frame*2.1f)*2.0f*k;
   inclinacao=-viradoDraw*(l->reacaoTipo==0?9:l->reacaoTipo==1?17:21)*k
              *an->recuoVisual;
   if(l->reacaoTipo==0){escX=1-0.04f*k*an->esmag;
    escY=1+0.02f*k*an->esmag;flash=l->hitstun>6;}
   else if(l->reacaoTipo==1){escY=1-0.09f*k*an->esmag;
    escX=1+0.06f*k*an->esmag;flash=l->hitstun>8;}
   else{escY=1-0.05f*k*an->esmag;escX=1+0.04f*k*an->esmag;
    flash=l->hitstun>8;}}
  else if(l->blockstun>0){ /* defesa: recua atras da guarda */
   float k=l->blockstun/8.0f;deslX=-viradoDraw*7*k;escY=0.98f;
   inclinacao=-viradoDraw*10*k;}
  else if(l->y>0){ /* fases do pulo: subida/apice/queda */
   if(l->vy>2.6f){escY=1+0.07f*an->esticPulo;escX=1-0.07f*an->esticPulo;
    deslX=dirMov*5;inclinacao=dirMov*an->leanCorrida*0.75f;}
   else if(l->vy>-2.6f){escY=1-0.03f*an->esmag;escX=1+0.03f*an->esmag;
    deslX=dirMov*3;inclinacao=dirMov*an->leanAndar;}
   else{escY=1+0.05f*an->esticPulo;escX=1-0.05f*an->esticPulo;
    deslX=dirMov*6;inclinacao=dirMov*an->leanCorrida;}}
  else if(l->atkTimer>0&&l->atkTotal>0){ /* golpe fluido:
    * antecipacao pra tras, arco pra frente, recuo suave */
   int dec=l->atkTotal-l->atkTimer;
   float amp=pose==POSE_CHUTE?19:pose==POSE_SOCO?15:11;
   if(dec<l->atkStartup){ /* antecipacao durante o startup */
    float q=l->atkStartup?(float)dec/l->atkStartup:1;
    deslX=-viradoDraw*5*(1-q);inclinacao=-viradoDraw*11*(1-q);
    escY=0.96f+0.04f*q;escX=0.97f+0.03f*q;}
   else{float pr=(float)dec/l->atkTotal;
    deslX=viradoDraw*amp*0.62f*sinf(3.1416f*pr);
    inclinacao=viradoDraw*15*sinf(3.1416f*pr);
    escX=1+0.06f*sinf(3.1416f*pr);escY=1-0.02f*sinf(3.1416f*pr);}}
  else if(l->tauntTimer>0){bob=sinf(frame/5.0f)*4.0f;
   escY=1+0.03f*sinf(frame/5.0f);}
  else if(l->andando&&l->y==0){
   if(l->correndo||l->dashTimer>0){ /* corrida KOF/Iori: tronco
     * inclinado pra frente, bob rapido das pernas */
    deslX=dirMov*6;inclinacao=dirMov*an->leanCorrida;
    escY=1-0.04f*an->esmag;
    escX=1+0.05f*an->esmag;
    bob=fabsf(sinf(frame*0.78f*an->bobVel+i*1.7f))*an->bobAmp;}
   else if(dirMov==viradoDraw){deslX=viradoDraw*3;
    inclinacao=viradoDraw*an->leanAndar;
    escY=0.99f;bob=fabsf(sinf(frame*0.45f*an->bobVel+i*1.7f))
     *an->bobAmp*0.55f;}
   else{deslX=-viradoDraw*4;inclinacao=-viradoDraw*an->leanAndar*1.15f;
    escX=0.98f;
    bob=fabsf(sinf(frame*0.45f*an->bobVel+i*1.7f))*an->bobAmp*0.42f;}}
  else if(l->skidTimer>0&&l->y==0){ /* derrapada da corrida */
   deslX=viradoDraw*7;inclinacao=viradoDraw*12;escY=0.96f;escX=1.04f;}
  else if(pose==POSE_IDLE&&l->y==0){
   bob=fabsf(sinf((frame+i*17)/9.0f*an->bobVel))*an->bobAmp*0.62f;
   escY=1+0.015f*an->esmag*sinf((frame+i*17)/9.0f*an->bobVel);
   inclinacao=viradoDraw*2.5f*sinf((frame+i*17)/16.0f*an->bobVel);}
  /* ---- 0.9.0 CLIP MUGEN: frame/offset/escala/inclinacao/
   * smear vem do quadro do clip (eixo nos pes); o desenho
   * carrega o movimento, sem deslize suave entre quadros ---- */
  int clipIdDraw,qiDraw;
  const ClipQuadro*cq=quadroAtual(i,&clipIdDraw,&qiDraw);
  int poseDraw=cq->frame;
  deslX=cq->dx*viradoDraw*2.4f;
  bob=-cq->dy*2.25f;
  escX=cq->escX/100.0f;escY=cq->escY/100.0f;
  inclinacao=cq->incl*viradoDraw;
  if(fimRound&&vencedorRound==1-i){ /* K.O. poeira no impacto */
   float prog=fase==FASE_FIM_LUTA?1.0f:(100-faseTimer)/38.0f;
   if(prog>0.72f){float a=(prog-0.72f)/0.28f;
    elipseM(cx-70,438,52,16,CORA(198,178,150,(int)(110*a)));
    elipseM(cx+22,440,58,14,CORA(198,178,150,(int)(90*a)));}}
  /* quantiza tudo: nada desliza suave entre quadros */
  /* 0.19.0 flash so no frame do contato (1 frame) */
  flash=(frame==l->flashFrame);
  /* 0.21.0 golpe baixo le agachado: corpo abaixa (pes no
   * chao), punho/pe na altura das pernas da hitbox. No PvP
   * o convidado deriva da flag agachado do snapshot. */
  if(l->atkTimer>0&&(l->atkAltura==1||l->agachado)&&
     (l->atkTipo==POSE_SOCO||l->atkTipo==POSE_CHUTE)){
   escY*=l->atkTipo==POSE_CHUTE?0.72f:0.78f;escX*=1.06f;}
  escX=roundf(escX*100)/100.0f;escY=roundf(escY*100)/100.0f;
  bob=roundf(bob);inclinacao=roundf(inclinacao/2)*2;
  deslX=roundf(deslX/2)*2;
  int sombra=l->assombrado;
  const SombraSkin*skS=&SOMBRA_SKINS[l->skinSombra];
  /* 0.3.16: so durante o golpe (atkTimer cobre soco/chute/
   * especial/unico/direcional, do startup a recovery) ele
   * vira a silhueta do dono do golpe; o resto e sombra */
  int sombraGolpe=sombra&&l->atkTimer>0&&!fimRound;
  if(sombra){ /* aura da skin pulsante; acende no golpe */
   float pulso=1+0.05f*sinf(frame/7.0f);
   elipseM(cx+deslX-altura*0.26f*pulso,pes-altura*1.03f-bob,
           altura*0.52f*pulso,altura*1.06f,
           sombraGolpe?corAlpha(skS->brilho,60):
           corAlpha(skS->aura,48));
   elipseM(cx+deslX-altura*0.21f,pes-altura*0.98f-bob,
           altura*0.42f,altura*1.0f,CORA(5,0,14,70));}
  /* detalhe proprio de cada um (idle/andar/correr) */
  if(!sombra&&!fimRound&&l->y==0&&l->atkTimer==0&&l->hitstun==0){
   if(l->quem==0) /* Darkness: aura roxa suave */
    elipseM(cx+deslX-altura*0.24f,pes-altura*0.98f-bob,
            altura*0.48f,altura*1.0f,CORA(147,82,255,26));
   else if(l->quem==2&&(frame+i*29)%61<2){ /* Nuscas: glitch */
    deslX+=(frame%2?3.5f:-3.5f);tintCor=COR(74,222,128);tintForca=0.28f;}
   else if(l->quem==3){ /* Piu: notinhas musicais flutuando */
    for(int n=0;n<2;n++){float nx=cx+deslX+viradoDraw*(34+n*22);
     float ny=pes-altura*0.78f-bob+sinf(frame/6.0f+n*2.1f)*7;
     elipseM(nx-7,ny,15,11,CORA(56,189,248,190));
     linhaM(nx+7,ny+3,nx+7,ny-17,CORA(56,189,248,190));
     linhaM(nx+7,ny-17,nx+15,ny-12,CORA(56,189,248,190));}}
   else if(l->quem==4&&(frame+i*23)%57<7){ /* Mushi: faisca eletrica */
    float ex=cx+deslX+viradoDraw*30,ey=pes-altura*0.62f-bob;
    linhaM(ex,ey,ex+viradoDraw*13,ey-9,COR(255,220,60));
    linhaM(ex+viradoDraw*13,ey-9,ex+viradoDraw*7,ey+3,COR(255,255,255));
    linhaM(ex+viradoDraw*7,ey+3,ex+viradoDraw*20,ey+8,COR(255,220,60));}}
  /* rastro (afterimage): corrida, dash e queda rapida */
  int rastro=!fimRound&&((l->andando&&l->y==0&&
    (l->correndo||l->dashTimer>0))||(l->y>0&&l->vy<-11.0f));
  if(rastro)for(int g=2;g>=1;g--){
   if(sombra&&!sombraGolpe) /* rastro da sombra, sem lutador */
    sombraChefaoM(cx+deslX-dirMov*g*26,pes-bob,altura,viradoDraw,
                  escX,escY,inclinacao,0,l->skinSombra,g==1?120:75);
   else spriteT(l->quem,l->skin,poseDraw,cx+deslX-dirMov*g*26,pes-bob,
           altura,viradoDraw,0,escX,escY,
           sombra?skS->borda:FICHAS[l->quem].corProj,
           g==1?0.36f:0.55f,inclinacao);}
  /* 0.4.0 REFLEXO no piso: espelhado, achatado e tingido
   * (Assombrado reflete a sombra; no golpe, a silhueta) */
  if(!fimRound||vencedorRound==i){
   float pesRef=452+l->y*2.25f-bob*0.3f;
   if(sombra&&!sombraGolpe)
    sombraChefaoM(cx+deslX,pesRef,altura,viradoDraw,escX,
     -0.34f*escY,inclinacao,0,l->skinSombra,52);
   else spriteT(l->quem,l->skin,poseDraw,cx+deslX,pesRef,altura,
     viradoDraw,0,escX,-0.34f*escY,
     sombra?skS->tint:COR(24,18,38),sombra?0.93f:0.62f,inclinacao);
   for(int v=0;v<4;v++)rectM(cx+deslX-altura*0.42f,452+v*14,
    altura*0.84f,14,CORA(6,4,14,54-v*12));} /* vela em degrade */
  /* 0.9.0 SMEAR do quadro do clip: fantasma esticado atras
   * (golpe/correr/cair), na cor do lutador */
  if(cq->smear&&!(sombra&&!sombraGolpe))
   spriteT(l->quem,l->skin,poseDraw,
    cx+deslX-viradoDraw*18,pes-bob+4,altura,viradoDraw,0,
    escX*1.22f,escY*0.97f,
    sombra?skS->borda:FICHAS[l->quem].corProj,0.42f,inclinacao);
  if(sombra&&!sombraGolpe) /* forma padrao: pessoa em guarda */
   sombraChefaoM(cx+deslX,pes-bob,altura,viradoDraw,escX,escY,
                 inclinacao,flash,l->skinSombra,255);
  else{ /* durante o golpe: silhueta escura do dono do golpe */
   if(sombra&&!flash){tintCor=skS->tint;tintForca=0.93f;}
   if(sombra&&!flash){ /* borda colorida da silhueta no golpe */
    const float off[4][2]={{-3,0},{3,0},{0,-3},{0,3}};
    for(int k=0;k<4;k++)
     spriteT(l->quem,l->skin,poseDraw,cx+deslX+off[k][0],
      pes-bob+off[k][1],altura,viradoDraw,0,escX,escY,
      skS->borda,0.9f,inclinacao);}
   spriteT(l->quem,l->skin,poseDraw,cx+deslX,pes-bob,altura,viradoDraw,
           flash,escX,escY,tintCor,tintForca,inclinacao);
   if(sombra)olhosSombraM(cx+deslX,pes-bob-altura*0.86f*escY,
    viradoDraw,1,l->skinSombra);}
  /* arco de movimento do golpe nos frames ativos */
  if(l->atkTimer>0&&l->atkTotal>0&&pose!=POSE_ESPECIAL){
   int dec=l->atkTotal-l->atkTimer;
   if(dec>=l->atkStartup&&dec<l->atkStartup+l->atkActive){
    float pr=l->atkActive>1?
     (float)(dec-l->atkStartup)/(l->atkActive-1):0.5f;
    float cyA=pes-altura*(pose==POSE_CHUTE?0.36f:0.68f);
    float raio=altura*(pose==POSE_CHUTE?0.25f:0.19f);
    float aC=viradoDraw>0?-1.15f+pr*2.0f:4.29f-pr*2.0f;
    arcoM(cx+deslX+viradoDraw*16,cyA,raio,aC-0.42f,aC+0.42f,
          CORA(255,240,200,175),4.5f);
    arcoM(cx+deslX+viradoDraw*16,cyA,raio*0.78f,aC-0.36f,aC+0.36f,
          corAlpha(FICHAS[l->quem].corProj,150),3.5f);}}
  /* especial carregando na antecipacao (brilho na mao) */
  if(l->atkTimer>0&&pose==POSE_ESPECIAL&&
     l->atkTotal-l->atkTimer<l->atkStartup){
   {float gx=cx+deslX+viradoDraw*52,gy=pes-altura*0.62f;
    float gp=30+(frame%3)*5; /* chama alongada carregando */
    triM(gx+viradoDraw*gp,gy,gx-viradoDraw*gp*0.4f,gy-gp*0.42f,
         gx-viradoDraw*gp*0.9f,gy,
         corAlpha(FICHAS[l->quem].corProj,90));
    triM(gx+viradoDraw*gp,gy,gx-viradoDraw*gp*0.9f,gy,
         gx-viradoDraw*gp*0.4f,gy+gp*0.42f,
         corAlpha(FICHAS[l->quem].corProj,90));
    triM(gx+viradoDraw*gp*0.55f,gy,gx,gy-gp*0.22f,
         gx-viradoDraw*gp*0.45f,gy,
         corAlpha(FICHAS[l->quem].corProj,190));
    triM(gx+viradoDraw*gp*0.55f,gy,gx-viradoDraw*gp*0.45f,gy,
         gx,gy+gp*0.22f,corAlpha(FICHAS[l->quem].corProj,190));}}
  /* arco de guarda na defesa */
  if(l->blockstun>0){
   float a0=viradoDraw>0?-1.15f:1.99f,a1=viradoDraw>0?1.15f:4.29f;
   arcoM(cx+deslX,pes-altura*0.52f,altura*0.34f,a0,a1,
         CORA(196,132,255,205),4.5f);
   arcoM(cx+deslX,pes-altura*0.52f,altura*0.29f,a0,a1,
         CORA(255,255,255,130),3.0f);}
  if(l->lagTimer>0){float lagY=452-alturaLutador(l->quem)-52;
   if(lagY<84)lagY=84; /* nao some atras do HUD */
   caixaM(l->x*2.4f-62,lagY,124,34,
          CORA(8,32,20,225),COR(74,222,128));
   textoM("CARREGANDO...",l->x*2.4f,lagY+24,15,
          COR(134,239,172),0);}
  if(l->escudoTimer>0){float altE=alturaLutador(l->quem);
   float cx2=l->x*2.4f,topo=452-altE-l->y*2.25f;
   elipseM(cx2-88,topo-16,176,altE+16,CORA(96,200,255,42));
   for(int k=0;k<8;k++){float a1=k*6.2832f/8,a2=(k+1)*6.2832f/8;
    linhaM(cx2+cosf(a1)*88,topo+altE/2+sinf(a1)*(altE/2+8),
           cx2+cosf(a2)*88,topo+altE/2+sinf(a2)*(altE/2+8),
           COR(125,211,252));}}
  if(l->overclockTimer>0)
   textoM("OVERCLOCK!",l->x*2.4f,
          fmaxf(96.0f,452-alturaLutador(l->quem)-56-l->y*2.25f),17,
          COR(255,220,60),0);}
 for(int i=0;i<2;i++){if(!proj[i].ativo)continue;
  float px=proj[i].x*2.4f,py=452-proj[i].y*2.25f;
  int quem=lut[proj[i].dono].quem;
  if(quem==2){caixaM(px-42,py-32,84,64,COR(8,32,20),COR(74,222,128));
   rectM(px-42,py-32,84,16,COR(22,101,52));
   circuloM(px-32,py-24,5,COR(220,38,38));circuloM(px-17,py-24,5,COR(250,204,21));
   rectM(px-32,py-9,42,5,COR(134,239,172));
   rectM(px-22,py+2,52,5,COR(134,239,172));
   rectM(px-32,py+13,30,5,COR(134,239,172));
   rectM(px+2,py+10,44,22,COR(220,38,38));
   textoM("ERRO",px+24,py+26,15,COR(255,255,255),0);continue;}
  if(quem==3){circuloM(px,py,40,CORA(56,189,248,90));
   elipseM(px-18,py-5,36,23,COR(250,204,21));
   linhaM(px+14,py+2,px+14,py-44,COR(56,189,248));
   triM(px+14,py-44,px+38,py-36,px+14,py-26,COR(56,189,248));continue;}
  if(quem==4){int dir=proj[i].vx>=0?1:-1; /* raio cibernetico */
   circuloM(px,py,40,CORA(96,200,255,80));
   float pts[7][2]={{-44,0},{-18,-21},{-5,-5},{16,-26},{5,3},{26,10},{46,0}};
   for(int k=0;k<6;k++){
    linhaM(px+dir*pts[k][0],py+pts[k][1],px+dir*pts[k+1][0],py+pts[k+1][1],
           COR(255,220,60));
    linhaM(px+dir*pts[k][0],py+pts[k][1]+5,px+dir*pts[k+1][0],
           py+pts[k+1][1]+5,COR(255,255,255));}
   circuloM(px,py,10,COR(255,255,255));continue;}
  if(quem==0){int dirp=proj[i].vx>=0?1:-1;
   /* 0.18.0 MAGIA DO DARKNESS: chama/garra das trevas
    * ALONGADA, nao bola roxa. Linguas de chama tremulando
    * atras, corpo escuro comprido e fino, 3 garras curvadas
    * na frente e nucleo violeta alongado. So desenho:
    * hitbox/dano/velocidade do projetil nao mudam. */
   float trem=sinf(frame*0.9f)*5.0f;
   float trem2=sinf(frame*1.3f+1.7f)*7.0f;
   /* linguas de chama atras (pontas pra tras) */
   triM(px-dirp*18,py-20,px-dirp*96,py-34+trem,
        px-dirp*30,py-2,CORA(88,28,135,150));
   triM(px-dirp*22,py+2,px-dirp*112,py+6+trem2,
        px-dirp*28,py+18,CORA(58,16,96,170));
   triM(px-dirp*16,py+16,px-dirp*88,py+38-trem,
        px-dirp*26,py+4,CORA(88,28,135,130));
   /* corpo alongado das trevas: gota de chama comprida
    * (ponta atras e na frente, nunca redondo/bola) */
   {const float corpo[6][2]={{-72,0},{-32,-23},{34,-18},
     {58,0},{34,18},{-32,23}};
    for(int k=1;k<5;k++)
     triM(px+dirp*corpo[0][0],py+corpo[0][1],
          px+dirp*corpo[k][0],py+corpo[k][1],
          px+dirp*corpo[k+1][0],py+corpo[k+1][1],
          CORA(24,8,44,240));}
   {const float chama[6][2]={{-48,0},{-16,-13},{30,-10},
     {46,0},{30,10},{-16,13}};
    for(int k=1;k<5;k++)
     triM(px+dirp*chama[0][0],py+chama[0][1],
          px+dirp*chama[k][0],py+chama[k][1],
          px+dirp*chama[k+1][0],py+chama[k+1][1],
          COR(88,28,165));}
   {const float nucleo[4][2]={{-28,0},{2,-6},{30,0},{2,6}};
    triM(px+dirp*nucleo[0][0],py,px+dirp*nucleo[1][0],py-6,
         px+dirp*nucleo[2][0],py,COR(196,150,255));
    triM(px+dirp*nucleo[0][0],py,px+dirp*nucleo[2][0],py,
         px+dirp*nucleo[3][0],py+6,COR(216,180,254));}
   /* 3 garras grandes na frente, separadas e curvadas */
   for(int g=-1;g<=1;g++){
    float gy=py+g*22,alc=78-(g?18:0);
    triM(px+dirp*36,gy-11,px+dirp*(36+alc),gy-g*14+trem*0.4f,
         px+dirp*42,gy+9,COR(18,6,34));
    triM(px+dirp*42,gy-5,px+dirp*(32+alc),gy-g*14+trem*0.4f,
         px+dirp*46,gy+4,COR(139,92,246));}
   /* brasas das trevas soltando atras */
   for(int e2=0;e2<5;e2++){
    float ex=px-dirp*(52+e2*16),ey=py+sinf(frame*0.7f+e2*2.1f)*16;
    circuloM(ex,ey,3.5f-e2*0.4f,CORA(168,85,247,150-e2*24));}
   continue;}
  {int dirp=proj[i].vx>=0?1:-1;
   /* 0.20.1 Onda death metal do Batuta (quem==1; reserva p/
    * qualquer outro sem desenho proprio): arcos de som
    * laranja/vermelho avancando, nunca bola roxa. */
   for(int k=0;k<3;k++){float raio=20+k*17;
    u32 corOnda=CORA(249,115-k*24,22,235-k*55);
    for(int a2=-4;a2<4;a2++){float ang=a2*0.24f;
     float x1=px+dirp*cosf(ang)*raio,y1=py+sinf(ang)*raio;
     float x2=px+dirp*cosf(ang+0.24f)*raio;
     float y2=py+sinf(ang+0.24f)*raio;
     linhaM(x1,y1,x2,y2,corOnda);
     linhaM(x1,y1+3,x2,y2+3,corOnda);}}
   elipseM(px-16,py-8,32,16,COR(255,220,130));}}
 for(int i=0;i<90;i++){Faisca*pt=&faiscas[i];if(pt->vida<=0)continue;
  float frac=pt->vidaMax?(float)pt->vida/pt->vidaMax:0;
  float prog=1.0f-frac;
  /* particula (coords de tela de cima) segue a camera */
  float pcx=(pt->x+camOffX*400.0f/960.0f-200.0f)*camZoom+200.0f;
  float pcy=(pt->y+camOffY*240.0f/540.0f-120.0f)*camZoom+120.0f;
  if(pt->tipo==4){ /* 0.19.0 nucleo ALONGADO na direcao do
    * golpe: losango comprido que estica e afina, miolo branco */
   float dirE=pt->vx>=0?1:-1;
   float comp=(17+prog*15)*pt->tam*camZoom;
   float alt=(4.6f-prog*2.6f)*pt->tam*camZoom;if(alt<1)alt=1;
   u32 ce=corAlpha(pt->cor,(int)(240*frac));
   C2D_DrawTriangle(pcx+dirE*comp,pcy,ce,
    pcx-dirE*comp*0.18f,pcy-alt,ce,
    pcx-dirE*comp*0.62f,pcy,ce,0.72f);
   C2D_DrawTriangle(pcx+dirE*comp,pcy,ce,
    pcx-dirE*comp*0.62f,pcy,ce,
    pcx-dirE*comp*0.18f,pcy+alt,ce,0.72f);
   u32 cb=corAlpha(COR(255,255,255),(int)(255*frac));
   float compB=comp*0.58f,altB=alt*0.52f;
   C2D_DrawTriangle(pcx+dirE*compB,pcy,cb,
    pcx-dirE*compB*0.2f,pcy-altB,cb,
    pcx-dirE*compB*0.6f,pcy,cb,0.73f);
   C2D_DrawTriangle(pcx+dirE*compB,pcy,cb,
    pcx-dirE*compB*0.6f,pcy,cb,
    pcx-dirE*compB*0.2f,pcy+altB,cb,0.73f);}
  else if(pt->tipo==0){ /* lasca triangular orientada pela
    * velocidade (ponta na frente, base atras), com gravidade */
   float vel=sqrtf(pt->vx*pt->vx+pt->vy*pt->vy);
   float ux=vel>0.1f?pt->vx/vel:1,uy=vel>0.1f?pt->vy/vel:0;
   float comp=(pt->tam*3.4f*frac+2.5f)*camZoom;
   float larg=pt->tam*0.5f*camZoom;
   u32 ce=corAlpha(pt->cor,(int)(255*frac));
   C2D_DrawTriangle(pcx+ux*comp,pcy+uy*comp,ce,
    pcx-uy*larg,pcy+ux*larg,ce,
    pcx+uy*larg,pcy-ux*larg,ce,0.7f);}
  else if(pt->tipo==1){ /* anel FINO expandindo (linha
    * continua achatada, sem blocos de alvo) */
   float raio=(5+prog*30)*pt->tam*camZoom;
   u32 c=corAlpha(pt->cor,(int)(205*frac));
   float esp=(2.2f-prog*1.2f)*camZoom;if(esp<0.8f)esp=0.8f;
   for(int k=0;k<24;k++){float a1=k*6.2832f/24;
    float a2=(k+1)*6.2832f/24;
    C2D_DrawLine(pcx+cosf(a1)*raio,pcy+sinf(a1)*raio*0.72f,c,
     pcx+cosf(a2)*raio,pcy+sinf(a2)*raio*0.72f,c,esp,0.7f);}}
  else if(pt->tipo==2){ /* poeira: nuvem que cresce e some */
   float w=pt->tam*(1+(pt->vidaMax-pt->vida)*0.18f)*camZoom;
   C2D_DrawEllipseSolid(pcx-w/2,pcy-w*0.22f,0.45f,w,w*0.45f,
                        corAlpha(pt->cor,(int)(105*frac)));}
  else{ /* speedline curta e fina, comprimento do tam */
   float comp=pt->tam*camZoom;if(comp<10)comp=10;
   float x0=pt->vx>=0?pcx-comp:pcx;
   C2D_DrawRectSolid(x0,pcy-1.0f,0.45f,comp,2.0f,
    corAlpha(pt->cor,(int)(175*frac)));}}
 desenharHitboxes(); /* 0.3.8: so treino+ligada */
 if(impactoFlash>0) /* flash proporcional ao dano (alfa direto) */
  rectM(-220,-120,1400,780,CORA(255,240,220,
   impactoFlash>140?140:impactoFlash));
 camZoom=1.0f;camOffX=0;camOffY=0; /* HUD sempre fixo */
 /* 0.21.0 fantasma escorre 1x por passo (pausa congela) */
 if(!pausado&&frame!=hpFantasmaFrame){hpFantasmaFrame=frame;
  for(int i=0;i<2;i++){
   if(hpFantasma[i]>lut[i].hp){hpFantasma[i]-=0.45f;
    if(hpFantasma[i]<lut[i].hp)hpFantasma[i]=lut[i].hp;}
   else hpFantasma[i]=lut[i].hp;}}
 /* HUD KOF 2002: faixa, retratos nas pontas, barras rumo
  * ao timer central, nomes/rounds sob as barras */
 faixaHudM();
 barraVidaM(0);barraVidaM(1);
 rectM(432,4,96,82,CORA(0,0,0,150));
 caixaM(436,8,88,74,CORA(8,6,20,235),COR(250,204,21));
 char buf[96];
 snprintf(buf,sizeof(buf),"%s",modo==MODO_TREINO?"--":"");
 if(modo!=MODO_TREINO)snprintf(buf,sizeof(buf),"%d",(tempoRound+59)/60);
 textoContornoM(buf,480,66,50,tempoRound<=600&&modo!=MODO_TREINO?COR(248,113,113):COR(255,255,255),COR(60,40,0));
 if(lut[0].assombrado)retratoSombraM(24,62,64,64,lut[0].skinSombra);
 else retratoM(lut[0].quem,lut[0].skin,24,62,64,64,0);
 if(lut[1].assombrado)retratoSombraM(872,62,64,64,lut[1].skinSombra);
 else retratoM(lut[1].quem,lut[1].skin,872,62,64,64,1);
 rectM(92,64,302,42,CORA(3,2,12,178)); /* placa do nome */
 rectM(566,64,302,42,CORA(3,2,12,178));
 rectM(92,64,302,3,CORA(250,204,21,120));
 rectM(566,64,302,3,CORA(235,60,60,120));
 textoM(lut[0].assombrado?"ASSOMBRADO":FICHAS[lut[0].quem].nome,
        96,98,27,COR(255,255,255),-1);
 textoM(lut[1].assombrado?"ASSOMBRADO":FICHAS[lut[1].quem].nome,
        864,98,27,COR(255,255,255),1);
 if(chefaoAtivo)textoM("CHEFAO FINAL",96,122,17,COR(255,110,110),-1);
 else if(modo==MODO_ARCADE&&!ehTime()){
  snprintf(buf,sizeof(buf),"ARCADE %d/%d",
   arcadeIdx+1,arcadeTotal+1);
  textoM(buf,96,122,17,COR(250,204,21),-1);}
 if(modo==MODO_ARCADE&&!attractAtivo){ /* 0.6.0 pontos no HUD */
  snprintf(buf,sizeof(buf),"PONTOS %06d",pontosArcade);
  textoM(buf,864,122,17,COR(250,204,21),1);}
 if(comboHits>=2&&comboTimer>0){snprintf(buf,sizeof(buf),"%d ACERTOS!",comboHits);
  float cyCombo=ehTime()?202:158; /* nao cobre os times */
  if(comboDono==0)textoContornoM(buf,150,cyCombo,36,COR(250,204,21),
   COR(90,40,0));
  else textoContornoM(buf,810,cyCombo,36,COR(250,204,21),COR(90,40,0));}
 if(!ehTime()){ /* subtitulo dele (0.6.0: desce no Arcade
   p/ nao cobrir ARCADE x/y nem PONTOS) */
  float sySub=122;
  if(lut[0].assombrado)
   textoM("O CHEFAO",96,sySub,16,COR(255,110,110),-1);
  if(lut[1].assombrado)
   textoM("O CHEFAO",864,sySub,16,COR(255,110,110),1);}
 desenharTimesHud();
 if(!ehTime())for(int i=0;i<2;i++){
  float cx1=398+i*28,cx2=562-i*28;
  triM(cx1,76,cx1+11,88,cx1,100,
   i<lut[0].vitorias?COR(250,204,21):CORA(20,16,36,90));
  triM(cx1,76,cx1-11,88,cx1,100,
   i<lut[0].vitorias?COR(220,170,20):CORA(20,16,36,90));
  triM(cx2,76,cx2+11,88,cx2,100,
   i<lut[1].vitorias?COR(250,204,21):CORA(20,16,36,90));
  triM(cx2,76,cx2-11,88,cx2,100,
   i<lut[1].vitorias?COR(220,170,20):CORA(20,16,36,90));}
 caixaM(888,104,56,48,CORA(20,10,38,170),COR(139,92,246));
 textoM("II",916,139,24,COR(255,255,255),0);
 if(!(modo==MODO_TREINO&&optHitbox)) /* legenda da hitbox no lugar */
  textoM(cenarioAtual==1?"USINA DO METAL":cenarioAtual==2?"CORREDOR DO TERROR":"PRATICA",
        480,532,14,CORA(255,255,255,170),0);
 {int ordemAviso=0; /* um aviso por Assombrado na luta */
  for(int i=0;i<2;i++)if(lut[i].assombrado&&
   assombradoAviso[i]>0&&fase!=FASE_FIM_LUTA){
   float ay=92+ordemAviso*44;ordemAviso++;
   caixaM(255,ay,450,40,CORA(8,2,20,225),
          SOMBRA_SKINS[lut[i].skinSombra].borda);
   snprintf(buf,sizeof(buf),"ASSOMBRADO COPIA: %s!",
    FICHAS[lut[i].quem].nome);
   textoM(buf,480,ay+28,24,COR(216,180,254),0);}}
 if(fase==FASE_INTRO){
  if(faseTimer>30){
   if(chefaoAtivo){textoM("CHEFAO FINAL",480,222,54,COR(235,60,60),0);
    textoM("ASSOMBRADO",480,282,64,COR(255,255,255),0);}
   else{snprintf(buf,sizeof(buf),ehTime()?"LUTA %d":"ASSALTO %d",
     roundAtual);
    textoM(buf,480,250,84,COR(250,204,21),0);
    if(ehTime()){snprintf(buf,sizeof(buf),"%s  x  %s",
      lut[0].assombrado?"ASSOMBRADO":FICHAS[lut[0].quem].nome,
      lut[1].assombrado?"ASSOMBRADO":FICHAS[lut[1].quem].nome);
     textoM(buf,480,292,24,COR(255,255,255),0);}}}
  else textoContornoM("LUTEM!",480,250,84,COR(250,204,21),COR(90,40,0));}
 else if(fase==FASE_FIM_ROUND){
  textoContornoM(tempoRound==0?"TEMPO ESGOTADO":"K.O.!",480,250,54,
   COR(250,204,21),COR(90,40,0));
  if(ehTime())
   textoM(vencedorRound==2?"OS DOIS CAEM - PROXIMOS ENTRAM":
          "VENCEDOR FICA - PROXIMO ENTRA",480,292,22,
          COR(255,255,255),0);}
 else if(fase==FASE_FIM_LUTA){
  int v=ehTime()?(vencedorTime==1?1:0):
        (lut[0].vitorias>=2?0:1);
  int campeao=modo==MODO_ARCADE&&arcadeIdx>=arcadeTotal&&
   (ehTime()?vencedorTime==0:lut[0].vitorias>=2);
  int ladoLocal=modo==MODO_PVP?(pvpHost?0:1):0;
  rectM(0,0,960,540,CORA(0,0,0,165));
  if(ehTime()&&vencedorTime==2){ /* empate: todos caidos */
   textoM("EMPATE",480,84,44,COR(250,204,21),0);
   textoM("OS DOIS TIMES CAIRAM",480,118,28,COR(255,255,255),0);
   for(int lado=0;lado<2;lado++)for(int k=0;k<tamTime;k++){
    int q=lado==0?timeJog[k]:timeCpu[k];
    int sk=lado==0?skinTimeJog[k]:skinTimeCpu[k];
    float cx=(lado==0?240:720)+(k-(tamTime-1)/2.0f)*130;
    if(q==IDX_ASSOMBRADO)sombraChefaoM(cx,322,172,lado==0?1:-1,
     1.2f,0.5f,0,0,sk,150);
    else spriteT(q,sk,FR_CHAO,cx,322,172,lado==0?1:-1,0,
            1.0f,1.0f,COL_WHITE,0,0);
    textoM(FICHAS[q].nome,cx,348,16,COR(200,180,230),0);}}
  else if(ehTime()){ /* time vencedor inteiro na tela */
   const int*time=v==0?timeJog:timeCpu;
   const int*skins=v==0?skinTimeJog:skinTimeCpu;
   int caidos=v==0?timeIdxJog:timeIdxCpu;
   textoM(campeao?"CAMPEOES!":
    v==ladoLocal?"SEU TIME VENCEU!":
    modo==MODO_PVP?"TIME DO AMIGO VENCEU":"TIME CPU VENCEU",
    480,84,44,COR(250,204,21),0);
   if(tamTime==2)snprintf(buf,sizeof(buf),"%s + %s",
    FICHAS[time[0]].nome,FICHAS[time[1]].nome);
   else snprintf(buf,sizeof(buf),"%s + %s + %s",
    FICHAS[time[0]].nome,FICHAS[time[1]].nome,
    FICHAS[time[2]].nome);
   textoM(buf,480,118,30,COR(255,255,255),0);
   if(campeao)textoM("VOCE DERROTOU O ASSOMBRADO!",480,146,19,
    COR(216,180,254),0);
   for(int k=0;k<tamTime;k++){
    float cx=480+(k-(tamTime-1)/2.0f)*240;
    if(k<caidos){
     if(time[k]==IDX_ASSOMBRADO)sombraChefaoM(cx,438,218,
      v==0?1:-1,1.2f,0.5f,0,0,skins[k],140);
     else spriteT(time[k],skins[k],FR_CHAO,cx,438,218,
      v==0?1:-1,0,1.0f,1.0f,COR(0,0,0),0.55f,0);
     textoM(FICHAS[time[k]].nome,cx,464,19,COR(235,60,60),0);}
    else{
     float py=438-fabsf(sinf(frame/7.0f+k*1.3f))*
      (k==caidos?7.0f:3.5f);
     if(time[k]==IDX_ASSOMBRADO)sombraChefaoM(cx,py,218,
      v==0?1:-1,1,1,0,0,skins[k],255);
     else spriteM(time[k],skins[k],FR_VITORIA,cx,py,218,
      v==0?1:-1,0);
     textoM(FICHAS[time[k]].nome,cx,464,19,COR(250,204,21),0);}}}
  else if(chefaoAtivo&&v==1){ /* o chefao venceu: sombra padrao */
   elipseM(250-323.0f*0.26f,488-323.0f*1.03f,
           323.0f*0.52f,323.0f*1.06f,CORA(60,10,110,55));
   sombraChefaoM(250,488,323.0f,-1,1,1,0,0,lut[1].skinSombra,255);
   textoM("ASSOMBRADO VENCEU",655,112,40,COR(235,60,60),0);
   textoM("O CHEFAO",655,158,34,COR(255,255,255),0);}
  else{ /* vencedor comum; Assombrado jogavel vence de sombra */
   if(lut[v].assombrado){
    elipseM(250-323.0f*0.26f,488-323.0f*1.03f,
            323.0f*0.52f,323.0f*1.06f,
            corAlpha(SOMBRA_SKINS[lut[v].skinSombra].aura,85));
    sombraChefaoM(250,488,323.0f,lut[1-v].x>=lut[v].x?1:-1,
     1,1,0,0,lut[v].skinSombra,255);}
   else spriteM(lut[v].quem,lut[v].skin,FR_VITORIA,250,488,
    323.0f,lut[1-v].x>=lut[v].x?1:-1,0);
   textoM(campeao?"CAMPEAO!":
    lut[v].assombrado?"ASSOMBRADO VENCEU":"VITORIA",
    655,112,46,COR(250,204,21),0);
   textoM(FICHAS[lut[v].assombrado?IDX_ASSOMBRADO:
    lut[v].quem].completo,655,158,34,COR(255,255,255),0);
   if(campeao)textoM("VOCE DERROTOU O ASSOMBRADO!",655,190,19,
                     COR(216,180,254),0);
   else if(!lut[v].assombrado&&lut[v].quem==1)
    textoM("Death metal e punk ate o fim!",655,190,19,
           COR(255,180,120),0);
   else if(!lut[v].assombrado&&lut[v].quem==3)
    textoM("Preguica, rima e pato: venceu na mordomia!",655,190,19,
           COR(150,220,255),0);
   else if(!lut[v].assombrado&&lut[v].quem==0)
    textoM("Magia das trevas ate o fim!",655,190,19,
           COR(216,180,254),0);
   else if(!lut[v].assombrado&&lut[v].quem==2)
    textoM("Fez o que podia no momento: carregou!",655,190,19,
           COR(134,239,172),0);
   else if(!lut[v].assombrado&&lut[v].quem==4)
    textoM("Talento venceu o drama: bla-bla!",655,190,19,
           COR(255,230,120),0);
   else if(!lut[v].assombrado&&lut[v].quem==5)
    textoM("Drama e historia: ta bom, Alex, venceu!",655,190,19,
           COR(255,170,120),0);}
  if(modo==MODO_ARCADE){snprintf(buf,sizeof(buf),
    "PONTOS: %06d",pontosArcade);
   if(ehTime())textoM(buf,480,campeao?174:150,22,
    COR(250,204,21),0);
   else textoM(buf,655,330,22,COR(250,204,21),0);}
  float bx=ehTime()?280:430,by=ehTime()?478:356;
  caixaM(bx,by,ehTime()?400:450,ehTime()?50:64,
   COR(109,40,217),COR(250,204,21));
  int venceuArcadeDraw=modo==MODO_ARCADE&&
   (ehTime()?vencedorTime==0:lut[0].vitorias>=2);
  textoM(modo==MODO_PVP?(revancheLocal&&revancheRemoto?"COMECANDO...":
         revancheLocal?"AGUARDANDO AMIGO...":"REVANCHE (A)"):
         campeao?"VER O FINAL (A)":
         venceuArcadeDraw&&arcadeIdx<arcadeTotal?
         (arcadeIdx==arcadeTotal-1?
          (ehTime()?"ETAPA FINAL >":"CHEFAO FINAL >"):
          (ehTime()?"PROXIMA ETAPA >":"PROXIMO OPONENTE >")):
         modo==MODO_ARCADE?"TENTAR DE NOVO (A)":"REVANCHE (A)",
         bx+(ehTime()?200:225),by+(ehTime()?36:42),
         modo==MODO_PVP&&revancheLocal?26:32,COR(255,255,255),0);
  if(modo==MODO_PVP&&revancheRemoto&&!revancheLocal)
   textoM("O amigo quer revanche!",ehTime()?480:655,
    ehTime()?150:330,20,COR(74,222,128),0);
  if(ehTime()){caixaM(716,478,212,50,
    CORA(20,10,38,220),COR(139,92,246));
   textoM("MENU (B)",822,513,28,COR(255,255,255),0);}
  else{caixaM(500,432,310,54,CORA(20,10,38,220),COR(139,92,246));
   textoM("MENU (B)",655,468,30,COR(255,255,255),0);}}
 if(fase==FASE_VS)desenharVsTopo(); /* 0.6.0 tela VS cheia */
 if(attractAtivo&&fase!=FASE_VS){ /* faixa da demonstracao */
  rectM(0,452,960,44,CORA(5,3,16,205));
  if((frame/20)%2==0)textoContornoM(
   "DEMONSTRACAO - APERTE A PARA JOGAR",480,484,26,
   COR(250,204,21),COR(90,40,0));}
 if(pausado){
  if(mostrandoComandos)desenharComandosTopo();
  else{rectM(0,0,960,540,CORA(0,0,0,170));
   caixaM(250,52,460,454,CORA(14,7,30,228),COR(250,204,21));
   textoContornoM("PAUSADO",480,118,54,COR(255,255,255),
    COR(60,30,0));
   const char*itens[5]={"CONTINUAR","COMANDOS","REINICIAR LUTA","OPCOES","SAIR PRO MENU"};
   const char*itensPvp[3]={"CONTINUAR","COMANDOS","SAIR"};
   int nPausa=modo==MODO_PVP?3:5;
   for(int i=0;i<nPausa;i++){float y=modo==MODO_PVP?190+i*74:140+i*62;
    placaMenuM(i==pausaSel?312:320,y,i==pausaSel?336:320,54,
     i==pausaSel);
    textoM(modo==MODO_PVP?itensPvp[i]:itens[i],480,y+36,27,
     i==pausaSel?COR(255,255,255):COR(226,216,248),0);}}}}
static void desenharOpcoesTopo(void){
 C2D_SceneBegin(topTarget);fundoMenuM();
 caixaM(150,24,660,492,CORA(12,6,28,218),COR(139,92,246));
 textoContornoM("OPCOES",480,72,50,COR(255,255,255),COR(76,18,120));
 linhaM(300,88,660,88,CORA(220,38,38,160));
 char buf[96];const char*rot[6]={"Tempo do round","Dificuldade da CPU",
  "Som","Musica","Cenario","Hitbox no treino"};
 for(int i=0;i<6;i++){float y=122+i*52;
  if(i==optSel)placaMenuM(182,y-28,410,50,1);
  textoM(rot[i],250,y+11,28,i==optSel?COR(255,255,255):
   COR(226,216,248),-1);
  caixaM(600,y-25,200,50,CORA(20,10,38,200),
         i==optSel?COR(250,204,21):COR(139,92,246));
  if(i==0)snprintf(buf,sizeof(buf),"%d",optTempo);
  else if(i==1)snprintf(buf,sizeof(buf),"%s",
   optDificuldade==0?"Facil":optDificuldade==1?"Normal":"Dificil");
  else if(i==2)snprintf(buf,sizeof(buf),"%s",optSom?"Ligado":"Desligado");
  else if(i==3)snprintf(buf,sizeof(buf),"%s",optMusica?"Ligada":"Desligada");
  else if(i==4)snprintf(buf,sizeof(buf),"%s",
   optCenario==0?"Aleatorio":optCenario==1?"Usina do Metal":
   optCenario==2?"Terror":"Pratica");
  else snprintf(buf,sizeof(buf),"%s",optHitbox?"Ligada":"Desligada");
  textoM(buf,700,y+11,28,COR(250,204,21),0);}
 textoM("D-pad muda - baixo+X = golpe forte",480,440,19,COR(200,180,230),0);
 placaMenuM(380,452,200,52,0);
 textoM("VOLTAR (B)",480,487,28,COR(255,255,255),0);}
static void desenharCreditosTopo(void){
 C2D_SceneBegin(topTarget);fundoMenuM();logoM(150,200);
 textoM("CREDITOS",480,316,44,COR(255,255,255),0);
 textoM("Aquela Galera The Fighting Game",480,356,23,COR(255,255,255),0);
 textoM("By DarknessMetal7",480,392,30,COR(216,180,254),0);
 textoM("Darkness (trevas) - Batuta, O Barbudo (death/punk)",480,410,20,COR(216,180,254),0);
 textoM("Nuscas Samambaia (lerdo/PC) - Piu Poi Pangua (rap/pato)",480,430,20,COR(216,180,254),0);
 textoM("Mushi Sales Mushimba (talento/drama) - Alex Freire (dramatico)",480,450,20,COR(216,180,254),0);
 textoM("Assombrado, O Chefao (jogavel e final do Arcade)",480,470,17,COR(235,120,120),0);
 placaMenuM(380,486,200,44,0);
 textoM("VOLTAR (B)",480,516,24,COR(255,255,255),0);}

/* INTRO (0.10.0, cena do Guigo, igual Mobile): noite numa
 * praca com show de metal; Alex da um soco no Mushi, os
 * outros olham preocupados, camera sobe ate o ceu ao luar
 * com o nome do jogo e APERTE START. Botao pula. */
static void desenharIntroTopo(void){
 C2D_SceneBegin(topTarget);
 float t=introTimer/60.0f;
 float u=(t-3.9f)/3.2f;if(u<0)u=0;if(u>1)u=1;
 float camY=(1-(1-u)*(1-u)*(1-u))*360;
 pracaNoiteM(camY);
 float chao=468+camY;
 if(camY<330){
  static const int amigos[4]={0,1,2,3};
  static const float ax4[4]={104,238,722,856};
  static const char*falas[4]={"Alex, calma!","Eita!",
   "Carregando","Qua?!"};
  for(int k=0;k<4;k++){float ax=ax4[k];
   elipseM(ax-52,chao-5,104,14,CORA(0,0,0,130));
   /* 0.14.0 amigos vivos quadro a quadro igual Mobile:
    * idle respirando e preocupados cada um no seu jeito */
   static const int cycIdle[4]={FR_IDLE,FR_IDLE2,FR_IDLE3,FR_IDLE2};
   int poseAmigo=t<=2.55f?cycIdle[((int)(t*3)+k)%4]:
    k==0?(((int)(t*2)%2==0)?FR_IDLE2:FR_IDLE3):
    k==1?(((int)(t*3)%2==0)?FR_BLOCK2:FR_BLOCK):
    k==2?(((int)(t*1.5f)%2==0)?FR_TAUNT2:FR_IDLE2):
         (((int)(t*4)%2==0)?FR_HIT3:FR_TAUNT2);
   spriteT(amigos[k],0,poseAmigo,
    ax,chao+4,196,ax<480?1:-1,0,1,1,COL_WHITE,0,0);
   if(t>2.7f&&t<5.6f)balaoM(ax,chao-272+(k%2)*38,falas[k]);}
  float av=(t-1.1f)/1.1f;if(av<0)av=0;if(av>1)av=1;
  av=1-(1-av)*(1-av)*(1-av);
  float alexX=356+av*62;
  float rec=(t-2.55f)/0.45f;if(rec<0)rec=0;if(rec>1)rec=1;
  rec=(1-(1-rec)*(1-rec)*(1-rec))*46;
  float mushiX=566+rec;
  /* 0.14.0 Alex ciclo andar desenhado/antecipacao/soco,
   * Mushi apanha em 2 quadros e se recupera (igual Mobile) */
  static const int cycAndar[4]={FR_ANDAR,FR_ANDAR3,FR_ANDAR2,FR_ANDAR3};
  static const int cycIdle3[3]={FR_IDLE,FR_IDLE2,FR_IDLE3};
  int poseAlex=t<1.1f?cycIdle3[(int)(t*3)%3]:
   t<2.2f?cycAndar[(int)((t-1.1f)*7)%4]:
   t<2.5f?FR_SOCO2:t<2.95f?FR_SOCO:
   t<3.4f?FR_IDLE2:cycIdle3[(int)(t*3)%3];
  int poseMushi=t<2.5f?cycIdle3[(2+(int)(t*3))%3]:
   t<2.8f?FR_HIT3:t<3.4f?FR_HIT:
   t<4.0f?FR_IDLE2:cycIdle3[(int)(t*3)%3];
  elipseM(alexX-62,chao-6,124,17,CORA(0,0,0,145));
  elipseM(mushiX-62,chao-6,124,17,CORA(0,0,0,145));
  spriteT(5,0,poseAlex,alexX,chao+4,242,1,0,1,1,COL_WHITE,0,0);
  spriteT(4,0,poseMushi,mushiX,chao+4,242,-1,0,1,1,COL_WHITE,0,0);
  if(t>2.5f&&t<3.15f){float k=1-(t-2.5f)/0.65f;
   float ix=mushiX-58,iy=chao-218;
   for(int i=0;i<8;i++){float ang=i*0.7854f+0.4f;
    linhaM(ix+cosf(ang)*14,iy+sinf(ang)*14,
     ix+cosf(ang)*(14+44*k),iy+sinf(ang)*(14+44*k),
     CORA(255,236,150,(int)(k*255)));}
   circuloM(ix,iy,13*k+4,CORA(255,236,150,(int)(k*255)));
   textoContornoM("POW!",ix+88,iy-34,30,COR(250,204,21),COR(90,40,0));}
  if(t<3.9f){textoContornoM("ALEX x MUSHI",480,62,30,
    COR(255,255,255),COR(60,30,90));
   textoM("na praca, no show de metal",480,90,17,
    COR(216,180,254),0);}}
 float pl=(t-5.6f)/1.5f;
 if(pl>0){if(pl>1)pl=1;float suave=1-(1-pl)*(1-pl)*(1-pl);
  logoM(228-(1-suave)*120,340*(0.6f+0.4f*suave));
  textoM("By DarknessMetal7",480,446,22,COR(216,180,254),0);}
 if(t>7.4f&&(frame/26)%2==0){
  placaMenuM(300,458,360,54,1);
  textoContornoM("APERTE START",480,496,36,COR(255,255,255),
   COR(90,40,0));}
 textoM("botao pula a abertura",480,24,14,CORA(200,180,230,170),0);}
/* 0.6.0 SPLASH de abertura: logo crescendo sobre a fileira
 * dos lutadores, tela cheia; qualquer botao pula pro titulo. */
static void desenharSplashTopo(void){
 C2D_SceneBegin(topTarget);fundoMenuM();
 float q=1.0f-splashTimer/170.0f;if(q<0)q=0;if(q>1)q=1;
 float ease=1-(1-q)*(1-q);
 for(int k=0;k<6;k++)spriteT(k,0,frameIdleClip(k,k*11),
   110+k*148,545,205,k<3?1:-1,0,1,1,COR(30,20,50),0.38f,0);
 logoM(205,150+190*ease);
 placaMenuM(300,420,360,72,0);
 if(q>0.35f)textoM("By DarknessMetal7",480,448,30,
  COR(216,180,254),0);
 if(q>0.6f)textoM("versao " VERSAO_JOGO,480,482,18,COR(150,130,185),0);
 rectM(0,0,960,540,CORA(0,0,0,(int)(200*(1-q)))); /* fade-in */}
/* 0.6.0 PONTUACOES: placar arcade de 8 (salvo no SD). */
static void desenharPontosTopo(void){
 C2D_SceneBegin(topTarget);fundoMenuM();
 textoContornoM("PONTUACOES",480,66,52,COR(250,204,21),COR(90,40,0));
 textoM("MELHORES DO ARCADE",480,96,19,COR(216,180,254),0);
 for(int i=0;i<N_PONTOS;i++){float y=112+i*46;int novo=i==pontosNovoIdx;
  placaMenuM(novo?182:190,y,novo?596:580,40,novo);
  char buf[64];snprintf(buf,sizeof(buf),"%d",i+1);
  textoM(buf,222,y+29,24,i==0?COR(250,204,21):COR(200,180,230),0);
  if(placarQuem[i]==IDX_ASSOMBRADO)
   retratoSombraM(248,y+3,34,34,0);
  else retratoM(placarQuem[i],0,248,y+3,34,34,0);
  textoM(FICHAS[placarQuem[i]].nome,296,y+29,24,
   COR(255,255,255),-1);
  snprintf(buf,sizeof(buf),"%06d",placarPontos[i]);
  textoM(buf,742,y+29,24,novo?COR(250,204,21):COR(216,180,254),1);}
 if(pontosNovoIdx==0)textoM("NOVO RECORDE!",480,498,24,
  COR(250,204,21),0);
 textoM(pontosAuto==1?"aperte A para jogar":
  "A/B volta",480,534,16,COR(170,155,205),0);}
/* 0.6.0 ENDING: final proprio de quem venceu o chefao. */
static const char *ENDING_TXT[N_SELECAO][3]={
 {"A lua cheia olha o campeao em silencio.",
  "As trevas guardam a Usina do Metal.",
  "Darkness Of The Moon venceu a sombra."},
 {"O riff final ecoa pelo bar inteiro.",
  "Death metal e punk ate o ultimo acorde.",
  "Batuta, O Barbudo, brinda a vitoria."},
 {"Carregando... vitoria concluida.",
  "Serio e lerdo, mas chegou la no momento dele.",
  "Nuscas Samambaia fechou o programa do chefao."},
 {"O beat para, o pato faz qua do nada.",
  "Preguica, rima e mordomia de campeao.",
  "Piu Poi Pangua venceu rimando."},
 {"Bla-bla, birra, drama... e talento.",
  "Ele nao desistiu dessa vez.",
  "Mushi Sales Mushimba venceu o drama."},
 {"Ele conta a historia do jeito dele.",
  "Os amigos concordam: ta bom, Alex, venceu!",
  "Alex Freire, dramatico ate o fim."},
 {"A sombra que copia agora e a campea.",
  "Ninguem sabe qual estilo ela usa amanha.",
  "Assombrado, O Chefao, tomou o trono."}};
static void desenharEndingTopo(void){
 C2D_SceneBegin(topTarget);fundoMenuM();
 elipseM(480-170,60,340,400,CORA(249,115,22,36));
 if(endingQuem==IDX_ASSOMBRADO)
  sombraChefaoM(480,420,320,1,1,1,0,0,endingSkin,255);
 else spriteT(endingQuem,endingSkin,FR_VITORIA,480,420,320,1,0,
  1,1,COL_WHITE,0,0);
 rectM(120,24,720,104,CORA(5,3,16,190));
 textoM("FINAL",480,68,44,COR(250,204,21),0);
 textoM(FICHAS[endingQuem].completo,480,104,30,COR(255,255,255),0);
 rectM(90,424,780,116,CORA(5,3,16,215));
 for(int i=0;i<3;i++)if(endingTimer>50+i*55)
  textoM(ENDING_TXT[endingQuem][i],480,456+i*26,21,
   COR(240,230,255),0);
 char buf[64];snprintf(buf,sizeof(buf),"PONTOS FINAIS: %06d",
  pontosArcade);
 if(endingTimer>220)textoM(buf,480,412,24,COR(250,204,21),0);
 if(endingTimer>280&&(frame/20)%2==0)
  textoM("APERTE A - PONTUACOES",480,532,17,COR(216,180,254),0);}

/* ---------- VS JOGADOR (UDS local + online SOC) ----------
 * Host (quem cria a sala) e o PLAYER 1, a esquerda, e simula
 * a luta (autoritativo) nos formatos 1 VS 1, 2 VS 2 e
 * 3 VS 3. Convidado e o PLAYER 2, a direita: manda inputs e
 * recebe snapshots ~30x/s pra desenhar, sem rodar CPU/fisica.
 * Wireless local = UDS sem internet, consoles perto; Wi-Fi
 * com internet = sockets SOC direto no IP do host, porta
 * 7777, sem servidor central. Bluetooth/Wi-Fi Direct nao
 * existe no 3DS (so no celular). Protocolo v3: HELLO leva o
 * formato do host (convidado adota o da sala), SELECAO leva
 * cursor/skin/pronto + time confirmado, COMECAR leva os
 * dois times/skins e o SNAPSHOT leva formato, indices da
 * eliminacao, vencedor do time e os dois times; snapshot
 * ~141 bytes, bem abaixo do UDS_DATAFRAME_MAXSIZE (0x5C6). */
#define PVP_WLANCOMM_ID 0x524C4654u /* "RLFT", so salas do jogo */
#define PVP_CANAL 1
#define PVP_PORTA 7777
#define PVP_PROTO 3 /* 0.11.0: times/skins N no PvP */
static const char *PVP_SENHA="realfighters-pvp-7777";
enum { PKT_HELLO=1,PKT_SELECAO,PKT_COMECAR,PKT_INPUT,PKT_SNAPSHOT,
       PKT_PAUSA,PKT_REVANCHE,PKT_ACK,PKT_TCHAU,PKT_PING };
/* transporte */
static int udsLigado=0,udsNaRede=0,udsBindFeito=0;
static udsBindContext udsCtx;
static int socLigado=0;static u32 *socBuffer=NULL;
static int sockEscuta=-1,sockPar=-1,sockConectando=0;
static u8 tcpRx[4096];static int tcpRxLen=0;
static u8 tcpTx[8192];static int tcpTxLen=0;
static u16 pvpSeq=0;static int pvpUltimoEnvio=0;
static void pvpFecharTransporte(void){
 if(udsLigado){
  if(udsNaRede){if(pvpHost)udsDestroyNetwork();
   else udsDisconnectNetwork();udsNaRede=0;}
  if(udsBindFeito){udsUnbind(&udsCtx);udsBindFeito=0;}
  udsExit();udsLigado=0;}
 if(sockPar>=0){close(sockPar);sockPar=-1;}
 if(sockEscuta>=0){close(sockEscuta);sockEscuta=-1;}
 sockConectando=0;tcpRxLen=tcpTxLen=0;
 if(socLigado){socExit();socLigado=0;}
 if(socBuffer){free(socBuffer);socBuffer=NULL;}}
static void pvpErro(const char *msg,const char *det){
 pvpFecharTransporte();pvpConectado=0;pausado=0;
 snprintf(pvpStatus,sizeof(pvpStatus),"%s",msg);
 snprintf(pvpDetalhe,sizeof(pvpDetalhe),"%s",det);
 pvpEtapa=4;tela=TELA_PVP;somTocar(SOM_MENU_ERRO,-1);}
static void pvpConexaoPerdida(void){
 pvpErro("Conexao perdida","O amigo saiu ou a conexao caiu.");}
static int pvpEnviarRaw(const u8 *buf,int len){
 if(len<=0||len>UDS_DATAFRAME_MAXSIZE)return 0;
 if(!pvpOnline){
  if(!udsLigado||!udsNaRede)return 0;
  Result r=udsSendTo(UDS_BROADCAST_NETWORKNODEID,PVP_CANAL,
                     UDS_SENDFLAG_Default,buf,(size_t)len);
  return R_SUCCEEDED(r);}
 if(sockPar<0)return 0;
 if(tcpTxLen+2+len>(int)sizeof(tcpTx))return 0; /* fila cheia: descarta */
 tcpTx[tcpTxLen++]=(u8)(len&0xFF);tcpTx[tcpTxLen++]=(u8)(len>>8);
 memcpy(tcpTx+tcpTxLen,buf,(size_t)len);tcpTxLen+=len;
 return 1;}
static void pvpFlushTcp(void){
 while(sockPar>=0&&tcpTxLen>0){
  int n=send(sockPar,tcpTx,tcpTxLen,0);
  if(n>0){memmove(tcpTx,tcpTx+n,(size_t)(tcpTxLen-n));tcpTxLen-=n;}
  else break; /* EAGAIN ou erro: timeout/desconexao trata */}}
static int pvpEnviar(int tipo,const u8 *payload,int plen){
 u8 buf[256];if(plen>240)return 0;
 buf[0]='R';buf[1]='F';buf[2]=PVP_PROTO;buf[3]=(u8)tipo;
 buf[4]=(u8)(pvpSeq&0xFF);buf[5]=(u8)(pvpSeq>>8);pvpSeq++;
 if(plen>0)memcpy(buf+6,payload,(size_t)plen);
 pvpUltimoEnvio=frame;
 return pvpEnviarRaw(buf,6+plen);}
static void pvpEnviarSimples(int tipo){pvpEnviar(tipo,NULL,0);}
static void pvpEnviarHello(void){
 u8 h[3]={PVP_PROTO,(u8)pvpHost,(u8)tamTime};
 pvpEnviar(PKT_HELLO,h,3);}
static void pvpEnviarSelecao(void){
 /* formato, picks confirmados, cursor, skin, pronto e o
  * time local (slots alem da etapa vao com o cursor) */
 u8 p[11];p[0]=(u8)tamTime;p[1]=(u8)selTimeEtapa;
 p[2]=(u8)selJogador;p[3]=(u8)skinJogador;p[4]=(u8)prontoLocal;
 for(int k=0;k<3;k++){
  p[5+k*2]=(u8)(k<selTimeEtapa?timeJog[k]:selJogador);
  p[6+k*2]=(u8)(k<selTimeEtapa?skinTimeJog[k]:skinJogador);}
 pvpEnviar(PKT_SELECAO,p,11);}
static void pvpEnviarComecar(void){
 /* formato, cenario, tempo, time do host, time do convidado */
 u8 p[15];p[0]=(u8)tamTime;p[1]=(u8)cenarioAtual;
 p[2]=(u8)optTempo;
 for(int k=0;k<3;k++){
  p[3+k*2]=(u8)(ehTime()?timeJog[k]:pvpQuem[0]);
  p[4+k*2]=(u8)(ehTime()?skinTimeJog[k]:pvpSkin[0]);
  p[9+k*2]=(u8)(ehTime()?timeCpu[k]:pvpQuem[1]);
  p[10+k*2]=(u8)(ehTime()?skinTimeCpu[k]:pvpSkin[1]);}
 pvpEnviar(PKT_COMECAR,p,15);pvpComecarTimer=frame;}
void pvpReenviarComecar(void){pvpEnviarComecar();}
void pvpSairDaLuta(void){ /* B/SAIR: avisa e volta ao menu */
 if(pvpConectado)pvpEnviarSimples(PKT_TCHAU);
 pvpFlushTcp();pvpFecharTransporte();
 pvpAtivo=0;pvpConectado=0;pausado=0;modo=MODO_VERSUS;
 tela=TELA_MENU;}
static void pvpEntrarSelecao(void){
 modo=MODO_PVP;prontoLocal=prontoRemoto=0;
 selTimeEtapa=0;selRemotoEtapa=0;
 selRemoto=(selJogador+1)%N_SELECAO;skinRemoto=0;
 revancheLocal=revancheRemoto=0;roleta=0;
 pvpUltimoPacote=frame;tela=TELA_SELECAO;
 pvpEnviarSelecao();}
void pvpIniciarPartidaHost(int revanche){
 if(!revanche&&!ehTime()){
  pvpQuem[0]=selJogador;pvpSkin[0]=skinJogador;
  pvpQuem[1]=selRemoto;pvpSkin[1]=skinRemoto;}
 /* em time, timeJog ja e o time do host e timeCpu o do
  * convidado (selecao); na revanche os times ficam */
 revancheLocal=revancheRemoto=0;pausado=0;
 int cen=optCenario==0?1+rand()%3:optCenario; /* host decide */
 if(ehTime())iniciarPartidaTime();else iniciarLuta();
 cenarioAtual=cen;
 pvpEnviarComecar();pvpComecarPendente=1;}
/* serializacao compacta do snapshot (inteiros escalados) */
static u8 snapBuf[256];static int snapPos=0;
static void put8(int v){snapBuf[snapPos++]=(u8)v;}
static void put16(int v){put8(v&0xFF);put8((v>>8)&0xFF);}
static void putEsc(float v,float esc){put16((int)(v*esc));}
static int get8(const u8 *b,int *p){return b[(*p)++];}
static int get16(const u8 *b,int *p){
 int v=b[*p]|(b[*p+1]<<8);*p+=2;return v>32767?v-65536:v;}
void pvpEnviarSnapshot(void){
 if(!pvpAtivo||!pvpHost||!pvpConectado)return;
 snapPos=0;
 put8(fase);put16(faseTimer);put16(tempoRound);put8(roundAtual);
 put8(vencedorRound+1);put8(cenarioAtual);put8(pausado);
 put8(comboHits);put16(comboTimer);put8(comboDono);
 put8((int)(shake*10));put8((revancheLocal?1:0)|(revancheRemoto?2:0));
 for(int i=0;i<2;i++){Lutador *l=&lut[i];
  put8(l->quem);put8(l->skin);putEsc(l->x,2);putEsc(l->y,2);
  putEsc(l->vx,10);putEsc(l->vy,10);put16(l->hp);put8(l->energia);
  put8(l->virado+1);put8(l->pose);put8(l->poseTimer);
  put8(l->atkTimer);put8(l->atkTotal);put8(l->atkTipo);
  put8(l->atkStartup);put8(l->atkActive);put8(l->hitstun);
  put8(l->blockstun);put8(l->tauntTimer);
  put8((l->agachado?1:0)|(l->andando?2:0)|(l->correndo?4:0)|
       (l->quedaPendente?8:0));
  put8(l->dashTimer);put8(l->dashDir+1);put8(l->invuln);
  put8(l->puloTimer);put8(l->pousoTimer);put8(l->quedaTimer);
  put8(l->reacaoTipo);put8(l->movDir+1);
  put8((int)(l->agachaBlend*100));put8(l->vitorias);
  put16(l->escudoTimer);put16(l->overclockTimer);put16(l->lagTimer);
  put8(l->assombrado?1+l->skinSombra:0);put16(assombradoHpMax[i]);
  put8(assombradoAviso[i]);put16(assombradoTimer[i]);}
 for(int i=0;i<2;i++){
  put8(proj[i].ativo);putEsc(proj[i].x,2);putEsc(proj[i].y,2);
  putEsc(proj[i].vx,10);put8(proj[i].dono);}
 /* 0.11.0 eliminacao sincronizada: formato, indices,
  * vencedor do time e os dois times/skins */
 put8(tamTime);put8(timeIdxJog);put8(timeIdxCpu);
 put8(vencedorTime+1);
 for(int k=0;k<3;k++){put8(timeJog[k]);put8(skinTimeJog[k]);}
 for(int k=0;k<3;k++){put8(timeCpu[k]);put8(skinTimeCpu[k]);}
 pvpEnviar(PKT_SNAPSHOT,snapBuf,snapPos);}
static void pvpAplicarSnapshot(const u8 *b,int len){
 int p=0;if(len<141)return; /* tamanho exato do snapshot v3 */
 int hpAntes[2]={lut[0].hp,lut[1].hp};
 int faseAntes=fase,atkAntes[2]={lut[0].atkTimer,lut[1].atkTimer};
 int tauntAntes[2]={lut[0].tauntTimer,lut[1].tauntTimer};
 float yAntes[2]={lut[0].y,lut[1].y};
 fase=get8(b,&p);if(fase>FASE_FIM_LUTA)fase=FASE_LUTANDO;
 faseTimer=get16(b,&p);tempoRound=get16(b,&p);
 roundAtual=get8(b,&p);vencedorRound=get8(b,&p)-1;
 cenarioAtual=get8(b,&p);if(cenarioAtual<1||cenarioAtual>3)cenarioAtual=1;
 int pausaNova=get8(b,&p);
 if(pausaNova&&!pausado){pausaSel=0;mostrandoComandos=0;}
 pausado=pausaNova;comboHits=get8(b,&p);comboTimer=get16(b,&p);
 comboDono=get8(b,&p);shake=get8(b,&p)/10.0f;
 int rev=get8(b,&p);revancheRemoto=rev&1; /* flag do host */
 if(rev&2)revancheLocal=1;
 /* 0.3.14 convidado ouve o anuncio pelas transicoes de fase */
 if(tela==TELA_LUTA&&fase!=faseAntes){
  if(faseAntes==FASE_INTRO&&fase==FASE_LUTANDO)somTocar(SOM_LUTEM,-1);
  else if(fase==FASE_FIM_ROUND)
   somTocar(tempoRound==0?SOM_TEMPO:SOM_KO,-1);
  else if(fase==FASE_INTRO||fase==FASE_FIM_LUTA)somTocar(SOM_PRONTO,-1);}
 for(int i=0;i<2;i++){Lutador *l=&lut[i];
  float xAntesSnap=l->x;
  l->quem=get8(b,&p)%N_LUTADORES;l->skin=get8(b,&p)%5;
  l->x=get16(b,&p)/2.0f;l->y=get16(b,&p)/2.0f;
  l->vx=get16(b,&p)/10.0f;l->vy=get16(b,&p)/10.0f;
  l->hp=get16(b,&p);l->energia=get8(b,&p);
  l->virado=get8(b,&p)-1;if(l->virado==0)l->virado=i==0?1:-1;
  l->pose=get8(b,&p)%10;l->poseTimer=get8(b,&p);
  l->atkTimer=get8(b,&p);l->atkTotal=get8(b,&p);l->atkTipo=get8(b,&p);
  l->atkStartup=get8(b,&p);l->atkActive=get8(b,&p);
  l->hitstun=get8(b,&p);l->blockstun=get8(b,&p);
  l->tauntTimer=get8(b,&p);
  int fl=get8(b,&p);l->agachado=fl&1;l->andando=(fl>>1)&1;
  l->correndo=(fl>>2)&1;l->quedaPendente=(fl>>3)&1;
  l->dashTimer=get8(b,&p);l->dashDir=get8(b,&p)-1;
  l->invuln=get8(b,&p);l->puloTimer=get8(b,&p);
  l->pousoTimer=get8(b,&p);l->quedaTimer=get8(b,&p);
  l->reacaoTipo=get8(b,&p);l->movDir=get8(b,&p)-1;
  l->agachaBlend=get8(b,&p)/100.0f;l->vitorias=get8(b,&p);
  l->escudoTimer=get16(b,&p);l->overclockTimer=get16(b,&p);
  l->lagTimer=get16(b,&p);
  int somb=get8(b,&p);l->assombrado=somb>0;
  l->skinSombra=somb>0?(somb-1)%5:0;
  assombradoHpMax[i]=get16(b,&p);assombradoAviso[i]=get8(b,&p);
  assombradoTimer[i]=get16(b,&p);
  /* fase do passo pelo deslocamento entre snapshots (protocolo
   * intacto); salto grande = teleporte/round, nao gira o ciclo */
  {float dxSnap=l->x-xAntesSnap;
   if(fabsf(dxSnap)<30&&l->y==0&&(l->andando||l->correndo||
      l->dashTimer>0))
    avancarPasso(i,dxSnap,l->correndo||l->dashTimer>0,0);}
  if(l->hp<hpAntes[i]&&tela==TELA_LUTA){
   l->flashFrame=frame; /* flash de 1 frame tambem no convidado */
   impactoFlash=26+(hpAntes[i]-l->hp)*2;
   if(impactoFlash>64)impactoFlash=64;
   {Caixa hb=hurtboxAtual(i); /* borda da hurtbox pro atacante */
    float ix=l->x+(l->virado>0?hb.x0:-hb.x1);
    soltarImpacto(ix,CHAO_Y-l->y-(hb.y0+hb.y1)/2.0f,
     l->virado>0?-1:1,0,COL_GOLD,
     0.72f+(hpAntes[i]-l->hp)/17.0f);}
   somTocar(hpAntes[i]-l->hp>=13?SOM_ACERTO_FORTE:SOM_ACERTO,
            lut[1-i].quem);}
  /* whoosh/taunt/pulo/pouso do convidado pelas bordas do estado */
  if(tela==TELA_LUTA&&fase==FASE_LUTANDO){
   if(l->atkTimer>atkAntes[i]&&atkAntes[i]==0)
    somTocar(l->atkTipo==POSE_SOCO?SOM_SOCO:
             l->atkTipo==POSE_CHUTE?SOM_CHUTE:SOM_ESPECIAL,l->quem);
   if(l->tauntTimer>tauntAntes[i]&&tauntAntes[i]==0)
    somTocar(SOM_TAUNT,l->quem);
   if(yAntes[i]==0&&l->y>0)somTocar(SOM_PULO,l->quem);
   if(yAntes[i]>0&&l->y==0)
    somTocar(l->quedaPendente?SOM_QUEDA:SOM_POUSO,l->quem);}
  piuPatoIdle(i,2); /* pato idle local, sem mudar o protocolo */}
 for(int i=0;i<2;i++){
  proj[i].ativo=get8(b,&p);proj[i].x=get16(b,&p)/2.0f;
  proj[i].y=get16(b,&p)/2.0f;proj[i].vx=get16(b,&p)/10.0f;
  proj[i].dono=get8(b,&p)&1;}
 tamTime=get8(b,&p);if(tamTime<1||tamTime>3)tamTime=1;
 timeIdxJog=get8(b,&p);timeIdxCpu=get8(b,&p);
 if(timeIdxJog>3)timeIdxJog=3;if(timeIdxCpu>3)timeIdxCpu=3;
 vencedorTime=get8(b,&p)-1;
 for(int k=0;k<3;k++){timeJog[k]=get8(b,&p)%N_SELECAO;
  skinTimeJog[k]=get8(b,&p)%5;}
 for(int k=0;k<3;k++){timeCpu[k]=get8(b,&p)%N_SELECAO;
  skinTimeCpu[k]=get8(b,&p)%5;}}
static u32 bitsParaTeclas(int bits){
 u32 k=0;
 if(bits&1)k|=KEY_LEFT;if(bits&2)k|=KEY_RIGHT;
 if(bits&4)k|=KEY_UP;if(bits&8)k|=KEY_DOWN;
 if(bits&16)k|=KEY_A;if(bits&32)k|=KEY_B;
 if(bits&64)k|=KEY_X;if(bits&128)k|=KEY_Y;
 return k;}
static int teclasParaBits(u32 k){
 int bits=0;
 if(k&KEY_LEFT)bits|=1;if(k&KEY_RIGHT)bits|=2;
 if(k&KEY_UP)bits|=4;if(k&KEY_DOWN)bits|=8;
 if(k&KEY_A)bits|=16;if(k&KEY_B)bits|=32;
 if(k&KEY_X)bits|=64;if(k&KEY_Y)bits|=128;
 return bits;}
static void pvpTratarPacote(const u8 *buf,int len){
 if(len<6||buf[0]!='R'||buf[1]!='F')return;
 if(buf[2]!=PVP_PROTO){
  pvpErro("Versoes diferentes","Os dois precisam da mesma versao do jogo.");
  return;}
 int tipo=buf[3];const u8 *p=buf+6;int plen=len-6;
 pvpUltimoPacote=frame;
 switch(tipo){
 case PKT_HELLO:{
  int eraConectado=pvpConectado;
  int tamRemoto=plen>=3?p[2]:tamTime;
  if(tamRemoto<1||tamRemoto>3)tamRemoto=tamTime;
  /* formato da sala e o do host: convidado adota e zera a
   * selecao; host responde de novo se o convidado divergir */
  if(!pvpHost&&plen>=2&&p[1]==1&&tamRemoto!=tamTime){
   tamTime=tamRemoto;selTimeEtapa=0;selRemotoEtapa=0;
   prontoLocal=prontoRemoto=0;roleta=0;
   if(tela==TELA_SELECAO)pvpEnviarSelecao();}
  if(!eraConectado){
   pvpConectado=1;pvpEnviarHello();
   if(tela==TELA_PVP)pvpEntrarSelecao();}
  else if(pvpHost&&tamRemoto!=tamTime)pvpEnviarHello();
  break;}
 case PKT_SELECAO:
  if(plen>=11&&p[0]==tamTime){ /* ignora formato velho */
   selRemotoEtapa=p[1];if(selRemotoEtapa>tamTime)
    selRemotoEtapa=tamTime;
   selRemoto=p[2]%N_SELECAO;skinRemoto=p[3]%5;
   prontoRemoto=p[4]?1:0;
   for(int k=0;k<3;k++){timeCpu[k]=p[5+k*2]%N_SELECAO;
    skinTimeCpu[k]=p[6+k*2]%5;}}
  break;
 case PKT_COMECAR:
  if(!pvpHost&&plen>=15){
   tamTime=p[0];if(tamTime<1||tamTime>3)tamTime=1;
   int cen=p[1];if(cen<1||cen>3)cen=1;
   if(p[2]>=30&&p[2]<=99)optTempo=p[2];
   for(int k=0;k<3;k++){
    timeJog[k]=p[3+k*2]%N_SELECAO;skinTimeJog[k]=p[4+k*2]%5;
    timeCpu[k]=p[9+k*2]%N_SELECAO;skinTimeCpu[k]=p[10+k*2]%5;}
   pvpQuem[0]=timeJog[0];pvpSkin[0]=skinTimeJog[0];
   pvpQuem[1]=timeCpu[0];pvpSkin[1]=skinTimeCpu[0];
   revancheLocal=revancheRemoto=0;pausado=0;
   if(ehTime())iniciarPartidaTime();else iniciarLuta();
   cenarioAtual=cen;
   pvpEnviarSimples(PKT_ACK);}
  break;
 case PKT_ACK:pvpComecarPendente=0;break;
 case PKT_INPUT:
  if(pvpHost&&plen>=2){remotoHeld=bitsParaTeclas(p[0]);
   remotoDown|=bitsParaTeclas(p[1]);}
  break;
 case PKT_SNAPSHOT:
  if(!pvpHost)pvpAplicarSnapshot(p,plen);
  break;
 case PKT_PAUSA:if(pvpHost)pvpPedidoPausa=1;break;
 case PKT_REVANCHE:if(pvpHost)revancheRemoto=1;break;
 case PKT_TCHAU:
  if(pvpConectado||tela==TELA_SELECAO||tela==TELA_LUTA)
   pvpConexaoPerdida();
  break;
 default:break;}}
void pvpReceberPacotes(void){
 if(!pvpOnline){
  if(!udsLigado||!udsNaRede)return;
  for(int i=0;i<16;i++){
   u8 buf[512];size_t real=0;u16 src=0;
   Result r=udsPullPacket(&udsCtx,buf,sizeof(buf),&real,&src);
   if(R_FAILED(r)||real==0)break;
   pvpTratarPacote(buf,(int)real);
   if(tela==TELA_PVP&&pvpEtapa==4)return; /* erro no meio */}}
 else{
  if(sockPar<0)return;
  for(int i=0;i<8;i++){
   if(tcpRxLen>=(int)sizeof(tcpRx))break;
   int n=recv(sockPar,tcpRx+tcpRxLen,
              sizeof(tcpRx)-(size_t)tcpRxLen,0);
   if(n>0)tcpRxLen+=n;
   else if(n==0){if(pvpConectado)pvpConexaoPerdida();return;}
   else{if(errno!=EAGAIN&&errno!=EWOULDBLOCK&&pvpConectado)
     pvpConexaoPerdida();break;}}
  while(tcpRxLen>=2){
   int len=tcpRx[0]|(tcpRx[1]<<8);
   if(len<6||len>250){tcpRxLen=0;break;} /* fluxo perdido */
   if(tcpRxLen<2+len)break;
   pvpTratarPacote(tcpRx+2,len);
   memmove(tcpRx,tcpRx+2+len,(size_t)(tcpRxLen-2-len));
   tcpRxLen-=2+len;
   if(tela==TELA_PVP&&pvpEtapa==4)return;}}
 pvpFlushTcp();}
/* vigilancia: timeout de pacotes + queda do UDS */
int pvpVigiar(void){ /* retorna 0 se caiu */
 if(!pvpConectado)return 1;
 if(frame-pvpUltimoPacote>360){pvpConexaoPerdida();return 0;}
 if(!pvpOnline&&udsLigado&&(frame%30)==0){
  udsConnectionStatus st;memset(&st,0,sizeof(st));
  if(R_SUCCEEDED(udsGetConnectionStatus(&st))&&st.total_nodes<2){
   pvpConexaoPerdida();return 0;}}
 return 1;}
/* ---------- comecar sala / entrar ---------- */
static void pvpPreparar(int online,int host){
 pvpFecharTransporte();
 pvpAtivo=1;pvpOnline=online;pvpHost=host;pvpConectado=0;
 prontoLocal=prontoRemoto=0;revancheLocal=revancheRemoto=0;
 remotoDown=remotoHeld=0;pvpPedidoPausa=0;pvpComecarPendente=0;
 pvpUltimoPacote=frame;pvpEsperaInicio=frame;pvpScanTimer=0;
 pvpIpHost[0]=0;}
static void pvpErroSimples(const char *msg){
 pvpErro(msg,"Confira o Wi-Fi e tente de novo.");}
static void pvpCriarLocal(void){
 pvpPreparar(0,1);
 if(R_FAILED(udsInit(0x1000,"Jogador"))){
  pvpErroSimples("Nao deu pra ligar o Wi-Fi local");return;}
 udsLigado=1;
 udsNetworkStruct rede;
 udsGenerateDefaultNetworkStruct(&rede,PVP_WLANCOMM_ID,0,2);
 Result r=udsCreateNetwork(&rede,PVP_SENHA,strlen(PVP_SENHA)+1,
  &udsCtx,PVP_CANAL,UDS_DEFAULT_RECVBUFSIZE);
 if(R_FAILED(r)){pvpErroSimples("Nao deu pra criar a sala");return;}
 udsNaRede=1;udsBindFeito=1;pvpEtapa=3;
 snprintf(pvpStatus,sizeof(pvpStatus),"Aguardando amigo...");
 snprintf(pvpDetalhe,sizeof(pvpDetalhe),
  "Local sem internet: os dois 3DS perto um do outro.");}
static void pvpEntrarLocal(void){
 pvpPreparar(0,0);
 if(R_FAILED(udsInit(0x1000,"Jogador"))){
  pvpErroSimples("Nao deu pra ligar o Wi-Fi local");return;}
 udsLigado=1;pvpEtapa=3;pvpScanTimer=0;
 snprintf(pvpStatus,sizeof(pvpStatus),"Procurando sala...");
 snprintf(pvpDetalhe,sizeof(pvpDetalhe),
  "O amigo precisa criar a sala primeiro, perto de voce.");}
static int pvpLigarSoc(void){
 socBuffer=(u32*)memalign(0x1000,0x100000);
 if(!socBuffer)return 0;
 if(R_FAILED(socInit(socBuffer,0x100000))){
  free(socBuffer);socBuffer=NULL;return 0;}
 socLigado=1;return 1;}
static void naoBloqueante(int s){
 fcntl(s,F_SETFL,fcntl(s,F_GETFL,0)|O_NONBLOCK);}
static void pvpCriarOnline(void){
 pvpPreparar(1,1);
 if(!pvpLigarSoc()){pvpErroSimples("Nao deu pra ligar a rede");return;}
 sockEscuta=socket(AF_INET,SOCK_STREAM,0);
 if(sockEscuta<0){pvpErroSimples("Nao deu pra criar a sala");return;}
 int sim=1;setsockopt(sockEscuta,SOL_SOCKET,SO_REUSEADDR,&sim,sizeof(sim));
 struct sockaddr_in end;memset(&end,0,sizeof(end));
 end.sin_family=AF_INET;end.sin_port=htons(PVP_PORTA);
 end.sin_addr.s_addr=htonl(INADDR_ANY);
 if(bind(sockEscuta,(struct sockaddr*)&end,sizeof(end))<0||
    listen(sockEscuta,1)<0){
  pvpErroSimples("Nao deu pra abrir a porta 7777");return;}
 naoBloqueante(sockEscuta);
 struct in_addr ip;memset(&ip,0,sizeof(ip));
 if(SOCU_GetIPInfo(&ip,NULL,NULL)==0&&ip.s_addr!=0)
  snprintf(pvpIpHost,sizeof(pvpIpHost),"%s",inet_ntoa(ip));
 else snprintf(pvpIpHost,sizeof(pvpIpHost),"(sem Wi-Fi?)");
 pvpEtapa=3;
 snprintf(pvpStatus,sizeof(pvpStatus),"Aguardando amigo...");
 snprintf(pvpDetalhe,sizeof(pvpDetalhe),
  "Passe seu IP pro amigo.");}
static void pvpEntrarOnline(void){
 char ipTxt[32];
 snprintf(ipTxt,sizeof(ipTxt),"%d.%d.%d.%d",
  ipOct[0],ipOct[1],ipOct[2],ipOct[3]);
 pvpPreparar(1,0);
 if(!pvpLigarSoc()){pvpErroSimples("Nao deu pra ligar a rede");return;}
 sockPar=socket(AF_INET,SOCK_STREAM,0);
 if(sockPar<0){pvpErroSimples("Nao deu pra conectar");return;}
 naoBloqueante(sockPar);
 struct sockaddr_in end;memset(&end,0,sizeof(end));
 end.sin_family=AF_INET;end.sin_port=htons(PVP_PORTA);
 end.sin_addr.s_addr=inet_addr(ipTxt);
 int r=connect(sockPar,(struct sockaddr*)&end,sizeof(end));
 if(r==0)sockConectando=2; /* ja conectou */
 else if(errno==EINPROGRESS)sockConectando=1;
 else{pvpErro("Nao deu pra conectar",
   "Confira o IP, a sala do amigo e a porta 7777.");return;}
 pvpEtapa=3;
 snprintf(pvpStatus,sizeof(pvpStatus),"Conectando...");
 snprintf(pvpDetalhe,sizeof(pvpDetalhe),"IP do amigo: %s",ipTxt);}
/* scan UDS do convidado: uma varredura por segundo (pode bloquear
 * um pouquinho, com o status ja na tela); B cancela entre elas */
static void pvpScanLocal(void){
 if(frame<pvpScanTimer)return;
 pvpScanTimer=frame+60;
 size_t tamBuf=0x4000;void *buf=malloc(tamBuf);
 if(!buf)return;
 udsNetworkScanInfo *redes=NULL;size_t total=0;
 Result r=udsScanBeacons(buf,tamBuf,&redes,&total,
  PVP_WLANCOMM_ID,0,NULL,false);
 if(R_SUCCEEDED(r)&&total>0&&redes){
  snprintf(pvpStatus,sizeof(pvpStatus),"Sala achada! Conectando...");
  udsNetworkStruct rede=redes[0].network; /* copia antes de liberar */
  free(redes);free(buf);
  Result rc=udsConnectNetwork(&rede,PVP_SENHA,strlen(PVP_SENHA)+1,
   &udsCtx,UDS_BROADCAST_NETWORKNODEID,UDSCONTYPE_Client,
   PVP_CANAL,UDS_DEFAULT_RECVBUFSIZE);
  if(R_SUCCEEDED(rc)){udsNaRede=1;udsBindFeito=1;
   pvpEsperaInicio=frame;
   snprintf(pvpStatus,sizeof(pvpStatus),"Conectado! Cumprimentando...");
   return;}
  pvpScanTimer=frame+120;
  snprintf(pvpStatus,sizeof(pvpStatus),"Procurando sala...");
  return;}
 if(redes)free(redes);
 free(buf);}
/* ---------- telas PvP (atualizacao) ---------- */
static void atualizarPvp(u32 down,u32 held){
 if(pvpEtapa==0){ /* WIRELESS LOCAL / WI-FI / VOLTAR */
  if(down&KEY_UP){pvpSel=(pvpSel+2)%3;somTocar(SOM_MENU_MOVER,-1);}
  if(down&KEY_DOWN){pvpSel=(pvpSel+1)%3;somTocar(SOM_MENU_MOVER,-1);}
  if(down&KEY_B){somTocar(SOM_MENU_VOLTAR,-1);
   formatoEtapa=1;tela=TELA_FORMATO;return;}
  if(down&KEY_A){somTocar(SOM_MENU_CONFIRMAR,-1);
   if(pvpSel==2){formatoEtapa=1;tela=TELA_FORMATO;return;}
   pvpOnline=pvpSel; pvpSel=0;pvpEtapa=1;}
  return;}
 if(pvpEtapa==1){ /* CRIAR / ENTRAR / VOLTAR */
  if(down&KEY_UP){pvpSel=(pvpSel+2)%3;somTocar(SOM_MENU_MOVER,-1);}
  if(down&KEY_DOWN){pvpSel=(pvpSel+1)%3;somTocar(SOM_MENU_MOVER,-1);}
  if(down&KEY_B){somTocar(SOM_MENU_VOLTAR,-1);pvpEtapa=0;pvpSel=pvpOnline;return;}
  if(down&KEY_A){somTocar(SOM_MENU_CONFIRMAR,-1);
   if(pvpSel==2){pvpEtapa=0;pvpSel=pvpOnline;return;}
   if(!pvpOnline){if(pvpSel==0)pvpCriarLocal();else pvpEntrarLocal();}
   else if(pvpSel==0)pvpCriarOnline();
   else pvpEtapa=2; /* digitar IP */}
  return;}
 if(pvpEtapa==2){ /* IP do amigo: D-pad escolhe e muda o numero */
  if(down&KEY_LEFT){ipSel=(ipSel+3)%4;somTocar(SOM_MENU_MOVER,-1);}
  if(down&KEY_RIGHT){ipSel=(ipSel+1)%4;somTocar(SOM_MENU_MOVER,-1);}
  int passo=(down&KEY_UP)?1:(down&KEY_DOWN)?-1:0;
  if(!passo&&(held&(KEY_UP|KEY_DOWN))&&(frame%6)==0)
   passo=(held&KEY_UP)?1:-1; /* segurar repete */
  if(passo){ipOct[ipSel]=(ipOct[ipSel]+passo+256)%256;somTocar(SOM_MENU_MOVER,-1);}
  if(down&KEY_B){somTocar(SOM_MENU_VOLTAR,-1);pvpEtapa=1;pvpSel=1;return;}
  if(down&KEY_A){somTocar(SOM_MENU_CONFIRMAR,-1);pvpEntrarOnline();}
  return;}
 if(pvpEtapa==4){ /* erro */
  if(down&(KEY_B|KEY_A)){somTocar(SOM_MENU_VOLTAR,-1);pvpAtivo=0;modo=MODO_VERSUS;tela=TELA_MENU;}
  return;}
 /* etapa 3: aguardando/conectando; B cancela e encerra */
 if(down&KEY_B){somTocar(SOM_MENU_VOLTAR,-1);
  pvpFecharTransporte();pvpAtivo=0;pvpConectado=0;modo=MODO_VERSUS;
  pvpEtapa=1;pvpSel=pvpHost?0:1;return;}
 if(!pvpOnline&&pvpHost){
  udsConnectionStatus st;memset(&st,0,sizeof(st));
  if(R_SUCCEEDED(udsGetConnectionStatus(&st))&&st.total_nodes>=2){
   snprintf(pvpStatus,sizeof(pvpStatus),"Amigo chegou! Cumprimentando...");
   if((frame%30)==0)pvpEnviarHello();}}
 if(!pvpOnline&&!pvpHost){
  if(!udsNaRede)pvpScanLocal();
  else if((frame%30)==0)pvpEnviarHello();}
 if(pvpOnline&&pvpHost&&sockPar<0&&sockEscuta>=0){
  struct sockaddr_in cli;socklen_t clen=sizeof(cli);
  int s=accept(sockEscuta,(struct sockaddr*)&cli,&clen);
  if(s>=0){sockPar=s;naoBloqueante(sockPar);
   snprintf(pvpStatus,sizeof(pvpStatus),"Amigo chegou! Cumprimentando...");
   pvpEsperaInicio=frame;}}
 if(pvpOnline&&!pvpHost&&sockConectando==1){
  fd_set ws;FD_ZERO(&ws);FD_SET(sockPar,&ws);
  struct timeval tv;tv.tv_sec=0;tv.tv_usec=0;
  if(select(sockPar+1,NULL,&ws,NULL,&tv)>0){
   int erro=0;socklen_t elen=sizeof(erro);
   getsockopt(sockPar,SOL_SOCKET,SO_ERROR,&erro,&elen);
   if(erro==0){sockConectando=2;pvpEsperaInicio=frame;
    snprintf(pvpStatus,sizeof(pvpStatus),"Conectado! Cumprimentando...");}
   else{pvpErro("Nao deu pra conectar",
     "Confira o IP, a sala do amigo e a porta 7777.");return;}}
  else if(frame-pvpEsperaInicio>600){
   pvpErro("Nao deu pra conectar",
    "Demorou demais. Confira o IP e a porta 7777.");return;}}
 if(pvpOnline&&sockPar>=0&&(frame%30)==0)pvpEnviarHello();
 pvpReceberPacotes();
 /* amigo conectou no transporte mas nao respondeu o HELLO */
 int transporteOk=pvpOnline?(sockPar>=0&&sockConectando!=1):udsNaRede;
 if(transporteOk&&!pvpConectado&&frame-pvpEsperaInicio>900)
  pvpErro("Amigo nao respondeu",
   "Os dois precisam estar na mesma versao do jogo.");}
static void atualizarSelecaoPvp(u32 down){
 pvpReceberPacotes();
 if(tela!=TELA_SELECAO)return; /* caiu/erro */
 if(!pvpVigiar())return;
 int mudou=0;
 if(down&KEY_B){
  if(prontoLocal){prontoLocal=0;mudou=1;
   somTocar(SOM_MENU_VOLTAR,-1);}
  else if(ehTime()&&selTimeEtapa>0){selTimeEtapa--;
   selJogador=timeJog[selTimeEtapa];
   skinJogador=skinTimeJog[selTimeEtapa];mudou=1;
   somTocar(SOM_MENU_VOLTAR,-1);} /* desfaz o ultimo pick */
  else{somTocar(SOM_MENU_VOLTAR,-1);pvpSairDaLuta();return;}}
 if(roleta>0){roleta--;
  if(frame%3==0){do{selJogador=rand()%N_SELECAO;}
   while(ehTime()&&jaNoTimeJog(selJogador));mudou=1;}
  if(frame%9==0)somTocar(SOM_MENU_MOVER,-1);}
 else if(!prontoLocal&&(!ehTime()||selTimeEtapa<tamTime)){
  if(down&KEY_RIGHT){do{selJogador=(selJogador+1)%N_SELECAO;}
   while(ehTime()&&jaNoTimeJog(selJogador));mudou=1;}
  if(down&KEY_LEFT){do{
    selJogador=(selJogador+N_SELECAO-1)%N_SELECAO;}
   while(ehTime()&&jaNoTimeJog(selJogador));mudou=1;}
  if(down&KEY_UP)roleta=60;
  if(down&KEY_L){skinJogador=(skinJogador+4)%5;mudou=1;}
  if(down&KEY_R){skinJogador=(skinJogador+1)%5;mudou=1;}}
 if(mudou&&!(down&KEY_A))somTocar(SOM_MENU_MOVER,-1);
 if(down&KEY_A&&roleta==0){
  if(ehTime()&&!prontoLocal&&selTimeEtapa<tamTime){
   if(jaNoTimeJog(selJogador))somTocar(SOM_MENU_ERRO,-1);
   else{timeJog[selTimeEtapa]=selJogador;
    skinTimeJog[selTimeEtapa]=skinJogador;selTimeEtapa++;
    mudou=1;somTocar(SOM_MENU_CONFIRMAR,-1);
    if(selTimeEtapa>=tamTime)prontoLocal=1; /* time fechado */
    else{skinJogador=0;
     do{selJogador=(selJogador+1)%N_SELECAO;}
     while(jaNoTimeJog(selJogador));}}}
  else{prontoLocal=!prontoLocal;mudou=1;
   somTocar(prontoLocal?SOM_MENU_CONFIRMAR:SOM_MENU_VOLTAR,-1);}}
 if(mudou||(frame%30)==0)pvpEnviarSelecao();
 if(pvpHost&&prontoLocal&&prontoRemoto)
  pvpIniciarPartidaHost(0);}
/* convidado na luta: manda inputs, recebe snapshots, nao simula */
static void atualizarLutaConvidado(u32 down,u32 held){
 pvpReceberPacotes();
 if(tela!=TELA_LUTA)return;
 if(!pvpVigiar())return;
 if(mostrandoComandos){
  if(down&(KEY_B|KEY_A)){mostrandoComandos=0;somTocar(SOM_MENU_VOLTAR,-1);}}
 else if(pausado){
  if(down&KEY_UP){pausaSel=(pausaSel+2)%3;somTocar(SOM_MENU_MOVER,-1);}
  if(down&KEY_DOWN){pausaSel=(pausaSel+1)%3;somTocar(SOM_MENU_MOVER,-1);}
  if(down&KEY_B){somTocar(SOM_MENU_VOLTAR,-1);pvpEnviarSimples(PKT_PAUSA);} /* continuar */
  else if(down&KEY_A){somTocar(SOM_MENU_CONFIRMAR,-1);
   if(pausaSel==0)pvpEnviarSimples(PKT_PAUSA);
   else if(pausaSel==1)mostrandoComandos=1;
   else{pvpSairDaLuta();return;}}}
 else if(fase==FASE_FIM_LUTA){
  if(down&KEY_A&&!revancheLocal){revancheLocal=1;somTocar(SOM_MENU_CONFIRMAR,-1);
   pvpEnviarSimples(PKT_REVANCHE);}
  else if(down&KEY_B){somTocar(SOM_MENU_VOLTAR,-1);pvpSairDaLuta();return;}}
 else if(down&KEY_START){pausaSel=0;somTocar(SOM_MENU_CONFIRMAR,-1);pvpEnviarSimples(PKT_PAUSA);}
 /* inputs: direcoes seguradas + botoes como evento */
 u8 inp[2];inp[0]=(u8)teclasParaBits(held);
 inp[1]=(!pausado&&fase!=FASE_FIM_LUTA)?
  (u8)teclasParaBits(down&(KEY_LEFT|KEY_RIGHT|KEY_UP|KEY_DOWN|
                           KEY_A|KEY_B|KEY_X|KEY_Y)):0;
 if(pausado||fase==FASE_FIM_LUTA)inp[0]=0;
 pvpEnviar(PKT_INPUT,inp,2);
 pvpFlushTcp();
 /* particulas locais (efeito visual do convidado) */
 for(int i=0;i<90;i++){Faisca *pt=&faiscas[i];if(pt->vida<=0)continue;
  pt->vida--;pt->x+=pt->vx;pt->y+=pt->vy;
  if(pt->tipo==0)pt->vy+=0.45f;
  else if(pt->tipo==2){pt->vx*=0.88f;pt->vy=pt->vy*0.9f-0.03f;}
  else if(pt->tipo==1)pt->vx*=0.8f;}
 if(shake>0)shake-=0.45f;}
/* desenho da tela PvP (mesmo visual do menu/pausa) */
static void itemPvp(float y,const char *nome,const char *desc,int sel){
 placaMenuM(sel?194:202,y,sel?572:556,62,sel);
 textoM(nome,282,desc?y+30:y+42,29,sel?COR(255,255,255):
  COR(226,216,248),-1);
 if(desc)textoM(desc,284,y+52,14,sel?COR(255,238,238):
  COR(200,180,230),-1);}
static void desenharPvpTopo(void){
 C2D_SceneBegin(topTarget);fundoMenuM();logoM(70,125);
 char buf[128];
 snprintf(buf,sizeof(buf),"VS JOGADOR %s",formatoNome());
 textoM(buf,480,176,40,COR(250,204,21),0);
 if(pvpEtapa==0){
  itemPvp(200,"WIRELESS LOCAL","sem internet, 2 consoles perto",pvpSel==0);
  itemPvp(274,"WI-FI COM INTERNET","pelo IP do amigo, porta 7777",pvpSel==1);
  itemPvp(348,"VOLTAR",NULL,pvpSel==2);
  textoM("Cada um no seu 3DS, mesmo lutador pode",480,448,17,
         COR(200,180,230),0);
  textoM("Bluetooth/Wi-Fi Direct: so no celular",480,476,15,
         COR(170,155,205),0);}
 else if(pvpEtapa==1){
  snprintf(buf,sizeof(buf),"%s - %s",formatoNome(),
   pvpOnline?"WI-FI COM INTERNET":"WIRELESS LOCAL");
  textoM(buf,480,204,20,COR(216,180,254),0);
  itemPvp(222,"CRIAR SALA","voce e o JOGADOR 1 (formato da sala)",pvpSel==0);
  itemPvp(298,"ENTRAR NA SALA",pvpOnline?"digitar o IP do amigo":"procurar a sala dele",pvpSel==1);
  itemPvp(374,"VOLTAR",NULL,pvpSel==2);
  textoM(pvpOnline?"Mesma rede Wi-Fi ou porta 7777 liberada":
         "Os dois perto um do outro, sem internet",480,478,18,
         COR(200,180,230),0);}
 else if(pvpEtapa==2){
  textoM("IP DO AMIGO",480,216,30,COR(255,255,255),0);
  for(int i=0;i<4;i++){float x=268+i*112;char b2[8];
   caixaM(x,238,96,72,CORA(20,10,38,230),
          i==ipSel?COR(250,204,21):COR(139,92,246));
   snprintf(b2,sizeof(b2),"%d",ipOct[i]);
   textoM(b2,x+48,288,40,i==ipSel?COR(250,204,21):COR(255,255,255),0);
   if(i<3)textoM(".",x+104,288,40,COR(255,255,255),0);}
  textoM("Esquerda/direita escolhe - cima/baixo muda",480,356,19,
         COR(200,180,230),0);
  placaMenuM(330,386,300,56,1);
  textoM("CONECTAR (A)",480,422,26,COR(255,255,255),0);
  textoM("B volta",480,478,18,COR(200,180,230),0);}
 else if(pvpEtapa==3){
  int pulso=(frame/18)%3;
  snprintf(buf,sizeof(buf),"%s%s",pvpStatus,
           pulso==0?"":pulso==1?".":"..");
  textoM(buf,480,252,32,COR(255,255,255),0);
  if(pvpOnline&&pvpHost&&pvpIpHost[0]){
   textoM("SEU IP:",480,306,20,COR(216,180,254),0);
   textoM(pvpIpHost,480,356,46,COR(250,204,21),0);
   textoM("porta 7777",480,390,20,COR(216,180,254),0);}
  textoM(pvpDetalhe,480,430,17,COR(200,180,230),0);
  if(pvpOnline&&pvpHost)
   textoM("Pela internet: liberar a porta 7777 no roteador",
          480,454,15,COR(200,180,230),0);
  textoM("B cancela",480,490,20,COR(248,113,113),0);}
 else{ /* erro */
  textoM(pvpStatus,480,262,36,COR(248,113,113),0);
  textoM(pvpDetalhe,480,318,19,COR(255,255,255),0);
  placaMenuM(350,368,260,56,0);
  textoM("VOLTAR (B)",480,404,26,COR(255,255,255),0);}
 textoM("versao " VERSAO_JOGO,480,524,17,COR(150,130,185),0);}

/* Tela de baixo: movimentos/comandos do personagem ESCOLHIDO
 * (Darkness os dele, Batuta os dele, Nuscas, Piu, Mushi, Alex), mais os
 * controles fisicos no layout do Mobile (direcional + botoes). */
static void desenharBaixo(void){
 C2D_SceneBegin(botTarget);
 for(int yy=0;yy<BOT_H;yy+=12){float t=yy/(float)BOT_H;
  C2D_DrawRectSolid(0,yy,0,BOT_W,13,
   COR(10+(int)(26*t*t),6+(int)(4*t),34-(int)(12*t)));}
 C2D_DrawCircleSolid(301,25,0.3f,25,CORA(139,92,246,34));
 C2D_DrawCircleSolid(301,25,0.31f,14,CORA(196,164,250,105));
 C2D_DrawLine(0,64,COR(220,38,38),BOT_W,64,COR(139,92,246),2,0.4f);
 C2D_DrawLine(0,220,COR(139,92,246),BOT_W,220,COR(220,38,38),1,0.4f);
 /* faixas alternadas atras dos comandos (leitura) */
 for(int i=0;i<8;i++)if(i%2==0)
  C2D_DrawRectSolid(6,79+i*14,0.35f,308,13,CORA(255,255,255,10));
 int idxLocal=(modo==MODO_PVP&&!pvpHost)?1:0;
 /* Assombrado: identidade sombra, golpes do estilo atual
  * (na selecao o estilo ainda nao foi sorteado: semEstilo) */
 int assombLocal=tela==TELA_LUTA?lut[idxLocal].assombrado:
  selJogador==IDX_ASSOMBRADO;
 int semEstilo=assombLocal&&tela!=TELA_LUTA;
 int quem=tela==TELA_LUTA?lut[idxLocal].quem:
  semEstilo?0:selJogador;
 int skin=tela==TELA_LUTA?lut[idxLocal].skin:skinJogador;
 int skinSombraLocal=tela==TELA_LUTA?lut[idxLocal].skinSombra:
  skinJogador;
 const Ficha*f=&FICHAS[assombLocal?IDX_ASSOMBRADO:quem];
 /* retrato + nome do escolhido */
 C2D_DrawRectSolid(6,6,0.5f,58,58,COR(250,204,21));
 C2D_DrawRectSolid(8,8,0.52f,54,54,COR(24,10,46));
 if(assombLocal){const SombraSkin*sk=&SOMBRA_SKINS[skinSombraLocal];
  C2D_DrawRectSolid(8,8,0.56f,54,54,COR(2,0,8));
  C2D_DrawEllipseSolid(14,40,0.6f,42,22,COR(10,6,22)); /* ombros */
  C2D_DrawEllipseSolid(25,12,0.62f,20,28,COR(7,4,14)); /* cabeca */
  C2D_DrawTriangle(27,16,corAlpha(sk->borda,255),14,22,
   corAlpha(sk->borda,255),27,28,corAlpha(sk->borda,255),0.61f);
  C2D_DrawCircleSolid(40,26,0.65f,5,corAlpha(sk->brilho,140));
  C2D_DrawLine(35,28,sk->olho,45,24,sk->olho,2,0.66f);}
 else if(sheets[quem]){C2D_Image img=imgLut(quem,FR_RETRATO);
  Tex3DS_SubTexture sub=*img.subtex;
  float l=img.subtex->left,r=img.subtex->right;
  sub.left=l+(r-l)*0.12f;sub.right=l+(r-l)*0.88f;
  sub.width=(u16)(img.subtex->width*0.76f);
  sub.bottom=img.subtex->top+(img.subtex->bottom-img.subtex->top)*0.36f;
  sub.height=(u16)(img.subtex->height*0.36f);img.subtex=&sub;
  C2D_ImageTint tint;C2D_ImageTint*pt=NULL;
  if(skin>0&&skin<5){C2D_PlainImageTint(&tint,SKIN_TINT[skin],0.30f);
   pt=&tint;}
  C2D_DrawImageAt(img,10,10,0.6f,pt,50.0f/sub.width,50.0f/sub.height);}
 texto(70,10,0.58f,COR(255,255,255),f->completo);
 char buf[96];
 if(assombLocal&&tela==TELA_LUTA)
  snprintf(buf,sizeof(buf),"O Chefao - copiando: %s",
   FICHAS[quem].nome);
 else snprintf(buf,sizeof(buf),"%s - %s",f->apelido,f->titulo);
 texto(70,30,0.42f,COR(216,180,254),buf);
 if(assombLocal)snprintf(buf,sizeof(buf),"Sombra: %s",
  FICHAS[IDX_ASSOMBRADO].skins[skinSombraLocal]);
 else snprintf(buf,sizeof(buf),"Roupa: %s",f->skins[skin]);
 texto(70,46,0.42f,COR(250,204,21),buf);
 /* golpes dele */
 const char*esp[N_LUTADORES]={"X  TREVA: chama/garra das trevas (30)",
  "X  RIFF: onda death metal (30)",
  "X  ERRO: janela de erro do PC (30)",
  "X  BEAT: nota do beat de rap (30)",
  "X  RAIO: raio cibernetico (30)",
  "X  SOCAO: avanca socando"};
 const char*unico[N_LUTADORES]={"Cima+X  Teleporte das Trevas (20)",
  "Cima+X  Agarrao / Ombrada punk",
  "Cima+X  Lag: carregando o rival (25)",
  "Cima+X  Rima no beat: +energia/vida",
  "Cima+X  Escudo/Overclock (25)",
  "Cima+X  Cabecada / Upper"};
 const char*frente[N_LUTADORES]={"Frente+X  Garra das Trevas (20)",
  "Frente+X  Cabecada punk (20)",
  "Frente+X  Teclado Voador +lag (20)",
  "Frente+X  Pandeiro no beat (20)",
  "Frente+X  Punho Voltaico (20)",
  "Frente+X  Soco Avancando (20)"};
 const char*tras[N_LUTADORES]={"Tras+X  Passo Sombrio invuln. (20)",
  "Tras+X  Rugido gutural (20)",
  "Tras+X  Backup +18 energia (20)",
  "Tras+X  Trompete no beat (20)",
  "Tras+X  Campo Magnetico escudo (20)",
  "Tras+X  Guarda Recuada (20)"};
 const char*extra[N_LUTADORES]={"Aura roxa com 50+ de energia",
  "Tank death metal/punk, vida 130, lento",
  "Programador serio: faz o que pode, carregando",
  "Rap e mordomia; pato do nada, tipo espirro",
  "Talento, codigo e bla-bla; desiste no drama",
  "Dramatico: historia que todos concordam"};
 texto(10,66,0.46f,COR(250,204,21),assombLocal&&tela==TELA_LUTA?
  "GOLPES DO ESTILO ATUAL:":"MOVIMENTOS DELE:");
 if(semEstilo){ /* estilo sorteado ao entrar na luta */
  texto(10,80,0.46f,COR(255,255,255),"Copia o estilo de um lutador");
  texto(10,94,0.46f,COR(255,255,255),"e troca a cada 8s ou 1/3 da vida");
  texto(10,108,0.46f,COR(216,180,254),"A soco  B chute  X especial dele");
  texto(10,122,0.46f,COR(216,180,254),"Cima+X unico do estilo atual");
  texto(10,136,0.46f,COR(216,180,254),"Frente/Tras+X direcional dele");
  texto(10,150,0.46f,COR(255,255,255),"Baixo+X  Golpe forte (50)");
  texto(10,164,0.46f,COR(255,255,255),"Y  Provocacao (so provoca, +energia)");
  texto(10,178,0.42f,COR(200,180,230),
   "Sombra padrao; no golpe vira o lutador");}
 else{
 texto(10,80,0.46f,COR(255,255,255),"A soco  B chute (agachado = baixo)");
 texto(10,94,0.46f,COR(255,255,255),esp[quem]);
 texto(10,108,0.46f,COR(216,180,254),unico[quem]);
 texto(10,122,0.46f,COR(216,180,254),frente[quem]);
 texto(10,136,0.46f,COR(216,180,254),tras[quem]);
 texto(10,150,0.46f,COR(255,255,255),"Baixo+X  Golpe forte (50)");
 const char*taunt[N_LUTADORES]={"Y  Provocacao sombrio (+energia, provoca)",
  "Y  Provocacao gutural (+energia, so provoca)",
  "Y  Provocacao serio: carregando... (+energia)",
  "Y  Provocacao rima/pato/preguica (+energia)",
  "Y  Provocacao bla-bla, birra e drama (+energia)",
  "Y  Provocacao dramatico: tchan! (+energia)"};
 texto(10,164,0.46f,COR(255,255,255),taunt[quem]);
 texto(10,178,0.42f,COR(200,180,230),extra[quem]);}
 /* tempos dele em frames: startup/ativo/recovery */
 if(semEstilo)snprintf(buf,sizeof(buf),
  "Na luta aqui vao os golpes do estilo");
 else snprintf(buf,sizeof(buf),"Tempos: soco %d/%d/%d chute %d/%d/%d esp %d/%d/%d",
  FRAMES[quem][MOV_SOCO].startup,FRAMES[quem][MOV_SOCO].active,
  FRAMES[quem][MOV_SOCO].recovery,FRAMES[quem][MOV_CHUTE].startup,
  FRAMES[quem][MOV_CHUTE].active,FRAMES[quem][MOV_CHUTE].recovery,
  FRAMES[quem][MOV_ESPECIAL].startup,FRAMES[quem][MOV_ESPECIAL].active,
  FRAMES[quem][MOV_ESPECIAL].recovery);
 texto(10,192,0.42f,COR(74,222,128),buf);
 texto(10,206,0.42f,COR(200,180,230),
  "Frente frente corre, tras tras dash");
 if(attractAtivo)textoCentro(160,224,0.42f,COR(250,204,21),
   "DEMONSTRACAO - movimentos da esquerda");
 else if(tela==TELA_INTRO)textoCentro(160,224,0.42f,
  COR(250,204,21),"A pula a abertura");
 else if(tela==TELA_SPLASH)textoCentro(160,224,0.42f,
   COR(150,130,185),"Aquela Galera - By DarknessMetal7");
 else if(tela==TELA_PONTOS)textoCentro(160,224,0.42f,
   COR(250,204,21),"Pontuacoes do Arcade (salvas no SD)");
 else if(tela==TELA_ENDING)textoCentro(160,224,0.42f,
   COR(250,204,21),"Final do campeao do Arcade!");
 else if(tela==TELA_LUTA&&modo==MODO_TREINO&&optHitbox)
  textoCentro(160,224,0.42f,COR(74,222,128),
   "Hitbox: verde corpo, vermelho ataque");
 else if(tela==TELA_LUTA&&chefaoAtivo)
  textoCentro(160,224,0.42f,COR(235,120,120),
   "CHEFAO FINAL: ASSOMBRADO copia estilos!");
 else if(tela==TELA_LUTA&&assombLocal){
  char buf2[64];snprintf(buf2,sizeof(buf2),
   "ASSOMBRADO copia: %s (troca em ~%ds)",FICHAS[quem].nome,
   assombradoTimer[idxLocal]>0?assombradoTimer[idxLocal]/60+1:0);
  textoCentro(160,224,0.42f,COR(235,120,120),buf2);}
 else if(tela==TELA_FORMATO)
  textoCentro(160,224,0.42f,COR(250,204,21),
   formatoEtapa==0?"Escolha o formato da luta":
   "Esquerda/direita: VS CPU ou VS JOGADOR");
 else if(tela==TELA_PVP){
  char buf2[64];snprintf(buf2,sizeof(buf2),
   "VS JOGADOR %s - comandos do seu lutador",formatoNome());
  textoCentro(160,224,0.42f,COR(150,130,185),buf2);}
 else if(ehTime()&&(tela==TELA_LUTA||tela==TELA_SELECAO)){
  char buf2[80];
  if(tela==TELA_LUTA){int idxTime=idxLocal==0?timeIdxJog:timeIdxCpu;
   snprintf(buf2,sizeof(buf2),"%s %s - seu lutador %d/%d",
    modo==MODO_ARCADE?"ARCADE":modo==MODO_PVP?"VS JOGADOR":"VS CPU",
    formatoNome(),idxTime<tamTime?idxTime+1:tamTime,tamTime);}
  else snprintf(buf2,sizeof(buf2),
   "%s - escolha %d/%d (L/R roupa)",formatoNome(),
   selTimeEtapa<tamTime?selTimeEtapa+1:tamTime,tamTime);
  textoCentro(160,224,0.42f,COR(150,130,185),buf2);}
 else if(modo==MODO_PVP&&(tela==TELA_LUTA||tela==TELA_SELECAO)){
  char buf2[64];snprintf(buf2,sizeof(buf2),
   "VS JOGADOR %s - voce e o JOGADOR %d",
   pvpOnline?"ONLINE":"LOCAL",pvpHost?1:2);
  textoCentro(160,224,0.42f,COR(150,130,185),buf2);}
 else if(modo==MODO_ARCADE&&tela==TELA_LUTA){
  char buf2[64];snprintf(buf2,sizeof(buf2),
   "ARCADE %s - etapa %d/%d",formatoNome(),
   arcadeIdx+1,arcadeTotal+1);
  textoCentro(160,224,0.42f,COR(150,130,185),buf2);}
 else textoCentro(160,224,0.42f,COR(150,130,185),"By DarknessMetal7");}

int main(void){
 gfxInitDefault();C3D_Init(C3D_DEFAULT_CMDBUF_SIZE);
 C2D_Init(C2D_DEFAULT_MAX_OBJECTS);C2D_Prepare();
 topTarget=C2D_CreateScreenTarget(GFX_TOP,GFX_LEFT);
 botTarget=C2D_CreateScreenTarget(GFX_BOTTOM,GFX_LEFT);
 textBuf=C2D_TextBufNew(4096);
 sheets[0]=C2D_SpriteSheetLoadFromMem(darkness_t3x,darkness_t3x_size);
 sheets[1]=C2D_SpriteSheetLoadFromMem(batuta_t3x,batuta_t3x_size);
 sheets[2]=C2D_SpriteSheetLoadFromMem(nuscas_t3x,nuscas_t3x_size);
 sheets[3]=C2D_SpriteSheetLoadFromMem(piu_t3x,piu_t3x_size);
 sheets[4]=C2D_SpriteSheetLoadFromMem(mushi_t3x,mushi_t3x_size);
 sheets[5]=C2D_SpriteSheetLoadFromMem(alex_t3x,alex_t3x_size);
 sheets2[0]=C2D_SpriteSheetLoadFromMem(darkness2_t3x,darkness2_t3x_size);
 sheets2[1]=C2D_SpriteSheetLoadFromMem(batuta2_t3x,batuta2_t3x_size);
 sheets2[2]=C2D_SpriteSheetLoadFromMem(nuscas2_t3x,nuscas2_t3x_size);
 sheets2[3]=C2D_SpriteSheetLoadFromMem(piu2_t3x,piu2_t3x_size);
 sheets2[4]=C2D_SpriteSheetLoadFromMem(mushi2_t3x,mushi2_t3x_size);
 sheets2[5]=C2D_SpriteSheetLoadFromMem(alex2_t3x,alex2_t3x_size);
 fundos=C2D_SpriteSheetLoadFromMem(fundos_t3x,fundos_t3x_size);
 /* 0.18.0: cenario pixel segue NEAREST (sem borrao, 0.17.0);
  * lutadores fieis grandes de volta ao LINEAR anterior */
 if(fundos)C3D_TexSetFilter(
  C2D_SpriteSheetGetImage(fundos,0).tex,GPU_NEAREST,GPU_NEAREST);
 for(int i=0;i<N_LUTADORES;i++){
  if(sheets[i]){
   C3D_TexSetFilter(C2D_SpriteSheetGetImage(sheets[i],0).tex,
    GPU_LINEAR,GPU_LINEAR);}
  if(sheets2[i]){
   C3D_TexSetFilter(C2D_SpriteSheetGetImage(sheets2[i],0).tex,
    GPU_LINEAR,GPU_LINEAR);}}
 srand((unsigned)svcGetSystemTick());
 audioInit(); /* sem dspfirm: mudo, sem crash */
 carregarPontos(); /* 0.6.0 placar do SD (falhou = padrao) */
 int sair=0;
 while(aptMainLoop()&&!sair){
  hidScanInput();u32 down=hidKeysDown(),held=hidKeysHeld();
  /* 0.19.0 timestep fixo 60Hz: acumulador pelo tick do ARM11
   * (268111856 Hz). Engasgo de render vira 2-3 passos de
   * simulacao (max 3, resto descartado: sem espiral e sem
   * slow-motion); frame/frameCena andam por PASSO, nao por
   * desenho. Botao apertado entre passos fica pendente. */
  static u64 tickAnt=0,acumulador=0;static u32 downPendente=0;
  u64 agora=svcGetSystemTick();
  if(!tickAnt)tickAnt=agora;
  acumulador+=agora-tickAnt;tickAnt=agora;
  const u64 passoTick=268111856ULL/60;
  int passos=(int)(acumulador/passoTick);
  if(passos>3){passos=3;acumulador=0;}
  else acumulador-=passos*passoTick;
  /* analogico (Circle Pad) = D-pad */
  circlePosition cp;hidCircleRead(&cp);static u32 analogPrev=0;u32 analog=0;
  /* 0.4.0 histerese: entra a 42, so solta abaixo de 26
   * (diagonal nao oscila entre andar/defender/pular) */
  int limX=(analogPrev&(KEY_LEFT|KEY_RIGHT))?26:42;
  int limY=(analogPrev&(KEY_UP|KEY_DOWN))?26:42;
  if(cp.dx>limX)analog|=KEY_RIGHT;if(cp.dx<-limX)analog|=KEY_LEFT;
  if(cp.dy>limY)analog|=KEY_UP;if(cp.dy<-limY)analog|=KEY_DOWN;
  down|=analog&~analogPrev;held|=analog;analogPrev=analog;
  /* segurar o D-pad repete nos menus/selecao (responsivo,
   * sem afetar a luta nem a digitacao do IP) */
  {static u32 repDir=0;static int repTimer=0;
   u32 dirHeld=held&(KEY_UP|KEY_DOWN|KEY_LEFT|KEY_RIGHT);
   int telaMenu=tela==TELA_MENU||tela==TELA_FORMATO||
    tela==TELA_SELECAO||tela==TELA_OPCOES;
   if(telaMenu&&dirHeld&&!(dirHeld&(dirHeld-1))){
    if(dirHeld==repDir){repTimer++;
     if(repTimer>22&&(repTimer-22)%5==0)down|=dirHeld;}
    else{repDir=dirHeld;repTimer=0;}}
   else{repDir=0;repTimer=0;}}
  downPendente|=down; /* inclui analogico e repeticao de menu */
  /* 0.21.0 frame sem passo (passos=0): o botao FICA pendente
   * pro proximo passo, nao e descartado (fluidez/input) */
  {u32 downPasso=passos?downPendente:0;
   if(passos)downPendente=0;
   for(int passo=0;passo<passos;passo++){
    down=passo?0:downPasso;frame++;
    if(hitstop<=0)frameCena++; /* cena congela no hitstop */
  if(tela==TELA_SPLASH){ /* abertura (botao pula) */
   if(down||--splashTimer<=0){tela=TELA_INTRO;introTimer=0;
    if(down)somTocar(SOM_MENU_CONFIRMAR,-1);}}
  else if(tela==TELA_INTRO){ /* 6 amigos entram, logo cai */
   if(down||++introTimer>636){tela=TELA_TITULO;tituloIdle=0;
    if(down)somTocar(SOM_MENU_CONFIRMAR,-1);}}
  else if(tela==TELA_PONTOS){ /* placar: auto volta ao titulo */
   if(pontosAuto==1){if(down&(KEY_A|KEY_START)){
     somTocar(SOM_MENU_CONFIRMAR,-1);tela=TELA_MENU;}
    else if(down||--pontosTimer<=0){tela=TELA_TITULO;tituloIdle=0;}}
   else if(down&(KEY_A|KEY_B)){somTocar(SOM_MENU_VOLTAR,-1);
    tela=pontosAuto==2?TELA_TITULO:TELA_MENU;tituloIdle=0;}}
  else if(tela==TELA_ENDING){endingTimer++;
   if(endingTimer>60&&(down&(KEY_A|KEY_B|KEY_START))){
    somTocar(SOM_MENU_CONFIRMAR,-1);pontosAuto=0;tela=TELA_PONTOS;}}
  else if(tela==TELA_TITULO){
   if(down&(KEY_A|KEY_START)){somTocar(SOM_MENU_CONFIRMAR,-1);
    tela=TELA_MENU;}
   else if(down&KEY_SELECT){somTocar(SOM_MENU_CONFIRMAR,-1);
    pontosAuto=2;pontosNovoIdx=-1;tela=TELA_PONTOS;}
   else if(down)tituloIdle=0;
   else if(++tituloIdle>720)iniciarAttract();} /* ~12s parado */
  else if(tela==TELA_MENU){
   if(down&KEY_UP){menuSel=(menuSel+5)%6;somTocar(SOM_MENU_MOVER,-1);}
   if(down&KEY_DOWN){menuSel=(menuSel+1)%6;somTocar(SOM_MENU_MOVER,-1);}
   if(down&KEY_A){somTocar(SOM_MENU_CONFIRMAR,-1);
    if(menuSel==0||menuSel==1){ /* ARCADE / VS: formato */
     formatoArcade=menuSel==0;formatoEtapa=0;
     formatoSel=tamTime-1;tela=TELA_FORMATO;}
    else if(menuSel==2){modo=MODO_TREINO;tamTime=1;
     if(selCpu==selJogador)selCpu=(selJogador+1)%N_SELECAO;
     tela=TELA_SELECAO;}
    else if(menuSel==3){pontosAuto=0;pontosNovoIdx=-1;
     tela=TELA_PONTOS;}
    else{optVeioDaPausa=0;
     tela=menuSel==4?TELA_OPCOES:TELA_CREDITOS;}}
   if(down&KEY_B){somTocar(SOM_MENU_VOLTAR,-1);sair=1;}}
  else if(tela==TELA_FORMATO){
   if(formatoEtapa==0){ /* 1 VS 1 / 2 VS 2 / 3 VS 3 */
    if(down&KEY_UP){formatoSel=(formatoSel+2)%3;
     somTocar(SOM_MENU_MOVER,-1);}
    if(down&KEY_DOWN){formatoSel=(formatoSel+1)%3;
     somTocar(SOM_MENU_MOVER,-1);}
    if(down&KEY_B){somTocar(SOM_MENU_VOLTAR,-1);tela=TELA_MENU;}
    else if(down&KEY_A){somTocar(SOM_MENU_CONFIRMAR,-1);
     tamTime=formatoSel+1;
     if(formatoArcade){modo=MODO_ARCADE;prepararArcade();
      pontosArcade=0;pontosRegistrado=0;pontosNovoIdx=-1;
      if(ehTime())prepararSelecaoTime();
      if(selCpu==selJogador)selCpu=(selJogador+1)%N_SELECAO;
      tela=TELA_SELECAO;}
     else formatoEtapa=1;}} /* VS: contra quem */
   else{ /* VS CPU <-> VS JOGADOR no D-pad esquerda/direita */
    if(down&(KEY_LEFT|KEY_RIGHT)){vsContraJogador=!vsContraJogador;
     somTocar(SOM_MENU_MOVER,-1);}
    if(down&KEY_B){somTocar(SOM_MENU_VOLTAR,-1);formatoEtapa=0;}
    else if(down&KEY_A){somTocar(SOM_MENU_CONFIRMAR,-1);
     if(vsContraJogador){modo=MODO_PVP;pvpEtapa=0;pvpSel=0;
      tela=TELA_PVP;}
     else{modo=MODO_VERSUS;
      if(ehTime())prepararSelecaoTime();
      if(selCpu==selJogador)selCpu=(selJogador+1)%N_SELECAO;
      tela=TELA_SELECAO;}}}}
  else if(tela==TELA_PVP)atualizarPvp(down,held);
  else if(tela==TELA_SELECAO&&modo==MODO_PVP)
   atualizarSelecaoPvp(down);
  else if(tela==TELA_SELECAO){
   if(roleta>0){roleta--;if(frame%9==0)somTocar(SOM_MENU_MOVER,-1);
    if(frame%3==0){do{selJogador=rand()%N_SELECAO;}
     while(ehTime()&&jaNoTimeJog(selJogador));
     if(modo==MODO_ARCADE&&!ehTime())prepararArcade();}
    if(roleta==0){if(modo==MODO_ARCADE&&!ehTime())prepararArcade();
     if(selCpu==selJogador)selCpu=(selJogador+1)%N_SELECAO;}}
   else{
    if(down&KEY_RIGHT){do{selJogador=(selJogador+1)%N_SELECAO;}
     while(ehTime()&&jaNoTimeJog(selJogador));
     if(modo==MODO_ARCADE&&!ehTime())prepararArcade();
     somTocar(SOM_MENU_MOVER,-1);}
    if(down&KEY_LEFT){do{
      selJogador=(selJogador+N_SELECAO-1)%N_SELECAO;}
     while(ehTime()&&jaNoTimeJog(selJogador));
     if(modo==MODO_ARCADE&&!ehTime())prepararArcade();
     somTocar(SOM_MENU_MOVER,-1);}
    if(down&KEY_UP){roleta=60;somTocar(SOM_MENU_MOVER,-1);}
    if(down&KEY_L){skinJogador=(skinJogador+4)%5;somTocar(SOM_MENU_MOVER,-1);}
    if(down&KEY_R){skinJogador=(skinJogador+1)%5;somTocar(SOM_MENU_MOVER,-1);}
    if(down&KEY_X){
     if(modo==MODO_ARCADE)somTocar(SOM_MENU_ERRO,-1);
     else if(ehTime()){sortearTimeCpu(); /* outro time da CPU */
      somTocar(SOM_MENU_MOVER,-1);}
     else{do{selCpu=(selCpu+1)%N_SELECAO;}while(selCpu==selJogador);
      skinCpu=rand()%5;somTocar(SOM_MENU_MOVER,-1);}}
    if(down&KEY_A){
     if(ehTime()){
      if(jaNoTimeJog(selJogador))somTocar(SOM_MENU_ERRO,-1);
      else{somTocar(SOM_MENU_CONFIRMAR,-1);
       timeJog[selTimeEtapa]=selJogador;
       skinTimeJog[selTimeEtapa]=skinJogador;
       selTimeEtapa++;
       if(selTimeEtapa>=tamTime){vsPendente=1;
        iniciarPartidaTime();}
       else{skinJogador=0; /* skin da proxima escolha */
        do{selJogador=(selJogador+1)%N_SELECAO;}
        while(jaNoTimeJog(selJogador));}}}
     else{somTocar(SOM_MENU_CONFIRMAR,-1);
      if(modo==MODO_ARCADE)prepararArcade();
      vsPendente=1;iniciarLuta();}}
    if(down&KEY_B){somTocar(SOM_MENU_VOLTAR,-1);
     if(ehTime()&&selTimeEtapa>0){selTimeEtapa--;
      selJogador=timeJog[selTimeEtapa];
      skinJogador=skinTimeJog[selTimeEtapa];} /* desfaz a ultima */
     else if(modo==MODO_ARCADE){formatoArcade=1;formatoEtapa=0;
      formatoSel=tamTime-1;tela=TELA_FORMATO;}
     else if(modo==MODO_VERSUS){formatoArcade=0;formatoEtapa=1;
      formatoSel=tamTime-1;tela=TELA_FORMATO;}
     else tela=TELA_MENU;}}}
  else if(tela==TELA_OPCOES){
   if(down&KEY_UP){optSel=(optSel+5)%6;somTocar(SOM_MENU_MOVER,-1);}
   if(down&KEY_DOWN){optSel=(optSel+1)%6;somTocar(SOM_MENU_MOVER,-1);}
   int d=(down&KEY_RIGHT)?1:(down&KEY_LEFT)?-1:0;
   if(d&&optSel==0){optTempo+=d*30;if(optTempo<30)optTempo=99;
    if(optTempo>99)optTempo=30;}
   if(d&&optSel==1)optDificuldade=(optDificuldade+3+d)%3;
   if(d&&optSel==2)optSom=!optSom;
   if(d&&optSel==3)optMusica=!optMusica;
   if(d&&optSel==4)optCenario=(optCenario+4+d)%4;
   if(d&&optSel==5)optHitbox=!optHitbox;
   if(d){audioTick();somTocar(SOM_MENU_MOVER,-1);} /* Som/Musica valem na hora */
   if(down&KEY_B){somTocar(SOM_MENU_VOLTAR,-1); /* veio da pausa: volta pra luta pausada */
    if(optVeioDaPausa){optVeioDaPausa=0;tela=TELA_LUTA;pausado=1;}
    else tela=TELA_MENU;}}
  else if(tela==TELA_CREDITOS){if(down&(KEY_B|KEY_A)){somTocar(SOM_MENU_VOLTAR,-1);tela=TELA_MENU;}}
  else if(modo==MODO_PVP&&!pvpHost)atualizarLutaConvidado(down,held);
  else atualizarLuta(down,held);
   }}
  audioTick(); /* troca menu<->cenario, respeita Som/Musica */
  C3D_FrameBegin(C3D_FRAME_SYNCDRAW);
  if(tela==TELA_SPLASH)desenharSplashTopo();
  else if(tela==TELA_INTRO)desenharIntroTopo();
  else if(tela==TELA_PONTOS)desenharPontosTopo();
  else if(tela==TELA_ENDING)desenharEndingTopo();
  else if(tela==TELA_TITULO)desenharTituloTopo();
  else if(tela==TELA_MENU)desenharMenuTopo();
  else if(tela==TELA_FORMATO)desenharFormatoTopo();
  else if(tela==TELA_SELECAO)desenharSelecaoTopo();
  else if(tela==TELA_OPCOES)desenharOpcoesTopo();
  else if(tela==TELA_CREDITOS)desenharCreditosTopo();
  else if(tela==TELA_PVP)desenharPvpTopo();
  else desenharLutaTopo();
  desenharBaixo();
  C3D_FrameEnd(0);}
 pvpFecharTransporte(); /* fecha UDS/SOC se sair no meio do PvP */
 audioExit();
 for(int i=0;i<N_LUTADORES;i++){
  if(sheets[i]){C2D_SpriteSheetFree(sheets[i]);}
  if(sheets2[i]){C2D_SpriteSheetFree(sheets2[i]);}}
 if(fundos)C2D_SpriteSheetFree(fundos);
 C2D_TextBufDelete(textBuf);C2D_Fini();C3D_Fini();gfxExit();return 0;}
