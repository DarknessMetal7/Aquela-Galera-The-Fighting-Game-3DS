#!/usr/bin/env python3
# Expressoes faciais SUTIS conforme a acao (revisao pedida
# pelo Guigo: a versao anterior ficou exagerada, com
# rabiscos -- sobrancelha diagonal flutuando, barra grossa
# na boca, boca vermelha gigante com faixa branca de
# dentes). Nada de sorriso permanente: sorriso SO em
# taunt/vitoria, que nao sao tocados.
#
# Principio profissional nesta escala (rosto ~25px):
# - NENHUMA sobrancelha desenhada por cima (a original do
#   sprite ja expressa; o risco diagonal era o rabisco).
# - Serio/tensao/KO: linha de boca de 1px, curta (5-7px),
#   marrom suave misturado na pele, pontas afinadas.
# - Esforco/dor: abertura pequena e fosca (6-7 x 3-5px),
#   sem faixa branca de dentes, sem contorno grosso.
# - Sem risco no olho apanhando.
# Frames gfx/{alex,batuta,mushi,piu}_f00..f45.png;
# Darkness/Nuscas ja sao serios em todas as poses.
#
# Mapa frame->pose (main.c FR_* + clips):
#   f00-02 idle, f03-06 andar, f07-10 correr, f11-13 pular,
#   f14 soco-ant, f15 soco, f16 chute-ant, f17 chute,
#   f18 esp-ant, f19 especial, f20-21 hit, f22 block,
#   f23 agachar, f24 cair, f25 chao, f26 levantar, f27 taunt,
#   f28 vitoria, f29 retrato, f30-31 idle2/3, f32-33 andar2/3,
#   f34-35 correr2/3, f36 pular2, f37 soco2, f38 chute2,
#   f39 especial2, f40 hit3, f41 block2, f42 agachar2,
#   f43 cair2, f44 taunt2, f45 vitoria2.
#
# Tecnica (idempotente, nao destroi likeness):
# 1. Marcas da versao exagerada tem cores exatas proprias;
#    sao achadas como componentes isolados, apagadas por
#    difusao dos pixels vizinhos (pele/barba, sem mancha
#    nem faixa) e a boca e redesenhada sutil no mesmo
#    centro. Sobrancelha/risco de olho antigos so apagam.
# 2. Sorriso restante onde a deteccao antiga falhou
#    (Mushi f05/f26/f31/f32): ancora manual conferida em
#    zoom; apaga dentes/interior e desenha serio sutil.
# 3. Sprite original com dentes (sem marca antiga):
#    deteccao conservadora do bloco de dentes, mesmo
#    apagamento por difusao e mesmo desenho sutil.
# Rodar de novo e no-op pratico (sem cores antigas, sem
# dentes). Depois: repacotar gfx.zip (297 arquivos:
# gfx/ + icon/banner/banner.wav/RSF), sem tocar banner,
# icone nem logo.
from pathlib import Path
from collections import deque
from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
GFX = RAIZ / "gfx"
LUTADORES = ["alex", "batuta", "mushi", "piu"]

EXPR = {}
for f in [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 23, 26,
          29, 30, 31, 32, 33, 34, 35, 36, 42]:
    EXPR[f] = "serio"
for f in [14, 15, 16, 17, 18, 19, 37, 38, 39]:
    EXPR[f] = "esforco"
for f in [20, 21, 40]:
    EXPR[f] = "dor"
for f in [22, 41]:
    EXPR[f] = "tensao"
for f in [24, 25, 43]:
    EXPR[f] = "ko"
for f in [27, 28, 44, 45]:
    EXPR[f] = "sorriso"  # taunt/vitoria: nao tocar

# Boca ja certa na arte original (coberta, barba/bigode
# fechado ou grito/dor desenhados): nao tocar.
JA_CERTO = {("batuta", 19), ("batuta", 24), ("batuta", 25),
            ("batuta", 41), ("batuta", 43), ("mushi", 24),
            ("mushi", 25), ("mushi", 43), ("piu", 43)}
# Sorriso com dentes que a deteccao antiga nao achou
# (caixa dos dentes conferida em zoom):
SORRISO_RESTANTE = {
    ("mushi", 5): (54, 30, 58, 32),
    ("mushi", 26): (104, 24, 108, 28),
    ("mushi", 31): (94, 33, 98, 35),
    ("mushi", 32): (66, 30, 70, 33),
}

# Cores exatas da versao exagerada (assinatura p/ apagar):
CORES_ANTIGAS = {(74, 38, 22): "L",    # linha grossa
                 (96, 28, 26): "B",    # boca vermelha
                 (40, 24, 16): "S",    # sobrancelha/olho
                 (245, 240, 230): "D"}  # faixa de dentes

LINHA = (92, 48, 32)       # marrom suave da boca fechada
ABERTA = (104, 44, 38)     # interior fosco, sem vermelho vivo
ABERTA_TOPO = (80, 32, 28)


def componentes_marcas(im):
    """Componentes das marcas antigas (8-conectividade)."""
    px = im.load()
    vistos, saida = set(), []
    for y in range(im.height):
        for x in range(im.width):
            if (x, y) in vistos or px[x, y][:3] not in CORES_ANTIGAS \
                    or px[x, y][3] < 200:
                continue
            fila = deque([(x, y)])
            vistos.add((x, y))
            pts = []
            while fila:
                cx, cy = fila.popleft()
                pts.append((cx, cy, CORES_ANTIGAS[px[cx, cy][:3]]))
                for dx in (-1, 0, 1):
                    for dy in (-1, 0, 1):
                        n = (cx + dx, cy + dy)
                        if 0 <= n[0] < im.width and 0 <= n[1] < im.height \
                                and n not in vistos \
                                and px[n][:3] in CORES_ANTIGAS \
                                and px[n][3] >= 200:
                            vistos.add(n)
                            fila.append(n)
            if len(pts) >= 3:
                xs = [p[0] for p in pts]
                ys = [p[1] for p in pts]
                saida.append({"pts": [(p[0], p[1]) for p in pts],
                              "tipos": {p[2] for p in pts},
                              "caixa": (min(xs), min(ys),
                                        max(xs), max(ys))})
    return saida


def _eh_pele(r, g, b):
    return r >= 125 and r - b >= 40 and r - g >= 12 \
        and min(r, g, b) < 215


def _eh_barba(r, g, b):
    return 35 < r < 125 and r >= g >= b and r - b < 75


def apagar_por_difusao(im, apagar, barba=False):
    """Preenche os pixels apagados com media ponderada so
    dos tons certos ao redor (pele, ou barba no Batuta):
    gradiente suave, sem puxar contorno/olho/cabelo (que
    virava mancha) e sem faixa de coluna."""
    px = im.load()
    apagar = {(x, y) for x, y in apagar
              if 0 <= x < im.width and 0 <= y < im.height
              and px[x, y][3] >= 200}
    if not apagar:
        return
    xs = [p[0] for p in apagar]
    ys = [p[1] for p in apagar]
    teste = _eh_barba if barba else _eh_pele
    fontes = []
    for y in range(min(ys) - 7, max(ys) + 8):
        for x in range(min(xs) - 7, max(xs) + 8):
            if (x, y) in apagar or not (0 <= x < im.width
                                         and 0 <= y < im.height):
                continue
            r, g, b, a = px[x, y]
            if a >= 200 and teste(r, g, b):
                fontes.append((x, y, (r, g, b)))
    if not fontes and barba:  # sem barba ao redor: pele
        apagar_por_difusao(im, apagar, barba=False)
        return
    if not fontes:
        return
    for x, y in apagar:
        perto = sorted(fontes,
                       key=lambda f: (f[0] - x) ** 2
                       + (f[1] - y) ** 2)[:14]
        pesos = [1.0 / (1 + (f[0] - x) ** 2 + (f[1] - y) ** 2)
                 for f in perto]
        total = sum(pesos)
        px[x, y] = tuple(int(sum(f[2][i] * w
                                 for f, w in zip(perto, pesos))
                             / total) for i in range(3)) + (255,)


def misturar(im, x, y, cor, alfa):
    if not (0 <= x < im.width and 0 <= y < im.height):
        return
    px = im.load()
    r, g, b, a = px[x, y]
    if a < 200:
        return
    px[x, y] = (int(r + (cor[0] - r) * alfa),
                int(g + (cor[1] - g) * alfa),
                int(b + (cor[2] - b) * alfa), 255)


def boca_sutil(im, quem, expr, caixa):
    """Redesenha so a boca, pequena e suave, no centro da
    caixa antiga. Sem sobrancelha, sem dentes, sem risco."""
    x0, y0, x1, y1 = caixa
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    largura = x1 - x0 + 1
    if expr in ("serio", "tensao", "ko"):
        if y1 - y0 > x1 - x0:  # cabeca de lado (cair/chao)
            for i, dy in enumerate(range(-2, 3)):
                misturar(im, cx, cy + dy, LINHA,
                         0.40 if i in (0, 4) else 0.62)
            return
        comp = max(6, min(8, largura - 3))
        if expr == "tensao":
            comp = max(6, min(7, largura - 4))
        if expr == "ko":
            comp = 6
        ini = cx - comp // 2
        for i in range(comp):
            alfa = 0.45 if i in (0, comp - 1) else 0.82
            if expr == "ko":
                alfa *= 0.80
            misturar(im, ini + i, cy, LINHA, alfa)
        if expr == "tensao":  # sombra leve do labio inferior
            for i in range(comp - 2):
                misturar(im, ini + 1 + i, cy + 2, LINHA, 0.20)
        return
    # esforco/dor: abertura pequena e fosca (bem menor que
    # a antiga, sem faixa de dentes); centro 1px acima do
    # centro da mancha antiga, que descia demais
    cy -= 1
    if quem == "mushi":
        larg, alt = 7, (4 if expr == "esforco" else 5)
    elif quem == "batuta":
        larg, alt = 7, 5
    else:
        larg, alt = 8, (5 if expr == "esforco" else 6)
    for dy in range(alt):
        # elipse manual: fileiras das pontas mais estreitas
        recuo = 1 if dy in (0, alt - 1) else 0
        cor = ABERTA_TOPO if dy == 0 else ABERTA
        alfa = 0.65 if dy == alt - 1 else 0.94
        for dx in range(recuo, larg - recuo):
            misturar(im, cx - larg // 2 + dx, cy - alt // 2 + dy,
                     cor, alfa)


def componentes_claros(im, limiar=120):
    """Blocos claros de baixa saturacao (dentes)."""
    px = im.load()
    vistos, saida = set(), []

    def ok(x, y):
        r, g, b, a = px[x, y]
        return a >= 200 and min(r, g, b) >= limiar \
            and max(r, g, b) - min(r, g, b) <= 75

    for y in range(im.height):
        for x in range(im.width):
            if (x, y) in vistos or not ok(x, y):
                continue
            fila = deque([(x, y)])
            vistos.add((x, y))
            pts = []
            while fila:
                cx, cy = fila.popleft()
                pts.append((cx, cy))
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    n = (cx + dx, cy + dy)
                    if 0 <= n[0] < im.width and 0 <= n[1] < im.height \
                            and n not in vistos and ok(*n):
                        vistos.add(n)
                        fila.append(n)
            xs = [p[0] for p in pts]
            ys = [p[1] for p in pts]
            saida.append((len(pts), min(xs), min(ys),
                          max(xs), max(ys)))
    return saida


def apagar_dentes(im, caixa, quem=""):
    """Apaga dentes/interior e a linha do sorriso ao redor
    da caixa, preenchendo com pele suave. Devolve quantos
    pixels de dente achou (0 = ja sem sorriso)."""
    px = im.load()
    x0, y0, x1, y1 = caixa
    apagar, dentes = [], 0
    for y in range(y0 - 1, y1 + 3):
        for x in range(x0 - 2, x1 + 4):
            if not (0 <= x < im.width and 0 <= y < im.height):
                continue
            r, g, b, a = px[x, y]
            if a < 200:
                continue
            dente = min(r, g, b) >= 100 \
                and max(r, g, b) - min(r, g, b) <= 85
            interior = r > 35 and g < 80 and b < 70 and r > g + 18
            linha_sorriso = r < 115 and r - b < 65 and y >= y0
            if dente:
                dentes += 1
            if dente or interior or linha_sorriso:
                apagar.append((x, y))
    if dentes:
        apagar_por_difusao(im, apagar, barba=(quem == "batuta"))
    return dentes


def edita(im, quem, frame):
    expr = EXPR[frame]
    if expr == "sorriso":
        return im, "sorriso mantido (taunt/vitoria)"
    im = im.copy()
    marcas = componentes_marcas(im)
    boca = [m for m in marcas if m["tipos"] & {"L", "B"}]
    riscos = [m for m in marcas if not m["tipos"] & {"L", "B"}]
    if marcas:
        nota = []
        if riscos:
            apagar_por_difusao(
                im, [p for m in riscos for p in m["pts"]])
            nota.append(f"{len(riscos)} risco(s) apagado(s)")
        if boca:
            alvo = max(boca, key=lambda m: len(m["pts"]))
            # apagar SO os pixels da marca antiga (expandir
            # comia o contorno do rosto e virava retangulo
            # chapado); Mushi esforco: tambem os dentes
            # cerrados dentro da caixa
            apagar = list(alvo["pts"])
            if quem == "mushi" and expr == "esforco":
                x0, y0, x1, y1 = alvo["caixa"]
                px = im.load()
                apagar += [(x, y) for y in range(y0, y1 + 1)
                           for x in range(x0, x1 + 1)
                           if min(px[x, y][:3]) >= 100
                           and max(px[x, y][:3])
                           - min(px[x, y][:3]) <= 85]
            apagar_por_difusao(im, apagar,
                               barba=(quem == "batuta"))
            boca_sutil(im, quem, expr, alvo["caixa"])
            nota.append(f"{expr} sutil em {alvo['caixa']}")
        else:
            if (quem, frame) == ("piu", 43):
                # olho fechado do KO: linha fina e suave
                x0, y0, x1, y1 = riscos[0]["caixa"]
                cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
                for i in range(-2, 3):
                    misturar(im, cx + i, cy, LINHA,
                             0.35 if abs(i) == 2 else 0.55)
                nota.append("olho fechado sutil (ko)")
        return im, "; ".join(nota)
    if (quem, frame) in SORRISO_RESTANTE:
        caixa = SORRISO_RESTANTE[(quem, frame)]
        if apagar_dentes(im, caixa, quem):
            boca_sutil(im, quem, expr, caixa)
            return im, f"sorriso restante -> {expr} sutil {caixa}"
        return im, "sem dentes (ja corrigido)"
    if (quem, frame) in JA_CERTO:
        return im, "arte original ja certa, nao tocar"
    # sprite original: deteccao conservadora dos dentes
    # (bloco claro cercado de pele; estampa/efeito claro
    # cercado de escuro nao conta -- falso positivo real)
    lo, hi = (40, 85) if frame in (36, 42) else (24, 48)
    px = im.load()

    def cercado_de_pele(c):
        _, x0, y0, x1, y1 = c
        pele = 0
        for y in range(y0 - 2, y1 + 3):
            for x in range(x0 - 2, x1 + 3):
                if x0 <= x <= x1 and y0 <= y <= y1:
                    continue
                if 0 <= x < im.width and 0 <= y < im.height:
                    r, g, b, a = px[x, y]
                    if a >= 200 and _eh_pele(r, g, b):
                        pele += 1
        return pele >= 20  # dente de verdade: ~36; brilho de mao: 14

    cs = [c for c in componentes_claros(im)
          if c[0] >= 10 and lo <= c[2] <= hi
          and 6 <= c[3] - c[1] <= 16 and c[4] - c[2] <= 6
          and cercado_de_pele(c)]
    if not cs:
        return im, "sem dentes visiveis (rosto coberto/ja certo)"
    caixa = max(cs, key=lambda c: (c[0], c[2]))[1:]
    apagar_dentes(im, caixa, quem)
    boca_sutil(im, quem, expr, caixa)
    return im, f"{expr} sutil (original) {caixa}"


def main():
    for quem in LUTADORES:
        for frame in range(46):
            caminho = GFX / f"{quem}_f{frame:02d}.png"
            original = Image.open(caminho).convert("RGBA")
            novo, nota = edita(original, quem, frame)
            if novo.tobytes() != original.tobytes():
                novo.save(caminho)
            print(f"{quem} f{frame:02d} {EXPR[frame]:8s} {nota}")


if __name__ == "__main__":
    main()
