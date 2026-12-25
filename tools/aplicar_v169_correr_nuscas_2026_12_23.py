#!/usr/bin/env python3
"""0.169.0: correr do Nuscas 7->9 poses distintas (3DS).

Troca so os tokens repetidos das linhas 5/6 de cada metade do
CLIP_NUSCAS_CORRER_TICK_Q pelos meios derivados novos
FR_MEIO_N00/N01 (meio_nuscas_26/27, warp de silhueta fonte
unica declarado, nao desenho a mao). Ticks/hurt/hit/dx/dy/esc/
incl intactos. Atlas meio_nuscas existente (gate solo/
selecao), modelo maxrects/skyline segue 1024x512 RGBA5551:
heap de textura sem aumento; sem o atlas cai na pose repetida
de antes. Local, sem subir, nao declara pronto.
"""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
p = BASE / "source/main.c"
s = p.read_text()

def troca(velho, novo, n=1):
    global s
    assert s.count(velho) >= n, velho[:80]
    s = s.replace(velho, novo, n)

troca('#define VERSAO_JOGO "0.168.0"', '#define VERSAO_JOGO "0.169.0"')
troca("/* 0.168.0 CORRER DO BATUTA 7->9 POSES DISTINTAS",
      "/* 0.169.0 CORRER DO NUSCAS 7->9 POSES DISTINTAS\n"
      " * (Guigo 2026-12-22 noite, auditoria 2026-12-23):\n"
      " * 39 clips tick do Nuscas, 924 slots/ticks, nenhuma\n"
      " * repeticao consecutiva token/hash (incl. loops),\n"
      " * mas a metade de 9 do CLIP_NUSCAS_CORRER_TICK_Q\n"
      " * repetia FR_VAR_CORRER e FR_CORRER_B igual ao\n"
      " * Darkness pre-0.167.0 e ao Batuta pre-0.168.0; os\n"
      " * 2 slots repetidos viram meios DISTINTOS derivados\n"
      " * por warp de silhueta fonte unica (FR_MEIO_N00\n"
      " * CORRER2->CORRER_B, FR_MEIO_N01 CORRER_B->\n"
      " * CORRER_C, altura 120; declarado: nao e desenho a\n"
      " * mao nem igual ao video). Salto medio do ciclo\n"
      " * 0,324->0,307, max 0,604 intacto. Andar auditado\n"
      " * (12 distintas/15) sem mexer: meios testados\n"
      " * pioraram o salto medio (0,158->0,163). Pular\n"
      " * 14 distintas/27 sem repeticao consecutiva.\n"
      " * Ticks/hurt/hit/dx/dy/esc/incl intactos, poses-\n"
      " * base aprovadas intactas. PNGs no atlas\n"
      " * meio_nuscas que ja existe (gate solo/selecao;\n"
      " * turma/time/heap caem na pose repetida de antes):\n"
      " * maxrects/skyline mantem 1024x512 RGBA5551\n"
      " * (skyline 484), heap sem aumento.\n"
      " * Teste tools/test_nuscas_v169_2026_12_23.py.\n"
      " * Local, sem subir; nao prova aparelho/CI. */\n"
      "/* 0.168.0 CORRER DO BATUTA 7->9 POSES DISTINTAS")
troca(" FR_MEIO_B00=284,FR_MEIO_B01 };",
      " FR_MEIO_B00=284,FR_MEIO_B01,\n"
      " /* 0.169.0 meios do correr do Nuscas (so ele;\n"
      "  * indices 26/27 do meio_nuscas via imgLut) */\n"
      " FR_MEIO_N00=286,FR_MEIO_N01 };")
# clip: linhas 5/6 das duas metades (token so)
troca(" CQ(FR_CORRER2,1,0,-7,100,102,15,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_VAR_CORRER,1,0,-6,101,101,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_B,1,0,-5,101,100,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-5,101,101,14,0,-11,19,4,135,0,0,0,0),",
      " CQ(FR_CORRER2,1,0,-7,100,102,15,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_MEIO_N00,1,0,-6,101,101,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_MEIO_N01,1,0,-5,101,100,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-5,101,101,14,0,-11,19,4,135,0,0,0,0),")
troca(" CQ(FR_CORRER2,1,0,-7,100,102,15,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_VAR_CORRER,1,0,-6,101,101,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_B,1,0,-5,101,100,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-5,101,99,14,0,-11,19,4,135,0,0,0,0),",
      " CQ(FR_CORRER2,1,0,-7,100,102,15,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_MEIO_N00,1,0,-6,101,101,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_MEIO_N01,1,0,-5,101,100,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-5,101,99,14,0,-11,19,4,135,0,0,0,0),")
# imgLut: clamp + nMeio/indice do Nuscas + fallback seguro
# (k=26..29 sao meios de correr de Darkness/Batuta: pro
# Nuscas nao podem cair nos indices 26/27 do meio_nuscas)
troca(" if(frame<0)frame=0;if(frame>285)frame=285; /* 0.168.0 meios correr */",
      " if(frame<0)frame=0;if(frame>287)frame=287; /* 0.169.0 meios correr */")
troca("  int nMeio=(quem==0||quem==1)?28:(quem<6?26:14);\n"
      "  int idxMeio=(quem==1&&k>=28)?k-2:k; /* 0.168.0 B00/B01 */\n"
      "  if(idxMeio<nMeio&&imgAtlasOk(meioSheets[quem],idxMeio,nMeio))\n"
      "   return C2D_SpriteSheetGetImage(meioSheets[quem],idxMeio);\n"
      "  if(k>=26) /* sem atlas: pose repetida de antes */\n"
      "   return imgLut(quem,(k==26||k==28)?230:8);",
      "  int nMeio=(quem==0||quem==1||quem==2)?28:(quem<6?26:14);\n"
      "  int idxMeio=k; /* 0.168.0 B00/B01, 0.169.0 N00/N01 */\n"
      "  if(quem==1)idxMeio=k>=30?99:(k>=28?k-2:k);\n"
      "  else if(quem==2)idxMeio=k>=30?k-4:(k>=26?99:k);\n"
      "  if(idxMeio<nMeio&&imgAtlasOk(meioSheets[quem],idxMeio,nMeio))\n"
      "   return C2D_SpriteSheetGetImage(meioSheets[quem],idxMeio);\n"
      "  if(k>=26) /* sem atlas: pose repetida de antes */\n"
      "   return imgLut(quem,(k==26||k==28||k==30)?230:8);")
troca("pose<0||pose>285)return; /* corpo 0.168.0 */",
      "pose<0||pose>287)return; /* corpo 0.169.0 */")
p.write_text(s)
print("main.c 0.169.0 aplicado")

t3s = BASE / "gfx/meio_nuscas.t3s"
t = t3s.read_text()
for arq in ("meio_nuscas_26.png", "meio_nuscas_27.png"):
    if arq not in t:
        t += arq + "\n"
t3s.write_text(t)
print("meio_nuscas.t3s", len(t.strip().splitlines()) - 1, "frames")

r = (BASE / "README.md").read_text()
nota = ("> **0.169.0 LOCAL (CORRER DO NUSCAS 7→9 POSES DISTINTAS, "
        "2026-12-23 madrugada, sem subir, não declara pronto):** "
        "auditoria dos 39 clips tick do Nuscas (924 slots/ticks, "
        "nenhuma repetição consecutiva token/hash incl. loops; "
        "andar 12 distintas/15, pular 14/27); os 2 slots "
        "repetidos da metade do correr viram meios derivados "
        "distintos (warp de silhueta fonte única declarado, não "
        "desenho à mão) no atlas `meio_nuscas` existente — "
        "maxrects/skyline segue 1024×512 RGBA5551 (skyline "
        "484), heap de textura sem aumento; sem o atlas "
        "(turma/time) cai na pose repetida de antes. "
        "Ticks/hitbox intactos, salto médio do ciclo "
        "0,324→0,307 (máx 0,604 intacto). Andar auditado sem "
        "mexer (meios testados pioraram o salto médio "
        "0,158→0,163). Teste "
        "`tools/test_nuscas_v169_2026_12_23.py`. Não prova "
        "aparelho/CI nem igual ao vídeo.\n>\n")
if "0.169.0 LOCAL" not in r:
    linhas = r.splitlines(keepends=True)
    r = linhas[0] + "\n" + nota + "".join(linhas[1:]).lstrip("\n")
    (BASE / "README.md").write_text(r)
print("README 0.169.0 aplicado")

# gfx.zip espelha gfx/: mesma ordem/compressao, t3s trocado,
# PNGs novos no fim (padrao das rodadas 0.167.0/0.168.0)
zip_path = BASE / "gfx.zip"
with zipfile.ZipFile(zip_path) as zin:
    infos = zin.infolist()
    dados = {i.filename: zin.read(i.filename) for i in infos}
nomes = [i.filename for i in infos]
dados["gfx/meio_nuscas.t3s"] = (BASE / "gfx/meio_nuscas.t3s").read_bytes()
for arq in ("meio_nuscas_26.png", "meio_nuscas_27.png"):
    nome = "gfx/" + arq
    dados[nome] = (BASE / "gfx" / arq).read_bytes()
    if nome not in nomes:
        nomes.append(nome)
tmp = BASE / "gfx.zip.tmp"
with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for nome in nomes:
        zout.writestr(nome, dados[nome])
tmp.replace(zip_path)
print("gfx.zip", len(nomes), "entradas")
