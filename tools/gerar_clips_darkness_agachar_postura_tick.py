#!/usr/bin/env python3
"""Gera as tabelas VISUAIS tick a tick 0.91.0 do
DARKNESS: AGACHAR<->EM PE por progresso real do
agachaBlend (22 tempos de transicao = 2 por degrau
da base, hurtbox IDENTICA a do degrau, + 8 tempos
de respiracao segurado agachado, que antes
congelava no q10 pra sempre), TROCA DE POSTURA
defendendo no blockstun (7 tempos em pe->baixo,
1 por tick da troca de 6 ticks; antes o clip
trocava de uma vez no blend>0,45 e baixo->em pe
so aparecia quando o blockstun acabava), e os
clips por progresso que ainda congelavam pose
dele: IDLE 44t em ciclo (antes 14 tempos de 3-5t),
MAX 20t (antes 12 tempos) e TONTO 36t em ciclo
(antes 12 tempos de 2-4t). So frames aprovados
que os clips genericos ja usavam, hurtbox copiada
da base no tick/degrau equivalente (caixa real le
a base), hitbox zero na tabela visual. Imprime as
tabelas CQ(...) pra colar em source/main.c; nao
edita nada sozinho. Recombinacao fina sobre poses
aprovadas, nao desenho a mao KOF 2002, sem arte
nova (bracos cruzados seguem pendentes)."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()

# limiares do blend por degrau da base (quadroBaseAtual)
LIM = [0, 0.06, 0.14, 0.24, 0.38, 0.52, 0.66, 0.80,
       0.88, 0.94, 0.975, 1.01]


def ler_base(nome, n):
    m = re.search(rf"{nome}\[{n}\]=\{{(.*?)\}};", D, re.S)
    linhas = re.findall(
        r"CQ\((\w+),(\d+),(-?\d+),(-?\d+),(\d+),(\d+),"
        r"(-?\d+),(\d+),(-?\d+),(-?\d+),(-?\d+),(-?\d+),"
        r"(-?\d+),(-?\d+),(-?\d+),(-?\d+)\)", m.group(1))
    assert len(linhas) == n, nome
    return [dict(frame=q[0], ticks=int(q[1]),
                 tr=tuple(int(v) for v in q[2:7]),
                 hurt=tuple(int(v) for v in q[8:12]))
            for q in linhas]


BASES = {
    "agachar": ler_base("CLIP_AGACHAR_Q", 11),
    "idle": ler_base("CLIP_IDLE_Q", 14),
    "max": ler_base("CLIP_MAX_Q", 12),
    "tonto": ler_base("CLIP_TONTO_Q", 12),
    "bloquear": ler_base("CLIP_BLOQUEAR_TICK_Q", 16),
    "bloq_agach": ler_base("CLIP_BLOQUEAR_AGACH_TICK_Q", 16),
}


def base_q_ciclo(base, dec):
    """Degrau generico no tick dec do ciclo/tabela."""
    inicio = 0
    for i, q in enumerate(BASES[base]):
        if dec < inicio + q["ticks"]:
            return i
        inicio += q["ticks"]
    return len(BASES[base]) - 1


def respirar(out, ciclo=False):
    """Onde a interpolacao repetiria a transformacao
    do tempo anterior, escY respira +-1: o corpo
    nunca congela dois tempos seguidos."""
    for i in range(1, len(out)):
        if out[i][2:7] == out[i - 1][2:7]:
            out[i][5] += 1 if i % 2 else -1
    if ciclo and out[0][2:7] == out[-1][2:7]:
        out[-1][5] += 1
    for i in range(1, len(out)):
        assert out[i][2:7] != out[i - 1][2:7], (i, out[i])
    if ciclo:
        assert out[0][2:7] != out[-1][2:7]


def imprimir(nome, linhas, hurts):
    print(f"static const ClipQuadro {nome}[{len(linhas)}]={{")
    for dec, q in enumerate(linhas):
        h = hurts[dec]
        print(" CQ(%s,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,"
              "0,0,0,0)%s" % (q[0], q[1], q[2], q[3], q[4],
                              q[5], q[6], q[7], h[0], h[1],
                              h[2], h[3],
                              "," if dec < len(linhas) - 1
                              else "};"))


def expandir(base, total, ciclo):
    """Expande o clip generico tick a tick: frame do
    degrau, transformacao interpolada rumo ao degrau
    seguinte dentro da duracao dele, hurtbox do
    degrau (identica a base no tick)."""
    qs = BASES[base]
    out, hurts = [], []
    for dec in range(total):
        i = base_q_ciclo(base, dec)
        inicio = sum(q["ticks"] for q in qs[:i])
        frac = (dec - inicio) / qs[i]["ticks"]
        if i + 1 < len(qs):
            prox = qs[i + 1]["tr"]
        elif ciclo:
            prox = qs[0]["tr"]
        else:  # MAX: assenta na guarda neutra
            prox = (0, 0, 100, 100, 0)
        tr = [round(qs[i]["tr"][k] +
                    (prox[k] - qs[i]["tr"][k]) * frac)
              for k in range(5)]
        out.append([qs[i]["frame"], 1] + tr + [0])
        hurts.append(qs[i]["hurt"])
    respirar(out, ciclo=ciclo)
    if base == "tonto":  # 0.151.0 transicoes
        for idx in (7, 30):
            assert out[idx][0] == "FR_HIT", (idx, out[idx][0])
            out[idx][0] = "FR_APANHAR_FUNDO"
    return out, hurts


# ancora do agachar por blend: (blend,dx,dy,escX,escY,incl)
ANC_AGACHAR = [
    (0.00, 0, 1, 101, 97, 2),
    (0.14, 0, 2, 102, 95, 3),
    (0.38, 1, 2, 104, 96, 4),
    (0.52, 1, 2, 104, 97, 5),
    (0.80, 2, 2, 103, 99, 5),
    (1.00, 2, 1, 102, 100, 4),
]


def tr_agachar(bl):
    a = max([k for k in ANC_AGACHAR if k[0] <= bl],
            key=lambda k: k[0])
    prox = [k for k in ANC_AGACHAR if k[0] > bl]
    if not prox:
        return list(a[1:])
    b = min(prox, key=lambda k: k[0])
    f = (bl - a[0]) / (b[0] - a[0])
    return [round(a[1 + i] + (b[1 + i] - a[1 + i]) * f)
            for i in range(5)]


def agachar():
    """22 tempos de transicao (2 por degrau da base,
    centro em 1/4 e 3/4 do degrau: hurtbox do
    degrau, identica pra qualquer blend) + 8 de
    respiracao segurado (hurtbox do q10)."""
    out, hurts = [], []
    for s in range(11):
        for metade in (0.25, 0.75):
            bl = LIM[s] + (LIM[s + 1] - LIM[s]) * metade
            if bl > 1:
                bl = 1
            out.append([BASES["agachar"][s]["frame"], 1]
                       + tr_agachar(bl) + [0])
            hurts.append(BASES["agachar"][s]["hurt"])
    # segurado agachado respirando: garra baixa sobe
    # e desce, tronco inclina 4->6->4, ciclo de 16t
    segurado = [
        ("FR_AGACHAR2", 2, 1, 102, 100, 4),
        ("FR_AGACHAR", 2, 2, 103, 99, 5),
        ("FR_AGACHAR_MEIO", 2, 2, 104, 98, 6),
        ("FR_AGACHAR2", 2, 1, 103, 99, 5),
        ("FR_AGACHAR2", 2, 1, 102, 100, 4),
        ("FR_AGACHAR", 2, 2, 103, 99, 5),
        ("FR_AGACHAR_MEIO", 2, 2, 104, 98, 6),
        ("FR_AGACHAR", 2, 1, 103, 99, 5),
    ]
    # q26 repete q22 de proposito (respiro volta ao
    # fundo) mas nao e consecutivo: ciclo fecha sem
    # congelar (q29 != q22)
    for frame, dx, dy, ex, ey, inc in segurado:
        out.append([frame, 1, dx, dy, ex, ey, inc, 0])
        hurts.append(BASES["agachar"][10]["hurt"])
    respirar(out)
    assert out[22][2:7] != out[29][2:7]
    # 0.151.0 transicoes (so o frame muda)
    assert out[1][0] == "FR_GUARDA3" and out[29][0] == "FR_AGACHAR"
    out[1][0] = "FR_AGACHAR_INICIO"
    out[29][0] = "FR_AGACHAR_RETORNO"
    return out, hurts


def troca_postura():
    """7 tempos da troca defendendo em pe -> baixo
    (1 por tick dos 6 ticks da troca; invertido e
    baixo -> em pe). Hurtbox anda do fundo em pe
    (-17,11,2,134) ao assentado baixo
    (-14,14,2,137), dentro dos extremos das duas
    bases, que sao identicas entre si no mesmo
    blockstun; a caixa real le a base."""
    tempos = [
        ("FR_BLOCK", -7, 2, 96, 98, -10),
        ("FR_BLOCK2", -6, 2, 98, 97, -8),
        ("FR_AGACHAR_INICIO", -5, 2, 100, 96, -5),  # 0.151.0
        ("FR_AGACHAR_MEIO", -5, 3, 101, 95, -5),
        ("FR_AGACHAR2", -6, 3, 103, 94, -8),
        ("FR_AGACHAR", -6, 3, 105, 94, -11),
        ("FR_AGACHAR2", -5, 2, 103, 96, -9),
    ]
    out = [[f, 1, dx, dy, ex, ey, inc, 0]
           for f, dx, dy, ex, ey, inc in tempos]
    ini = BASES["bloquear"][5]["hurt"]
    fim = BASES["bloq_agach"][15]["hurt"]
    hurts = [tuple(round(ini[k] + (fim[k] - ini[k]) * i / 6)
                   for k in range(4)) for i in range(7)]
    respirar(out)
    return out, hurts


if __name__ == "__main__":
    out, hurts = agachar()
    imprimir("CLIP_DARK_AGACHAR_TICK_Q", out, hurts)
    out, hurts = troca_postura()
    imprimir("CLIP_DARK_BLOQ_TROCA_TICK_Q", out, hurts)
    out, hurts = expandir("idle", 44, ciclo=True)
    imprimir("CLIP_DARK_IDLE_TICK_Q", out, hurts)
    out, hurts = expandir("max", 20, ciclo=False)
    imprimir("CLIP_DARK_MAX_TICK_Q", out, hurts)
    out, hurts = expandir("tonto", 36, ciclo=True)
    imprimir("CLIP_DARK_TONTO_TICK_Q", out, hurts)
