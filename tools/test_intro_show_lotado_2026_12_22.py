#!/usr/bin/env python3
"""0.162.0 intro show lotado (Guigo 2026-12-22).

Confere: plateia de costas em 2 camadas (13+15)
curtindo (ola/chifrinho/palma/celular) e reagindo
ao soco do Alex no Mushi (susto/recuo/maos na
cabeca/apontando), palco detalhado (banda em
silhueta, truss, banners, luzinhas, refletores
coloridos, skyline, cordoes), cada amigo curtindo
no seu jeito com ciclo de 6 poses limpas e
preocupado depois, sem escrito no canto, final
lua/logo/TODA A GALERA/START mantido e faixa com
nome de todos + novos amigos (Joao/Jonathan/
Rafael/Gil/PV provisorios) dourados, sem atlas/
PNG/heap novo. Nao prova aparelho/CI.
"""
import subprocess
import sys
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
main = (RAIZ / "source/main.c").read_text()
codigo = main[main.index("#include <3ds.h>"):]
falhas, total = [], 0


def ok(cond, nome):
    global total
    total += 1
    if not cond:
        falhas.append(nome)
        print("FALHA", nome)


def trecho(ini, fim):
    a = codigo.index(ini)
    return codigo[a:codigo.index(fim, a)]


ok('#define VERSAO_JOGO "0.162.0"' in codigo, "bump 0.162.0")
ok("#define INTRO_SHOW_PRIM_TETO 560" in codigo,
   "teto de primitivas da intro")

praca = trecho("static void pracaNoiteM",
               "/* 0.44.0 balao")
for ancora in ("skyline da praca", "luzinhas perseguindo",
               "banners laterais", "torres laterais",
               "refletores coloridos varrendo",
               "banda em silhueta tocando",
               "baquetas", "cordao de luzinhas",
               "piscinas de luz", "confete ja caido",
               '"SHOW DE METAL"'):
    ok(ancora in praca, f"palco: {ancora}")
# plateia antiga escondida atras do chao saiu
ok("512+oy+bob" not in praca, "plateia invisivel removida")

plateia = trecho("static void plateiaShowM",
                 "/* INTRO (0.10.0")
ok("int n=frente?13:15;" in plateia, "32 pessoas (13+15)")
for ancora in ("ola viajando", "chifrinho dos dois lados",
               "palma no ritmo", "celular gravando",
               "maos na cabeca, assustado",
               "apontando pro Alex/Mushi",
               "maos no rosto", "cabelao caindo",
               "bone virado", "moicano",
               "int reagindo=t>=3.35f;",
               "float susto=reagindo&&dt<0.6f"):
    ok(ancora in plateia, f"plateia: {ancora}")
ok("rand(" not in plateia and "malloc" not in plateia,
   "plateia deterministica sem alloc")

intro = trecho("static void desenharIntroTopo",
               "static void desenharSplashTopo")
ok(intro.count("plateiaShowM(t,camY,") == 2,
   "plateia nas 2 camadas da intro")
ok("plateiaShowM(t,camY,0)" in intro
   and "plateiaShowM(t,camY,1)" in intro,
   "meio atras da turma, frente em 1o plano")
for ancora in ("cycFesta[4][6]", "cycPreoc[4][3]",
               "festaAmp[4]={9,12,7,19}",
               "cycFestaAlex[6]", "cycFestaMushi[6]",
               "estrelinhas girando na cabeca do Mushi",
               "confete caindo sobre a plateia",
               "notas do show subindo",
               "float ini=3.55f+k*0.62f",
               '"POW!"'):
    ok(ancora in intro, f"intro: {ancora}")
ok("FR_VITORIA," not in intro and "FR_VITORIA}" not in intro,
   "sem frame vitoria sujo na intro")
ok(intro.count(",218,") == 3,
   "proporcao uniforme 218 (amigos/Alex/Mushi)")
ok("A TURMA NO SHOW" not in intro
   and "toque ou botão pula" not in intro
   and "sem texto no canto" in intro,
   "sem placa/escrito no canto")
# final mantido + nomes + novos dourados
for ancora in ("pracaNoiteM(camY)", "logoM(",
               '"TODA A GALERA!"',
               '"TOQUE OU APERTE START"',
               "textoM(FICHAS[quem].nome,rx+29,440",
               "int novo=quem>=7;",
               "moldura=novo?COR(250,204,21)",
               "brilho de quem chegou"):
    ok(ancora in intro, f"final: {ancora}")
for nome in ('"JOÃO"', '"JONATHAN"', '"RAFAEL"',
             '"GIL"', '"PV"'):
    ok(nome in codigo, f"ficha novo amigo {nome}")
ok("atlasTurma(-1);" in intro,
   "intro nao carrega atlas dos novos (heap)")

with zipfile.ZipFile(RAIZ / "gfx.zip") as z:
    ok(z.testzip() is None and len(z.namelist()) == 1343,
       "gfx.zip 1343 entradas, nenhum PNG novo")

r = subprocess.run(["sh", "tools/check_syntax.sh"], cwd=RAIZ,
                   capture_output=True, text=True)
ok(r.returncode == 0, "sintaxe stubs")

print(f"{total - len(falhas)}/{total} ok; "
      f"FALHAS: {falhas or 'nenhuma'}")
sys.exit(1 if falhas else 0)
