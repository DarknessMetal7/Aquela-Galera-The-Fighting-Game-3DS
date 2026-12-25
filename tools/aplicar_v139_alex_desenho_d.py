#!/usr/bin/env python3
"""0.139.0 ALEX (4/6) DESENHO NOVO OPCAO D --
edicoes estruturais no main.c (include do atlas
alex3, enum FR_AD_* 96-107, imgLut/spriteT com
fallback, carga por ultimo + filtro + free,
VERSAO_JOGO e cabecalho). Os clips entram por
tools/gerar_clips_alex_desenho_d.py, os frames
por tools/gerar_frames_alex_d.py e o corpo
restante limpo/harmonizado por
tools/gerar_sprites_alex_corpo_d_v139.py.
Rodar uma vez sobre a 0.138.0."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"

CABECALHO = """/* 3DS 0.139.0 (ALEX 4/6: DESENHO NOVO OPCAO D
 * aprovada pelo Guigo em 2026-12-19 21:22 --
 * sombreado suave, rosto limpo, luz de borda
 * azul fria; ordem Darkness->Batuta->Nuscas->
 * Alex->Piu->Mushi, partes dificeis primeiro).
 * 12 frames novos alex_f56-f67: 6 poses da folha
 * D (assinatura poser apontando -> preparacao
 * baixa -> avanco/sumico com fantasmas azuis ->
 * corte pelas costas com arco azul -> retorno
 * -> guarda) + 6 intermediarios novos por
 * deformacao alinhada faixa a faixa
 * (tools/gerar_frames_alex_d.py; conferido um a
 * um: bandana azul, camiseta preta lisa SEM
 * escrita METAL, sem paleto mafioso/chapeu/
 * chama, calca cargo azul, magrinho na
 * proporcao do Darkness, sem raposa, uma skin).
 * Aplicados nos 11 clips mais visiveis dele
 * (392 ticks): assinatura entrada 75/taunt 28/
 * vitoria 27 na sequencia da folha, idle 29
 * guarda respirando (idle dele e 29, rapido),
 * avanco/sumico/costas/recuo, super/super-seq
 * (CORTE PELAS COSTAS) e MAX -- tabelas por
 * tools/gerar_clips_alex_desenho_d.py. A pose
 * suja antiga FR_ESP (chama laranja + METAL)
 * saiu de TODOS os clips do Alex. Corpo
 * restante f00-f55 harmonizado pra paleta D e
 * com a estampa caveira+METAL apagada da
 * camiseta (preta lisa como na folha; alfa/
 * silhueta/rosto intactos, retrato recortado do
 * f29 limpo, HUD retrato Opcao A intacto). So
 * desenho: ticks/dy/escY/inclinacao/smear e
 * CAIXAS identicos tick a tick aos da 0.138.0
 * (provado contra o backup), frame data/dano/
 * custos/balanceamento/super canonico (70)
 * intactos, PvP v3 sem campo novo (SNAP_TAM
 * 201; convidado/replay derivam dos mesmos
 * campos), outros 5 intactos (frames D so
 * quem==5; Assombrado forma-Alex herda pelo
 * quem). Atlas novo alex3 RGBA5551 (12 frames
 * 168px, fonte acima dos ~157px do lutador na
 * tela de cima; 1024x512 = 1MB) carregado por
 * ultimo, depois do nuscas3: sem ele o imgLut
 * cai na guarda aprovada f0, sem crash;
 * texturas ~26,1MB (limite inferior), linear
 * estimado ~30MB < teto 32MB, SystemMode 64MB,
 * sem 3D obrigatorio, sem dspfirm abre mudo sem
 * crash. gfx.zip 436 integro (12 PNG + alex3.t3s
 * novos). Logo/icone/banner/HUD retrato Opcao
 * A/Darkness so garra penultimo + Assombrado
 * chefao intactos, pt-BR, KOF nao Smash.
 * Honestidade: desenho novo D aplicado na
 * assinatura/idle/familia especial/super/MAX;
 * soco/chute/recuo-de-andar/correr/pulo/
 * agachar/bloquear/apanhar/cair/levantar/virar/
 * dash/esquiva/tonto seguem recombinacao fina
 * das poses aprovadas harmonizadas e sem
 * estampa (a folha D nao tem essas poses) --
 * nao e desenho a mao quadro a quadro padrao
 * KOF 2002, nao e 100% nem igual ao video ainda;
 * restam Piu 5/6, Mushi 6/6, vozes reais,
 * rastreador/espacos, subir em bloco/CI/
 * aparelho real. Teste novo
 * tools/test_alex_desenho_d.py. Sem devkitARM
 * local o .cia so sai no CI + 3DS real -- ainda
 * nao e a vez do Guigo testar, sem upload). */
"""

TROCAS = [
    ('#include "nuscas3_t3x.h" /* 0.137.0 desenho D Nuscas */',
     '#include "nuscas3_t3x.h" /* 0.137.0 desenho D Nuscas */\n'
     '#include "alex3_t3x.h" /* 0.139.0 desenho D Alex */'),
    ('#define VERSAO_JOGO "0.138.0"',
     '#define VERSAO_JOGO "0.139.0"'),
    (""" FR_ND_MEIO_RETORNO_GUARDA=94,
 FR_ND_MEIO_GUARDA_ASSIN=95 };""",
     """ FR_ND_MEIO_RETORNO_GUARDA=94,
 FR_ND_MEIO_GUARDA_ASSIN=95,
 /* 0.139.0 desenho novo do Alex (opcao D
  * aprovada pelo Guigo 2026-12-19 21:22:
  * sombreado suave, rosto limpo, luz de borda
  * azul fria): alex_f56-f61 poses da folha D
  * (assinatura apontando -> preparacao baixa
  * -> avanco fantasmas -> corte -> retorno ->
  * guarda) + f62-f67 intermediarios novos por
  * deformacao alinhada; moram no atlas alex3
  * (so quem==5; os outros 5 nao tem) */
 FR_AD_ASSINATURA=96,FR_AD_PREPARO=97,
 FR_AD_AVANCO=98,FR_AD_CORTE=99,
 FR_AD_RETORNO=100,FR_AD_GUARDA=101,
 FR_AD_MEIO_ASSIN_PREP=102,
 FR_AD_MEIO_PREP_AVANCO=103,
 FR_AD_MEIO_AVANCO_CORTE=104,
 FR_AD_MEIO_CORTE_RETORNO=105,
 FR_AD_MEIO_RETORNO_GUARDA=106,
 FR_AD_MEIO_GUARDA_ASSIN=107 };"""),
    ("static C2D_SpriteSheet nuscas3; /* 0.137.0 desenho D (f60-f71, so Nuscas) */",
     "static C2D_SpriteSheet nuscas3; /* 0.137.0 desenho D (f60-f71, so Nuscas) */\n"
     "static C2D_SpriteSheet alex3; /* 0.139.0 desenho D (f56-f67, so Alex) */"),
    ("#define ATLAS_NUSCAS3_N 12 /* 0.137.0 f60-f71 desenho D Nuscas */",
     "#define ATLAS_NUSCAS3_N 12 /* 0.137.0 f60-f71 desenho D Nuscas */\n"
     "#define ATLAS_ALEX3_N 12 /* 0.139.0 f56-f67 desenho D Alex */"),
    (""" if(frame<0)frame=0;if(frame>95)frame=95; /* 0.137.0 f95 */
 if(frame>=84){ /* desenho D Nuscas: so quem==2 tem;""",
     """ if(frame<0)frame=0;if(frame>107)frame=107; /* 0.139.0 f107 */
 if(frame>=96){ /* desenho D Alex: so quem==5 tem;
  * sem o atlas alex3 (ou outro lutador
  * pedindo) cai na guarda aprovada f0 do
  * sheet1, nunca indice fora do limite */
  if(quem==5&&imgAtlasOk(alex3,frame-96,
     ATLAS_ALEX3_N))
   return C2D_SpriteSheetGetImage(alex3,frame-96);
  if(imgAtlasOk(sheets[quem],0,ATLAS_N1[quem]))
   return C2D_SpriteSheetGetImage(sheets[quem],0);
  if(imgAtlasOk(sheets2[quem],0,ATLAS_N2[quem]))
   return C2D_SpriteSheetGetImage(sheets2[quem],0);}
 if(frame>=84){ /* desenho D Nuscas: so quem==2 tem;"""),
    (""" if(quem<0||quem>=N_LUTADORES||pose<0||pose>95)return;
 if(!sheets[quem]&&!sheets2[quem]&&
    !(quem==0&&darkness3)&&
    !(quem==1&&batuta3)&&
    !(quem==2&&nuscas3))return;""",
     """ if(quem<0||quem>=N_LUTADORES||pose<0||pose>107)return;
 if(!sheets[quem]&&!sheets2[quem]&&
    !(quem==0&&darkness3)&&
    !(quem==1&&batuta3)&&
    !(quem==2&&nuscas3)&&
    !(quem==5&&alex3))return;"""),
    (" nuscas3=C2D_SpriteSheetLoadFromMem(nuscas3_t3x,nuscas3_t3x_size);",
     " nuscas3=C2D_SpriteSheetLoadFromMem(nuscas3_t3x,nuscas3_t3x_size);\n"
     " /* 0.139.0 desenho D do Alex por ultimo\n"
     "  * (menor prioridade no heap linear): se\n"
     "  * faltar memoria, o imgLut cai no frame\n"
     "  * aprovado equivalente, sem crash */\n"
     " alex3=C2D_SpriteSheetLoadFromMem(alex3_t3x,alex3_t3x_size);"),
    (""" if(imgAtlasOk(nuscas3,0,ATLAS_NUSCAS3_N))
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(nuscas3,0).tex,
   GPU_LINEAR,GPU_LINEAR);""",
     """ if(imgAtlasOk(nuscas3,0,ATLAS_NUSCAS3_N))
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(nuscas3,0).tex,
   GPU_LINEAR,GPU_LINEAR);
 if(imgAtlasOk(alex3,0,ATLAS_ALEX3_N))
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(alex3,0).tex,
   GPU_LINEAR,GPU_LINEAR);"""),
    (" if(nuscas3)C2D_SpriteSheetFree(nuscas3);",
     " if(nuscas3)C2D_SpriteSheetFree(nuscas3);\n"
     " if(alex3)C2D_SpriteSheetFree(alex3);"),
]

if __name__ == "__main__":
    texto = MAIN.read_text()
    assert "0.139.0 (ALEX" not in texto
    for velho, novo in TROCAS:
        assert texto.count(velho) == 1, velho[:60]
        texto = texto.replace(velho, novo)
    MAIN.write_text(CABECALHO + texto)
    print("main.c 0.139.0 desenho D do Alex aplicado")
