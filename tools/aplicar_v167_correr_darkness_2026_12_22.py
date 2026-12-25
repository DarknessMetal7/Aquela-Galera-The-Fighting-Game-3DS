#!/usr/bin/env python3
"""0.167.0: correr do Darkness 7->9 poses distintas (3DS).

Troca so os tokens repetidos das linhas 5/6 de cada metade do
CLIP_DARK_CORRER_TICK_Q pelos meios derivados novos
FR_MEIO_C00/C01 (meio_darkness_26/27, warp de silhueta fonte
unica declarado, nao desenho a mao). Ticks/hurt/hit/dx/dy/esc/
incl intactos. Atlas meio_darkness existente (gate solo/
selecao), modelo maxrects segue 1024x1024 RGBA5551: heap de
textura sem aumento; sem o atlas cai na pose repetida de antes.
Local, sem subir, nao declara pronto.
"""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
p = BASE / "source/main.c"
s = p.read_text()

def troca(velho, novo, n=1):
    global s
    assert s.count(velho) >= n, velho[:80]
    s = s.replace(velho, novo, n)

troca('#define VERSAO_JOGO "0.166.0"', '#define VERSAO_JOGO "0.167.0"')
troca("/* 0.166.0 CARDS IGUAIS MOBILE+3DS",
      "/* 0.167.0 CORRER DO DARKNESS 7->9 POSES DISTINTAS\n"
      " * (Guigo 2026-12-22 noite, auditoria triplo): a\n"
      " * metade de 9 do CLIP_DARK_CORRER_TICK_Q repetia\n"
      " * FR_VAR_CORRER e FR_CORRER_B; os 2 slots repetidos\n"
      " * viram meios DISTINTOS derivados por warp de\n"
      " * silhueta fonte unica (FR_MEIO_C00 CORRER2->\n"
      " * CORRER_B, FR_MEIO_C01 CORRER_B->CORRER_C, altura\n"
      " * 120; declarado: nao e desenho a mao nem igual ao\n"
      " * video). Salto medio do ciclo 0,290->0,266, max\n"
      " * 0,424 intacto (transicao B->3 nao mexida). Ticks/\n"
      " * hurt/hit/dx/dy/esc/incl intactos, poses-base\n"
      " * aprovadas intactas. PNGs no atlas meio_darkness\n"
      " * que ja existe (gate solo/selecao; turma/time/heap\n"
      " * caem na pose repetida de antes): modelo maxrects\n"
      " * mantem 1024x1024 RGBA5551, heap sem aumento.\n"
      " * Teste tools/test_correr_darkness_v167_2026_12_22.py.\n"
      " * Local, sem subir; nao prova aparelho/CI. */\n"
      "/* 0.166.0 CARDS IGUAIS MOBILE+3DS")
troca(" FR_MEIO_T08,FR_MEIO_T09,FR_MEIO_T10,FR_MEIO_T11 };",
      " FR_MEIO_T08,FR_MEIO_T09,FR_MEIO_T10,FR_MEIO_T11,\n"
      " /* 0.167.0 meios do correr do Darkness (so ele) */\n"
      " FR_MEIO_C00=282,FR_MEIO_C01 };")
# clip: linhas 5/6 das duas metades (token so)
troca(" CQ(FR_CORRER2,1,0,-7,101,101,14,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_VAR_CORRER,1,0,-6,102,100,13,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_B,1,0,-5,102,99,13,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-5,102,100,13,0,-11,19,4,135,0,0,0,0),",
      " CQ(FR_CORRER2,1,0,-7,101,101,14,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_MEIO_C00,1,0,-6,102,100,13,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_MEIO_C01,1,0,-5,102,99,13,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-5,102,100,13,0,-11,19,4,135,0,0,0,0),")
troca(" CQ(FR_CORRER2,1,0,-7,101,101,14,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_VAR_CORRER,1,0,-6,102,100,13,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_B,1,0,-5,102,99,13,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-5,102,98,13,0,-11,19,4,135,0,0,0,0),",
      " CQ(FR_CORRER2,1,0,-7,101,101,14,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_MEIO_C00,1,0,-6,102,100,13,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_MEIO_C01,1,0,-5,102,99,13,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-5,102,98,13,0,-11,19,4,135,0,0,0,0),")
# imgLut: clamp + nMeio do Darkness + fallback seguro
troca(" if(frame<0)frame=0;if(frame>281)frame=281; /* 0.163.0 meios */",
      " if(frame<0)frame=0;if(frame>283)frame=283; /* 0.167.0 meios correr */")
troca("  int nMeio=quem<6?26:14;\n"
      "  if(k<nMeio&&imgAtlasOk(meioSheets[quem],k,nMeio))\n"
      "   return C2D_SpriteSheetGetImage(meioSheets[quem],k);\n"
      "  if(k<14)return imgLut(quem,MEIO_EQ_G[k]);",
      "  int nMeio=quem==0?28:(quem<6?26:14); /* 0.167.0 */\n"
      "  if(k<nMeio&&imgAtlasOk(meioSheets[quem],k,nMeio))\n"
      "   return C2D_SpriteSheetGetImage(meioSheets[quem],k);\n"
      "  if(k>=26) /* 0.167.0 sem atlas: pose repetida de antes */\n"
      "   return imgLut(quem,k==26?230:8);\n"
      "  if(k<14)return imgLut(quem,MEIO_EQ_G[k]);")
troca("pose<0||pose>281)return; /* corpo */",
      "pose<0||pose>283)return; /* corpo 0.167.0 */")
p.write_text(s)
print("main.c 0.167.0 aplicado")

t3s = BASE / "gfx/meio_darkness.t3s"
t = t3s.read_text()
for arq in ("meio_darkness_26.png", "meio_darkness_27.png"):
    if arq not in t:
        t += arq + "\n"
t3s.write_text(t)
print("meio_darkness.t3s", len(t.strip().splitlines()) - 1, "frames")

r = (BASE / "README.md").read_text()
nota = ("> **0.167.0 LOCAL (CORRER DO DARKNESS 7→9 POSES DISTINTAS, "
        "2026-12-22 noite, sem subir, não declara pronto):** os 2 slots "
        "repetidos da metade do correr viram meios derivados distintos "
        "(warp de silhueta fonte única declarado, não desenho à mão) no "
        "atlas `meio_darkness` existente — modelo maxrects segue "
        "1024×1024 RGBA5551, heap de textura sem aumento; sem o atlas "
        "(turma/time) cai na pose repetida de antes. Ticks/hitbox "
        "intactos, salto médio do ciclo 0,290→0,266 (máx 0,424 intacto). "
        "Teste `tools/test_correr_darkness_v167_2026_12_22.py`. Não prova "
        "aparelho/CI nem igual ao vídeo.\n>\n")
if "0.167.0 LOCAL" not in r:
    linhas = r.splitlines(keepends=True)
    # insere depois do titulo (1a linha) e linha em branco
    r = linhas[0] + "\n" + nota + "".join(linhas[1:]).lstrip("\n")
    (BASE / "README.md").write_text(r)
print("README 0.167.0 aplicado")
