#!/usr/bin/env python3
"""0.162.0 proporcao/intro/clips/cabelo (Guigo 2026-12-22).

Auditoria desenhada vs Darkness (fillH = altura do
desenho/canvas; spriteT escala pelo canvas):
- luta ja uniforme: alturaLutador 386,2 p/ todos
  (escala 1,02 nas 12 fichas); fillH em pe mediano
  Darkness 0,958, Batuta/Nuscas 0,964, Piu/Mushi
  0,958, Alex 0,952, novos 0,960 -> 367,8-372,4px
  (+-0,6% do Darkness).
- intro era Alex/Mushi 242 x amigos 196 (+23,5%);
  menu era Darkness 362 x Batuta 302/Alex 296.
  Agora intro todos 218, menu todos 330 mesmo pes.
- Sombra guarda fillH 1,000 x idle Darkness 0,964:
  desenha a 0,964 da altura (sem +3,7%).
Intro sem placa "A TURMA NO SHOW"/"ALEX x MUSHI" e
sem texto no canto; final lua/logo/TODA A GALERA/
START mantido. Clips: 274 clips, zero repeat
consecutivo, nenhum hold >7t fora entrada antiga;
entrada generica (novos) 13->30 quadros, 75t,
hurtbox tick a tick igual ao backup, maxhold 3.
Cabelo Darkness: risco roxo vivo dos morphs
escurecido (20 PNGs, 591px); gfx.zip 1343 integro.
Nao prova aparelho/CI nem igual ao video."""
import re
import statistics as st
import subprocess
import sys
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
codigo = main[main.index("#include <3ds.h>"):]
bak = (BASE / "tools/backup-antes-proporcao-intro-"
       "2026-12-22.c.bak").read_text()
falhas, total = [], 0


def chk(nome, cond):
    global total
    total += 1
    if not cond:
        falhas.append(nome)
        print("FALHA", nome)


chk("versao 0.162.0", '#define VERSAO_JOGO "0.162.0"' in codigo)
chk("escala 1,02 nas 12 fichas",
    codigo.count(",1.02f,") >= 12)
chk("alturaLutador uniforme",
    "return 382.0f*(1.0f+(FICHAS[quem].escala-1.0f)*0.55f);"
    in codigo)

# fillH em pe mediano por lutador vs Darkness
def fillh(f):
    im = Image.open(f).convert("RGBA")
    bb = im.getchannel("A").point(
        lambda a: 255 if a > 16 else 0).getbbox()
    return (bb[3] - bb[1]) / im.height


nomes = ["darkness", "batuta", "nuscas", "piu", "mushi",
         "alex", "joao", "jonathan", "rafael", "gil", "pv"]
med = {}
for n in nomes:
    med[n] = st.median(fillh(BASE / f"gfx/{n}_f{k:02d}.png")
                       for k in (0, 1, 2, 6, 30, 31, 46))
    print(n, "fillH", round(med[n], 4),
          "desenhado", round(386.2 * med[n], 1), "px",
          round(med[n] / med["darkness"] * 100, 1), "%")
for n in nomes:
    chk(f"{n} +-1,5% do Darkness em pe",
        abs(med[n] / med["darkness"] - 1) < 0.015)
chk("sombra guarda fillH 1,000",
    fillh(BASE / "gfx/sombra_f132.png") == 1.0)
chk("sombra desenha a 0,964",
    "desenharSombraSpriteInt(frame,cx,pes,altura*0.964f,"
    in codigo)

# intro/menu escala uniforme, sem placa/canto
intro = codigo[codigo.index("static void desenharIntroTopo"):]
intro = intro[:intro.index("static void desenharSplashTopo")]
chk("intro sem A TURMA NO SHOW",
    "A TURMA NO SHOW" not in intro
    and "ALEX x MUSHI" not in intro
    and "curtindo o metal" not in intro)
chk("intro sem texto no canto",
    "toque ou botão pula" not in intro)
chk("intro final lua/logo/galera/start mantido",
    "pracaNoiteM(camY)" in intro and "logoM(" in intro
    and '"TODA A GALERA!"' in intro
    and '"TOQUE OU APERTE START"' in intro)
chk("intro todos a 218",
    intro.count(",218,") == 3 and ",242," not in intro
    and ",196," not in intro)
menu = codigo[codigo.index("static void desenharMenuTopo"):]
menu = menu[:menu.index("static void desenharSelecaoTopo")
            if "desenharSelecaoTopo" in menu else 4000]
chk("menu todos a 330 mesmo pes",
    menu.count(",540,330,") == 3)

# clips: zero repeat consecutivo, holds
code_nc = re.sub(r"/\*.*?\*/", "", codigo, flags=re.S)
arrays = re.findall(
    r"static const ClipQuadro (\w+)\[(\d+)\]=\{(.*?)\};",
    code_nc, re.S)
chk("274 clips", len(arrays) == 274)
repeats, holds = 0, []
for nome, n, corpo in arrays:
    qs = re.findall(r"CQ\((\w+),(\d+),", corpo)
    chk(f"{nome} n confere", len(qs) == int(n))
    repeats += sum(1 for a, b in zip(qs, qs[1:])
                   if a[0] == b[0])
    holds += [(nome, q[0], int(q[1])) for q in qs
              if int(q[1]) >= 8]
chk("zero repeat consecutivo nos clips", repeats == 0)
chk("nenhum hold >=8t (congelado)", holds == [])


def entrada(fonte):
    m = re.search(r"CLIP_ENTRADA_Q\[\d+\]=\{(.*?)\};",
                  fonte, re.S)
    return re.findall(
        r"CQ\((\w+),(\d+),(-?\d+),(-?\d+),(\d+),(\d+),"
        r"(-?\d+),(\d+),(-?\d+),(-?\d+),(-?\d+),(-?\d+),",
        m.group(1))


novo, velho = entrada(codigo), entrada(bak)
chk("entrada 30 quadros 75t maxhold 3",
    len(novo) == 30
    and sum(int(q[1]) for q in novo) == 75
    and max(int(q[1]) for q in novo) == 3)
hb = lambda qs: [q[8:12] for q in qs
                 for _ in range(int(q[1]))]
chk("entrada hurtbox tick a tick igual", hb(novo) == hb(velho))
chk("entrada na tabela 30",
    '{"entrada",CLIP_ENTRADA_Q,30,0},' in codigo)

# cabelo: sem risco roxo vivo no topo dos morphs
for nome in ("darkness_f19.png", "darkness_f39.png",
             "darkness_f66.png", "darkness_f67.png",
             "darkness_f68.png", "darkness_f71.png",
             "darkness_f181.png", "darkness_f183.png",
             "darkness_f184.png"):
    im = Image.open(BASE / "gfx" / nome).convert("RGBA")
    px = im.load()
    risco = sum(
        1 for y in range(int(im.height * 0.38))
        for x in range(im.width)
        if px[x, y][3] > 160 and px[x, y][2] > 150
        and px[x, y][0] > 80 and px[x, y][1] < 90)
    chk(f"{nome} sem risco roxo ({risco}px)", risco <= 8)

with zipfile.ZipFile(BASE / "gfx.zip") as z:
    chk("gfx.zip 1343 integro",
        len(z.namelist()) == 1343 and z.testzip() is None)
    chk("gfx.zip com cabelo corrigido",
        z.read("gfx/darkness_f71.png")
        == (BASE / "gfx/darkness_f71.png").read_bytes())

r = subprocess.run(["sh", "tools/check_syntax.sh"], cwd=BASE,
                   capture_output=True, text=True)
chk("sintaxe stubs", r.returncode == 0)

print(f"{total - len(falhas)}/{total} ok; "
      f"FALHAS: {falhas or 'nenhuma'}")
sys.exit(1 if falhas else 0)
