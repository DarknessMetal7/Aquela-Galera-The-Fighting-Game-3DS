#!/usr/bin/env python3
"""Aplica a EXPANSAO do Darkness (2a rodada
2026-12-21) no source/main.c: enum f179-f186, atlas
darkness6 sob gate de conjunto (so luta solo/
selecao; turma/menu/ending/time nao carregam --
heap do Old), fallback imgLut pro frame equivalente
e 60 subquadros religados SO pelo token do frame
(ticks/dx/dy/escala/inclinacao/smear/hurt/hit
identicos). Idempotente a partir do backup datado
tools/backup-darkness-expansao-2026-12-21/."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
BACKUP = (BASE / "tools" / "backup-darkness-expansao-2026-12-21"
          / "source" / "main.c")
MAIN = BASE / "source" / "main.c"

# clip -> {indice do subquadro: frame novo}
RELIGAR = {
    "CLIP_GARRA1_TICK": {3: "FR_D_AVANCO_MEIO", 4: "FR_D_AVANCO_MEIO",
                         7: "FR_D_AVANCO_SUSTENTADO",
                         8: "FR_D_AVANCO_SUSTENTADO"},
    "CLIP_GARRA2_TICK": {4: "FR_D_AVANCO_MEIO", 5: "FR_D_AVANCO_MEIO",
                         8: "FR_D_AVANCO_SUSTENTADO",
                         9: "FR_D_AVANCO_SUSTENTADO"},
    "CLIP_GARRA3_TICK": {4: "FR_D_AVANCO_MEIO", 5: "FR_D_AVANCO_MEIO",
                         6: "FR_D_AVANCO_MEIO",
                         9: "FR_D_AVANCO_SUSTENTADO",
                         10: "FR_D_AVANCO_SUSTENTADO",
                         11: "FR_D_AVANCO_SUSTENTADO"},
    "CLIP_TREVA_TICK": {4: "FR_D_GARRAS_BAIXANDO",
                        5: "FR_D_GARRAS_BAIXANDO",
                        9: "FR_D_AGACHADO_VARRE",
                        16: "FR_D_AGACHADO_VARRE"},
    "CLIP_TELEPORTE_TICK": {4: "FR_D_GARRAS_BAIXANDO",
                            9: "FR_D_AGACHADO_VARRE"},
    "CLIP_PASSO_TICK": {2: "FR_D_AGACHADO_VARRE",
                        6: "FR_D_GARRAS_BAIXANDO"},
    "CLIP_SUPER_TICK": {11: "FR_D_AGACHADO_VARRE",
                        15: "FR_D_AGACHADO_VARRE",
                        17: "FR_D_GARRAS_BAIXANDO",
                        34: "FR_D_GARRAS_BAIXANDO"},
    "CLIP_SUPER_SEQ_TICK": {4: "FR_D_GARRAS_BAIXANDO",
                            5: "FR_D_GARRAS_BAIXANDO",
                            11: "FR_D_AGACHADO_VARRE",
                            23: "FR_D_AGACHADO_VARRE",
                            41: "FR_D_AGACHADO_VARRE",
                            50: "FR_D_AGACHADO_VARRE"},
    "CLIP_DARK_MAX_TICK": {4: "FR_D_CRUZADO_RESPIRO",
                           6: "FR_D_GARRAS_BAIXANDO",
                           19: "FR_D_CRUZADO_RESPIRO"},
    "CLIP_DARK_ENTRADA_TICK": {2: "FR_D_CRUZADO_RESPIRO",
                               3: "FR_D_CRUZADO_RESPIRO",
                               17: "FR_D_ABRINDO_MEIO",
                               18: "FR_D_ABRINDO_MEIO",
                               19: "FR_D_ABRINDO_MEIO",
                               61: "FR_D_AVANCO_MEIO",
                               62: "FR_D_AVANCO_MEIO",
                               68: "FR_D_AVANCO_SUSTENTADO",
                               69: "FR_D_AVANCO_SUSTENTADO"},
    "CLIP_DARK_CAIR_CHAO_TICK": {6: "FR_D_TOMBANDO_MEIO",
                                 7: "FR_D_TOMBANDO_MEIO",
                                 26: "FR_D_CHAO_ASSENTA",
                                 27: "FR_D_CHAO_ASSENTA",
                                 36: "FR_D_CHAO_ASSENTA",
                                 37: "FR_D_CHAO_ASSENTA"},
    "CLIP_DARK_CAIR_KO_TICK": {6: "FR_D_TOMBANDO_MEIO",
                               7: "FR_D_TOMBANDO_MEIO",
                               36: "FR_D_CHAO_ASSENTA",
                               37: "FR_D_CHAO_ASSENTA"},
    "CLIP_DARK_IDLE_TICK": {5: "FR_D_CRUZADO_RESPIRO",
                            17: "FR_D_CRUZADO_RESPIRO",
                            32: "FR_D_CRUZADO_RESPIRO"},
    "CLIP_DARK_SOCO_TICK": {3: "FR_D_AVANCO_MEIO",
                            5: "FR_D_AVANCO_SUSTENTADO",
                            6: "FR_D_AVANCO_SUSTENTADO"},
}


def troca(s, velho, novo):
    assert s.count(velho) == 1, velho[:70]
    return s.replace(velho, novo)


s = BACKUP.read_text()

# cabecalho da leva
s = troca(s, "/* 3DS 0.157.0 (5 NOVOS LUTADORES JOGAVEIS",
          "/* Darkness EXPANSAO 2026-12-21 (Nova Regra,\n"
          " * 2a rodada, letra D, sem bump): atlas novo\n"
          " * darkness6 com 8 quadros distintos f179-f186\n"
          " * (especiais/MAX/entrada/cair-KO/idle primeiro;\n"
          " * deformacao alinhada fonte unica + acabamento\n"
          " * D, magrinho/cabelao roxo/rosto limpo/garras,\n"
          " * aprovados intocados) e 60 subquadros religados\n"
          " * so pelo token. HEAP Old: darkness6 (pior caso\n"
          " * 1,00MB residente) SO carrega na luta solo/\n"
          " * selecao (par 13,75-><=14,75MB textura); turma/\n"
          " * menu/ending/time 3v3 nao carregam e caem no\n"
          " * frame equivalente -- piores conjuntos com\n"
          " * residente identico. gfx.zip 989->998.\n"
          " * tools/gerar_darkness_expansao_2026_12_21.py +\n"
          " * aplicar_darkness_expansao_2026_12_21.py;\n"
          " * teste tools/test_darkness_expansao_2026_12_21.py.\n"
          " * Ainda nao e desenho a mao completo nem igual\n"
          " * ao video: faltam quadros (auditoria), CI e\n"
          " * aparelho real. Sem upload/link. */\n"
          "/* 3DS 0.157.0 (5 NOVOS LUTADORES JOGAVEIS")

# enum f179-f186 (frame e unsigned char: cabe ate 255)
s = troca(s, " FR_SD_VIRAR_MEIO=177,FR_SD_APANHAR_MEIO2=178 };",
          " FR_SD_VIRAR_MEIO=177,FR_SD_APANHAR_MEIO2=178,\n"
          " /* 2026-12-21 expansao Darkness: atlas darkness6\n"
          "  * (so quem==0; Sombra forma-Darkness herda) */\n"
          " FR_D_AVANCO_MEIO=179,FR_D_AVANCO_SUSTENTADO=180,\n"
          " FR_D_GARRAS_BAIXANDO=181,FR_D_AGACHADO_VARRE=182,\n"
          " FR_D_CRUZADO_RESPIRO=183,FR_D_ABRINDO_MEIO=184,\n"
          " FR_D_CHAO_ASSENTA=185,FR_D_TOMBANDO_MEIO=186 };")

# include do t3x novo (Makefile pega gfx/*.t3s)
s = troca(s, '#include "darkness_t3x.h"',
          '#include "darkness_t3x.h"\n'
          '#include "darkness6_t3x.h" /* 2026-12-21 expansao */')

# variavel do atlas + gate
s = troca(s, "static C2D_SpriteSheet darkness3;",
          "static C2D_SpriteSheet darkness6; /* 2026-12-21 expansao\n"
          " * f179-f186: so luta solo/selecao (heap Old) */\n"
          "static C2D_SpriteSheet darkness3;")

# contagem + equivalentes + branch imgLut
s = troca(s, "#define ATLAS_NOVO_N 82",
          "#define ATLAS_DARK6_N 8 /* 2026-12-21 expansao */\n"
          "#define ATLAS_NOVO_N 82")
s = troca(s, "static int imgAtlasOk(C2D_SpriteSheet sheet,int idx,int n){",
          "/* 2026-12-21 expansao: ordem do darkness6.t3s e\n"
          " * equivalente de sempre se o atlas nao estiver\n"
          " * residente (turma/menu/ending/time/heap) */\n"
          "static const signed char DARK6_IDX[8]={0,3,5,6,2,1,4,7};\n"
          "static const signed char DARK6_EQ[8]={\n"
          " 69,64,68,63,71,66,25,167};\n"
          "static int imgAtlasOk(C2D_SpriteSheet sheet,int idx,int n){")
s = troca(s, " if(frame<0)frame=0;if(frame>178)frame=178; /* 0.151.0 f178 */",
          " if(frame<0)frame=0;if(frame>186)frame=186; /* expansao f186 */\n"
          " if(frame>=179){ /* 2026-12-21 darkness6 (so Darkness) */\n"
          "  int k=frame-179;\n"
          "  if(quem==0&&imgAtlasOk(darkness6,DARK6_IDX[k],\n"
          "     ATLAS_DARK6_N))\n"
          "   return C2D_SpriteSheetGetImage(darkness6,\n"
          "    DARK6_IDX[k]);\n"
          "  return imgLut(quem,DARK6_EQ[k]);}")

# liberar junto do Darkness
s = troca(s, " if(quem==0){if(darkness3){C2D_SpriteSheetFree(darkness3);",
          " if(quem==0){if(darkness6){C2D_SpriteSheetFree(darkness6);\n"
          "   darkness6=NULL;}\n"
          "  if(darkness3){C2D_SpriteSheetFree(darkness3);")

# gate: garantirDark6 + chamadas por conjunto
s = troca(s, "static void atlasTurma(int extra){",
          "/* 2026-12-21 expansao: darkness6 so no conjunto\n"
          " * luta solo/selecao (par residente); nos piores\n"
          " * conjuntos (turma/menu/ending/time) ele nao\n"
          " * entra e o imgLut cai no equivalente -- heap\n"
          " * linear do Old com residente identico neles. */\n"
          "static void garantirDark6(int quer){\n"
          " if(quer&&atlasResidente[0]&&!darkness6)\n"
          "  darkness6=carregarAtlas(darkness6_t3x,\n"
          "   darkness6_t3x_size);\n"
          " else if(!quer&&darkness6){\n"
          "  C2D_SpriteSheetFree(darkness6);darkness6=NULL;}}\n"
          "static void atlasTurma(int extra){")
s = troca(s, " garantirSombra(0); /* titulo/intro/ending turma */\n"
             " garantirLutadores(lista,ehEstilo(extra)&&extra>=7?7:6);}",
          " garantirSombra(0); /* titulo/intro/ending turma */\n"
          " garantirLutadores(lista,ehEstilo(extra)&&extra>=7?7:6);\n"
          " garantirDark6(0);}")
s = troca(s, " garantirSombra(cena==0);\n"
             " {int lista[1]={quem};garantirLutadores(lista,1);}}",
          " garantirSombra(cena==0);\n"
          " {int lista[1]={quem};garantirLutadores(lista,1);}\n"
          " garantirDark6(0);}")
s = troca(s, " garantirSombra(0);\n garantirLutadores(lista,3);}",
          " garantirSombra(0);\n garantirLutadores(lista,3);\n"
          " garantirDark6(0);}")
s = troca(s, " garantirLutadores(lista,ehTime()?8:2);}",
          " garantirLutadores(lista,ehTime()?8:2);\n"
          " garantirDark6(!ehTime());}")
s = troca(s, " int lista[2]={selJogador,cpu};\n garantirLutadores(lista,2);}",
          " int lista[2]={selJogador,cpu};\n garantirLutadores(lista,2);\n"
          " garantirDark6(1);}")

# spriteT: teto de pose + atlas presente
s = troca(s, " if(quem<0||quem>=N_LUTADORES||pose<0||pose>178)return; /* 0.151.0 */",
          " if(quem<0||quem>=N_LUTADORES||pose<0||pose>186)return; /* expansao */")
s = troca(s, "    !(quem==0&&darkness3)&&",
          "    !(quem==0&&darkness3)&&!(quem==0&&darkness6)&&")

# free final
s = troca(s, " if(darkness5)C2D_SpriteSheetFree(darkness5);",
          " if(darkness6)C2D_SpriteSheetFree(darkness6);\n"
          " if(darkness5)C2D_SpriteSheetFree(darkness5);")

# clips: so o token do frame, por indice
total = 0
for clip, mapa in RELIGAR.items():
    m = re.search(r"(static const ClipQuadro " + clip +
                  r"_Q\[\d+\]=\{)(.*?)(\};)", s, re.S)
    assert m, clip
    corpo = m.group(2)
    partes = re.split(r"(CQ\(FR_\w+)", corpo)
    # partes impares sao os CQ(FR_...
    idx = -1
    for i in range(1, len(partes), 2):
        idx += 1
        if idx in mapa:
            partes[i] = "CQ(" + mapa[idx]
            total += 1
    assert idx + 1 > max(mapa), clip
    s = s[:m.start(2)] + "".join(partes) + s[m.end(2):]
assert total == 60, total
MAIN.write_text(s)
print(f"aplicar_darkness_expansao: OK ({total} subquadros religados)")
