#!/usr/bin/env python3
"""0.172.0: correr do Mushi 7->9 poses distintas + andar
12->14 (slots 9+14) (3DS).

Troca so os tokens repetidos das linhas 5/6 de cada metade
do CLIP_MUSHI_CORRER_TICK_Q pelos meios derivados novos
FR_MEIO_M00/M01 e os slots 9/14 de cada metade do
CLIP_MUSHI_ANDAR_TICK_Q pelos FR_MEIO_M02/M03 (warp de
silhueta fonte unica declarado, nao desenho a mao).
Ticks/hurt/hit/dx/dy/esc/incl intactos. Bloq-troca do
Mushi auditado sem congelamento (f160 != f56), sem mexer.

Os 4 PNGs vao pro fim do meio_mushi.t3s (indices
26/27/28/29: skyline 484 antes/depois, maxrects segue
1024x512 RGBA5551): heap de textura sem aumento nos dois
modelos; sem o atlas meio_mushi residente cai na pose
repetida de antes. nMeio do Mushi 26->30 via idxMeio
(k 38/39/40/41 -> 26/27/28/29); os meios dos irmaos
(k 26-37) seguem caindo no fallback pra quem==4, e os do
Mushi caem no fallback pros outros quem (inclusive
quem==5: a rota do Alex segue so k 32-34 desde a 0.171.0).

Defeito-irmao: sombraFrameDoEstado normalizava pose>=282
por paridade (par->230, impar->8), que acertaria 294/295
por acaso mas mandaria o 296/297 (andar) pra 230/8 em vez
de 222 (VAR_ANDAR)/33 (ANDAR3); agora 294->230, 295->8,
296->222, 297->33 explicitos antes da paridade dos
irmaos. Local, sem subir, nao declara pronto.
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

troca('#define VERSAO_JOGO "0.171.0"', '#define VERSAO_JOGO "0.172.0"')
troca("/* 0.171.0 CORRER DO PIU 7->9 POSES DISTINTAS +",
      "/* 0.172.0 CORRER DO MUSHI 7->9 POSES DISTINTAS +\n"
      " * ANDAR 12->14 (Guigo 2026-12-22 noite, auditoria\n"
      " * 2026-12-23): 39 clips tick do Mushi, 946 slots/\n"
      " * ticks, nenhuma repeticao consecutiva de token\n"
      " * nem de hash (incl. loops; bloq-troca dele nao\n"
      " * esta congelado: AGACHAR_INICIO f160 e\n"
      " * AGACHAR_MEIO f56 distintos, 6/7), mas a metade\n"
      " * de 9 do CLIP_MUSHI_CORRER_TICK_Q repetia\n"
      " * FR_VAR_CORRER e FR_CORRER_B igual aos irmaos\n"
      " * pre-0.167/168/169/170/171. Slots repetidos viram\n"
      " * meios DISTINTOS derivados por warp de silhueta\n"
      " * fonte unica (FR_MEIO_M00 CORRER2->CORRER_B,\n"
      " * M01 CORRER_B->CORRER_C, altura 120; declarado:\n"
      " * nao e desenho a mao nem igual ao video).\n"
      " * Salto medio do correr 0,366->0,359, max 0,610\n"
      " * intacto (fora dos slots mexidos). Andar 12\n"
      " * distintas token/hash em 30: candidatos dos\n"
      " * slots 9+14 (FR_MEIO_M02 VAR_ANDAR2->PASSAGEM,\n"
      " * M03 VAR_PASSO2->ANDAR) melhoram o salto medio\n"
      " * 0,2099->0,1977 (max 0,541->0,522) e entram;\n"
      " * slot 11 piorava a media (0,2259 sozinho,\n"
      " * 0,2137 com 9+14), rejeitado. Pular 15 distintas\n"
      " * token/14 hash em 28 sem repeticao consecutiva,\n"
      " * sem mexer. Ticks/hurt/hit/dx/dy/esc/incl\n"
      " * intactos, poses-base aprovadas intactas\n"
      " * (vermelha/cabelo escuro da folha E). PNGs no fim\n"
      " * do meio_mushi (indices 26/27/28/29, skyline 484\n"
      " * antes/depois, maxrects segue 1024x512\n"
      " * RGBA5551): heap sem aumento; sem o meio_mushi\n"
      " * cai na pose repetida de antes. Defeito-irmao: a\n"
      " * normalizacao por paridade da Sombra mandaria os\n"
      " * meios de andar 296/297 pra 230/8; explicitos.\n"
      " * Teste tools/test_mushi_v172_2026_12_23.py.\n"
      " * Local, sem subir; nao prova aparelho/CI. */\n"
      "/* 0.171.0 CORRER DO PIU 7->9 POSES DISTINTAS +")
troca(" FR_MEIO_P00=291,FR_MEIO_P01,FR_MEIO_P02 };",
      " FR_MEIO_P00=291,FR_MEIO_P01,FR_MEIO_P02,\n"
      " /* 0.172.0 meios do correr/andar do Mushi (so ele;\n"
      "  * indices 26/27/28/29 do meio_mushi via imgLut) */\n"
      " FR_MEIO_M00=294,FR_MEIO_M01,FR_MEIO_M02,FR_MEIO_M03 };")
# correr: linhas 5/6 das duas metades (token so)
troca(" CQ(FR_CORRER2,1,0,-6,100,100,14,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_VAR_CORRER,1,0,-5,101,99,13,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_B,1,0,-4,101,98,12,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-4,101,99,12,0,-11,19,4,135,0,0,0,0),",
      " CQ(FR_CORRER2,1,0,-6,100,100,14,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_MEIO_M00,1,0,-5,101,99,13,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_MEIO_M01,1,0,-4,101,98,12,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-4,101,99,12,0,-11,19,4,135,0,0,0,0),")
troca(" CQ(FR_CORRER2,1,0,-6,100,100,14,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_VAR_CORRER,1,0,-5,101,99,12,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_B,1,0,-4,101,98,12,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-4,101,97,13,0,-11,19,4,135,0,0,0,0),",
      " CQ(FR_CORRER2,1,0,-6,100,100,14,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_MEIO_M00,1,0,-5,101,99,12,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_MEIO_M01,1,0,-4,101,98,12,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-4,101,97,13,0,-11,19,4,135,0,0,0,0),")
# andar: slots 9 e 14 das duas metades (token so)
troca(" CQ(FR_VAR_ANDAR2,1,0,-3,98,99,7,0,-12,16,2,140,0,0,0,0),\n"
      " CQ(FR_VAR_ANDAR,1,0,-2,99,99,6,0,-12,16,2,140,0,0,0,0),\n"
      " CQ(FR_PASSAGEM,1,0,-3,99,99,7,0,-13,15,2,138,0,0,0,0),",
      " CQ(FR_VAR_ANDAR2,1,0,-3,98,99,7,0,-12,16,2,140,0,0,0,0),\n"
      " CQ(FR_MEIO_M02,1,0,-2,99,99,6,0,-12,16,2,140,0,0,0,0),\n"
      " CQ(FR_PASSAGEM,1,0,-3,99,99,7,0,-13,15,2,138,0,0,0,0),")
troca(" CQ(FR_VAR_ANDAR2,1,0,-3,98,101,6,0,-12,16,2,140,0,0,0,0),\n"
      " CQ(FR_VAR_ANDAR,1,0,-2,99,99,6,0,-12,16,2,140,0,0,0,0),\n"
      " CQ(FR_PASSAGEM,1,0,-3,99,99,6,0,-13,15,2,138,0,0,0,0),",
      " CQ(FR_VAR_ANDAR2,1,0,-3,98,101,6,0,-12,16,2,140,0,0,0,0),\n"
      " CQ(FR_MEIO_M02,1,0,-2,99,99,6,0,-12,16,2,140,0,0,0,0),\n"
      " CQ(FR_PASSAGEM,1,0,-3,99,99,6,0,-13,15,2,138,0,0,0,0),")
troca(" CQ(FR_VAR_PASSO2,1,0,-1,99,100,6,0,-13,15,2,138,0,0,0,0),\n"
      " CQ(FR_ANDAR3,1,0,0,99,99,4,0,-13,15,2,137,0,0,0,0),",
      " CQ(FR_VAR_PASSO2,1,0,-1,99,100,6,0,-13,15,2,138,0,0,0,0),\n"
      " CQ(FR_MEIO_M03,1,0,0,99,99,4,0,-13,15,2,137,0,0,0,0),")
troca(" CQ(FR_VAR_PASSO2,1,0,-1,99,98,6,0,-13,15,2,138,0,0,0,0),\n"
      " CQ(FR_ANDAR3,1,0,0,99,99,5,0,-13,15,2,137,0,0,0,0)};",
      " CQ(FR_VAR_PASSO2,1,0,-1,99,98,6,0,-13,15,2,138,0,0,0,0),\n"
      " CQ(FR_MEIO_M03,1,0,0,99,99,5,0,-13,15,2,137,0,0,0,0)};")
# imgLut: teto + rota dos meios do Mushi + fallback
troca(" if(frame<0)frame=0;if(frame>293)frame=293; /* 0.171.0 meios correr */",
      " if(frame<0)frame=0;if(frame>297)frame=297; /* 0.172.0 meios correr */")
troca("  int nMeio=(quem==0||quem==1||quem==2)?28:(quem==3?29:(quem<6?26:14)); /* 0.171.0 Piu 29 */",
      "  int nMeio=(quem==0||quem==1||quem==2)?28:(quem==3?29:(quem==4?30:(quem<6?26:14))); /* 0.172.0 Piu 29, Mushi 30 */")
troca("  else if(quem==3)idxMeio=k>=35?k-9:(k>=26?99:k); /* 0.171.0 P00/P01/P02 */",
      "  else if(quem==3)idxMeio=k>=35?k-9:(k>=26?99:k); /* 0.171.0 P00/P01/P02 */\n"
      "  else if(quem==4)idxMeio=k>=38?k-12:(k>=26?99:k);"
      " /* 0.172.0 M00/M01/M02/M03 */")
troca("  if(k>=26) /* sem atlas: pose repetida de antes */\n"
      "   return imgLut(quem,k==37?222:k==34?56:\n"
      "    (k==26||k==28||k==30||k==32||k==35)?230:8);",
      "  if(k>=26) /* sem atlas: pose repetida de antes */\n"
      "   return imgLut(quem,k==40?222:k==41?33:k==37?222:k==34?56:\n"
      "    (k==26||k==28||k==30||k==32||k==35||k==38)?230:8);")
troca("pose<0||pose>293)return; /* corpo 0.171.0 */",
      "pose<0||pose>297)return; /* corpo 0.172.0 */")
# sombraFrameDoEstado: meios do Mushi explicitos (paridade erraria o andar)
troca(" if(pose>=282){ /* 0.170.0 meios de correr/bloq (C/B/N/A/P):\n"
      "  * normaliza pra pose repetida equivalente; MEIO_EQ_T\n"
      "  * so tem 12 colunas (270-281); 0.171.0 Piu explicito\n"
      "  * (a paridade inverteria 291/292 e o 293 e andar) */\n"
      "  pose=pose==293?222:pose==291?230:pose==292?8:\n"
      "   pose==290?56:(pose%2==0)?230:8;}",
      " if(pose>=282){ /* 0.170.0 meios de correr/bloq (C/B/N/A/P/M):\n"
      "  * normaliza pra pose repetida equivalente; MEIO_EQ_T\n"
      "  * so tem 12 colunas (270-281); 0.171.0 Piu e 0.172.0\n"
      "  * Mushi explicitos (a paridade inverteria 291/292 e\n"
      "  * mandaria o andar 293/296/297 pra 230/8) */\n"
      "  pose=pose==297?33:pose==296?222:pose==294?230:pose==295?8:\n"
      "   pose==293?222:pose==291?230:pose==292?8:\n"
      "   pose==290?56:(pose%2==0)?230:8;}")
p.write_text(s)
print("main.c 0.172.0 aplicado")

t3s = BASE / "gfx/meio_mushi.t3s"
t = t3s.read_text()
for arq in ("meio_mushi_26.png", "meio_mushi_27.png",
            "meio_mushi_28.png", "meio_mushi_29.png"):
    if arq not in t:
        t += arq + "\n"
t3s.write_text(t)
print("meio_mushi.t3s", len(t.strip().splitlines()) - 1, "frames")

r = (BASE / "README.md").read_text()
nota = ("> **0.172.0 LOCAL (CORRER DO MUSHI 7→9 POSES DISTINTAS + "
        "ANDAR 12→14, 2026-12-23 madrugada, sem subir, não declara "
        "pronto):** auditoria dos 39 clips tick do Mushi (946 "
        "slots/ticks, nenhuma repetição consecutiva de token nem "
        "de hash incl. loops — bloq-troca dele não está congelado, "
        "`mushi_f160` ≠ `mushi_f56`, 6 distintas em 7; pular 15 de "
        "token/14 de hash em 28); os 2 slots repetidos da metade "
        "do correr e os slots 9+14 repetidos do andar viram meios "
        "derivados distintos (warp de silhueta fonte única "
        "declarado, não desenho à mão; vermelha/cabelo escuro da "
        "folha E intactos). Os 4 PNGs foram pro fim do atlas "
        "`meio_mushi` (índices 26/27/28/29, skyline 484 "
        "antes/depois, maxrects segue 1024×512 RGBA5551) — heap "
        "de textura sem aumento; sem o atlas residente cai na pose "
        "repetida de antes. Ticks/hitbox intactos, salto médio do "
        "correr 0,366→0,359 (máx 0,610 intacto, fora dos slots "
        "mexidos), andar 0,2099→0,1977 (máx 0,541→0,522). "
        "Candidato do andar slot 11 rejeitado (piorava a média). "
        "Defeito-irmão corrigido: a normalização por paridade da "
        "Sombra mandaria os meios de andar 296/297 do Mushi pra "
        "230/8 em vez de 222/33. Teste "
        "`tools/test_mushi_v172_2026_12_23.py`. Não prova "
        "aparelho/CI nem igual ao vídeo.\n>\n")
if "0.172.0 LOCAL" not in r:
    linhas = r.splitlines(keepends=True)
    r = linhas[0] + "\n" + nota + "".join(linhas[1:]).lstrip("\n")
    (BASE / "README.md").write_text(r)
print("README 0.172.0 aplicado")

zip_path = BASE / "gfx.zip"
with zipfile.ZipFile(zip_path) as zin:
    infos = zin.infolist()
    dados = {i.filename: zin.read(i.filename) for i in infos}
nomes = [i.filename for i in infos]
dados["gfx/meio_mushi.t3s"] = (BASE / "gfx/meio_mushi.t3s").read_bytes()
for arq in ("meio_mushi_26.png", "meio_mushi_27.png",
            "meio_mushi_28.png", "meio_mushi_29.png"):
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
