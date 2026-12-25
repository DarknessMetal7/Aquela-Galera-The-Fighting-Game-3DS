#!/usr/bin/env python3
"""Titulo forte no centro + intro show Metal (2026-12-22).

Confere ancoras: logo grande centralizada com raios,
placa TOQUE OU APERTE START, toque entra no menu,
intro em 2 tempos (curtindo -> Alex agride Mushi ->
preocupada com baloes), sem atlas/PNG novo e sem
bump de versao. Sintaxe com stubs no fim.
"""
import subprocess, sys, zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
main = (RAIZ / "source/main.c").read_text()
codigo = main[main.index("#include <3ds.h>"):]
falhas = []
total = 0

def ok(cond, nome):
    global total
    total += 1
    if not cond:
        falhas.append(nome)

# titulo forte no centro
ok("raiosVitoriaM(480,198,340,42)" in codigo, "raios atras da logo")
ok("logoM(198,340)" in codigo, "logo grande centralizada")
ok(codigo.count('"TOQUE OU APERTE START"') >= 4,
   "placa toque/start titulo+intro")
ok("placaMenuM(240,404,480,60,1)" in codigo, "placa larga titulo")
ok("down&(KEY_A|KEY_START|KEY_TOUCH)" in codigo,
   "toque entra no menu pelo titulo")
ok('"Toque aqui ou aperte START"' in codigo, "baixo ensina toque")
ok('"Toque ou botão pula a abertura"' in codigo, "baixo intro toque")

# intro 2 tempos
# 0.162.0 Guigo: intro sem placa/texto na cena nem canto
ok('"A TURMA NO SHOW"' not in codigo, "sem placa curtindo")
ok('"curtindo o metal na praça"' not in codigo, "sem sub curtindo")
ok('"toque ou botão pula a abertura"' not in codigo,
   "sem texto no canto da intro")
ok("cycFesta" in codigo and "bobFesta" in codigo,
   "turma curtindo pulando/headbang")
ok("notas do show subindo" in codigo, "notas subindo")
ok("t<3.35f?FR_SOCO2" not in codigo and
   "t<3.35f?FR_SOCO2" in codigo.replace(" ", "") or
   "FR_SOCO2:t<3.8f?FR_SOCO" in codigo, "Alex agride Mushi")
ok("float ini=3.55f+k*0.62f" in codigo,
   "baloes preocupados depois do soco")
ok('"Alex, calma!"' in codigo and '"Qua?!"' in codigo,
   "falas preocupadas mantidas")
ok("caixaM(bx-132,y-56,264,74" in codigo, "balao legivel 264")
ok("float u=(t-4.6f)/3.0f" in codigo, "camera sobe depois")
ok("float pl=(t-6.2f)/1.5f" in codigo, "logo depois da cena")
ok("if(t>8.0f)" in codigo, "placa start no fim da intro")

# sem custo novo
ok('VERSAO_JOGO "0.162.0"' in codigo, "bump 0.162.0")
with zipfile.ZipFile(RAIZ / "gfx.zip") as z:
    ok(z.testzip() is None and len(z.namelist()) == 1343,
       "gfx.zip 1343 entradas, nenhum PNG novo")

r = subprocess.run(["sh", "tools/check_syntax.sh"], cwd=RAIZ,
                   capture_output=True, text=True)
ok(r.returncode == 0, "sintaxe stubs")

print(f"{total - len(falhas)}/{total} ok; "
      f"FALHAS: {falhas or 'nenhuma'}")
sys.exit(1 if falhas else 0)
