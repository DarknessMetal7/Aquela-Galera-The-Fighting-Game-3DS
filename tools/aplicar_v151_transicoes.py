#!/usr/bin/env python3
"""0.151.0 TRANSICOES QUADRO A QUADRO -- aplica no
source/main.c (frames gerados por
tools/gerar_frames_transicoes_v151.py):
- enum FR_ f159-f168 (seis) e f169-f178 (Sombra);
- tabelas NOVO151_SHEET/IDX (atlas/indice por
  lutador, folga dos atlas existentes) + codigo 3
  no imgAtlasCodigo (atlas *3) e ATLAS_N3;
- contagens ATLAS_N1/N2/N4/N5/DARK5/*3/SOMBRA;
- imgLut/spriteT teto 158 -> 178, fallback dos
  frames novos pro equivalente de sempre;
- clips: SO o token do frame muda em posicoes
  escolhidas (ticks/dx/dy/escala/inclinacao/
  smear/hurt/hit de cada CQ ficam identicos --
  frame data/dano/caixas por construcao);
- sombraFrameDoEstado: esquiva/rolamento/virar/
  tonto/bloquear/agachar/pular/pouso/andar/correr/
  apanhar ganham os frames novos pelo clip/pose.
Frame data/dano/caixas/super 70/HUD/logo/save
slots+global/PvP v3/sons intactos."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"

CABECALHO = """/* 3DS 0.151.0 (TRANSICOES QUADRO A QUADRO QUE
 * FALTAVAM -- auditoria dos 7: 274 clips, 6105
 * quadros, 3366 pares consecutivos com o mesmo
 * frame so mudando offset/escala/inclinacao;
 * entrada 75t, super-seq 84t e cair-chao 38t sao
 * holds de assinatura/deitado de proposito). As
 * poses de transicao das folhas aprovadas que
 * nunca entraram agora sao frames de verdade:
 * 10 por lutador f159-f168 (correr retorno,
 * agachar inicio/retorno, bloquear inicio/
 * retorno, pular preparo, pouso meio, apanhar
 * fundo, cair tombando, levantar meio2 -- folhas
 * 0.144/0.145 nas direcoes aprovadas Darkness D,
 * Batuta D, Nuscas D, Alex D, Piu C, Mushi E) e
 * 10 do Sombra f169-f178 (andar/correr meio,
 * pular preparo, pouso meio, agachar/bloquear
 * inicio/retorno, virar meio, apanhar meio2 --
 * folhas D da 0.150.0, capuz/olhos vermelhos/
 * garras, golpe segue silhueta do estilo
 * copiado). Clips genericos e tick dos seis +
 * sombraFrameDoEstado leem os frames novos nas
 * transicoes (correr/dash/virar-correr, agachar,
 * bloquear/troca, pular/pouso, apanhar/tonto,
 * cair/queda/rec-aerea/rolamento, levantar,
 * esquiva): SO o frame do quadro muda, ticks/
 * offset/escala/inclinacao/smear/hurt/hit de
 * cada CQ identicos -- frame data/dano/caixas/
 * super 70 intactos por construcao. Esquiva,
 * rolamento, virar e tonto do Sombra deixam de
 * ser um frame congelado. TEXTURA: nenhum atlas
 * novo, 70 PNGs na folga dos atlas existentes
 * (NOVO151_SHEET/IDX), empacotado estimado
 * ~30,4/32MB igual, gfx.zip 569. HUD/logo/save
 * slots+global/PvP v3 SNAP_TAM 201/sons
 * intactos. Honestidade: folhas geradas nas
 * direcoes aprovadas com poses selecionadas/
 * recortadas + transformacao tick a tick nos
 * holds; nao e desenho a mao quadro a quadro
 * KOF 2002, nao e 100%. Teste novo
 * tools/test_transicoes_v151.py. Sem devkitARM
 * local o .cia so sai no CI + 3DS real -- ainda
 * nao e a vez do Guigo testar, sem upload.
 */
"""

# (clip generico, indice, frame velho, frame novo)
GENERICOS = [
    ("CLIP_CORRER_Q", 7, "FR_CORRER3", "FR_CORRER_RETORNO"),
    ("CLIP_CORRER_Q", 15, "FR_CORRER3", "FR_CORRER_RETORNO"),
    ("CLIP_DASH_FRENTE_Q", 12, "FR_CORRER3", "FR_CORRER_RETORNO"),
    ("CLIP_AGACHAR_Q", 0, "FR_GUARDA3", "FR_AGACHAR_INICIO"),
    ("CLIP_AGACHAR_Q", 10, "FR_AGACHAR2", "FR_AGACHAR_RETORNO"),
    ("CLIP_BLOQUEAR_Q", 0, "FR_GUARDA3", "FR_BLOQUEAR_INICIO"),
    ("CLIP_BLOQUEAR_Q", 8, "FR_IDLE_MEIO", "FR_BLOQUEAR_RETORNO"),
    ("CLIP_PULAR_Q", 0, "FR_AGACHAR2", "FR_PULAR_PREPARO"),
    ("CLIP_PULAR_Q", 11, "FR_AGACHAR2", "FR_POUSO_MEIO"),
    ("CLIP_POUSO_Q", 2, "FR_AGACHAR2", "FR_POUSO_MEIO"),
    ("CLIP_APANHAR_Q", 2, "FR_HIT", "FR_APANHAR_FUNDO"),
    ("CLIP_TONTO_Q", 2, "FR_HIT", "FR_APANHAR_FUNDO"),
    ("CLIP_TONTO_Q", 10, "FR_HIT", "FR_APANHAR_FUNDO"),
    ("CLIP_CAIR_Q", 0, "FR_HIT3", "FR_CAIR_TOMBANDO"),
    ("CLIP_CAIR_CHAO_Q", 0, "FR_CAIR2", "FR_CAIR_TOMBANDO"),
    ("CLIP_CAIR_KO_Q", 3, "FR_CAIR2", "FR_CAIR_TOMBANDO"),
    ("CLIP_LEVANTAR_Q", 3, "FR_LEVANTAR", "FR_LEVANTAR_MEIO2"),
    ("CLIP_ROLAMENTO_Q", 3, "FR_CAIR2", "FR_CAIR_TOMBANDO"),
    ("CLIP_ESQUIVA_Q", 23, "FR_LEVANTAR", "FR_AGACHAR_RETORNO"),
]

# (sufixo do clip tick dos seis, indice, velho, novo)
TICK = [
    ("CORRER_TICK_Q", 8, "FR_CORRER3", "FR_CORRER_RETORNO"),
    ("CORRER_TICK_Q", 17, "FR_CORRER3", "FR_CORRER_RETORNO"),
    ("DASH_FRENTE_TICK_Q", 12, "FR_CORRER3", "FR_CORRER_RETORNO"),
    ("VIRAR_CORRER_TICK_Q", 2, "FR_CORRER3", "FR_CORRER_RETORNO"),
    ("AGACHAR_TICK_Q", 1, "FR_GUARDA3", "FR_AGACHAR_INICIO"),
    ("AGACHAR_TICK_Q", 29, "FR_AGACHAR", "FR_AGACHAR_RETORNO"),
    ("BLOQUEAR_TICK_Q", 0, "FR_GUARDA3", "FR_BLOQUEAR_INICIO"),
    ("BLOQUEAR_TICK_Q", 15, "FR_IDLE_MEIO", "FR_BLOQUEAR_RETORNO"),
    ("BLOQ_TROCA_TICK_Q", 2, "FR_GUARDA3", "FR_AGACHAR_INICIO"),
    ("PULAR_TICK_Q", 0, "FR_AGACHAR2", "FR_PULAR_PREPARO"),
    ("POUSO_TICK_Q", 2, "FR_AGACHAR2", "FR_POUSO_MEIO"),
    ("APANHAR_TICK_Q", 3, "FR_HIT", "FR_APANHAR_FUNDO"),
    ("APANH_AR_TICK_Q", 3, "FR_APANHAR_MEIO", "FR_APANHAR_FUNDO"),
    ("TONTO_TICK_Q", 7, "FR_HIT", "FR_APANHAR_FUNDO"),
    ("TONTO_TICK_Q", 30, "FR_HIT", "FR_APANHAR_FUNDO"),
    ("CAIR_CHAO_TICK_Q", 0, "FR_CAIR2", "FR_CAIR_TOMBANDO"),
    ("CAIR_KO_TICK_Q", 3, "FR_CAIR2", "FR_CAIR_TOMBANDO"),
    ("QUEDA_PEND_TICK_Q", 0, "FR_HIT3", "FR_CAIR_TOMBANDO"),
    ("REC_AEREA_TICK_Q", 0, "FR_CAIR2", "FR_CAIR_TOMBANDO"),
    ("ROLAMENTO_TICK_Q", 4, "FR_CAIR2", "FR_CAIR_TOMBANDO"),
    ("LEVANTAR_TICK_Q", 3, "FR_LEVANTAR", "FR_LEVANTAR_MEIO2"),
    ("ESQUIVA_TICK_Q", 23, "FR_LEVANTAR", "FR_AGACHAR_RETORNO"),
]
PREFIXOS = ["DARK", "BATUTA", "NUSCAS", "ALEX", "PIU", "MUSHI"]


def trocar(src, velho, novo, n=1):
    assert src.count(velho) >= n, velho[:80]
    return src.replace(velho, novo, n)


def substituir_quadro(src, clip, indice, velho, novo):
    padrao = re.compile(
        r"(static const ClipQuadro " + clip +
        r"\[\d+\]=\{)(.*?)(\};)", re.S)
    m = padrao.search(src)
    assert m, clip
    corpo = m.group(2)
    quadros = list(re.finditer(r"CQ\((FR_\w+),", corpo))
    assert indice < len(quadros), (clip, indice)
    q = quadros[indice]
    assert q.group(1) == velho, (clip, indice, q.group(1), velho)
    corpo = (corpo[:q.start(1)] + novo + corpo[q.end(1):])
    return src[:m.start(2)] + corpo + src[m.end(2):]


def main():
    src = MAIN.read_text()
    if "0.151.0 (TRANSICOES" in src:
        print("ja aplicado")
        return
    src = CABECALHO + src
    src = trocar(src, '#define VERSAO_JOGO "0.150.0"',
                 '#define VERSAO_JOGO "0.151.0"')

    # enum FR_ novos
    src = trocar(src, " FR_SD_D_RETORNO=158 };",
                 """ FR_SD_D_RETORNO=158,
 /* 0.151.0 transicoes que faltavam: poses das
  * folhas aprovadas 0.144/0.145 que nunca
  * entraram (10 por lutador, atlas existentes
  * via NOVO151_SHEET/IDX) */
 FR_CORRER_RETORNO=159,FR_AGACHAR_INICIO=160,
 FR_AGACHAR_RETORNO=161,FR_BLOQUEAR_INICIO=162,
 FR_BLOQUEAR_RETORNO=163,FR_PULAR_PREPARO=164,
 FR_POUSO_MEIO=165,FR_APANHAR_FUNDO=166,
 FR_CAIR_TOMBANDO=167,FR_LEVANTAR_MEIO2=168,
 /* 0.151.0 Sombra: transicoes das folhas D
  * (atlas sombra, indices 27-36) */
 FR_SD_ANDAR_MEIO=169,FR_SD_CORRER_MEIO=170,
 FR_SD_PULAR_PREPARO=171,FR_SD_POUSO_MEIO=172,
 FR_SD_AGACHAR_INICIO=173,FR_SD_AGACHAR_RETORNO=174,
 FR_SD_BLOQUEAR_INICIO=175,FR_SD_BLOQUEAR_RETORNO=176,
 FR_SD_VIRAR_MEIO=177,FR_SD_APANHAR_MEIO2=178 };""")

    # clips: so o token do frame
    total = 0
    for clip, idx, velho, novo in GENERICOS:
        src = substituir_quadro(src, clip, idx, velho, novo)
        total += 1
    for pref in PREFIXOS:
        for suf, idx, velho, novo in TICK:
            src = substituir_quadro(
                src, f"CLIP_{pref}_{suf}", idx, velho, novo)
            total += 1
    print("quadros substituidos nos clips:", total)

    # contagens de atlas
    src = trocar(src,
                 "static const signed char ATLAS_N1[6]={16,35,20,21,20,30};",
                 "static const signed char ATLAS_N1[6]={18,35,20,21,22,34}; /* 0.151.0 */")
    src = trocar(src,
                 "static const signed char ATLAS_N2[6]={15,25,5,5,21,5};",
                 "static const signed char ATLAS_N2[6]={16,35,6,6,22,6}; /* 0.151.0 */")
    src = trocar(src,
                 "static const signed char ATLAS_N5[6]={0,0,20,16,0,21};",
                 "static const signed char ATLAS_N5[6]={0,0,21,19,0,22}; /* 0.151.0 */")
    src = trocar(src,
                 "static const signed char ATLAS_N4[6]={14,0,15,18,19,0};",
                 "static const signed char ATLAS_N4[6]={14,0,18,20,21,0}; /* 0.151.0 */")
    src = trocar(src, "#define ATLAS_DARK5_N 15",
                 "#define ATLAS_DARK5_N 17 /* 0.151.0 */")
    for nome, n in [("DARK3", 17), ("BATUTA3", 17),
                    ("NUSCAS3", 17), ("ALEX3", 19),
                    ("PIU3", 16), ("MUSHI3", 17)]:
        src = trocar(src, f"#define ATLAS_{nome}_N 12",
                     f"#define ATLAS_{nome}_N {n} /* 0.151.0 */")
    src = trocar(src, "#define ATLAS_SOMBRA_N 27",
                 "#define ATLAS_SOMBRA_N 29 /* 0.151.0 */")

    # tabelas NOVO151 + ATLAS_N3 (antes do imgAtlasOk)
    tabelas = """/* 0.151.0 frames de transicao f159-f168: codigo
 * do atlas (1/2/3/4/5) e indice por lutador --
 * moram na folga dos atlas existentes, nenhum
 * atlas novo; ATLAS_N3 = contagem do atlas *3 */
static const signed char ATLAS_N3[6]={17,17,17,16,17,19};
static const signed char NOVO151_SHEET[6][10]={
 {3,3,5,5,1,3,2,1,3,3},{3,2,3,2,3,2,3,2,3,2},
 {2,5,4,3,3,4,3,4,3,3},{5,4,4,3,3,5,3,5,2,3},
 {3,2,3,1,1,3,4,4,3,3},{3,3,5,3,3,3,1,3,2,3}};
static const signed char NOVO151_IDX[6][10]={
 {12,13,15,16,16,14,15,17,15,16},
 {12,25,13,26,14,27,15,28,16,29},
 {5,20,15,12,13,16,14,17,15,16},
 {16,18,19,12,13,17,14,18,5,15},
 {12,21,13,20,21,14,19,20,15,16},
 {12,13,21,14,15,16,30,17,5,18}};
/* equivalente de sempre se o atlas nao carregar */
static const signed char NOVO151_EQ[10]={
 10,42,42,41,41,42,42,20,24,26};
/* 0.151.0 transicoes do Sombra f169-f178 na
 * folga dos atlas existentes (sombra cheio
 * estourava area/skyline; atlas novo +1MB):
 * 0=sombra, 1=batuta2, 2=alex */
static const signed char SOMBRA151_SHEET[10]={
 0,1,0,1,1,1,1,2,2,2};
static const signed char SOMBRA151_IDX[10]={
 27,30,28,31,32,33,34,31,32,33};
"""
    src = trocar(src, "static int imgAtlasOk(",
                 tabelas + "static int imgAtlasOk(")

    # codigo 3 no imgAtlasCodigo
    src = trocar(src, """ else if(codigo==2){sheet=sheets2[quem];n=ATLAS_N2[quem];}""",
                 """ else if(codigo==2){sheet=sheets2[quem];n=ATLAS_N2[quem];}
 else if(codigo==3){ /* 0.151.0 atlas *3 do lutador */
  sheet=quem==0?darkness3:quem==1?batuta3:
   quem==2?nuscas3:quem==3?piu3:quem==4?mushi3:alex3;
  n=ATLAS_N3[quem];}""")

    # imgLut: teto + ramos novos
    src = trocar(src,
                 " if(frame<0)frame=0;if(frame>158)frame=158; /* 0.150.0 f158 */",
                 " if(frame<0)frame=0;if(frame>178)frame=178; /* 0.151.0 f178 */")
    src = trocar(src, " if(frame>=132){ /* 0.150.0 Sombra D f132-f158:",
                 """ if(frame>=169){ /* 0.151.0 Sombra transicoes
  * f169-f178 na folga (SOMBRA151_SHEET/IDX) */
  int k=frame-169;
  C2D_SpriteSheet sh=SOMBRA151_SHEET[k]==0?sombra:
   SOMBRA151_SHEET[k]==1?sheets2[1]:sheets[5];
  int nn=SOMBRA151_SHEET[k]==0?ATLAS_SOMBRA_N:
   SOMBRA151_SHEET[k]==1?ATLAS_N2[1]:ATLAS_N1[5];
  if(imgAtlasOk(sh,SOMBRA151_IDX[k],nn))
   return C2D_SpriteSheetGetImage(sh,SOMBRA151_IDX[k]);
  if(imgFolha1(quem,0,&img))return img;
  if(imgFolha2(quem,0,&img))return img;
  return img;}
 if(frame>=159){ /* 0.151.0 transicoes dos seis
  * f159-f168 nos atlas existentes; sem o atlas
  * cai no frame equivalente de sempre */
  int k=frame-159;
  if(imgAtlasCodigo(quem,NOVO151_SHEET[quem][k],
     NOVO151_IDX[quem][k],&img))return img;
  return imgLut(quem,NOVO151_EQ[k]);}
 if(frame>=132){ /* 0.150.0 Sombra D f132-f158:""")

    src = trocar(src, """ if(!imgAtlasOk(sombra,frame-132,ATLAS_SOMBRA_N))
  return 0;
 C2D_Image img=C2D_SpriteSheetGetImage(sombra,
  frame-132);""",
                 """ /* 0.151.0 f169+ na folga (SOMBRA151_*) */
 C2D_SpriteSheet sheetS=sombra;
 int idxS=frame-132,nS=ATLAS_SOMBRA_N;
 if(frame>=169){int k=frame-169;
  sheetS=SOMBRA151_SHEET[k]==0?sombra:
   SOMBRA151_SHEET[k]==1?sheets2[1]:sheets[5];
  idxS=SOMBRA151_IDX[k];
  nS=SOMBRA151_SHEET[k]==0?ATLAS_SOMBRA_N:
   SOMBRA151_SHEET[k]==1?ATLAS_N2[1]:ATLAS_N1[5];}
 if(!imgAtlasOk(sheetS,idxS,nS))return 0;
 C2D_Image img=C2D_SpriteSheetGetImage(sheetS,idxS);""")

    # spriteT teto
    src = trocar(src, "pose<0||pose>158)return;",
                 "pose<0||pose>178)return; /* 0.151.0 */")

    # sombraFrameDoEstado: transicoes por clip/pose
    src = trocar(src, """    (clipId>=CLIP_MUSHI_VIRAR_TICK&&
     clipId<=CLIP_MUSHI_VIRAR_AGACH_TICK))
  return FR_SD_VIRAR;""",
                 """    (clipId>=CLIP_MUSHI_VIRAR_TICK&&
     clipId<=CLIP_MUSHI_VIRAR_AGACH_TICK))
  /* 0.151.0 virar em 3 tempos: meio -> costas
   * -> meio (era costas congelado) */
  return (pose==FR_GUARDA2)?FR_SD_VIRAR:
   FR_SD_VIRAR_MEIO;""")
    src = trocar(src, """    clipId==CLIP_MUSHI_ESQUIVA_TICK)
  return FR_SD_AGACHAR; /* esquiva achatada */""",
                 """    clipId==CLIP_MUSHI_ESQUIVA_TICK)
  /* 0.151.0 esquiva pelo quadro: giro baixo,
   * retorno subindo, saida em guarda */
  return pose==FR_CAIR2?FR_SD_CAIR2:
   pose==FR_LEVANTAR?FR_SD_AGACHAR_RETORNO:
   pose==FR_IDLE2?FR_SD_GUARDA:FR_SD_AGACHAR;""")
    src = trocar(src, """    clipId==CLIP_MUSHI_TONTO_TICK)
  return FR_SD_TONTO;""",
                 """    clipId==CLIP_MUSHI_TONTO_TICK)
  /* 0.151.0 tonto balanca entre apanhar/tonto/
   * guarda pelo quadro (era um frame so) */
  return pose==FR_HIT||pose==FR_HIT2?FR_SD_APANHAR1:
   pose==FR_APANHAR_MEIO?FR_SD_APANHAR_MEIO2:
   pose==FR_TONTO_MEIO?FR_SD_TONTO:FR_SD_GUARDA2;""")
    src = trocar(src, """    clipId==CLIP_MUSHI_ROLAMENTO_TICK)
  return FR_SD_CAIR2;""",
                 """    clipId==CLIP_MUSHI_ROLAMENTO_TICK)
  /* 0.151.0 rolamento pelo quadro do giro */
  return pose==FR_CHAO?FR_SD_CAIR_CHAO:
   pose==FR_CAIR_MEIO?FR_SD_LEVANTAR:FR_SD_CAIR2;""")
    # poses novas no switch (antes do default)
    src = trocar(src, """  case FR_SOCO:case FR_CHUTE:case FR_ESP:
  case FR_SOCO2:case FR_CHUTE2:case FR_ESP2:
   return FR_SD_D_GARRA;""",
                 """  case FR_SOCO:case FR_CHUTE:case FR_ESP:
  case FR_SOCO2:case FR_CHUTE2:case FR_ESP2:
   return FR_SD_D_GARRA;
  /* 0.151.0 frames de transicao dos seis lidos
   * pelo Sombra (forma padrao acompanha) */
  case FR_CORRER_RETORNO:return FR_SD_CORRER_MEIO;
  case FR_AGACHAR_INICIO:return FR_SD_AGACHAR_INICIO;
  case FR_AGACHAR_RETORNO:return FR_SD_AGACHAR_RETORNO;
  case FR_BLOQUEAR_INICIO:return FR_SD_BLOQUEAR_INICIO;
  case FR_BLOQUEAR_RETORNO:return FR_SD_BLOQUEAR_RETORNO;
  case FR_PULAR_PREPARO:return FR_SD_PULAR_PREPARO;
  case FR_POUSO_MEIO:return FR_SD_POUSO_MEIO;
  case FR_APANHAR_FUNDO:return FR_SD_APANHAR_MEIO2;
  case FR_CAIR_TOMBANDO:return FR_SD_CAIR1;
  case FR_LEVANTAR_MEIO2:return FR_SD_LEVANTAR;""")
    # andar/correr/apanhar meios do Sombra
    src = trocar(src, """  case FR_PASSO2:case FR_PASSAGEM:
  case FR_ANDAR_MEIO:return FR_SD_ANDAR3;""",
                 """  case FR_PASSO2:return FR_SD_ANDAR_MEIO;
  case FR_PASSAGEM:
  case FR_ANDAR_MEIO:return FR_SD_ANDAR3;""")
    src = trocar(src, "  case FR_CORRER_C:return FR_SD_CORRER3;",
                 "  case FR_CORRER_C:return FR_SD_CORRER_MEIO;")
    src = trocar(src, """  case FR_HIT2:case FR_APANHAR_MEIO:
   return FR_SD_APANHAR2;""",
                 """  case FR_HIT2:return FR_SD_APANHAR2;
  case FR_APANHAR_MEIO:return FR_SD_APANHAR_MEIO2;""")

    MAIN.write_text(src)
    print("main.c 0.151.0 aplicado")


if __name__ == "__main__":
    main()
