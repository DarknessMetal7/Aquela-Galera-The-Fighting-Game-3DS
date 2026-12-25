#!/usr/bin/env python3
"""0.143.0 MUSHI (6/6, ultimo) DESENHO NOVO OPCAO E
-- edicoes estruturais no main.c (include do atlas
mushi3, enum FR_ME_* 120-131, imgLut/spriteT com
fallback, carga por ultimo + filtro + free,
VERSAO_JOGO, cabecalho e correcao do nome do jogo
nos textos visiveis: "Aquela Galera - The Fighting
Game", pedido do Guigo 2026-12-19 22:24). Os clips
entram por tools/gerar_clips_mushi_desenho_e.py, os
frames por tools/gerar_frames_mushi_e.py, o corpo
restante harmonizado por
tools/gerar_sprites_mushi_corpo_e_v143.py e a
otimizacao de textura dos cenarios por
tools/otimizar_cenarios_v143.py. Rodar uma vez
sobre a 0.142.0."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"

CABECALHO = """/* 3DS 0.143.0 (MUSHI 6/6, ultimo: DESENHO NOVO
 * OPCAO E aprovada pelo Guigo em 2026-12-19 22:23
 * -- luz de borda quente dourada, dramatica, na
 * direcao de sombreado suave/rosto limpo; ordem
 * Darkness->Batuta->Nuscas->Alex->Piu->Mushi,
 * partes dificeis primeiro. CORRECAO DE NOME,
 * pedido do Guigo 2026-12-19 22:24: o jogo e
 * "Aquela Galera - The Fighting Game" -- textos
 * visiveis (creditos, tela de baixo do splash),
 * APP_TITLE do Makefile e Title do RSF com hifen;
 * TARGET/RealFighters3DS.rsf e identificadores
 * ficam por compatibilidade com o CI, logo/icone
 * aprovados sem alteracao).
 * 12 frames novos mushi_f60-f71: 6 poses da folha
 * E (assinatura postura de judo de maos abertas ->
 * preparo agachado buscando a pegada -> pegada
 * segurando/girando -> solta com palma estendida
 * -> retorno -> guarda) + 6 intermediarios novos
 * por deformacao alinhada faixa a faixa
 * (tools/gerar_frames_mushi_e.py; brilho dourado
 * do fundo da folha separado do corpo, conferido
 * um a um: camiseta vermelha lisa, SEM avental de
 * tatuador, SEM raio azul, cabelo preto cacheado,
 * bigode/cavanhaque leves, magrinho na proporcao
 * do Darkness, rosto limpo, sem raposa, uma skin).
 * Aplicados nos 12 clips mais visiveis dele
 * (446 ticks E de 449): assinatura entrada 75/taunt 28/
 * vitoria 27 na sequencia da folha, idle 44 guarda
 * respirando, soco (palma de judo), tremor/
 * arremesso/agarrao, postura (assinatura
 * segurada), super/super-seq (JUDO QUE JOGA
 * LONGE) e MAX -- tabelas por
 * tools/gerar_clips_mushi_desenho_e.py. Corpo
 * restante f00-f59 harmonizado pra direcao E
 * (brilho quente + luz de borda dourada;
 * alfa/silhueta/rosto intactos, retrato recortado
 * do f00 harmonizado, HUD retrato Opcao A
 * intacto). So desenho: ticks/dy/escY/inclinacao/
 * smear e CAIXAS identicos tick a tick aos da
 * 0.142.0 (provado contra o backup), frame data/
 * dano/custos/balanceamento/super canonico (70
 * energia, JUDO QUE JOGA LONGE, SDM +35% vida
 * <=25%) intactos, PvP v3 sem campo novo
 * (SNAP_TAM 201; convidado/replay derivam dos
 * mesmos campos), outros 5 intactos (frames E so
 * quem==4; Assombrado forma-Mushi herda pelo
 * quem), sons atuais ficam.
 * TEXTURA MEDIDA (tools/test_orcamento_textura.py):
 * antes LB 25,6MB / empacotado ~32,1MB -- o atlas
 * mushi3 (+1MB) estouraria o empacotado (~33,1MB >
 * heap linear 32MB). Otimizacao sem tocar sprite
 * aprovado: cenarios 640x360 -> 448x252 (acima dos
 * 400x240 da tela, veu escuro + NEAREST, 64 cores;
 * tools/otimizar_cenarios_v143.py) libera
 * empacotado 3,0 -> 1,0MB. Depois: LB 25,6MB,
 * empacotado ~31,1MB < 32MB. Atlas novo mushi3
 * RGBA5551 (12 frames 168px, 1024x512 = 1MB)
 * carregado por ultimo, depois do piu3: sem ele o
 * imgLut cai na guarda aprovada f0, sem crash;
 * SystemMode 64MB, sem 3D obrigatorio, sem
 * dspfirm abre mudo sem crash. gfx.zip 463 integro
 * (12 PNG + mushi3.t3s novos). Logo/icone Opcao 1/
 * banner/HUD retrato Opcao A/Darkness so garra
 * penultimo + Assombrado chefao intactos, pt-BR,
 * KOF nao Smash.
 * Honestidade: desenho novo E aplicado na
 * assinatura/idle/familia do golpe/postura/super/
 * MAX; chute/andar/correr/pulo/agachar/bloquear/
 * apanhar/cair/levantar/virar/dash/esquiva/tonto
 * seguem recombinacao fina das poses aprovadas
 * harmonizadas pra direcao E (a folha E nao tem
 * essas poses) -- nao e desenho a mao quadro a
 * quadro padrao KOF 2002, nao e 100% nem igual ao
 * video ainda; com o Mushi fecha o desenho novo
 * dos 6 (Darkness D, Batuta D, Nuscas D, Alex D,
 * Piu C, Mushi E); restam vozes reais, rastreador/
 * espacos, subir em bloco/CI/aparelho real. Teste
 * novo tools/test_mushi_desenho_e.py. Sem
 * devkitARM local o .cia so sai no CI + 3DS real
 * -- ainda nao e a vez do Guigo testar, sem
 * upload). */
"""

TROCAS = [
    ('#include "piu3_t3x.h" /* 0.141.0 desenho C Piu */',
     '#include "piu3_t3x.h" /* 0.141.0 desenho C Piu */\n'
     '#include "mushi3_t3x.h" /* 0.143.0 desenho E Mushi */'),
    ('#define VERSAO_JOGO "0.142.0"',
     '#define VERSAO_JOGO "0.143.0"'),
    (""" FR_PC_MEIO_RETORNO_GUARDA=118,
 FR_PC_MEIO_GUARDA_ASSIN=119 };""",
     """ FR_PC_MEIO_RETORNO_GUARDA=118,
 FR_PC_MEIO_GUARDA_ASSIN=119,
 /* 0.143.0 desenho novo do Mushi (opcao E
  * aprovada pelo Guigo 2026-12-19 22:23: luz de
  * borda quente dourada, dramatica): mushi_f60-
  * f65 poses da folha E (assinatura postura de
  * judo -> preparo agachado -> pegada -> solta
  * palma estendida -> retorno -> guarda) +
  * f66-f71 intermediarios novos por deformacao
  * alinhada; moram no atlas mushi3 (so quem==4;
  * os outros 5 nao tem) */
 FR_ME_ASSINATURA=120,FR_ME_PREPARO=121,
 FR_ME_PEGADA=122,FR_ME_SOLTA=123,
 FR_ME_RETORNO=124,FR_ME_GUARDA=125,
 FR_ME_MEIO_ASSIN_PREP=126,
 FR_ME_MEIO_PREP_PEGADA=127,
 FR_ME_MEIO_PEGADA_SOLTA=128,
 FR_ME_MEIO_SOLTA_RETORNO=129,
 FR_ME_MEIO_RETORNO_GUARDA=130,
 FR_ME_MEIO_GUARDA_ASSIN=131 };"""),
    ("static C2D_SpriteSheet piu3; /* 0.141.0 desenho C (f60-f71, so Piu) */",
     "static C2D_SpriteSheet piu3; /* 0.141.0 desenho C (f60-f71, so Piu) */\n"
     "static C2D_SpriteSheet mushi3; /* 0.143.0 desenho E (f60-f71, so Mushi) */"),
    ("#define ATLAS_PIU3_N 12 /* 0.141.0 f60-f71 desenho C Piu */",
     "#define ATLAS_PIU3_N 12 /* 0.141.0 f60-f71 desenho C Piu */\n"
     "#define ATLAS_MUSHI3_N 12 /* 0.143.0 f60-f71 desenho E Mushi */"),
    (""" if(frame<0)frame=0;if(frame>119)frame=119; /* 0.141.0 f119 */
 if(frame>=108){ /* desenho C Piu: so quem==3 tem;""",
     """ if(frame<0)frame=0;if(frame>131)frame=131; /* 0.143.0 f131 */
 if(frame>=120){ /* desenho E Mushi: so quem==4 tem;
  * sem o atlas mushi3 (ou outro lutador
  * pedindo) cai na guarda aprovada f0 do
  * sheet1, nunca indice fora do limite */
  if(quem==4&&imgAtlasOk(mushi3,frame-120,
     ATLAS_MUSHI3_N))
   return C2D_SpriteSheetGetImage(mushi3,frame-120);
  if(imgAtlasOk(sheets[quem],0,ATLAS_N1[quem]))
   return C2D_SpriteSheetGetImage(sheets[quem],0);
  if(imgAtlasOk(sheets2[quem],0,ATLAS_N2[quem]))
   return C2D_SpriteSheetGetImage(sheets2[quem],0);}
 if(frame>=108){ /* desenho C Piu: so quem==3 tem;"""),
    (""" if(quem<0||quem>=N_LUTADORES||pose<0||pose>119)return;
 if(!sheets[quem]&&!sheets2[quem]&&
    !(quem==0&&darkness3)&&
    !(quem==1&&batuta3)&&
    !(quem==2&&nuscas3)&&
    !(quem==3&&piu3)&&
    !(quem==5&&alex3))return;""",
     """ if(quem<0||quem>=N_LUTADORES||pose<0||pose>131)return;
 if(!sheets[quem]&&!sheets2[quem]&&
    !(quem==0&&darkness3)&&
    !(quem==1&&batuta3)&&
    !(quem==2&&nuscas3)&&
    !(quem==3&&piu3)&&
    !(quem==4&&mushi3)&&
    !(quem==5&&alex3))return;"""),
    (" piu3=C2D_SpriteSheetLoadFromMem(piu3_t3x,piu3_t3x_size);",
     " piu3=C2D_SpriteSheetLoadFromMem(piu3_t3x,piu3_t3x_size);\n"
     " /* 0.143.0 desenho E do Mushi por ultimo\n"
     "  * (menor prioridade no heap linear): se\n"
     "  * faltar memoria, o imgLut cai no frame\n"
     "  * aprovado equivalente, sem crash */\n"
     " mushi3=C2D_SpriteSheetLoadFromMem(mushi3_t3x,mushi3_t3x_size);"),
    (""" if(imgAtlasOk(piu3,0,ATLAS_PIU3_N))
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(piu3,0).tex,
   GPU_LINEAR,GPU_LINEAR);""",
     """ if(imgAtlasOk(piu3,0,ATLAS_PIU3_N))
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(piu3,0).tex,
   GPU_LINEAR,GPU_LINEAR);
 if(imgAtlasOk(mushi3,0,ATLAS_MUSHI3_N))
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(mushi3,0).tex,
   GPU_LINEAR,GPU_LINEAR);"""),
    (" if(piu3)C2D_SpriteSheetFree(piu3);",
     " if(piu3)C2D_SpriteSheetFree(piu3);\n"
     " if(mushi3)C2D_SpriteSheetFree(mushi3);"),
    # correcao de nome nos textos visiveis
    # (Guigo 2026-12-19 22:24)
    ('textoM("Aquela Galera The Fighting Game",480,318,23,',
     'textoM("Aquela Galera - The Fighting Game",480,318,23,'),
    ('"Aquela Galera - By DarknessMetal7");',
     '"Aquela Galera - The Fighting Game");'),
]

if __name__ == "__main__":
    texto = MAIN.read_text()
    assert "0.143.0 (MUSHI" not in texto
    for velho, novo in TROCAS:
        assert texto.count(velho) == 1, velho[:60]
        texto = texto.replace(velho, novo)
    MAIN.write_text(CABECALHO + texto)
    print("main.c 0.143.0 desenho E do Mushi aplicado")
