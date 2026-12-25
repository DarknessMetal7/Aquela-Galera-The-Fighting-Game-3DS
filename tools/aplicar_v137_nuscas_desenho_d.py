#!/usr/bin/env python3
"""0.137.0 NUSCAS (3/6) DESENHO NOVO OPCAO D --
edicoes estruturais no main.c (include do atlas
nuscas3, enum FR_ND_* 84-95, imgLut/spriteT com
fallback, carga por ultimo + filtro + free,
VERSAO_JOGO e cabecalho). Os clips entram por
tools/gerar_clips_nuscas_desenho_d.py, os frames
por tools/gerar_frames_nuscas_d.py e a paleta do
corpo restante por
tools/gerar_sprites_nuscas_corpo_d_v137.py.
Rodar uma vez sobre a 0.136.0."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"

CABECALHO = """/* 3DS 0.137.0 (NUSCAS 3/6: DESENHO NOVO OPCAO D
 * aprovada pelo Guigo em 2026-12-19 20:52 -- luz
 * de borda fria azulada no cabelo/ombros,
 * sombreado suave, rosto limpo; ordem Darkness->
 * Batuta->Nuscas->Alex->Piu->Mushi, partes
 * dificeis primeiro). 12 frames novos
 * nuscas_f60-f71: 6 poses da folha D (assinatura
 * relaxada tipo Ramon chamando com a mao aberta
 * -> preparacao agachado torcendo o tronco ->
 * giro baixo com rastro de folhas de samambaia
 * -> giro alto com anel de folhas -> retorno/
 * pouso com folhas assentando -> guarda de luta)
 * + 6 intermediarios novos por deformacao
 * alinhada faixa a faixa
 * (tools/gerar_frames_nuscas_d.py; fusao 50/50
 * gerava cabeca/braco duplo, conferido um a um:
 * cabelo cacheado preto volumoso, barba cheia,
 * camiseta verde/oliva lisa, calca cargo escura,
 * magrinho na proporcao do Darkness, ZERO
 * computador/janela verde, zero casaco, zero
 * touca, sem raposa, uma skin). Aplicados nos
 * 11 clips mais visiveis dele (421 ticks):
 * assinatura entrada 75/taunt 28/vitoria 27 na
 * sequencia da folha, idle 44 guarda respirando,
 * chute/chute giratorio, giro/agarrao giratorio,
 * super/super-seq (GIRO SAMAMBAIA TOTAL) e MAX
 * -- tabelas por
 * tools/gerar_clips_nuscas_desenho_d.py. Corpo
 * restante f00-f59 harmonizado pra paleta D
 * (saturacao mediana 0,25-0,40 -> direcao dos
 * 0,30-0,41 do D; croma comprimido leve
 * preservando luma/alfa/silhueta, 222.495 px,
 * retrato recortado do f29 harmonizado, HUD
 * retrato Opcao A intacto). So desenho: ticks/
 * dy/escY/inclinacao/smear e CAIXAS identicos
 * tick a tick aos da 0.136.0 (provado contra o
 * backup), frame data/dano/custos/balanceamento/
 * super canonico (70) intactos, PvP v3 sem campo
 * novo (SNAP_TAM 201; convidado/replay derivam
 * dos mesmos campos), outros 5 intactos (frames
 * D so quem==2; Assombrado forma-Nuscas herda
 * pelo quem). Atlas novo nuscas3 RGBA5551 (12
 * frames 168px, fonte acima dos ~157px do
 * lutador na tela de cima; 1024x512 = 1MB)
 * carregado por ultimo, depois do batuta3: sem
 * ele o imgLut cai na guarda aprovada f0, sem
 * crash; texturas ~25,1MB (limite inferior),
 * linear estimado ~29MB < teto 32MB, SystemMode
 * 64MB, sem 3D obrigatorio, sem dspfirm abre
 * mudo sem crash. gfx.zip 423 integro (12 PNG +
 * nuscas3.t3s novos). Logo/icone/banner/HUD
 * retrato Opcao A/Darkness so garra penultimo +
 * Assombrado chefao intactos, pt-BR, KOF nao
 * Smash. Honestidade: desenho novo D aplicado na
 * assinatura/idle/chute/giro/especial/super/MAX;
 * soco/recuo/andar/correr/pulo/agachar/bloquear/
 * apanhar/cair/levantar/virar/dash/esquiva/tonto
 * seguem recombinacao fina das poses aprovadas
 * harmonizadas (a folha D nao tem essas poses)
 * -- nao e desenho a mao quadro a quadro padrao
 * KOF 2002, nao e 100% nem igual ao video ainda;
 * restam Alex 4/6, Piu 5/6, Mushi 6/6, vozes
 * reais, rastreador/espacos, subir em bloco/CI/
 * aparelho real. Teste novo
 * tools/test_nuscas_desenho_d.py. Sem devkitARM
 * local o .cia so sai no CI + 3DS real -- ainda
 * nao e a vez do Guigo testar, sem upload). */
"""

TROCAS = [
    ('#include "batuta3_t3x.h" /* 0.135.0 desenho D Batuta */',
     '#include "batuta3_t3x.h" /* 0.135.0 desenho D Batuta */\n'
     '#include "nuscas3_t3x.h" /* 0.137.0 desenho D Nuscas */'),
    ('#define VERSAO_JOGO "0.136.0"',
     '#define VERSAO_JOGO "0.137.0"'),
    (""" FR_BD_MEIO_RETORNO_GUARDA=82,
 FR_BD_MEIO_GUARDAS=83 };""",
     """ FR_BD_MEIO_RETORNO_GUARDA=82,
 FR_BD_MEIO_GUARDAS=83,
 /* 0.137.0 desenho novo do Nuscas (opcao D
  * aprovada pelo Guigo 2026-12-19 20:52: luz de
  * borda fria azulada, sombreado suave, rosto
  * limpo): nuscas_f60-f65 poses da folha D
  * (assinatura chamando -> preparacao torcendo
  * -> giro baixo -> giro alto -> retorno ->
  * guarda) + f66-f71 intermediarios novos por
  * deformacao alinhada; moram no atlas nuscas3
  * (so quem==2; os outros 5 nao tem) */
 FR_ND_ASSINATURA=84,FR_ND_PREPARO=85,
 FR_ND_GIRO_BAIXO=86,FR_ND_GIRO_ALTO=87,
 FR_ND_RETORNO=88,FR_ND_GUARDA=89,
 FR_ND_MEIO_ASSIN_PREP=90,
 FR_ND_MEIO_PREP_GIRO_BAIXO=91,
 FR_ND_MEIO_GIRO_BAIXO_ALTO=92,
 FR_ND_MEIO_GIRO_ALTO_RETORNO=93,
 FR_ND_MEIO_RETORNO_GUARDA=94,
 FR_ND_MEIO_GUARDA_ASSIN=95 };"""),
    ("static C2D_SpriteSheet batuta3; /* 0.135.0 desenho D (f60-f71, so Batuta) */",
     "static C2D_SpriteSheet batuta3; /* 0.135.0 desenho D (f60-f71, so Batuta) */\n"
     "static C2D_SpriteSheet nuscas3; /* 0.137.0 desenho D (f60-f71, so Nuscas) */"),
    ("#define ATLAS_BATUTA3_N 12 /* 0.135.0 f60-f71 desenho D Batuta */",
     "#define ATLAS_BATUTA3_N 12 /* 0.135.0 f60-f71 desenho D Batuta */\n"
     "#define ATLAS_NUSCAS3_N 12 /* 0.137.0 f60-f71 desenho D Nuscas */"),
    (""" if(frame<0)frame=0;if(frame>83)frame=83; /* 0.135.0 f83 */
 if(frame>=72){ /* desenho D Batuta: so quem==1 tem;""",
     """ if(frame<0)frame=0;if(frame>95)frame=95; /* 0.137.0 f95 */
 if(frame>=84){ /* desenho D Nuscas: so quem==2 tem;
  * sem o atlas nuscas3 (ou outro lutador
  * pedindo) cai na guarda aprovada f0 do
  * sheet1, nunca indice fora do limite */
  if(quem==2&&imgAtlasOk(nuscas3,frame-84,
     ATLAS_NUSCAS3_N))
   return C2D_SpriteSheetGetImage(nuscas3,frame-84);
  if(imgAtlasOk(sheets[quem],0,ATLAS_N1[quem]))
   return C2D_SpriteSheetGetImage(sheets[quem],0);
  if(imgAtlasOk(sheets2[quem],0,ATLAS_N2[quem]))
   return C2D_SpriteSheetGetImage(sheets2[quem],0);}
 if(frame>=72){ /* desenho D Batuta: so quem==1 tem;"""),
    (""" if(quem<0||quem>=N_LUTADORES||pose<0||pose>83)return;
 if(!sheets[quem]&&!sheets2[quem]&&
    !(quem==0&&darkness3)&&
    !(quem==1&&batuta3))return;""",
     """ if(quem<0||quem>=N_LUTADORES||pose<0||pose>95)return;
 if(!sheets[quem]&&!sheets2[quem]&&
    !(quem==0&&darkness3)&&
    !(quem==1&&batuta3)&&
    !(quem==2&&nuscas3))return;"""),
    (" batuta3=C2D_SpriteSheetLoadFromMem(batuta3_t3x,batuta3_t3x_size);",
     " batuta3=C2D_SpriteSheetLoadFromMem(batuta3_t3x,batuta3_t3x_size);\n"
     " /* 0.137.0 desenho D do Nuscas por ultimo\n"
     "  * (menor prioridade no heap linear): se\n"
     "  * faltar memoria, o imgLut cai no frame\n"
     "  * aprovado equivalente, sem crash */\n"
     " nuscas3=C2D_SpriteSheetLoadFromMem(nuscas3_t3x,nuscas3_t3x_size);"),
    (""" if(imgAtlasOk(batuta3,0,ATLAS_BATUTA3_N))
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(batuta3,0).tex,
   GPU_LINEAR,GPU_LINEAR);""",
     """ if(imgAtlasOk(batuta3,0,ATLAS_BATUTA3_N))
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(batuta3,0).tex,
   GPU_LINEAR,GPU_LINEAR);
 if(imgAtlasOk(nuscas3,0,ATLAS_NUSCAS3_N))
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(nuscas3,0).tex,
   GPU_LINEAR,GPU_LINEAR);"""),
    (" if(batuta3)C2D_SpriteSheetFree(batuta3);",
     " if(batuta3)C2D_SpriteSheetFree(batuta3);\n"
     " if(nuscas3)C2D_SpriteSheetFree(nuscas3);"),
]

if __name__ == "__main__":
    texto = MAIN.read_text()
    assert "0.137.0 (NUSCAS" not in texto
    for velho, novo in TROCAS:
        assert texto.count(velho) == 1, velho[:60]
        texto = texto.replace(velho, novo)
    MAIN.write_text(CABECALHO + texto)
    print("main.c 0.137.0 desenho D do Nuscas aplicado")
