#!/usr/bin/env python3
"""0.171.0: correr do Piu 7->9 poses distintas + andar
12->13 (slot 9) (3DS).

Troca so os tokens repetidos das linhas 5/6 de cada metade
do CLIP_PIU_CORRER_TICK_Q pelos meios derivados novos
FR_MEIO_P00/P01 e o slot 9 de cada metade do
CLIP_PIU_ANDAR_TICK_Q pelo FR_MEIO_P02 (warp de silhueta
fonte unica declarado, nao desenho a mao). Ticks/hurt/hit/
dx/dy/esc/incl intactos. Bloq-troca do Piu auditado sem
congelamento (f160 != f56), sem mexer.

Os 3 PNGs vao pro fim do meio_piu.t3s (indices 26/27/28:
skyline 484 antes/depois, maxrects segue 1024x512
RGBA5551): heap de textura sem aumento nos dois modelos;
sem o atlas meio_piu residente cai na pose repetida de
antes. nMeio do Piu 26->29 via idxMeio (k 35/36/37 ->
26/27/28); os meios dos irmaos (k 26-34) seguem caindo no
fallback pra quem==3, e os do Piu caem no fallback pros
outros quem (inclusive quem==5: a rota do Alex agora so
vale k 32-34, defeito-irmao -- antes k>=32 devolvia a
pose 56 pra qualquer meio futuro).

Defeito-irmao: sombraFrameDoEstado normalizava pose>=282
por paridade (par->230, impar->8), que inverteria os
meios do Piu 291/292 e nao conhecia o 293 (andar);
agora 291->230, 292->8, 293->222 explicitos antes da
paridade dos irmaos. Local, sem subir, nao declara pronto.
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

troca('#define VERSAO_JOGO "0.170.0"', '#define VERSAO_JOGO "0.171.0"')
troca("/* 0.170.0 CORRER DO ALEX 7->9 POSES DISTINTAS +",
      "/* 0.171.0 CORRER DO PIU 7->9 POSES DISTINTAS +\n"
      " * ANDAR 12->13 (Guigo 2026-12-22 noite, auditoria\n"
      " * 2026-12-23): 39 clips tick do Piu, 889 slots/\n"
      " * ticks, nenhuma repeticao consecutiva de token\n"
      " * nem de hash (incl. loops; bloq-troca dele nao\n"
      " * esta congelado: AGACHAR_INICIO f160 e\n"
      " * AGACHAR_MEIO f56 distintos, 6/7), mas a metade\n"
      " * de 9 do CLIP_PIU_CORRER_TICK_Q repetia\n"
      " * FR_VAR_CORRER e FR_CORRER_B igual aos irmaos\n"
      " * pre-0.167/168/169/170. Slots repetidos viram\n"
      " * meios DISTINTOS derivados por warp de silhueta\n"
      " * fonte unica (FR_MEIO_P00 CORRER2->CORRER_B,\n"
      " * P01 CORRER_B->CORRER_C, altura 120; declarado:\n"
      " * nao e desenho a mao nem igual ao video).\n"
      " * Salto medio do correr 0,313->0,286, max\n"
      " * 0,505->0,460. Andar 12 distintas token/hash em\n"
      " * 30: candidato do slot 9 (FR_MEIO_P02\n"
      " * VAR_ANDAR2->PASSAGEM) melhora o salto medio\n"
      " * 0,2616->0,2403 (max 0,549 intacto) e entra;\n"
      " * slot 11 piorava a media (0,2756) e 9+14\n"
      " * estouraria o meio_piu pra 1024x1024 (skyline\n"
      " * 484->605), rejeitados. Pular 13 distintas\n"
      " * token/12 hash em 26 sem repeticao consecutiva\n"
      " * (D_PULAR_SUBIDA_MEIO cai no f11 do FR_PULAR),\n"
      " * sem mexer. Ticks/hurt/hit/dx/dy/esc/incl\n"
      " * intactos, poses-base aprovadas intactas (azul/\n"
      " * bone/cordao dourado da folha C). PNGs no fim do\n"
      " * meio_piu (indices 26/27/28, skyline 484 antes/\n"
      " * depois, maxrects segue 1024x512 RGBA5551):\n"
      " * heap sem aumento; sem o meio_piu cai na pose\n"
      " * repetida de antes. Defeito-irmao: rota do Alex\n"
      " * no imgLut (quem==5, k>=32) devolvia a pose 56\n"
      " * pra meios futuros e a normalizacao por paridade\n"
      " * da Sombra inverteria 291/292; ambos explicitos.\n"
      " * Teste tools/test_piu_v171_2026_12_23.py.\n"
      " * Local, sem subir; nao prova aparelho/CI. */\n"
      "/* 0.170.0 CORRER DO ALEX 7->9 POSES DISTINTAS +")
troca(" FR_MEIO_A00=288,FR_MEIO_A01,FR_MEIO_A02 };",
      " FR_MEIO_A00=288,FR_MEIO_A01,FR_MEIO_A02,\n"
      " /* 0.171.0 meios do correr/andar do Piu (so ele;\n"
      "  * indices 26/27/28 do meio_piu via imgLut) */\n"
      " FR_MEIO_P00=291,FR_MEIO_P01,FR_MEIO_P02 };")
# correr: linhas 5/6 das duas metades (token so)
troca(" CQ(FR_CORRER2,1,0,-7,100,100,13,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_VAR_CORRER,1,0,-8,101,101,13,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_B,1,0,-8,101,101,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-7,101,101,14,0,-11,19,4,135,0,0,0,0),",
      " CQ(FR_CORRER2,1,0,-7,100,100,13,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_MEIO_P00,1,0,-8,101,101,13,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_MEIO_P01,1,0,-8,101,101,14,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-7,101,101,14,0,-11,19,4,135,0,0,0,0),")
troca(" CQ(FR_CORRER2,1,0,-9,100,102,15,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_VAR_CORRER,1,0,-6,101,99,13,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_B,1,0,-4,101,97,12,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-5,101,97,12,0,-11,19,4,135,0,0,0,0),",
      " CQ(FR_CORRER2,1,0,-9,100,102,15,0,-11,19,4,136,0,0,0,0),\n"
      " CQ(FR_MEIO_P00,1,0,-6,101,99,13,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_MEIO_P01,1,0,-4,101,97,12,0,-12,18,4,134,0,0,0,0),\n"
      " CQ(FR_CORRER_C,1,0,-5,101,97,12,0,-11,19,4,135,0,0,0,0),")
# andar: slot 9 das duas metades (token so)
troca(" CQ(FR_VAR_ANDAR2,1,0,-4,98,99,7,0,-12,16,2,140,0,0,0,0),\n"
      " CQ(FR_VAR_ANDAR,1,0,-2,99,98,5,0,-12,16,2,140,0,0,0,0),\n"
      " CQ(FR_PASSAGEM,1,0,-4,99,99,5,0,-13,15,2,138,0,0,0,0),",
      " CQ(FR_VAR_ANDAR2,1,0,-4,98,99,7,0,-12,16,2,140,0,0,0,0),\n"
      " CQ(FR_MEIO_P02,1,0,-2,99,98,5,0,-12,16,2,140,0,0,0,0),\n"
      " CQ(FR_PASSAGEM,1,0,-4,99,99,5,0,-13,15,2,138,0,0,0,0),")
troca(" CQ(FR_VAR_ANDAR2,1,0,-6,98,103,7,0,-12,16,2,140,0,0,0,0),\n"
      " CQ(FR_VAR_ANDAR,1,0,-6,99,102,7,0,-12,16,2,140,0,0,0,0),\n"
      " CQ(FR_PASSAGEM,1,0,-6,99,101,7,0,-13,15,2,138,0,0,0,0),",
      " CQ(FR_VAR_ANDAR2,1,0,-6,98,103,7,0,-12,16,2,140,0,0,0,0),\n"
      " CQ(FR_MEIO_P02,1,0,-6,99,102,7,0,-12,16,2,140,0,0,0,0),\n"
      " CQ(FR_PASSAGEM,1,0,-6,99,101,7,0,-13,15,2,138,0,0,0,0),")
# imgLut: teto + rota dos meios do Piu + fallback
troca(" if(frame<0)frame=0;if(frame>290)frame=290; /* 0.170.0 meios correr */",
      " if(frame<0)frame=0;if(frame>293)frame=293; /* 0.171.0 meios correr */")
troca("  if(quem==5&&k>=32){ /* 0.170.0 meios do Alex no alex */",
      "  if(quem==5&&k>=32&&k<=34){ /* 0.170.0 meios do Alex no alex;\n"
      "   * 0.171.0 teto k<=34 (meios futuros caem no fallback) */")
troca("  int nMeio=(quem==0||quem==1||quem==2)?28:(quem<6?26:14);",
      "  int nMeio=(quem==0||quem==1||quem==2)?28:"
      "(quem==3?29:(quem<6?26:14)); /* 0.171.0 Piu 29 */")
troca("  if(quem==1)idxMeio=k>=30?99:(k>=28?k-2:k);\n"
      "  else if(quem==2)idxMeio=k>=30?k-4:(k>=26?99:k);",
      "  if(quem==1)idxMeio=k>=30?99:(k>=28?k-2:k);\n"
      "  else if(quem==2)idxMeio=k>=30?k-4:(k>=26?99:k);\n"
      "  else if(quem==3)idxMeio=k>=35?k-9:(k>=26?99:k);"
      " /* 0.171.0 P00/P01/P02 */")
troca("  if(k>=26) /* sem atlas: pose repetida de antes */\n"
      "   return imgLut(quem,k==34?56:\n"
      "    (k==26||k==28||k==30||k==32)?230:8);",
      "  if(k>=26) /* sem atlas: pose repetida de antes */\n"
      "   return imgLut(quem,k==37?222:k==34?56:\n"
      "    (k==26||k==28||k==30||k==32||k==35)?230:8);")
troca("pose<0||pose>290)return; /* corpo 0.170.0 */",
      "pose<0||pose>293)return; /* corpo 0.171.0 */")
# sombraFrameDoEstado: meios do Piu explicitos (paridade inverteria)
troca(" if(pose>=282){ /* 0.170.0 meios de correr/bloq (C/B/N/A):\n"
      "  * normaliza pra pose repetida equivalente; MEIO_EQ_T\n"
      "  * so tem 12 colunas (270-281) */\n"
      "  pose=pose==290?56:(pose%2==0)?230:8;}",
      " if(pose>=282){ /* 0.170.0 meios de correr/bloq (C/B/N/A/P):\n"
      "  * normaliza pra pose repetida equivalente; MEIO_EQ_T\n"
      "  * so tem 12 colunas (270-281); 0.171.0 Piu explicito\n"
      "  * (a paridade inverteria 291/292 e o 293 e andar) */\n"
      "  pose=pose==293?222:pose==291?230:pose==292?8:\n"
      "   pose==290?56:(pose%2==0)?230:8;}")
p.write_text(s)
print("main.c 0.171.0 aplicado")

t3s = BASE / "gfx/meio_piu.t3s"
t = t3s.read_text()
for arq in ("meio_piu_26.png", "meio_piu_27.png", "meio_piu_28.png"):
    if arq not in t:
        t += arq + "\n"
t3s.write_text(t)
print("meio_piu.t3s", len(t.strip().splitlines()) - 1, "frames")

r = (BASE / "README.md").read_text()
nota = ("> **0.171.0 LOCAL (CORRER DO PIU 7→9 POSES DISTINTAS + "
        "ANDAR 12→13, 2026-12-23 madrugada, sem subir, não declara "
        "pronto):** auditoria dos 39 clips tick do Piu (889 "
        "slots/ticks, nenhuma repetição consecutiva de token nem "
        "de hash incl. loops — bloq-troca dele não está congelado, "
        "`piu_f160` ≠ `piu_f56`, 6 distintas em 7; pular 13 de "
        "token/12 de hash em 26); os 2 slots repetidos da metade "
        "do correr e o slot 9 repetido do andar viram meios "
        "derivados distintos (warp de silhueta fonte única "
        "declarado, não desenho à mão; azul/boné/cordão dourado "
        "da folha C intactos). Os 3 PNGs foram pro fim do atlas "
        "`meio_piu` (índices 26/27/28, skyline 484 antes/depois, "
        "maxrects segue 1024×512 RGBA5551) — heap de textura sem "
        "aumento; sem o atlas residente cai na pose repetida de "
        "antes. Ticks/hitbox intactos, salto médio do correr "
        "0,313→0,286 (máx 0,505→0,460), andar 0,2616→0,2403 "
        "(máx 0,549 intacto). Candidatos do andar slot 11 "
        "(piorava a média) e 9+14 (estouraria o atlas pra "
        "1024×1024) rejeitados. Defeito-irmão corrigido: rota do "
        "Alex no `imgLut` devolvia a pose 56 pra meios futuros e "
        "a normalização por paridade da Sombra inverteria os "
        "meios 291/292 do Piu. Teste "
        "`tools/test_piu_v171_2026_12_23.py`. Não prova "
        "aparelho/CI nem igual ao vídeo.\n>\n")
if "0.171.0 LOCAL" not in r:
    linhas = r.splitlines(keepends=True)
    r = linhas[0] + "\n" + nota + "".join(linhas[1:]).lstrip("\n")
    (BASE / "README.md").write_text(r)
print("README 0.171.0 aplicado")

zip_path = BASE / "gfx.zip"
with zipfile.ZipFile(zip_path) as zin:
    infos = zin.infolist()
    dados = {i.filename: zin.read(i.filename) for i in infos}
nomes = [i.filename for i in infos]
dados["gfx/meio_piu.t3s"] = (BASE / "gfx/meio_piu.t3s").read_bytes()
for arq in ("meio_piu_26.png", "meio_piu_27.png", "meio_piu_28.png"):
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
