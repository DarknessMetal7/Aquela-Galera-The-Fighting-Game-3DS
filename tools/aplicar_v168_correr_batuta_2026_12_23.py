#!/usr/bin/env python3
"""0.168.0: correr do Batuta 7->9 poses distintas (3DS).

Troca so os tokens repetidos das linhas 5/6 de cada metade do
CLIP_BATUTA_CORRER_TICK_Q pelos meios derivados novos
FR_MEIO_B00/B01 (meio_batuta_26/27, warp de silhueta fonte
unica declarado, nao desenho a mao). Ticks/hurt/hit/dx/dy/esc/
incl intactos. Atlas meio_batuta existente (gate solo/
selecao), modelo maxrects/skyline segue 1024x512 RGBA5551:
heap de textura sem aumento; sem o atlas cai na pose repetida
de antes. Local, sem subir, nao declara pronto.
"""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
p = BASE / "source/main.c"
s = p.read_text()

def troca(velho, novo, n=1):
    global s
    assert s.count(velho) >= n, velho[:80]
    s = s.replace(velho, novo, n)

troca('#define VERSAO_JOGO "0.167.0"', '#define VERSAO_JOGO "0.168.0"')
troca("/* 0.167.0 CORRER DO DARKNESS 7->9 POSES DISTINTAS",
      "/* 0.168.0 CORRER DO BATUTA 7->9 POSES DISTINTAS\n"
      " * (Guigo 2026-12-22 noite, auditoria 2026-12-23):\n"
      " * 39 clips tick do Batuta, 952 slots/ticks, nenhuma\n"
      " * repeticao consecutiva token/hash (incl. loops),\n"
      " * mas a metade de 9 do CLIP_BATUTA_CORRER_TICK_Q\n"
      " * repetia FR_VAR_CORRER e FR_CORRER_B igual ao\n"
      " * Darkness pre-0.167.0; os 2 slots repetidos viram\n"
      " * meios DISTINTOS derivados por warp de silhueta\n"
      " * fonte unica (FR_MEIO_B00 CORRER2->CORRER_B,\n"
      " * FR_MEIO_B01 CORRER_B->CORRER_C, altura 120;\n"
      " * declarado: nao e desenho a mao nem igual ao\n"
      " * video). Salto medio do ciclo 0,339->0,304, max\n"
      " * 0,564 intacto. Andar auditado (12 distintas/15)\n"
      " * sem mexer: meios testados pioraram o salto medio\n"
      " * (0,241->0,257). Ticks/hurt/hit/dx/dy/esc/incl\n"
      " * intactos, poses-base aprovadas intactas. PNGs no\n"
      " * atlas meio_batuta que ja existe (gate solo/\n"
      " * selecao; turma/time/heap caem na pose repetida de\n"
      " * antes): maxrects/skyline mantem 1024x512\n"
      " * RGBA5551 (skyline 484), heap sem aumento.\n"
      " * Teste tools/test_batuta_v168_2026_12_23.py.\n"
      " * Local, sem subir; nao prova aparelho/CI. */\n"
      "/* 0.167.0 CORRER DO DARKNESS 7->9 POSES DISTINTAS")
troca(" FR_MEIO_C00=282,FR_MEIO_C01 };",
      " FR_MEIO_C00=282,FR_MEIO_C01,\n"
      " /* 0.168.0 meios do correr do Batuta (so ele;\n"
      "  * indices 26/27 do meio_batuta via imgLut) */\n"
      " FR_MEIO_B00=284,FR_MEIO_B01 };")
# clip: linhas 5/6 das duas metades (token so)
troca(" CQ(FR_CORRER2,1,0,-7,102,100,15,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_VAR_CORRER,1,0,-6,103,99,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_B,1,0,-5,103,98,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-5,103,99,14,0,-11,19,4,135,0,0,0,0),",
      " CQ(FR_CORRER2,1,0,-7,102,100,15,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_MEIO_B00,1,0,-6,103,99,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_MEIO_B01,1,0,-5,103,98,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-5,103,99,14,0,-11,19,4,135,0,0,0,0),")
troca(" CQ(FR_CORRER2,1,0,-7,102,100,15,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_VAR_CORRER,1,0,-6,103,99,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_B,1,0,-5,103,98,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-5,103,97,14,0,-11,19,4,135,0,0,0,0),",
      " CQ(FR_CORRER2,1,0,-7,102,100,15,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_MEIO_B00,1,0,-6,103,99,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_MEIO_B01,1,0,-5,103,98,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-5,103,97,14,0,-11,19,4,135,0,0,0,0),")
# imgLut: clamp + nMeio/indice do Batuta + fallback seguro
troca(" if(frame<0)frame=0;if(frame>283)frame=283; /* 0.167.0 meios correr */",
      " if(frame<0)frame=0;if(frame>285)frame=285; /* 0.168.0 meios correr */")
troca("  int nMeio=quem==0?28:(quem<6?26:14); /* 0.167.0 */\n"
      "  if(k<nMeio&&imgAtlasOk(meioSheets[quem],k,nMeio))\n"
      "   return C2D_SpriteSheetGetImage(meioSheets[quem],k);\n"
      "  if(k>=26) /* 0.167.0 sem atlas: pose repetida de antes */\n"
      "   return imgLut(quem,k==26?230:8);",
      "  int nMeio=(quem==0||quem==1)?28:(quem<6?26:14);\n"
      "  int idxMeio=(quem==1&&k>=28)?k-2:k; /* 0.168.0 B00/B01 */\n"
      "  if(idxMeio<nMeio&&imgAtlasOk(meioSheets[quem],idxMeio,nMeio))\n"
      "   return C2D_SpriteSheetGetImage(meioSheets[quem],idxMeio);\n"
      "  if(k>=26) /* sem atlas: pose repetida de antes */\n"
      "   return imgLut(quem,(k==26||k==28)?230:8);")
troca("pose<0||pose>283)return; /* corpo 0.167.0 */",
      "pose<0||pose>285)return; /* corpo 0.168.0 */")
p.write_text(s)
print("main.c 0.168.0 aplicado")

t3s = BASE / "gfx/meio_batuta.t3s"
t = t3s.read_text()
for arq in ("meio_batuta_26.png", "meio_batuta_27.png"):
    if arq not in t:
        t += arq + "\n"
t3s.write_text(t)
print("meio_batuta.t3s", len(t.strip().splitlines()) - 1, "frames")

r = (BASE / "README.md").read_text()
nota = ("> **0.168.0 LOCAL (CORRER DO BATUTA 7→9 POSES DISTINTAS, "
        "2026-12-23 madrugada, sem subir, não declara pronto):** "
        "auditoria dos 39 clips tick do Batuta (952 slots/ticks, "
        "nenhuma repetição consecutiva token/hash incl. loops); os "
        "2 slots repetidos da metade do correr viram meios "
        "derivados distintos (warp de silhueta fonte única "
        "declarado, não desenho à mão) no atlas `meio_batuta` "
        "existente — maxrects/skyline segue 1024×512 RGBA5551 "
        "(skyline 484), heap de textura sem aumento; sem o atlas "
        "(turma/time) cai na pose repetida de antes. Ticks/hitbox "
        "intactos, salto médio do ciclo 0,339→0,304 (máx 0,564 "
        "intacto). Andar auditado sem mexer (meios testados "
        "pioraram o salto médio 0,241→0,257). Teste "
        "`tools/test_batuta_v168_2026_12_23.py`. Não prova "
        "aparelho/CI nem igual ao vídeo.\n>\n")
if "0.168.0 LOCAL" not in r:
    linhas = r.splitlines(keepends=True)
    r = linhas[0] + "\n" + nota + "".join(linhas[1:]).lstrip("\n")
    (BASE / "README.md").write_text(r)
print("README 0.168.0 aplicado")
