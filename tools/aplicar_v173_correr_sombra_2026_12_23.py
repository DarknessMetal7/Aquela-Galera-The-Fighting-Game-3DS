#!/usr/bin/env python3
"""0.173.0: correr da forma padrao do Sombra 4->8 poses
distintas por metade (3DS).

O Sombra nao tem clips tick proprios: na luta transforma-se
no personagem copiado (versao trevas, sem texto do que
copiou) e usa os clips do estilo -- correr transformado ja
e 9 distintas em 18 apos 0.167-0.172. A forma padrao
(sombraFrameDoEstado) colapsava o correr em 4 distintas
(C1,C1,C2,C3,C2,C1,C2,CM,CM), com VAR_CORRER e os meios
novos dos irmaos (282-295) normalizados pras poses
repetidas. Agora, so nos clips de correr (6 tick +
generico dos novos estilos), esses tokens viram meios
DISTINTOS do proprio Sombra FR_MEIO_S00..S03 (warp de
silhueta fonte unica declarado, nao desenho a mao):
S00 VAR_CORRER, S01 meio1 dos irmaos, S02 meio2, S03
CORRER_RETORNO. Nenhum clip muda: ticks/hurt/hit/dx/dy/
esc/incl de todos os slots intactos, poses-base aprovadas
intactas, transformacao preservada.

PNGs no fim do meio_sombra (indices 14/15/16/17) apos
aparar largura+topo dos 14 genericos (conteudo identico,
centro <=0,5px, pes preservados): skyline 676->660,
maxrects segue 1024x512 RGBA5551, heap sem aumento nos
dois modelos; sem o atlas residente cai na pose repetida
de antes. Andar (4/30), pular (5/26-28) e bloq-troca
(3/7) da forma padrao auditados sem mexer (atlas sem
folga pra mais meios sem estourar o tier).

Defeito-irmao corrigido: desenharSombraSpriteInt lia
SOMBRA151_SHEET/IDX fora da tabela pra frame>=256 (o
segundo if sobrescrevia o ramo do meio generico: k=87+
numa tabela de 10) -- meio generico da forma padrao
desenhava de indice invalido. Agora else-if e os meios
S00-S03 tem fallback pra pose repetida equivalente.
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

troca('#define VERSAO_JOGO "0.172.0"', '#define VERSAO_JOGO "0.173.0"')
troca("/* 0.172.0 CORRER DO MUSHI 7->9 POSES DISTINTAS +",
      "/* 0.173.0 CORRER DA FORMA PADRAO DO SOMBRA 4->8\n"
      " * POSES DISTINTAS POR METADE (Guigo 2026-12-22\n"
      " * noite, auditoria 2026-12-23): o Sombra nao tem\n"
      " * clips tick proprios -- na luta transforma-se no\n"
      " * personagem copiado (versao trevas, sem texto do\n"
      " * que copiou) e usa os clips do estilo (228 clips\n"
      " * tick dos 6 principais, 5315 slots/ticks; correr\n"
      " * transformado ja 9 distintas em 18 apos\n"
      " * 0.167-0.172, bloq-troca 6/7 sem congelar). A\n"
      " * forma padrao (sombraFrameDoEstado) colapsava o\n"
      " * correr em 4 distintas em 18 (C1,C1,C2,C3,C2,C1,\n"
      " * C2,CM,CM por metade, 4 repeticoes consecutivas\n"
      " * por clip): VAR_CORRER e os meios novos dos\n"
      " * irmaos 282-295 eram normalizados pras poses\n"
      " * repetidas equivalentes. So nos clips de correr\n"
      " * (6 tick + generico), esses tokens viram meios\n"
      " * DISTINTOS dele FR_MEIO_S00..S03 (warp de\n"
      " * silhueta fonte unica da arte aprovada, capuz/\n"
      " * roxo/olhos vermelhos intactos; declarado: nao\n"
      " * e desenho a mao nem igual ao video). Correr\n"
      " * forma padrao 8 distintas em 9 por metade,\n"
      " * repeticao consecutiva 4->0 por clip, salto\n"
      " * medio 0,245->0,237, max 0,382->0,333. Nenhum\n"
      " * clip muda: ticks/hurt/hit/dx/dy/esc/incl\n"
      " * intactos em todos os slots. PNGs no fim do\n"
      " * meio_sombra (indices 14/15/16/17) apos aparar\n"
      " * largura+topo dos 14 genericos (conteudo\n"
      " * identico, centro <=0,5px, pes preservados):\n"
      " * skyline 676->660, maxrects segue 1024x512\n"
      " * RGBA5551, heap sem aumento; sem o atlas cai na\n"
      " * pose repetida de antes. Andar forma padrao\n"
      " * 4/30, pular 5/26-28, bloq-troca 3/7 auditados\n"
      " * sem mexer (sem folga no atlas). Defeito-irmao:\n"
      " * desenharSombraSpriteInt lia SOMBRA151 fora da\n"
      " * tabela pra frame>=256 (meio generico); else-if\n"
      " * + fallback dos meios S. Teste\n"
      " * tools/test_sombra_v173_2026_12_23.py. Local,\n"
      " * sem subir; nao prova aparelho/CI. */\n"
      "/* 0.172.0 CORRER DO MUSHI 7->9 POSES DISTINTAS +")
troca(" FR_MEIO_M00=294,FR_MEIO_M01,FR_MEIO_M02,FR_MEIO_M03 };",
      " FR_MEIO_M00=294,FR_MEIO_M01,FR_MEIO_M02,FR_MEIO_M03,\n"
      " /* 0.173.0 meios do correr da forma padrao do\n"
      "  * Sombra (so ele; indices 14/15/16/17 do\n"
      "  * meio_sombra via desenharSombraSpriteInt) */\n"
      " FR_MEIO_S00=298,FR_MEIO_S01,FR_MEIO_S02,FR_MEIO_S03 };")
# imgLut: teto + rota dos meios do Sombra (quem==6) + fallback
troca(" if(frame<0)frame=0;if(frame>297)frame=297; /* 0.172.0 meios correr */",
      " if(frame<0)frame=0;if(frame>301)frame=301; /* 0.173.0 meios correr Sombra */")
troca("  int nMeio=(quem==0||quem==1||quem==2)?28:(quem==3?29:(quem==4?30:(quem<6?26:14))); /* 0.172.0 Piu 29, Mushi 30 */",
      "  int nMeio=(quem==0||quem==1||quem==2)?28:(quem==3?29:(quem==4?30:(quem<6?26:(quem==6?18:14)))); /* 0.173.0 Sombra 18 */")
troca("  else if(quem==4)idxMeio=k>=38?k-12:(k>=26?99:k); /* 0.172.0 M00/M01/M02/M03 */",
      "  else if(quem==4)idxMeio=k>=38?k-12:(k>=26?99:k); /* 0.172.0 M00/M01/M02/M03 */\n"
      "  else if(quem==6)idxMeio=k>=42?k-28:k; /* 0.173.0 S00/S01/S02/S03 */")
troca("  if(k>=26) /* sem atlas: pose repetida de antes */\n"
      "   return imgLut(quem,k==40?222:k==41?33:k==37?222:k==34?56:\n"
      "    (k==26||k==28||k==30||k==32||k==35||k==38)?230:8);",
      "  if(k>=42) /* 0.173.0 sem meio_sombra: pose repetida */\n"
      "   return imgLut(quem,k==42?139:k==43?140:170);\n"
      "  if(k>=26) /* sem atlas: pose repetida de antes */\n"
      "   return imgLut(quem,k==40?222:k==41?33:k==37?222:k==34?56:\n"
      "    (k==26||k==28||k==30||k==32||k==35||k==38)?230:8);")
troca("pose<0||pose>297)return; /* corpo 0.172.0 */",
      "pose<0||pose>301)return; /* corpo 0.173.0 */")
# desenharSombraSpriteInt: OOB do meio generico + meios S
troca(" if(frame>=256){ /* 0.163.0 meio da forma padrao */\n"
      "  sheetS=meioSheets[IDX_ASSOMBRADO];idxS=frame-256;nS=14;}\n"
      " if(frame>=169){int k=frame-169;",
      " if(frame>=298){ /* 0.173.0 meios do correr dele */\n"
      "  sheetS=meioSheets[IDX_ASSOMBRADO];\n"
      "  idxS=14+(frame-298);nS=18;\n"
      "  if(!imgAtlasOk(sheetS,idxS,nS)) /* sem atlas:\n"
      "   * pose repetida de antes */\n"
      "   return desenharSombraSpriteInt(\n"
      "    frame==298?FR_SD_CORRER1:frame==299?\n"
      "    FR_SD_CORRER2:FR_SD_CORRER_MEIO,cx,pes,altura,\n"
      "    virado,escX,escY,inclinacao,flash,alfa,contorno);}\n"
      " else if(frame>=256){ /* 0.163.0 meio da forma\n"
      "  * padrao (0.173.0 else-if: o if solto lia\n"
      "  * SOMBRA151 fora da tabela pra frame>=256) */\n"
      "  sheetS=meioSheets[IDX_ASSOMBRADO];idxS=frame-256;nS=14;}\n"
      " else if(frame>=169){int k=frame-169;")
# sombraFrameDoEstado: meios S so nos clips de correr
troca(" if(pose>=256&&pose<270)return pose; /* 0.163.0 meio generico */",
      " if(clipId==CLIP_CORRER||\n"
      "    clipId==CLIP_DARK_CORRER_TICK||\n"
      "    clipId==CLIP_BATUTA_CORRER_TICK||\n"
      "    clipId==CLIP_NUSCAS_CORRER_TICK||\n"
      "    clipId==CLIP_ALEX_CORRER_TICK||\n"
      "    clipId==CLIP_PIU_CORRER_TICK||\n"
      "    clipId==CLIP_MUSHI_CORRER_TICK){ /* 0.173.0\n"
      "  * meios do correr da forma padrao: VAR_CORRER e\n"
      "  * os meios novos dos irmaos nao colapsam mais\n"
      "  * pras poses repetidas (paridade/normalizacao) */\n"
      "  if(pose==FR_VAR_CORRER)return FR_MEIO_S00;\n"
      "  if(pose==282||pose==284||pose==286||pose==288||\n"
      "     pose==291||pose==294)return FR_MEIO_S01;\n"
      "  if(pose==283||pose==285||pose==287||pose==289||\n"
      "     pose==292||pose==295)return FR_MEIO_S02;\n"
      "  if(pose==FR_CORRER_RETORNO)return FR_MEIO_S03;}\n"
      " if(pose>=256&&pose<270)return pose; /* 0.163.0 meio generico */")
p.write_text(s)
print("main.c 0.173.0 aplicado")

t3s = BASE / "gfx/meio_sombra.t3s"
t = t3s.read_text()
for arq in ("meio_sombra_14.png", "meio_sombra_15.png",
            "meio_sombra_16.png", "meio_sombra_17.png"):
    if arq not in t:
        t += arq + "\n"
t3s.write_text(t)
print("meio_sombra.t3s", len(t.strip().splitlines()) - 1, "frames")

r = (BASE / "README.md").read_text()
nota = ("> **0.173.0 LOCAL (CORRER DA FORMA PADRÃO DO SOMBRA 4→8 "
        "POSES DISTINTAS POR METADE, 2026-12-23 madrugada, sem "
        "subir, não declara pronto):** o Sombra não tem clips "
        "tick próprios — na luta transforma-se no personagem "
        "copiado (versão trevas, sem texto do que copiou) e usa "
        "os clips do estilo (228 clips tick dos 6 principais, "
        "5315 slots/ticks; correr transformado já 9 distintas "
        "em 18 após 0.167–0.172, bloq-troca 6/7 sem congelar); "
        "a forma padrão colapsava o correr em 4 distintas em 18 "
        "(4 repetições consecutivas por clip), porque VAR_CORRER "
        "e os meios novos dos irmãos 282–295 eram normalizados "
        "pras poses repetidas. Só nos clips de correr esses "
        "tokens viram meios distintos dele `FR_MEIO_S00..S03` "
        "(warp de silhueta fonte única declarado, não desenho à "
        "mão; capuz/roxo/olhos vermelhos intactos): 8 distintas "
        "em 9 por metade, repetição consecutiva 4→0, salto "
        "médio 0,245→0,237 (máx 0,382→0,333). Nenhum clip muda "
        "(ticks/hitbox intactos em todos os slots). Os 4 PNGs "
        "foram pro fim do atlas `meio_sombra` (índices "
        "14/15/16/17) após aparar largura+topo dos 14 genéricos "
        "(conteúdo idêntico, centro ≤0,5px, pés preservados) — "
        "skyline 676→660, maxrects segue 1024×512 RGBA5551, "
        "heap de textura sem aumento; sem o atlas cai na pose "
        "repetida de antes. Andar (4/30), pular (5/26–28) e "
        "bloq-troca (3/7) da forma padrão auditados sem mexer "
        "(sem folga no atlas). Defeito-irmão corrigido: "
        "`desenharSombraSpriteInt` lia `SOMBRA151` fora da "
        "tabela pra frame≥256 (meio genérico). Teste "
        "`tools/test_sombra_v173_2026_12_23.py`. Não prova "
        "aparelho/CI nem igual ao vídeo.\n>\n")
if "0.173.0 LOCAL" not in r:
    linhas = r.splitlines(keepends=True)
    r = linhas[0] + "\n" + nota + "".join(linhas[1:]).lstrip("\n")
    (BASE / "README.md").write_text(r)
print("README 0.173.0 aplicado")

zip_path = BASE / "gfx.zip"
with zipfile.ZipFile(zip_path) as zin:
    infos = zin.infolist()
    dados = {i.filename: zin.read(i.filename) for i in infos}
nomes = [i.filename for i in infos]
dados["gfx/meio_sombra.t3s"] = (BASE / "gfx/meio_sombra.t3s").read_bytes()
for i in range(18):
    arq = "meio_sombra_%02d.png" % i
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
