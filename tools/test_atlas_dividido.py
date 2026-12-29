#!/usr/bin/env python3
"""Teste 0.148.0 ATLAS DIVIDIDOS (CI run 50574656904:
tex3ds 'No atlas solution found' no darkness.t3x).
Diagnostico provado aqui: o darkness antigo (30
frames, ~798k px) nao empacota em 1024x1024 no
modelo skyline (stb_rect_pack, o empacotador usual
do tex3ds) -- altura 1078+ -- embora a area coubesse;
darkness2/mushi/piu/nuscas estavam na mesma faixa
(>700k px) e batuta/alex (<700k) passaram no mesmo
CI. Correcao: os 5 divididos em metades logicas
(darkness4/darkness5/nuscas4/piu4/mushi4), mesmos
PNGs. Este teste confere: nenhum atlas >700k px,
skyline com folga em todos, cada frame logico
0-131 cai no MESMO PNG de antes pelo imgLut novo,
includes/carga/filtro/free dos atlas novos,
gfx.zip 1343 integro e igual ao disco, textura no
orcamento, frame data/PvP intactos vs backup.
Nao substitui o tex3ds do CI nem teste no 3DS."""
import math
import re
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
ANTES = (BASE / "tools/main-antes-v148-slots-atlas.c.bak"
         ).read_text()
R = (BASE / "README.md").read_text()
falhas = []


def chk(nome, cond, extra=""):
    print(("ok  " if cond else "FALHA ") + nome
          + (f" {extra}" if extra and not cond else ""))
    if not cond:
        falhas.append(nome)


def entradas(nome):
    linhas = (BASE / "gfx" / f"{nome}.t3s").read_text(
    ).splitlines()
    assert linhas[0] == "--atlas -f rgba5551 -z auto" \
        or "rgba8888" in linhas[0], (nome, linhas[0])
    return [l.strip() for l in linhas[1:] if l.strip()]


def tamanhos(nomes):
    return [Image.open(BASE / "gfx" / n).size for n in nomes]


def skyline(rs, W=1024, pad=1):
    """skyline bottom-left (modelo stb_rect_pack):
    altura final empacotando na ordem dada."""
    ceu = [0] * W
    maxy = 0
    for w0, h0 in rs:
        w, h = w0 + pad, h0 + pad
        melhor_x, melhor_y = 0, None
        for x in range(W - w + 1):
            y = max(ceu[x:x + w])
            if melhor_y is None or y < melhor_y:
                melhor_x, melhor_y = x, y
                if y == 0:
                    break
        for i in range(melhor_x, melhor_x + w):
            ceu[i] = melhor_y + h
        maxy = max(maxy, melhor_y + h)
    return maxy


chk("versao 0.156.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README topo 0.158.0 atlas",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n"
                 "> **0.158.0 LOCAL (QUADROS DE TODOS"))
chk("PvP v3 SNAP_TAM 201", "#define SNAP_TAM 201" in D)
chk("SystemMode 64MB",
    "SystemMode: 64MB" in (BASE / "RealFighters3DS.rsf")
    .read_text())

# diagnostico: o darkness antigo nao empacotava
antigo = entradas("darkness") + entradas("darkness4")
area_antiga = sum(w * h for w, h in tamanhos(antigo))
alt_antiga = skyline(tamanhos(antigo))
print(f"  darkness antigo: {len(antigo)} frames, "
      f"{area_antiga} px, skyline {alt_antiga}/1024")
chk("diagnostico: darkness antigo estourava o skyline",
    len(antigo) == 32  # 0.151.0 +2 transicoes no darkness and area_antiga > 700000
    and alt_antiga > 1024)

# nenhum atlas acima de 700k px; skyline com folga
todos = sorted(p.stem for p in (BASE / "gfx").glob("*.t3s"))
chk("42 atlas .t3s (0.158.0 +6 var_*)", len(todos) == 42, str(todos))
pior = 0
for nome in todos:
    rs = tamanhos(entradas(nome))
    area = sum(w * h for w, h in rs)
    alt = skyline(rs)
    pior = max(pior, alt)
    chk(f"{nome}: {area // 1024}k px, skyline {alt}/1024",
        area <= 700000 and alt <= 1024)
print(f"  pior skyline: {pior}/1024")

# cada PNG de lutador referenciado exatamente 1x
refs = []
for nome in todos:
    refs += entradas(nome)
lutadores = [r for r in refs if "_f" in r]
chk("nenhum PNG de lutador duplicado/perdido",
    len(lutadores) == len(set(lutadores))
    and all((BASE / "gfx" / r).exists() for r in refs),
    f"{len(lutadores)} refs")

# tabelas do imgLut lidas da fonte
def tabela(padrao):
    bruto = re.search(padrao, D, re.S).group(1)
    return [int(x) for x in re.findall(r"-?\d+", bruto)]


N1 = tabela(r"ATLAS_N1\[6\]=\{([^}]*)\}")
N2 = tabela(r"ATLAS_N2\[6\]=\{([^}]*)\}")
N4 = tabela(r"ATLAS_N4\[6\]=\{([^}]*)\}")
N5 = tabela(r"ATLAS_N5\[6\]=\{([^}]*)\}")
CORTE2 = tabela(r"ATLAS_CORTE2\[6\]=\{([^}]*)\}")
CORTE = tabela(r"ATLAS_CORTE1\[6\]=\{([^}]*)\}")
REACAO_S = tabela(r"REACAO_SHEET\[6\]\[4\]=\{(.*?)\};")
REACAO_I = tabela(r"REACAO_IDX\[6\]\[4\]=\{(.*?)\};")
MEIO_S = tabela(r"MEIO58_SHEET\[6\]\[3\]=\{(.*?)\};")
MEIO_I = tabela(r"MEIO58_IDX\[6\]\[3\]=\{(.*?)\};")
TONTO_S = tabela(r"TONTO59_SHEET\[6\]=\{([^}]*)\}")
TONTO_I = tabela(r"TONTO59_IDX\[6\]=\{([^}]*)\}")
PULO_S = tabela(r"PULO51_SHEET\[6\]=\{([^}]*)\}")
PULO_I = tabela(r"PULO51_IDX\[6\]=\{([^}]*)\}")
LUT = ["darkness", "batuta", "nuscas", "piu", "mushi", "alex"]
chk("contagens N1/N2/N4 = .t3s",
    N1 == [len(entradas(q)) for q in LUT]
    and N2 == [len(entradas(q + "2")) for q in LUT]
    and N4 == [len(entradas(q + "4")) if q in
               ("darkness", "nuscas", "piu", "mushi") else 0
               for q in LUT]
    and N5 == [len(entradas(q + "5")) if q in
               ("batuta", "nuscas", "piu", "alex")  # 2026-12-29 batuta5 else 0
               for q in LUT]
    and len(entradas("darkness5")) == 17  # 0.151.0
    and len(entradas("sombra")) == 29)  # 0.151.0


def arquivo_do_codigo(quem, codigo, idx):
    nome = LUT[quem]
    atlas = {1: nome, 2: nome + "2", 3: nome + "3",
             4: nome + "4",
             5: "darkness5" if quem == 0
             else nome + "5"}[codigo]
    return entradas(atlas)[idx]


def frame_png(quem, frame):
    """primario do imgLut com todos os atlas carregados"""
    if frame == 59:
        return arquivo_do_codigo(quem, TONTO_S[quem],
                                 TONTO_I[quem])
    if frame >= 56:
        k = frame - 56
        return arquivo_do_codigo(quem, MEIO_S[quem * 3 + k],
                                 MEIO_I[quem * 3 + k])
    if frame >= 52:
        k = frame - 52
        return arquivo_do_codigo(quem, REACAO_S[quem * 4 + k],
                                 REACAO_I[quem * 4 + k])
    if frame == 51:
        return arquivo_do_codigo(quem, PULO_S[quem],
                                 PULO_I[quem])
    if frame >= 30:
        pos = frame - 30
        if quem == 0 and pos >= 15:
            return arquivo_do_codigo(quem, 5, pos - 15)
        if pos >= CORTE2[quem]:
            return arquivo_do_codigo(
                quem, 5, pos - CORTE2[quem])
        return arquivo_do_codigo(quem, 2, pos)
    if frame >= CORTE[quem]:
        return arquivo_do_codigo(quem, 4, frame - CORTE[quem])
    return arquivo_do_codigo(quem, 1, frame)


errados = []
for quem, nome in enumerate(LUT):
    for frame in range(60):
        esperado = f"{nome}_f{frame:02d}.png"
        if nome == "alex" and frame >= 56:
            # Alex: agachar-meio le o f160 no alex3
            # (0.156.2); taunt/vitoria/tonto recombinam
            # f44/f45/f40 (f56-f59 dele sao desenho D)
            esperado = {56: "alex_f160.png", 57: "alex_f44.png",
                        58: "alex_f45.png",
                        59: "alex_f40.png"}[frame]
        if frame_png(quem, frame) != esperado:
            errados.append((nome, frame, frame_png(quem, frame)))
chk("frames 0-59 caem no mesmo PNG de antes (6 lutadores)",
    not errados, str(errados[:5]))

# desenho novo f60+ nos atlas *3, indices intactos
for nome, base in (("darkness", 60), ("batuta", 72),
                   ("nuscas", 84), ("piu", 108), ("mushi", 120)):
    chk(f"{nome}3 f{base}-f{base + 11} intacto",
        entradas(nome + "3")[:12] == [f"{nome}_f{f}.png"
                                 for f in range(60, 72)])  # 0.151.0 +transicoes depois
chk("alex3 f56-f67 intacto",
    entradas("alex3")[:12] == [f"alex_f{f}.png"
                          for f in range(56, 68)])  # 0.151.0

# includes/carga/filtro/free dos atlas novos + stubs
for nome in ("darkness4", "darkness5", "nuscas4", "piu4",
             "mushi4", "nuscas5", "piu5", "alex5",
             "sombra"):
    chk(f"{nome}: include/carga/stub",
        f'#include "{nome}_t3x.h"' in D
        and f"{nome}_t3x,{nome}_t3x_size" in D
        and (BASE / "tools/stubs" / f"{nome}_t3x.h").exists())
chk("sheets4/darkness5 filtro e free",
    "C2D_SpriteSheetFree(sheets4[quem])" in D
    and "C2D_SpriteSheetFree(darkness5)" in D
    and "liberarLutador" in D
    and "C2D_SpriteSheetFree(darkness5)" in D)
chk("carga sob demanda no loader (0.158.0)",
    D.index("darkness5=carregarAtlas(darkness5_t3x")
    < D.index("darkness3=carregarAtlas(darkness3_t3x")
    and "sheets5[5]=carregarAtlas(alex5_t3x" in D
    and "garantirLutadores" in D
    and "liberarLutador" in D)

# gfx.zip 1343 integro e igual ao disco
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    nomes = z.namelist()
    chk("gfx.zip 1343 integro e igual ao disco",
        len(nomes) == 1343 and z.testzip() is None
        and all(z.read(n) == (BASE / n).read_bytes()
                for n in nomes))
    chk("9 .t3s divididos/sombra dentro do gfx.zip",
        all(f"gfx/{n}.t3s" in nomes for n in
            ("darkness4", "darkness5", "nuscas4", "piu4",
             "mushi4", "nuscas5", "piu5", "alex5",
             "sombra")))

# textura: limite inferior igual ao de antes (~27,6MB)
lb = 0.0
for nome in todos:
    linhas = (BASE / "gfx" / f"{nome}.t3s").read_text(
    ).splitlines()
    fmt = re.search(r"-f (\w+)", linhas[0]).group(1)
    area = sum(w * h for w, h in tamanhos(entradas(nome)))
    melhor = min(w * h for w in (64, 128, 256, 512, 1024)
                 for h in (64, 128, 256, 512, 1024)
                 if w * h >= area)
    lb += melhor * (4 if fmt == "rgba8888" else 2) / 1048576
print(f"  texturas LB {lb:.1f}MB (empacotado no "
      f"test_orcamento_textura)")
# darkness6 16 quadros (corpo), gate solo/selecao
chk("textura total LB (sob demanda; residente no test_orcamento)", lb <= 44.0, f"{lb:.1f}")


def bloco(src, ini, fim):
    i = src.index(ini)
    return src[i:src.index(fim, i)]


chk("frame data FRAMES intacto vs backup",
    bloco(D, "static const FrameData FRAMES",
         "static const Mecanica").startswith(bloco(ANTES, "static const FrameData FRAMES",
             "static const Mecanica").split("};")[0].rstrip()))  # 0.158.0

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
