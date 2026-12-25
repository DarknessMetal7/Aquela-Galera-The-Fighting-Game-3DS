#!/usr/bin/env python3
"""0.135.0 BATUTA (2/6) DESENHO NOVO OPCAO D --
edicoes estruturais no main.c (include do atlas
batuta3, enum FR_BD_* 72-83, imgLut/spriteT com
fallback, carga por ultimo + filtro + free,
VERSAO_JOGO e cabecalho). Os clips entram por
tools/gerar_clips_batuta_desenho_d.py, os frames
por tools/gerar_frames_batuta_d.py e a paleta do
corpo restante por
tools/gerar_sprites_batuta_corpo_d_v135.py.
Rodar uma vez sobre a 0.134.0."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"

CABECALHO = """/* 3DS 0.135.0 (BATUTA 2/6: DESENHO NOVO OPCAO D
 * aprovada pelo Guigo em 2026-12-19 20:28 -- luz
 * de borda fria discreta, sombreado suave, rosto
 * limpo; ordem Darkness->Batuta->Nuscas->Alex->
 * Piu->Mushi, partes dificeis primeiro). 12
 * frames novos batuta_f60-f71: 6 poses da folha D
 * (guarda assinatura -> preparacao -> carga
 * agachada -> punho estendido com rachadura/
 * poeira -> retorno -> guarda) + 6 intermediarios
 * novos por deformacao alinhada faixa a faixa
 * (tools/gerar_frames_batuta_d.py; fusao 50/50
 * gerava cabeca/braco duplo, conferido um a um:
 * barba cheia, cabelo curto castanho degrade,
 * alargador, braco tatuado, regata/bermuda
 * pretas, pulseiras de tachas, magrinho na
 * proporcao do Darkness, sem bola roxa, sem
 * raposa, uma skin). Aplicados nos 12 clips mais
 * visiveis dele (446 ticks): assinatura entrada
 * 75/taunt 28/vitoria 27 na sequencia da folha,
 * idle 44 guarda respirando, soco, Punho Sismico/
 * prensa/guarda/agarrao (familia especial),
 * super/super-seq e MAX -- tabelas por
 * tools/gerar_clips_batuta_desenho_d.py. Corpo
 * restante f00-f59 harmonizado pra paleta D
 * (saturacao mediana 0,32-0,44 -> direcao dos
 * 0,27-0,34 do D; croma comprimido preservando
 * luma/alfa/silhueta, retrato recortado do f29
 * harmonizado, HUD retrato Opcao A intacto).
 * So desenho: ticks/dy/escY/inclinacao/smear e
 * CAIXAS identicos tick a tick aos da 0.134.0
 * (provado contra o backup), frame data/dano/
 * custos/balanceamento/super canonico (70)
 * intactos, PvP v3 sem campo novo (SNAP_TAM 201;
 * convidado/replay derivam dos mesmos campos),
 * outros 5 intactos (frames D so quem==1;
 * Assombrado forma-Batuta herda pelo quem).
 * Atlas novo batuta3 RGBA5551 (12 frames 168px,
 * fonte acima dos ~157px do lutador na tela de
 * cima; 1024x512 = 1MB) carregado por ultimo,
 * depois do darkness3: sem ele o imgLut cai na
 * guarda aprovada f0, sem crash; texturas
 * ~24,1MB (limite inferior), linear estimado
 * ~28MB < teto 32MB, SystemMode 64MB, sem 3D
 * obrigatorio, sem dspfirm abre mudo sem crash.
 * gfx.zip 410 integro (12 PNG + batuta3.t3s
 * novos). Logo/icone/banner/HUD retrato Opcao A/
 * Darkness so garra penultimo + Assombrado chefao
 * intactos, pt-BR, KOF nao Smash.
 * Honestidade: desenho novo D aplicado na
 * assinatura/idle/soco/Punho/especial/super/MAX;
 * andar/correr/pulo/agachar/bloquear/apanhar/
 * cair/levantar/virar/dash/esquiva/tonto/chute
 * seguem recombinacao fina das poses aprovadas
 * harmonizadas (a folha D nao tem essas poses)
 * -- nao e desenho a mao quadro a quadro padrao
 * KOF 2002, nao e 100% nem igual ao video ainda;
 * restam Nuscas 3/6, Alex 4/6, Piu 5/6, Mushi
 * 6/6, vozes reais, rastreador/espacos, subir em
 * bloco/CI/aparelho real. Teste novo
 * tools/test_batuta_desenho_d.py. Sem devkitARM
 * local o .cia so sai no CI + 3DS real -- ainda
 * nao e a vez do Guigo testar, sem upload). */
"""

TROCAS = [
    ('#include "darkness3_t3x.h" /* 0.126.0 desenho D */',
     '#include "darkness3_t3x.h" /* 0.126.0 desenho D */\n'
     '#include "batuta3_t3x.h" /* 0.135.0 desenho D Batuta */'),
    ('#define VERSAO_JOGO "0.134.0"',
     '#define VERSAO_JOGO "0.135.0"'),
    (""" FR_D_MEIO_AVANCO_CRUZ=70,
 FR_D_MEIO_CRUZADOS=71 };""",
     """ FR_D_MEIO_AVANCO_CRUZ=70,
 FR_D_MEIO_CRUZADOS=71,
 /* 0.135.0 desenho novo do Batuta (opcao D
  * aprovada pelo Guigo 2026-12-19 20:28: luz de
  * borda fria discreta, sombreado suave, rosto
  * limpo): batuta_f60-f65 poses da folha D
  * (guarda -> preparacao -> carga agachada ->
  * punho estendido -> retorno -> guarda) +
  * f66-f71 intermediarios novos por deformacao
  * alinhada; moram no atlas batuta3 (so quem==1;
  * os outros 5 nao tem) */
 FR_BD_GUARDA=72,FR_BD_PREPARO=73,FR_BD_CARGA=74,
 FR_BD_PUNHO=75,FR_BD_RETORNO=76,FR_BD_GUARDA2=77,
 FR_BD_MEIO_GUARDA_PREP=78,
 FR_BD_MEIO_PREP_CARGA=79,
 FR_BD_MEIO_CARGA_PUNHO=80,
 FR_BD_MEIO_PUNHO_RETORNO=81,
 FR_BD_MEIO_RETORNO_GUARDA=82,
 FR_BD_MEIO_GUARDAS=83 };"""),
    ("static C2D_SpriteSheet darkness3; /* 0.126.0 desenho D (f60-f71, so Darkness) */",
     "static C2D_SpriteSheet darkness3; /* 0.126.0 desenho D (f60-f71, so Darkness) */\n"
     "static C2D_SpriteSheet batuta3; /* 0.135.0 desenho D (f60-f71, so Batuta) */"),
    ("#define ATLAS_DARK3_N 12 /* 0.126.0 f60-f71 desenho D */",
     "#define ATLAS_DARK3_N 12 /* 0.126.0 f60-f71 desenho D */\n"
     "#define ATLAS_BATUTA3_N 12 /* 0.135.0 f60-f71 desenho D Batuta */"),
    (""" if(frame<0)frame=0;if(frame>71)frame=71; /* 0.126.0 f71 */
 if(frame>=60){ /* desenho D: so o Darkness tem;""",
     """ if(frame<0)frame=0;if(frame>83)frame=83; /* 0.135.0 f83 */
 if(frame>=72){ /* desenho D Batuta: so quem==1 tem;
  * sem o atlas batuta3 (ou outro lutador
  * pedindo) cai na guarda aprovada f0 do
  * sheet1, nunca indice fora do limite */
  if(quem==1&&imgAtlasOk(batuta3,frame-72,
     ATLAS_BATUTA3_N))
   return C2D_SpriteSheetGetImage(batuta3,frame-72);
  if(imgAtlasOk(sheets[quem],0,ATLAS_N1[quem]))
   return C2D_SpriteSheetGetImage(sheets[quem],0);
  if(imgAtlasOk(sheets2[quem],0,ATLAS_N2[quem]))
   return C2D_SpriteSheetGetImage(sheets2[quem],0);}
 if(frame>=60){ /* desenho D: so o Darkness tem;"""),
    (""" if(quem<0||quem>=N_LUTADORES||pose<0||pose>71)return;
 if(!sheets[quem]&&!sheets2[quem]&&
    !(quem==0&&darkness3))return;""",
     """ if(quem<0||quem>=N_LUTADORES||pose<0||pose>83)return;
 if(!sheets[quem]&&!sheets2[quem]&&
    !(quem==0&&darkness3)&&
    !(quem==1&&batuta3))return;"""),
    (" darkness3=C2D_SpriteSheetLoadFromMem(darkness3_t3x,darkness3_t3x_size);",
     " darkness3=C2D_SpriteSheetLoadFromMem(darkness3_t3x,darkness3_t3x_size);\n"
     " /* 0.135.0 desenho D do Batuta por ultimo\n"
     "  * (menor prioridade no heap linear): se\n"
     "  * faltar memoria, o imgLut cai no frame\n"
     "  * aprovado equivalente, sem crash */\n"
     " batuta3=C2D_SpriteSheetLoadFromMem(batuta3_t3x,batuta3_t3x_size);"),
    (""" if(imgAtlasOk(darkness3,0,ATLAS_DARK3_N))
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(darkness3,0).tex,
   GPU_LINEAR,GPU_LINEAR);""",
     """ if(imgAtlasOk(darkness3,0,ATLAS_DARK3_N))
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(darkness3,0).tex,
   GPU_LINEAR,GPU_LINEAR);
 if(imgAtlasOk(batuta3,0,ATLAS_BATUTA3_N))
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(batuta3,0).tex,
   GPU_LINEAR,GPU_LINEAR);"""),
    (" if(darkness3)C2D_SpriteSheetFree(darkness3);",
     " if(darkness3)C2D_SpriteSheetFree(darkness3);\n"
     " if(batuta3)C2D_SpriteSheetFree(batuta3);"),
]

if __name__ == "__main__":
    texto = MAIN.read_text()
    assert "0.135.0 (BATUTA" not in texto
    for velho, novo in TROCAS:
        assert texto.count(velho) == 1, velho[:60]
        texto = texto.replace(velho, novo)
    MAIN.write_text(CABECALHO + texto)
    print("main.c 0.135.0 desenho D do Batuta aplicado")
