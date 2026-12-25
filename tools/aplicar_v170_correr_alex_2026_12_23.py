#!/usr/bin/env python3
"""0.170.0: correr do Alex 7->9 poses distintas + bloq-troca
sem repeticao de hash (3DS).

Troca so os tokens repetidos das linhas 5/6 de cada metade
do CLIP_ALEX_CORRER_TICK_Q pelos meios derivados novos
FR_MEIO_A00/A01 e o slot 3 do CLIP_ALEX_BLOQ_TROCA_TICK_Q
(FR_AGACHAR_MEIO, mesmo hash f160 do slot anterior) pelo
FR_MEIO_A02 (warp de silhueta fonte unica declarado, nao
desenho a mao). Ticks/hurt/hit/dx/dy/esc/incl intactos.

meio_alex esta cheio (nem 1 meio de 129px cabe no modelo
maxrects 1024x512), entao os PNGs vao pro fim do alex.t3s
(indices 34/35/36: skyline 887 antes/depois, maxrects
segue 1024x1024): heap de textura sem aumento nos dois
modelos; sem o atlas alex residente cai na pose repetida
de antes. ATLAS_N1[5] 34->37 (indices novos inalcancaveis
pelo imgFolha1: frame logico 0-29).

Defeito-irmao corrigido: sombraFrameDoEstado lia
MEIO_EQ_T[qm][pose-270] pra pose>=270, fora da tabela
[12] pros meios de correr 282-289 (C/B/N/A) e 290; agora
normaliza pra pose repetida equivalente antes da tabela.
Local, sem subir, nao declara pronto.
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

troca('#define VERSAO_JOGO "0.169.0"', '#define VERSAO_JOGO "0.170.0"')
troca("/* 0.169.0 CORRER DO NUSCAS 7->9 POSES DISTINTAS",
      "/* 0.170.0 CORRER DO ALEX 7->9 POSES DISTINTAS +\n"
      " * BLOQ-TROCA SEM HASH REPETIDO (Guigo 2026-12-22\n"
      " * noite, auditoria 2026-12-23): 39 clips tick do\n"
      " * Alex, 901 slots/ticks, nenhuma repeticao\n"
      " * consecutiva de token (incl. loops), mas 1 de\n"
      " * hash (bloq-troca slots 2/3: AGACHAR_INICIO e\n"
      " * AGACHAR_MEIO caem os dois no alex_f160) e a\n"
      " * metade de 9 do CLIP_ALEX_CORRER_TICK_Q repetia\n"
      " * FR_VAR_CORRER e FR_CORRER_B igual aos irmaos\n"
      " * pre-0.167/168/169. Slots repetidos viram meios\n"
      " * DISTINTOS derivados por warp de silhueta fonte\n"
      " * unica (FR_MEIO_A00 CORRER2->CORRER_B, A01\n"
      " * CORRER_B->CORRER_C, A02 f160->AGACHAR2, altura\n"
      " * 120; declarado: nao e desenho a mao nem igual\n"
      " * ao video). Salto medio do correr 0,269->0,239,\n"
      " * max 0,465 intacto; bloq-troca hash 5->6\n"
      " * distintas (token segue 6),\n"
      " * max 0,377->0,378 (o salto 0,000 congelado vira\n"
      " * 0,240). Andar auditado (12 distintas token/\n"
      " * hash em 30) sem mexer: meios candidatos\n"
      " * pioraram salto medio 0,1295->0,1303 e max\n"
      " * 0,274->0,303. Pular 13 distintas token/12 hash\n"
      " * em 26 sem repeticao consecutiva (D_PULAR_-\n"
      " * SUBIDA_MEIO cai no f11 do FR_PULAR). Ticks/\n"
      " * hurt/hit/dx/dy/esc/incl intactos, poses-base\n"
      " * aprovadas intactas. meio_alex cheio (nem 1 meio\n"
      " * de 129px cabe no maxrects 1024x512), entao os\n"
      " * PNGs vao pro fim do alex (indices 34/35/36,\n"
      " * skyline 887 antes/depois, maxrects segue\n"
      " * 1024x1024): heap sem aumento; sem o alex cai\n"
      " * na pose repetida de antes. Defeito-irmao:\n"
      " * sombraFrameDoEstado lia MEIO_EQ_T fora da\n"
      " * tabela pros meios de correr 282+; normalizado.\n"
      " * Teste tools/test_alex_v170_2026_12_23.py.\n"
      " * Local, sem subir; nao prova aparelho/CI. */\n"
      "/* 0.169.0 CORRER DO NUSCAS 7->9 POSES DISTINTAS")
troca(" FR_MEIO_N00=286,FR_MEIO_N01 };",
      " FR_MEIO_N00=286,FR_MEIO_N01,\n"
      " /* 0.170.0 meios do correr/bloq do Alex (so ele;\n"
      "  * indices 34/35/36 do alex via imgLut, meio_alex\n"
      "  * cheio) */\n"
      " FR_MEIO_A00=288,FR_MEIO_A01,FR_MEIO_A02 };")
# correr: linhas 5/6 das duas metades (token so)
troca(" CQ(FR_CORRER2,1,0,-6,100,100,15,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_VAR_CORRER,1,0,-5,101,99,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_B,1,0,-4,101,98,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-4,101,99,14,0,-11,19,4,135,0,0,0,0),",
      " CQ(FR_CORRER2,1,0,-6,100,100,15,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_MEIO_A00,1,0,-5,101,99,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_MEIO_A01,1,0,-4,101,98,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-4,101,99,14,0,-11,19,4,135,0,0,0,0),")
troca(" CQ(FR_CORRER2,1,0,-6,100,100,15,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_VAR_CORRER,1,0,-5,101,99,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_B,1,0,-4,101,98,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-4,101,97,14,0,-11,19,4,135,0,0,0,0),",
      " CQ(FR_CORRER2,1,0,-6,100,100,15,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_MEIO_A00,1,0,-5,101,99,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_MEIO_A01,1,0,-4,101,98,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-4,101,97,14,0,-11,19,4,135,0,0,0,0),")
# bloq-troca slot 3 (token so)
troca(" CQ(FR_AGACHAR_INICIO,1,-5,3,98,95,-4,0,-16,12,2,135,0,0,0,0),\n"
      " CQ(FR_AGACHAR_MEIO,1,-5,4,99,94,-4,0,-16,12,2,136,0,0,0,0),",
      " CQ(FR_AGACHAR_INICIO,1,-5,3,98,95,-4,0,-16,12,2,135,0,0,0,0),\n"
      " CQ(FR_MEIO_A02,1,-5,4,99,94,-4,0,-16,12,2,136,0,0,0,0),")
# ATLAS_N1 do Alex 34->37 (indices 34/35/36 = meios novos)
troca("static const signed char ATLAS_N1[6]={18,35,20,21,22,34}; /* 0.151.0 */",
      "static const signed char ATLAS_N1[6]={18,35,20,21,22,37};"
      " /* 0.151.0; Alex 37 na 0.170.0 (meios correr/bloq"
      " nos indices 34/35/36 do alex) */")
# imgLut: teto + rota dos meios do Alex + fallback
troca(" if(frame<0)frame=0;if(frame>287)frame=287; /* 0.169.0 meios correr */",
      " if(frame<0)frame=0;if(frame>290)frame=290; /* 0.170.0 meios correr */")
troca("  int k=frame-256;\n"
      "  int nMeio=(quem==0||quem==1||quem==2)?28:(quem<6?26:14);",
      "  int k=frame-256;\n"
      "  if(quem==5&&k>=32){ /* 0.170.0 meios do Alex no alex */\n"
      "   if(imgAtlasOk(sheets[5],k+2,37))\n"
      "    return C2D_SpriteSheetGetImage(sheets[5],k+2);\n"
      "   return imgLut(quem,k==32?230:k==33?8:56);}\n"
      "  int nMeio=(quem==0||quem==1||quem==2)?28:(quem<6?26:14);")
troca("  if(k>=26) /* sem atlas: pose repetida de antes */\n"
      "   return imgLut(quem,(k==26||k==28||k==30)?230:8);",
      "  if(k>=26) /* sem atlas: pose repetida de antes */\n"
      "   return imgLut(quem,k==34?56:\n"
      "    (k==26||k==28||k==30||k==32)?230:8);")
troca("pose<0||pose>287)return; /* corpo 0.169.0 */",
      "pose<0||pose>290)return; /* corpo 0.170.0 */")
# sombraFrameDoEstado: nao ler MEIO_EQ_T fora da tabela
troca(" if(pose>=270){ /* 0.163.0 meio tick do estilo: normaliza\n"
      "  * pro token que a linha tinha e segue o mapa de sempre */",
      " if(pose>=282){ /* 0.170.0 meios de correr/bloq (C/B/N/A):\n"
      "  * normaliza pra pose repetida equivalente; MEIO_EQ_T\n"
      "  * so tem 12 colunas (270-281) */\n"
      "  pose=pose==290?56:(pose%2==0)?230:8;}\n"
      " else if(pose>=270){ /* 0.163.0 meio tick do estilo: normaliza\n"
      "  * pro token que a linha tinha e segue o mapa de sempre */")
p.write_text(s)
print("main.c 0.170.0 aplicado")

t3s = BASE / "gfx/alex.t3s"
t = t3s.read_text()
for arq in ("meio_alex_26.png", "meio_alex_27.png", "meio_alex_28.png"):
    if arq not in t:
        t += arq + "\n"
t3s.write_text(t)
print("alex.t3s", len(t.strip().splitlines()) - 1, "frames")

r = (BASE / "README.md").read_text()
nota = ("> **0.170.0 LOCAL (CORRER DO ALEX 7→9 POSES DISTINTAS + "
        "BLOQ-TROCA SEM HASH REPETIDO, 2026-12-23 madrugada, sem "
        "subir, não declara pronto):** auditoria dos 39 clips tick "
        "do Alex (901 slots/ticks, nenhuma repetição consecutiva de "
        "token incl. loops, mas 1 de hash no bloq-troca — "
        "AGACHAR_INICIO e AGACHAR_MEIO caíam os dois no "
        "`alex_f160`; andar 12 distintas token/hash em 30, pular "
        "13 de token/12 de hash em 26); os 2 slots repetidos da "
        "metade do correr e o slot repetido do bloq-troca viram "
        "meios derivados distintos (warp de silhueta fonte única "
        "declarado, não desenho à mão). O atlas `meio_alex` está "
        "cheio (nem 1 meio de 129px cabe no modelo maxrects "
        "1024×512), então os 3 PNGs foram pro fim do atlas `alex` "
        "(índices 34/35/36, skyline 887 antes/depois, maxrects "
        "segue 1024×1024 RGBA5551) — heap de textura sem aumento; "
        "sem o atlas `alex` residente cai na pose repetida de "
        "antes. "
        "Ticks/hitbox intactos, salto médio do correr "
        "0,269→0,239 (máx 0,465 intacto), bloq-troca 5→6 distintas de hash (token segue 6). Andar auditado sem mexer (meios candidatos "
        "pioraram o salto médio 0,1295→0,1303 e o máximo "
        "0,274→0,303). Defeito-irmão corrigido: "
        "`sombraFrameDoEstado` lia `MEIO_EQ_T` fora da tabela pros "
        "meios de correr 282+. Teste "
        "`tools/test_alex_v170_2026_12_23.py`. Não prova "
        "aparelho/CI nem igual ao vídeo.\n>\n")
if "0.170.0 LOCAL" not in r:
    linhas = r.splitlines(keepends=True)
    r = linhas[0] + "\n" + nota + "".join(linhas[1:]).lstrip("\n")
    (BASE / "README.md").write_text(r)
print("README 0.170.0 aplicado")

zip_path = BASE / "gfx.zip"
with zipfile.ZipFile(zip_path) as zin:
    infos = zin.infolist()
    dados = {i.filename: zin.read(i.filename) for i in infos}
nomes = [i.filename for i in infos]
dados["gfx/alex.t3s"] = (BASE / "gfx/alex.t3s").read_bytes()
for arq in ("meio_alex_26.png", "meio_alex_27.png", "meio_alex_28.png"):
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
