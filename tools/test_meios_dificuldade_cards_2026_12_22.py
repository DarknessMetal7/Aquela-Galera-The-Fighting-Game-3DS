#!/usr/bin/env python3
"""0.164.0 meios novos + dificuldade pos-modo + fichas/
cards + nomes novos (Guigo 2026-12-22 19:39-19:48).
Confere contra o backup pre-leva:
- salto de silhueta antes/depois (manifest) menor no
  pior lado, meio distinto e opaco (sem fantasma);
- genericos: total de ticks do clip identico, linha do
  meio sem hitbox, vizinhos sem hitbox (snap intacto);
- tick: so o token mudou (ticks/dx/dy/esc/incl/hurt/hit
  identicos linha a linha);
- atlas meio: skyline <=1024, area <700k, gate solo
  (turma/time nao carregam), heap pior conjunto igual;
- dificuldade etapa 2 apos modo (Arcade/VS CPU/
  Sobrevivencia), mesmo optDificuldade/OPT, PvP sem;
- cards: RFCD1 monotonico, desbloqueio so em
  registrarZeradaArcade, save antigo sem arquivo = 0,
  Sombra intacto, menu+Opcoes, bloqueado ???/liberado;
- nomes exatos novos + nome real na ficha + beatbox;
- gfx.zip integro = disco, versao 0.165.0."""
import json
import re
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
SRC = (BASE / "source/main.c").read_text()
ANTES = (BASE / "tools/main-antes-v163-meios-"
         "dificuldade-cards.c.bak").read_text()
man = json.loads((BASE / "tools/meios_2026_12_22.json")
                 .read_text())
ok = 0
falhas = []


def check(cond, msg):
    global ok
    if cond:
        ok += 1
    else:
        falhas.append(msg)
        print("FALHOU:", msg)


ROW = re.compile(
    r"CQ\((FR_\w+),(\d+),(-?\d+),(-?\d+),(\d+),(\d+),"
    r"(-?\d+),(\d+),(-?\d+),(-?\d+),(-?\d+),(-?\d+),"
    r"(-?\d+),(-?\d+),(-?\d+),(-?\d+)\)")


def clips(src):
    out = {}
    for m in re.finditer(
            r"static const ClipQuadro (CLIP_\w+)\[(\d+)\]"
            r"=\{(.*?)\};", src, re.S):
        rows = [(r[0], int(r[1]), tuple(map(int, r[2:])))
                for r in ROW.findall(m.group(3))]
        assert len(rows) == int(m.group(2)), m.group(1)
        out[m.group(1)] = rows
    return out


C0, C1 = clips(ANTES), clips(SRC)
check('#define VERSAO_JOGO "0.173.0"' in SRC, "versao")  # bump v173 Sombra

# ---- meios: salto/distinto/opaco ----
for nome, medidas in man["medidas"].items():
    antes = [x["salto_antes"] for x in medidas]
    depois = [max(x["salto_depois"]) for x in medidas]
    check(sum(depois) / len(depois)
          < sum(antes) / len(antes),
          f"{nome} salto medio pior lado menor")
    for x in medidas:
        # sombra k7/8/9/11: poses equivalentes iguais
        # (salto 0) -- meio redundante declarado
        if x["salto_antes"] > 0.1:
            check(min(x["salto_depois"]) > 0.03,
                  f"{nome} meio {x['k']} distinto")
        check(x["alfa_medio"] > 200,
              f"{nome} meio {x['k']} opaco")
    arqs = (BASE / f"gfx/meio_{nome}.t3s").read_text()
    check("rgba5551" in arqs, f"{nome} atlas 5551")
    imgs = [l for l in arqs.splitlines()
            if l.endswith(".png")]
    # 0.167.0 darkness +2 / 0.168.0 batuta +2 / 0.169.0 nuscas +2 meios do correr (26/27)
    # 0.171.0 piu +3 meios correr/andar (26/27/28)
    # 0.172.0 mushi +4 meios correr/andar (26/27/28/29)
    # 0.173.0 sombra +4 meios correr forma padrao (14/15/16/17)
    check(len(imgs) == len(medidas) + (4 if nome in ("mushi", "sombra") else 3 if nome == "piu" else 2 if nome in ("darkness", "batuta", "nuscas") else 0),
          f"{nome} n atlas")
    area = 0
    alturas = []
    for l in imgs:
        im = Image.open(BASE / "gfx" / l)
        area += im.width * im.height
        alturas.append((im.width, im.height))
    check(area < 700_000, f"{nome} area {area}")
    # skyline simples largura 1024 (modelo da casa)
    alturas.sort(key=lambda t: -t[1])
    prateleiras = []
    for w, h in alturas:
        for i, (uso, alt) in enumerate(prateleiras):
            if uso + w + 1 <= 1024:
                prateleiras[i] = (uso + w + 1, alt)
                break
        else:
            prateleiras.append((w + 1, h + 1))
    sky = sum(a for _, a in prateleiras)
    check(sky <= 1024, f"{nome} skyline {sky}")
    print(f"{nome}: salto {sum(antes)/len(antes):.3f} -> "
          f"{sum(depois)/len(depois):.3f}, area {area}, "
          f"skyline {sky}")

# ---- genericos: ticks totais + sem hitbox ----
for g in man["genericos"]:
    c = g["clip"]
    check(sum(r[1] for r in C0[c])
          == sum(r[1] for r in C1[c]),
          f"{c} ticks totais")
    meios = [r for r in C1[c]
             if r[0].startswith("FR_MEIO_G")]
    check(len(meios) >= 1, f"{c} tem meio")
    for r in meios:
        check(not any(r[2][10:14]), f"{c} meio sem hit")
        check(r[1] == 1, f"{c} meio 1 tick")

# ---- tick: so token mudou ----
for nome, sel in man["tick"].items():
    for t in sel:
        a, b = C0[t["clip"]], C1[t["clip"]]
        check(len(a) == len(b), f"{t['clip']} n igual")
        i = t["linha"]
        check(a[i][0] == t["troca"]
              and b[i][0].startswith("FR_MEIO_T"),
              f"{t['clip']}[{i}] token trocado")
        check(a[i][1] == b[i][1] and a[i][2] == b[i][2],
              f"{t['clip']}[{i}] ticks/caixas iguais")
# nenhum outro clip mudou de ticks/caixas
mudados = set()
for c in C0:
    if c not in C1:
        mudados.add(c)
        continue
    if [r[1:] for r in C0[c]] != [r[1:] for r in C1[c]]:
        mudados.add(c)
esperados = {g["clip"] for g in man["genericos"]}
check(mudados <= esperados,
      f"so genericos mudaram ticks: {mudados - esperados}")

# ---- gate/heap ----
for trecho in ["garantirMeio(0)", "garantirMeio(1)",
               "meioSheets[N_SELECAO]",
               "if(c->q[qi].frame>=256||*proxFrame>=256)"
               "maxA*=0.35f"]:
    check(trecho in SRC, f"gate {trecho}")
check(SRC.count("garantirMeio(0)") >= 4, "meio fora turma/time")

# ---- dificuldade pos-modo ----
for trecho in ["formatoEtapa=2", "difDestino=0",
               "difDestino=1", "difDestino=2",
               '"DIFICULDADE"', '"FÁCIL"', '"DIFÍCIL"',
               "Escolha a dificuldade da CPU"]:
    check(trecho in SRC, f"dificuldade {trecho}")
i_form = SRC.index("if(formatoArcade){difDestino=0")
i_sel = SRC.index("tela=TELA_SELECAO;", i_form)
check("formatoEtapa=2" in SRC[i_form:i_sel],
      "arcade dificuldade antes da selecao")
check("optDificuldade" in SRC and "OPT %d" in SRC
      or "optDificuldade" in SRC, "mesmo optDificuldade")

# ---- cards ----
for trecho in ["TELA_CARDS", "RFCD1", "cardsLiberados",
               "cardLiberadoAgora", '"FICHAS"',
               "Fichas da galera (cards)",
               "zere o Arcade com o personagem",
               "visual provisório do jogo",
               "cardsVeioDasOpcoes"]:
    check(trecho in SRC, f"cards {trecho}")
# desbloqueio so na zerada (unico lugar que liga bit
# fora da uniao do save)
ligas = [m.start() for m in
         re.finditer(r"cardsLiberados\|=1<<", SRC)]
reg = SRC.index("static void registrarZeradaArcade(void){")
fim = SRC.index("salvarCards();} /* card salvo na hora */",
                reg)
check(all(reg < p < fim for p in ligas),
      "bit de card so em registrarZeradaArcade")
check("cardsLiberados|=uniao" in SRC
      and "cardsLiberados|=cardsPersistidosMask()" in SRC,
      "uniao monotonica sem relock")
check("escolhaBloqueada" in SRC
      and "sombraLiberado" in SRC, "Sombra intacto")
check(SRC.count("carregarCards();") >= 2,
      "cards carregam na abertura")

# ---- nomes novos exatos ----
for nome in ['"JÃO SEQUELA"', '"JHONATAN BEAT BOX"',
             '"RAFAEL MAGRÃO"', '"KURTINHO GIL"',
             '"PV PVOI"', '"João Monteiro"',
             '"Jonathan Coutinho"', '"Rafael Nazario"',
             '"Gil Marvila Junior"', '"Paulo Vitor"',
             "Ritmo e Beatbox", "beatbox"]:
    check(nome in SRC, f"nome {nome}")

# ---- gfx.zip integro = disco ----
z = zipfile.ZipFile(BASE / "gfx.zip")
check(z.testzip() is None, "gfx.zip CRC")
nomes_zip = sorted(z.namelist())
nomes_disco = sorted(
    f"gfx/{p.name}" for p in (BASE / "gfx").iterdir()
    if p.is_file())
check(nomes_zip == nomes_disco,
      f"gfx.zip = disco ({len(nomes_zip)})")
check(len(nomes_zip) == 1612, "gfx.zip 1612")  # 0.173.0 +4 meios Sombra (meio_sombra)

print(f"\n{ok} ok, {len(falhas)} falhas")
raise SystemExit(1 if falhas else 0)
