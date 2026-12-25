#!/usr/bin/env python3
"""Aplica o CORPO do Darkness fora dos especiais
(2026-12-21 noite) no source/main.c: enum f187-f194,
darkness6 8->16 quadros no MESMO gate de conjunto
(so luta solo/selecao; turma/menu/ending/time nao
carregam -- heap do Old), fallback imgLut pro frame
equivalente e 34 subquadros religados SO pelo token
(ticks/dx/dy/escala/inclinacao/smear/hurt/hit
identicos), nenhum clip de especial/golpe
(garra/treva/teleporte/passo/super/MAX/soco/chute
intocados -- folha de coreografias A-E aguardando
aprovacao do Guigo). Idempotente a partir do backup
tools/backup-darkness-corpo-2026-12-21/."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
BACKUP = (BASE / "tools" / "backup-darkness-corpo-2026-12-21"
          / "source" / "main.c")
MAIN = BASE / "source" / "main.c"

# clip de CORPO -> {indice do subquadro: frame novo}
RELIGAR = {
    "CLIP_DARK_IDLE_TICK": {4: "FR_D_CRUZADO_RESPIRO2",
                            16: "FR_D_CRUZADO_RESPIRO2",
                            25: "FR_D_CRUZADO_RESPIRO2",
                            31: "FR_D_CRUZADO_RESPIRO2",
                            40: "FR_D_CRUZADO_RESPIRO2"},
    "CLIP_DARK_TAUNT_TICK": {1: "FR_D_CRUZADO_RESPIRO2"},
    "CLIP_DARK_VITORIA_TICK": {4: "FR_D_CRUZADO_RESPIRO2"},
    "CLIP_DARK_ANDAR_TICK": {1: "FR_D_ANDAR_PASSAGEM_MEIO",
                             10: "FR_D_ANDAR_PASSAGEM_MEIO",
                             16: "FR_D_ANDAR_PASSAGEM_MEIO"},
    "CLIP_DARK_AGACHAR_TICK": {9: "FR_D_AGACHAR_FUNDO_MEIO",
                               19: "FR_D_AGACHAR_FUNDO_MEIO"},
    "CLIP_DARK_BLOQUEAR_AGACH_TICK": {7: "FR_D_AGACHAR_FUNDO_MEIO"},
    "CLIP_DARK_APANH_AGACH_TICK": {5: "FR_D_AGACHAR_FUNDO_MEIO"},
    "CLIP_DARK_VIRAR_AGACH_TICK": {3: "FR_D_AGACHAR_FUNDO_MEIO"},
    "CLIP_DARK_ESQUIVA_TICK": {17: "FR_D_AGACHAR_FUNDO_MEIO",
                               14: "FR_D_LEVANTAR_IMPULSO_MEIO",
                               22: "FR_D_LEVANTAR_IMPULSO_MEIO"},
    "CLIP_DARK_BLOQUEAR_TICK": {3: "FR_D_BLOQUEAR_IMPACTO_MEIO",
                                5: "FR_D_BLOQUEAR_IMPACTO_MEIO"},
    "CLIP_DARK_PULAR_TICK": {4: "FR_D_PULAR_SUBIDA_MEIO",
                             13: "FR_D_PULAR_SUBIDA_MEIO"},
    "CLIP_DARK_APANH_AR_TICK": {6: "FR_D_ROLAMENTO_GIRO_MEIO",
                                18: "FR_D_PULAR_SUBIDA_MEIO"},
    "CLIP_DARK_REC_AEREA_TICK": {12: "FR_D_PULAR_SUBIDA_MEIO"},
    "CLIP_DARK_TONTO_TICK": {5: "FR_D_TONTO_BALANCO_MEIO",
                             34: "FR_D_TONTO_BALANCO_MEIO"},
    "CLIP_DARK_ROLAMENTO_TICK": {6: "FR_D_ROLAMENTO_GIRO_MEIO",
                                 13: "FR_D_ROLAMENTO_GIRO_MEIO"},
    "CLIP_DARK_CAIR_CHAO_TICK": {9: "FR_D_ROLAMENTO_GIRO_MEIO",
                                 16: "FR_D_ROLAMENTO_GIRO_MEIO"},
    "CLIP_DARK_QUEDA_PEND_TICK": {4: "FR_D_ROLAMENTO_GIRO_MEIO"},
    "CLIP_DARK_DASH_TRAS_TICK": {6: "FR_D_ROLAMENTO_GIRO_MEIO"},
    "CLIP_DARK_LEVANTAR_TICK": {7: "FR_D_LEVANTAR_IMPULSO_MEIO"},
}


def troca(s, velho, novo):
    assert s.count(velho) == 1, velho[:70]
    return s.replace(velho, novo)


s = BACKUP.read_text()

s = troca(s, "/* Darkness EXPANSAO 2026-12-21 (Nova Regra,",
          "/* Darkness CORPO 2026-12-21 noite (Nova Regra,\n"
          " * fora dos especiais -- folha de coreografias\n"
          " * A-E aguardando aprovacao, nenhuma pose nova\n"
          " * de especial; sem bump): darkness6 8->16\n"
          " * quadros com f187-f194 (idle/andar/agachar/\n"
          " * bloquear/pular/tonto/rolamento/levantar;\n"
          " * deformacao alinhada fonte unica + acabamento\n"
          " * D, magrinho/cabelao roxo/rosto limpo/garras,\n"
          " * aprovados intocados) e 34 subquadros de corpo\n"
          " * religados so pelo token. HEAP Old: mesmo gate\n"
          " * (so luta solo/selecao; turma/menu/ending/time\n"
          " * nao carregam, residente identico neles) e\n"
          " * mesmo pior caso orcado (prateleira 1024x512\n"
          " * 918/984/791 = 1,00MB; mesmo 1024x1024 so o\n"
          " * par solo pagaria, 20,0MB << 37MB). gfx.zip\n"
          " * 998->1006. tools/gerar_darkness_corpo_\n"
          " * 2026_12_21.py + aplicar_darkness_corpo_\n"
          " * 2026_12_21.py; teste tools/test_darkness_\n"
          " * corpo_2026_12_21.py. Ainda nao e desenho a\n"
          " * mao completo nem igual ao video: faltam\n"
          " * quadros (auditoria), CI e aparelho real.\n"
          " * Sem upload/link. */\n"
          "/* Darkness EXPANSAO 2026-12-21 (Nova Regra,")

s = troca(s, " FR_D_CHAO_ASSENTA=185,FR_D_TOMBANDO_MEIO=186 };",
          " FR_D_CHAO_ASSENTA=185,FR_D_TOMBANDO_MEIO=186,\n"
          " /* 2026-12-21 noite corpo fora dos especiais:\n"
          "  * darkness6 8->16 (so quem==0, mesmo gate) */\n"
          " FR_D_CRUZADO_RESPIRO2=187,FR_D_ANDAR_PASSAGEM_MEIO=188,\n"
          " FR_D_AGACHAR_FUNDO_MEIO=189,FR_D_BLOQUEAR_IMPACTO_MEIO=190,\n"
          " FR_D_PULAR_SUBIDA_MEIO=191,FR_D_TONTO_BALANCO_MEIO=192,\n"
          " FR_D_ROLAMENTO_GIRO_MEIO=193,FR_D_LEVANTAR_IMPULSO_MEIO=194 };")

s = troca(s, "#define ATLAS_DARK6_N 8 /* 2026-12-21 expansao */",
          "#define ATLAS_DARK6_N 16 /* 2026-12-21 expansao+corpo */")
s = troca(s, "static const signed char DARK6_IDX[8]={0,3,5,6,2,1,4,7};\n"
             "static const signed char DARK6_EQ[8]={\n"
             " 69,64,68,63,71,66,25,167};",
          "static const signed char DARK6_IDX[16]={\n"
          " 0,1,7,8,14,13,3,2,15,9,11,12,10,6,4,5};\n"
          "static const signed char DARK6_EQ[16]={\n"
          " 69,64,68,63,71,66,25,167,71,9,23,22,11,59,43,26};")
s = troca(s, " if(frame<0)frame=0;if(frame>186)frame=186; /* expansao f186 */",
          " if(frame<0)frame=0;if(frame>194)frame=194; /* corpo f194 */")
s = troca(s, "pose<0||pose>186)return; /* expansao */",
          "pose<0||pose>194)return; /* corpo */")
s = troca(s, " * f179-f186: so luta solo/selecao (heap Old) */",
          " * f179-f194: so luta solo/selecao (heap Old) */")

total = 0
for clip, mapa in RELIGAR.items():
    m = re.search(r"(static const ClipQuadro " + clip +
                  r"_Q\[\d+\]=\{)(.*?)(\};)", s, re.S)
    assert m, clip
    partes = re.split(r"(CQ\(FR_\w+)", m.group(2))
    idx = -1
    for i in range(1, len(partes), 2):
        idx += 1
        if idx in mapa:
            partes[i] = "CQ(" + mapa[idx]
            total += 1
    assert idx + 1 > max(mapa), clip
    s = s[:m.start(2)] + "".join(partes) + s[m.end(2):]
assert total == 34, total
MAIN.write_text(s)
print(f"aplicar_darkness_corpo: OK ({total} subquadros religados)")
