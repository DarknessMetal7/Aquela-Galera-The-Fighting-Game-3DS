#!/usr/bin/env python3
"""Gera as tabelas VISUAIS tick a tick 0.90.0 da
ASSINATURA do Darkness (entrada do round 75t,
taunt 28t, vitoria 27t em ciclo) a partir de
ancoras de transformacao sobre os frames aprovados
que os clips genericos ja usavam (guarda/idle/
passagem/taunt/vitoria -- nenhuma pose nova, sem
inventar bracos cruzados sem aprovacao de arte).
A hurtbox de cada tick copia a do clip BASE no
mapeamento antigo equivalente (entrada: progresso
(75-faseTimer)/75; taunt: (28-tauntTimer)/28 sobre
tabela de 25t; vitoria: ciclo de 27t): caixa real
le a base, hitbox da tabela visual e zero.
Imprime as tabelas CQ(...) pra colar em
source/main.c; nao edita nada sozinho.
Recombinacao fina, nao desenho a mao KOF 2002."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()


def ler_base(nome, n):
    m = re.search(rf"{nome}\[{n}\]=\{{(.*?)\}};", D, re.S)
    linhas = re.findall(
        r"CQ\((\w+),(\d+),(-?\d+),(-?\d+),(\d+),(\d+),"
        r"(-?\d+),(\d+),(-?\d+),(-?\d+),(-?\d+),(-?\d+),"
        r"(-?\d+),(-?\d+),(-?\d+),(-?\d+)\)", m.group(1))
    assert len(linhas) == n, nome
    ticks = [int(q[1]) for q in linhas]
    hurt = [tuple(int(v) for v in q[8:12]) for q in linhas]
    return ticks, hurt


BASES = {"entrada": ler_base("CLIP_ENTRADA_Q", 13),
         "taunt": ler_base("CLIP_TAUNT_Q", 13),
         "vitoria": ler_base("CLIP_VITORIA_Q", 13)}


def base_q(base, dec):
    """Subquadro do clip generico no tick dec, pelo
    mapeamento antigo (progresso/ciclo)."""
    ticks, _ = BASES[base]
    total_tab = sum(ticks)
    if base == "entrada":
        pos = dec / 75.0 * total_tab
    elif base == "taunt":
        pos = dec / 28.0 * total_tab
    else:  # vitoria: ciclo de 27 ticks = tabela
        pos = dec % 27
    inicio = 0
    for i, tk in enumerate(ticks):
        if pos < inicio + tk:
            return i
        inicio += tk
    return len(ticks) - 1


# ancora: (tick, frame, dx, dy, escX, escY, incl)
def montar(total, ancoras):
    out = []
    for t in range(total):
        a = max([k for k in ancoras if k[0] <= t],
                key=lambda k: k[0])
        prox = [k for k in ancoras if k[0] > t]
        if not prox or a[0] == t:
            vals = list(a[2:])
            frame = a[1]
        else:
            b = min(prox, key=lambda k: k[0])
            f = (t - a[0]) / (b[0] - a[0])
            vals = [round(a[2 + i] + (b[2 + i] - a[2 + i]) * f)
                    for i in range(5)]
            frame = a[1]
        out.append([frame, 1] + vals + [0])  # smear 0
    # respiracao fina: onde a interpolacao lenta
    # repetiria a transformacao do tick anterior
    # (pico segurado da entrada, guarda pronta no
    # fim), escY respira +-1 -- o corpo nunca congela
    for i in range(1, total):
        if out[i][2:7] == out[i - 1][2:7]:
            out[i][5] += 1 if i % 2 else -1
    for i in range(1, total):
        assert out[i][2:7] != out[i - 1][2:7], (i, out[i])
    return out


def tabela(nome, total, base, ancoras):
    linhas = montar(total, ancoras)
    print(f"static const ClipQuadro {nome}[{total}]={{")
    for dec, q in enumerate(linhas):
        hurt = BASES[base][1][base_q(base, dec)]
        print(" CQ(%s,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,"
              "0,0,0,0)%s" % (q[0], q[1], q[2], q[3], q[4],
                              q[5], q[6], q[7], hurt[0],
                              hurt[1], hurt[2], hurt[3],
                              "," if dec < total - 1 else "};"))


G3, G1, G2 = "FR_GUARDA3", "FR_GUARDA1", "FR_GUARDA2"
IDLE, PASS = "FR_IDLE_MEIO", "FR_PASSAGEM"
TM, T1, T2 = "FR_TAUNT_MEIO", "FR_TAUNT", "FR_TAUNT2"
VM, V1, V2 = "FR_VITORIA_MEIO", "FR_VITORIA", "FR_VITORIA2"

if __name__ == "__main__":
    # ENTRADA 75t (ASSALTO -> LUTEM): guarda sobe pra
    # pose de assinatura, pico respirando nos 12t que
    # antes congelavam (q6 generico), desce e assenta
    # na guarda pronta antes do LUTEM
    tabela("CLIP_DARK_ENTRADA_TICK_Q", 75, "entrada", [
        (0, G3, 0, 0, 100, 100, 0),
        (4, IDLE, 1, -2, 99, 101, 2),
        (8, PASS, 1, -3, 99, 101, 3),
        (11, TM, 1, -4, 98, 102, 4),
        (16, T1, 2, -6, 98, 103, 5),
        (23, TM, 2, -8, 98, 104, 6),
        (28, T2, 2, -9, 97, 105, 7),
        (31, T2, 2, -10, 97, 106, 7),
        (34, T2, 3, -9, 97, 105, 8),
        (37, T2, 2, -10, 96, 106, 7),
        (40, T1, 2, -7, 98, 104, 6),
        (47, TM, 1, -5, 99, 103, 4),
        (52, PASS, 1, -3, 99, 101, 3),
        (57, G3, 1, -2, 100, 101, 2),
        (62, IDLE, 0, -1, 100, 100, 1),
        (67, G1, 0, 0, 100, 100, 0),
        (74, G1, 0, 0, 100, 100, 0)])
    # TAUNT 28t: provocacao sobe, pico dy-9, volta
    # assentando na guarda (cancelamento/energia do
    # taunt mecanico intactos, so desenho)
    tabela("CLIP_DARK_TAUNT_TICK_Q", 28, "taunt", [
        (0, T2, 0, 0, 100, 100, 2),
        (3, TM, 0, -2, 99, 101, 3),
        (5, PASS, 0, -3, 99, 101, 3),
        (8, T1, 1, -6, 98, 103, 5),
        (11, TM, 1, -8, 98, 104, 6),
        (14, T2, 2, -9, 97, 105, 7),
        (17, T1, 2, -7, 98, 104, 6),
        (19, TM, 1, -5, 99, 103, 5),
        (21, T2, 1, -4, 99, 102, 4),
        (23, "FR_IDLE2", 0, -3, 99, 101, 3),
        (25, G3, 0, -2, 100, 100, 2),
        (27, G1, 0, -1, 100, 100, 1)])
    # VITORIA 27t em ciclo: sobe mais alto (dy-12),
    # desce e emenda suave no inicio do ciclo
    tabela("CLIP_DARK_VITORIA_TICK_Q", 27, "vitoria", [
        (0, V2, 0, 0, 100, 100, 2),
        (3, VM, 0, -3, 99, 101, 3),
        (5, PASS, 0, -4, 99, 101, 3),
        (8, V1, 1, -8, 98, 103, 5),
        (10, VM, 1, -10, 98, 104, 6),
        (13, V2, 2, -12, 97, 105, 7),
        (16, V1, 2, -9, 98, 104, 6),
        (18, VM, 1, -7, 99, 103, 5),
        (20, V2, 1, -6, 99, 102, 4),
        (22, "FR_IDLE3", 0, -4, 99, 101, 3),
        (24, G3, 0, -3, 100, 101, 2),
        (26, G2, 0, -1, 100, 100, 1)])
