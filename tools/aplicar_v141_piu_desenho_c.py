#!/usr/bin/env python3
"""0.141.0 PIU (5/6) DESENHO NOVO OPCAO C --
edicoes estruturais no main.c (include do atlas
piu3, enum FR_PC_* 108-119, imgLut/spriteT com
fallback, carga por ultimo + filtro + free,
VERSAO_JOGO e cabecalho). Os clips entram por
tools/gerar_clips_piu_desenho_c.py, os frames
por tools/gerar_frames_piu_c.py e o corpo
restante harmonizado por
tools/gerar_sprites_piu_corpo_c_v141.py.
Rodar uma vez sobre a 0.140.0."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"

CABECALHO = """/* 3DS 0.141.0 (PIU 5/6: DESENHO NOVO OPCAO C
 * aprovada pelo Guigo em 2026-12-19 21:47 --
 * sombras mais profundas, um pouco mais escura/
 * contrastada que a D dos outros; respeitar C,
 * nao converter pra D; ordem Darkness->Batuta->
 * Nuscas->Alex->Piu->Mushi, partes dificeis
 * primeiro).
 * 12 frames novos piu_f60-f71: 6 poses da folha
 * C (assinatura relaxada/boba apontando o dedo
 * de maos livres -> preparacao agachado armando
 * o soco -> golpe saindo com nota musical no
 * punho -> golpe ativo com rastro de notas ->
 * retorno -> guarda) + 6 intermediarios novos
 * por deformacao alinhada faixa a faixa
 * (tools/gerar_frames_piu_c.py; conferido um a
 * um: bone azul/branco pra tras, camiseta e
 * jeans azuis, CORDAO DOURADO RETO, simetrico e
 * centrado com pingente no centro do peito em
 * todos os quadros, sem embleminha na manga,
 * nota musical SO nos quadros do golpe, nenhum
 * teclado grudado no corpo, magrinho na
 * proporcao do Darkness, rosto limpo, sem
 * raposa, uma skin).
 * Aplicados nos 12 clips mais visiveis dele
 * (397 ticks): assinatura entrada 75/taunt 28/
 * vitoria 27 na sequencia da folha, idle 29
 * guarda respirando, soco/pandeiro, nota/
 * trompete, rima (assinatura apontando), super/
 * super-seq (BEAT FINAL DA TURMA) e MAX --
 * tabelas por tools/gerar_clips_piu_desenho_c.py.
 * As poses sujas antigas FR_ESP (teclado grudado
 * + notas, f19) e FR_ESP2 (notas ao redor fora
 * do golpe, f39) sairam de TODOS os clips do
 * Piu. Corpo restante f00-f59 harmonizado pra
 * paleta C (croma comprimido + sombra profunda;
 * alfa/silhueta/rosto intactos, retrato recortado
 * do f29 harmonizado, HUD retrato Opcao A
 * intacto). So desenho: ticks/dy/escY/inclinacao/
 * smear e CAIXAS identicos tick a tick aos da
 * 0.140.0 (provado contra o backup), frame data/
 * dano/custos/balanceamento/super canonico (70
 * energia, BEAT FINAL DA TURMA, SDM +35% vida
 * <=25%) intactos, PvP v3 sem campo novo
 * (SNAP_TAM 201; convidado/replay derivam dos
 * mesmos campos), outros 5 intactos (frames C so
 * quem==3; Assombrado forma-Piu herda pelo
 * quem), sons atuais ficam (quack preservado).
 * Atlas novo piu3 RGBA5551 (12 frames 168px,
 * fonte acima dos ~157px do lutador na tela de
 * cima; 1024x512 = 1MB) carregado por ultimo,
 * depois do alex3: sem ele o imgLut cai na
 * guarda aprovada f0, sem crash; texturas
 * ~27,1MB (limite inferior), linear estimado
 * ~31,0MB < teto 32MB, SystemMode 64MB, sem 3D
 * obrigatorio, sem dspfirm abre mudo sem crash.
 * gfx.zip 449 integro (12 PNG + piu3.t3s novos).
 * Logo/icone Opcao 1/banner/HUD retrato Opcao A/
 * Darkness so garra penultimo + Assombrado
 * chefao intactos, pt-BR, KOF nao Smash.
 * Honestidade: desenho novo C aplicado na
 * assinatura/idle/familia do golpe/super/MAX;
 * chute/andar/correr/pulo/agachar/bloquear/
 * apanhar/cair/levantar/virar/dash/esquiva/tonto
 * seguem recombinacao fina das poses aprovadas
 * harmonizadas pra paleta C (a folha C nao tem
 * essas poses) -- nao e desenho a mao quadro a
 * quadro padrao KOF 2002, nao e 100% nem igual
 * ao video ainda; restam Mushi 6/6 (folha dele;
 * atencao: mais 1 atlas de 1MB encosta no teto
 * linear estimado -- medir antes), vozes reais,
 * rastreador/espacos, subir em bloco/CI/aparelho
 * real. Teste novo tools/test_piu_desenho_c.py.
 * Sem devkitARM local o .cia so sai no CI + 3DS
 * real -- ainda nao e a vez do Guigo testar, sem
 * upload). */
"""

TROCAS = [
    ('#include "alex3_t3x.h" /* 0.139.0 desenho D Alex */',
     '#include "alex3_t3x.h" /* 0.139.0 desenho D Alex */\n'
     '#include "piu3_t3x.h" /* 0.141.0 desenho C Piu */'),
    ('#define VERSAO_JOGO "0.140.0"',
     '#define VERSAO_JOGO "0.141.0"'),
    (""" FR_AD_MEIO_RETORNO_GUARDA=106,
 FR_AD_MEIO_GUARDA_ASSIN=107 };""",
     """ FR_AD_MEIO_RETORNO_GUARDA=106,
 FR_AD_MEIO_GUARDA_ASSIN=107,
 /* 0.141.0 desenho novo do Piu (opcao C
  * aprovada pelo Guigo 2026-12-19 21:47:
  * sombras mais profundas, mais escura/
  * contrastada que a D): piu_f60-f65 poses da
  * folha C (assinatura apontando -> preparacao
  * agachado -> golpe com nota -> ativo com
  * rastro de notas -> retorno -> guarda) +
  * f66-f71 intermediarios novos por deformacao
  * alinhada; moram no atlas piu3 (so quem==3;
  * os outros 5 nao tem) */
 FR_PC_ASSINATURA=108,FR_PC_PREPARO=109,
 FR_PC_GOLPE=110,FR_PC_ATIVO=111,
 FR_PC_RETORNO=112,FR_PC_GUARDA=113,
 FR_PC_MEIO_ASSIN_PREP=114,
 FR_PC_MEIO_PREP_GOLPE=115,
 FR_PC_MEIO_GOLPE_ATIVO=116,
 FR_PC_MEIO_ATIVO_RETORNO=117,
 FR_PC_MEIO_RETORNO_GUARDA=118,
 FR_PC_MEIO_GUARDA_ASSIN=119 };"""),
    ("static C2D_SpriteSheet alex3; /* 0.139.0 desenho D (f56-f67, so Alex) */",
     "static C2D_SpriteSheet alex3; /* 0.139.0 desenho D (f56-f67, so Alex) */\n"
     "static C2D_SpriteSheet piu3; /* 0.141.0 desenho C (f60-f71, so Piu) */"),
    ("#define ATLAS_ALEX3_N 12 /* 0.139.0 f56-f67 desenho D Alex */",
     "#define ATLAS_ALEX3_N 12 /* 0.139.0 f56-f67 desenho D Alex */\n"
     "#define ATLAS_PIU3_N 12 /* 0.141.0 f60-f71 desenho C Piu */"),
    (""" if(frame<0)frame=0;if(frame>107)frame=107; /* 0.139.0 f107 */
 if(frame>=96){ /* desenho D Alex: so quem==5 tem;""",
     """ if(frame<0)frame=0;if(frame>119)frame=119; /* 0.141.0 f119 */
 if(frame>=108){ /* desenho C Piu: so quem==3 tem;
  * sem o atlas piu3 (ou outro lutador
  * pedindo) cai na guarda aprovada f0 do
  * sheet1, nunca indice fora do limite */
  if(quem==3&&imgAtlasOk(piu3,frame-108,
     ATLAS_PIU3_N))
   return C2D_SpriteSheetGetImage(piu3,frame-108);
  if(imgAtlasOk(sheets[quem],0,ATLAS_N1[quem]))
   return C2D_SpriteSheetGetImage(sheets[quem],0);
  if(imgAtlasOk(sheets2[quem],0,ATLAS_N2[quem]))
   return C2D_SpriteSheetGetImage(sheets2[quem],0);}
 if(frame>=96){ /* desenho D Alex: so quem==5 tem;"""),
    (""" if(quem<0||quem>=N_LUTADORES||pose<0||pose>107)return;
 if(!sheets[quem]&&!sheets2[quem]&&
    !(quem==0&&darkness3)&&
    !(quem==1&&batuta3)&&
    !(quem==2&&nuscas3)&&
    !(quem==5&&alex3))return;""",
     """ if(quem<0||quem>=N_LUTADORES||pose<0||pose>119)return;
 if(!sheets[quem]&&!sheets2[quem]&&
    !(quem==0&&darkness3)&&
    !(quem==1&&batuta3)&&
    !(quem==2&&nuscas3)&&
    !(quem==3&&piu3)&&
    !(quem==5&&alex3))return;"""),
    (" alex3=C2D_SpriteSheetLoadFromMem(alex3_t3x,alex3_t3x_size);",
     " alex3=C2D_SpriteSheetLoadFromMem(alex3_t3x,alex3_t3x_size);\n"
     " /* 0.141.0 desenho C do Piu por ultimo\n"
     "  * (menor prioridade no heap linear): se\n"
     "  * faltar memoria, o imgLut cai no frame\n"
     "  * aprovado equivalente, sem crash */\n"
     " piu3=C2D_SpriteSheetLoadFromMem(piu3_t3x,piu3_t3x_size);"),
    (""" if(imgAtlasOk(alex3,0,ATLAS_ALEX3_N))
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(alex3,0).tex,
   GPU_LINEAR,GPU_LINEAR);""",
     """ if(imgAtlasOk(alex3,0,ATLAS_ALEX3_N))
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(alex3,0).tex,
   GPU_LINEAR,GPU_LINEAR);
 if(imgAtlasOk(piu3,0,ATLAS_PIU3_N))
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(piu3,0).tex,
   GPU_LINEAR,GPU_LINEAR);"""),
    (" if(alex3)C2D_SpriteSheetFree(alex3);",
     " if(alex3)C2D_SpriteSheetFree(alex3);\n"
     " if(piu3)C2D_SpriteSheetFree(piu3);"),
]

if __name__ == "__main__":
    texto = MAIN.read_text()
    assert "0.141.0 (PIU" not in texto
    for velho, novo in TROCAS:
        assert texto.count(velho) == 1, velho[:60]
        texto = texto.replace(velho, novo)
    MAIN.write_text(CABECALHO + texto)
    print("main.c 0.141.0 desenho C do Piu aplicado")
