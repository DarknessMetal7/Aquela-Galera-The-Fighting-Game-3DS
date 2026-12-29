#!/usr/bin/env python3
"""ORCAMENTO DE TEXTURA (0.143.0, Mushi 6/6 E):
mede de verdade
todos os atlas .t3s -- limite inferior potencia
de 2 E estimativa empacotada (maxrects em bins
1024x1024, encolhendo cada bin pra potencia de
2). Antes: LB 27,1MB mas empacotado ~36,6MB,
acima do heap linear de 32MB do libctru (atlas
do fim da fila podiam falhar e cair no fallback
sem crash). Agora fundos dividido: logo sozinho
RGBA8888 intocado (0,5MB) + cenarios RGBA5551
(mesmos PNGs, erro de cor <=4/255): LB 25,6MB,
empacotado ~32,1MB. Na 0.143.0 o atlas mushi3
(+1MB) estouraria o empacotado (~33,1MB), entao
cenarios 640x360 -> 448x252 liberou empacotado
3,0 -> 1,0MB: LB 25,6MB, empacotado ~31,1MB.
Nao substitui o tex3ds do
CI nem teste no 3DS real (empacotamento exato
so la)."""
import re
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
BPP = {"rgba8888": 4, "rgba5551": 2}
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


def atlas(t3s):
    linhas = (BASE / "gfx" / t3s).read_text().splitlines()
    fmt = re.search(r"-f (\w+)", linhas[0]).group(1)
    rects = []
    for nome in linhas[1:]:
        nome = nome.strip()
        if nome.endswith(".png"):
            with Image.open(BASE / "gfx" / nome) as im:
                rects.append((im.width, im.height))
    return fmt, rects


def limite_inferior(rects, fmt):
    area = sum(w * h for w, h in rects)
    melhor = min(w * h for w in (64, 128, 256, 512, 1024)
                 for h in (64, 128, 256, 512, 1024)
                 if w * h >= area)
    return melhor * BPP[fmt] / 1048576


def maxrects_cabe(rects, W, H, chave):
    livres = [(0, 0, W, H)]
    for w, h in sorted(rects, key=chave):
        melhor = None
        for x, y, fw, fh in livres:
            if w <= fw and h <= fh:
                nota = (min(fw - w, fh - h),
                        max(fw - w, fh - h))
                if melhor is None or nota < melhor[0]:
                    melhor = (nota, x, y)
        if melhor is None:
            return False
        _, x, y = melhor
        novos = []
        for fx, fy, fw, fh in livres:
            if (x >= fx + fw or x + w <= fx
                    or y >= fy + fh or y + h <= fy):
                novos.append((fx, fy, fw, fh))
                continue
            if x > fx:
                novos.append((fx, fy, x - fx, fh))
            if x + w < fx + fw:
                novos.append((x + w, fy,
                              fx + fw - (x + w), fh))
            if y > fy:
                novos.append((fx, fy, fw, y - fy))
            if y + h < fy + fh:
                novos.append((fx, y + h, fw,
                              fy + fh - (y + h)))
        livres = [r for i, r in enumerate(novos)
                  if r[2] > 0 and r[3] > 0 and not any(
                      i != j and r[0] >= s[0]
                      and r[1] >= s[1]
                      and r[0] + r[2] <= s[0] + s[2]
                      and r[1] + r[3] <= s[1] + s[3]
                      for j, s in enumerate(novos))]
    return True


CHAVES = [lambda r: -r[1], lambda r: -r[0] * r[1],
          lambda r: -max(r), lambda r: -(r[0] + r[1])]


def melhor_atlas(rects):
    tamanhos = sorted(
        [(w, h) for w in (64, 128, 256, 512, 1024)
         for h in (64, 128, 256, 512, 1024)],
        key=lambda s: (s[0] * s[1], max(s)))
    for W, H in tamanhos:
        if (all(w <= W and h <= H for w, h in rects)
                and any(maxrects_cabe(rects, W, H, k)
                        for k in CHAVES)):
            return (W, H)
    return None


def empacotado(rects, fmt):
    bins, atual = [], []
    for r in sorted(rects, key=lambda r: -r[1]):
        if atual and not any(
                maxrects_cabe(atual + [r], 1024, 1024, k)
                for k in CHAVES):
            bins.append(atual)
            atual = [r]
        else:
            atual.append(r)
    if atual:
        bins.append(atual)
    total = 0
    for b in bins:
        W, H = melhor_atlas(b) or (1024, 1024)
        total += W * H
    return total * BPP[fmt] / 1048576


lb_total = emp_total = 0.0
emp_por_atlas = {}
for t3s in sorted((BASE / "gfx").glob("*.t3s")):
    fmt, rects = atlas(t3s.name)
    lb = limite_inferior(rects, fmt)
    emp = empacotado(rects, fmt)
    emp_por_atlas[t3s.stem] = emp
    lb_total += lb
    emp_total += emp
    print(f"  {t3s.stem:12s} {fmt} LB {lb:.2f}MB "
          f"empacotado {emp:.2f}MB")
print(f"texturas TODAS: LB {lb_total:.1f}MB, "
      f"empacotado {emp_total:.1f}MB (0.158.0: atlas sob "
      f"demanda, nao ficam todas residentes)")
# 2026-12-22: residente por modo (atlas sob demanda).
# Solo/selecao carrega var_* (+darkness6); turma/menu/
# ending/time NAO carregam var/dark6 (equivalente).
base_mb = sum(emp_por_atlas[n] for n in
              ("fundos", "cenarios", "retratos"))  # 1,75
sombra_mb = emp_por_atlas["sombra"]
lut_base = {
    0: ["darkness", "darkness2", "darkness3", "darkness4",
        "darkness5"],
    1: ["batuta", "batuta2", "batuta3", "batuta5"],  # 2026-12-29
    2: ["nuscas", "nuscas2", "nuscas3", "nuscas4", "nuscas5"],
    3: ["piu", "piu2", "piu3", "piu4", "piu5"],
    4: ["mushi", "mushi2", "mushi3", "mushi4"],
    5: ["alex", "alex2", "alex3", "alex5"],
    7: ["joao"], 8: ["jonathan"], 9: ["rafael"],
    10: ["gil"], 11: ["pv"]}
var_mb = {0: "var_darkness", 1: "var_batuta", 2: "var_nuscas",
          3: "var_piu", 4: "var_mushi", 5: "var_alex"}
solo = {q: sum(emp_por_atlas[n] for n in v)
        + (emp_por_atlas[var_mb[q]] if q in var_mb else 0)
        + (emp_por_atlas["darkness6"] if q == 0 else 0)
        for q, v in lut_base.items()}
base_lut = {q: sum(emp_por_atlas[n] for n in v)
            for q, v in lut_base.items()}
antigos = [base_lut[q] for q in range(6)]
residente_luta = base_mb + sombra_mb + sum(
    sorted(solo.values(), reverse=True)[:2])
residente_selecao = residente_luta + max(solo.values())
residente_menu = base_mb + sum(base_lut[q] for q in (0, 1, 5))
residente_turma = base_mb + sum(antigos) + 1.0  # +campeao novo
residente_time = base_mb + sombra_mb + sum(antigos)
# pico de transicao: liberar antes de carregar (2026-12-22)
# => pico = maior conjunto, sem Sombra somada a turma
pico = max(residente_luta, residente_selecao, residente_menu,
           residente_turma, residente_time)
print(f"residente luta pior par ~{residente_luta:.2f}MB, "
      f"selecao+extra ~{residente_selecao:.2f}MB, "
      f"menu ~{residente_menu:.2f}MB, "
      f"ending turma+campeao ~{residente_turma:.2f}MB, "
      f"time ~{residente_time:.2f}MB, pico ~{pico:.2f}MB")
chk("inventario atlas empacotado <= 45MB (sob demanda, "
    "nunca tudo residente)", emp_total <= 45.0)
chk("residente luta (var/dark6) <= 19MB", residente_luta <= 19.0)
chk("residente selecao+extra <= 27MB", residente_selecao <= 27.0)
chk("residente ending turma <= 30MB", residente_turma <= 30.0)
chk("residente time <= 31MB", residente_time <= 31.0)
chk("pico transicao <= 31MB (liberar antes; era ~31,5)",
    pico <= 31.0)
_main_atlas = (BASE / "source/main.c").read_text()
_i_luta = _main_atlas.index("static void atlasLuta(void){")
_i_luta_fim = _main_atlas.index("static void atlasSelecao", _i_luta)
_trecho = _main_atlas[_i_luta:_i_luta_fim]
chk("atlasLuta libera antes de carregar Sombra",
    _trecho.index("garantirLutadores")
    < _trecho.index("garantirSombra(1)"))
chk("roleta sem carga de atlas por sorteio",
    "roleta>0&&ehEstilo(selJogador)&&" in _main_atlas)

fmt_fundos, rects_fundos = atlas("fundos.t3s")
fmt_cen, rects_cen = atlas("cenarios.t3s")
fmt_ret, _ = atlas("retratos.t3s")
chk("logo sozinho RGBA8888 intocado (512x199)",
    fmt_fundos == "rgba8888"
    and rects_fundos == [(512, 199)])
chk("cenarios RGBA5551 (3x 448x252, otimizados "
    "na 0.143.0)",
    fmt_cen == "rgba5551"
    and rects_cen == [(448, 252)] * 3)
chk("retratos HUD Opcao A seguem RGBA8888",
    fmt_ret == "rgba8888")

# erro de cor da quantizacao 5551 nos cenarios
for nome in ("cenario_bar.png", "cenario_terror.png",
             "cenario_treino.png"):
    with Image.open(BASE / "gfx" / nome) as im:
        rgb = im.convert("RGB")
        cores = rgb.getcolors(maxcolors=1000000)
        erro_max = 0.0
        for _, (r, g, b) in cores:
            for v in (r, g, b):
                q = round(v / 255 * 31) * 255 / 31
                erro_max = max(erro_max, abs(v - q))
    chk(f"{nome}: <=64 cores, erro 5551 <=5/255",
        len(cores) <= 64 and erro_max <= 5)

with zipfile.ZipFile(BASE / "gfx.zip") as z:
    nomes = z.namelist()
    chk("gfx.zip 1343 integro, .t3s do zip = disco",
        len(nomes) == 1343 and z.testzip() is None
        and all(z.read(n) == (BASE / n).read_bytes()
                for n in nomes if n.endswith(".t3s")))
main = (BASE / "source/main.c").read_text()
chk("carga/filtro/free do atlas de cenarios",
    "cenarios=C2D_SpriteSheetLoadFromMem"
    "(cenarios_t3x,cenarios_t3x_size);" in main
    and "#define ATLAS_CENARIOS_N 3" in main
    and "#define ATLAS_FUNDOS_N 1" in main
    and "if(cenarios)C2D_SpriteSheetFree(cenarios);"
    in main)
chk("SystemMode 64MB mantido",
    "64MB" in (BASE / "RealFighters3DS.rsf").read_text())

print("test_orcamento_textura:",
      "OK" if not falhas else f"FALHAS {falhas}")
raise SystemExit(1 if falhas else 0)
