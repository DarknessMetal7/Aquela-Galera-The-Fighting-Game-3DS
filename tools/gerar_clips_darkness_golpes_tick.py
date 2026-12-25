#!/usr/bin/env python3
"""Gera as tabelas VISUAIS tick a tick 0.89.0 dos
golpes do Darkness (soco/chute/Treva/teleporte/
Passo Sombrio/super/SDM sequencia) a partir de
ancoras de transformacao sobre os frames aprovados.
A hurtbox de cada tick copia a do clip BASE no dec
equivalente (CLIP_SOCO/CHUTE/ESPECIAL via
golpeFronteiras + ciclo do super), igual as garras
da 0.88.0: caixa real le a base, hitbox da tabela
visual e zero. Imprime as tabelas CQ(...) pra
colar em source/main.c; nao edita nada sozinho.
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
    return [tuple(int(v) for v in q[8:12]) for q in linhas]


HURT = {"soco": ler_base("CLIP_SOCO_Q", 9),
        "chute": ler_base("CLIP_CHUTE_Q", 11),
        "especial": ler_base("CLIP_ESPECIAL_Q", 11)}


def fronteiras(st, ac, total, n, rec_sub):
    """Replica golpeFronteiras() do main.c."""
    b = [0] * (n + 1)
    rec_ini = n - rec_sub
    ini_rec = st + ac
    rec = max(total - ini_rec, 1)
    if st >= 4:
        b[1] = max(st // 4, 1)
        b[2] = st // 2
        if b[2] <= b[1]:
            b[2] = b[1] + 1
        b[3] = 3 * st // 4
        if b[3] <= b[2]:
            b[3] = b[2] + 1
        if b[3] > st - 1:
            b[3] = st - 1
        if b[2] > b[3] - 1:
            b[2] = b[3] - 1
        if b[1] > b[2] - 1:
            b[1] = b[2] - 1
    elif st == 3:
        b[1], b[2], b[3] = 1, 2, 3
    elif st == 2:
        b[1] = b[2] = b[3] = 1
    b[4] = st
    if n == 9:
        b[5] = st + ac // 2 if ac > 1 else ini_rec
        b[6] = ini_rec
    elif ac >= 3:
        b[5] = st + ac // 3
        if b[5] <= st:
            b[5] = st + 1
        b[6] = st + 2 * ac // 3
        if b[6] <= b[5]:
            b[6] = b[5] + 1
        if b[6] > ini_rec - 1:
            b[6] = ini_rec - 1
        b[7] = ini_rec
    elif ac == 2:
        b[5], b[6], b[7] = st + 1, ini_rec, ini_rec
    else:
        b[5] = b[6] = b[7] = ini_rec
    if rec >= rec_sub:
        for k in range(1, rec_sub):
            b[rec_ini + k] = ini_rec + rec * k // rec_sub
            if b[rec_ini + k] <= b[rec_ini + k - 1]:
                b[rec_ini + k] = b[rec_ini + k - 1] + 1
            if b[rec_ini + k] > total - (rec_sub - k):
                b[rec_ini + k] = total - (rec_sub - k)
    else:
        for k in range(1, rec_sub):
            b[rec_ini + k] = total
    b[n] = total
    return b


def base_q(base, st, ac, total, dec, super_seq=False):
    if super_seq and 12 <= dec <= 12 + 36 + 2:
        return [5, 6, 7, 8, 9, 1, 2, 3, 4][(dec - 12) % 9]
    n = 9 if base == "soco" else 11
    rec_sub = 3 if base == "soco" else 4
    b = fronteiras(st, ac, total, n, rec_sub)
    for i in range(n):
        if dec < b[i + 1]:
            return i
    return n - 1


# ancora: (tick, frame, dx, dy, escX, escY, incl)
def montar(total, ancoras, smear_ticks, rec_ini):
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
        if t >= rec_ini and t < total - 3:
            # respiracao do assentamento: a recuperacao
            # longa nao congela a transformacao
            vals[3] += (0, 1, 0, -1)[(t - rec_ini) % 4]
            vals[1] += 1 if (t - rec_ini) % 3 == 1 else 0
        out.append([frame, 1] + vals +
                   [1 if t in smear_ticks else 0])
    for i in range(1, total):
        assert out[i][2:7] != out[i - 1][2:7], (i, out[i])
    return out


def tabela(nome, total, base, st, ac, ancoras, smear,
           super_seq=False):
    linhas = montar(total, ancoras, smear, st + ac)
    print(f"static const ClipQuadro {nome}[{total}]={{")
    for dec, q in enumerate(linhas):
        hurt = HURT[base][base_q(base, st, ac, total, dec,
                                 super_seq)]
        print(" CQ(%s,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,"
              "0,0,0,0)%s" % (q[0], q[1], q[2], q[3], q[4],
                              q[5], q[6], q[7], hurt[0],
                              hurt[1], hurt[2], hurt[3],
                              "," if dec < total - 1 else "};"))


ANT, MEIO, ESP2, ESP = ("FR_ESP_ANT", "FR_ESP_MEIO",
                        "FR_ESP2", "FR_ESP")
IDLE = "FR_IDLE_MEIO"
SUPER_INI = [(0, ANT, -2, 1, 99, 99, -6),
             (3, MEIO, -4, 2, 97, 98, -9),
             (6, ESP2, -6, 3, 95, 97, -12),
             (9, ESP2, -7, 3, 94, 97, -14),
             (11, ESP2, -8, 4, 92, 96, -16)]

if __name__ == "__main__":
    # soco/garra curta 4/3/8 = 15: rasgo curto desce
    tabela("CLIP_DARK_SOCO_TICK_Q", 15, "soco", 4, 3, [
        (0, "FR_SOCO_ANT", -2, 1, 99, 99, -5),
        (3, "FR_SOCO2", -7, 2, 96, 98, -12),
        (4, "FR_SOCO", 7, 1, 104, 99, 10),
        (5, "FR_SOCO", 9, 2, 106, 98, 13),
        (6, "FR_SOCO", 8, 3, 105, 98, 12),
        (7, "FR_SOCO_MEIO", 6, 2, 103, 99, 9),
        (10, "FR_SOCO_ANT", 3, 1, 101, 100, 3),
        (12, IDLE, 1, 1, 100, 100, 1),
        (13, IDLE, 1, 0, 100, 100, 1),
        (14, IDLE, 0, 0, 100, 100, 0)], {4, 5, 6, 7})
    # chute 7/4/13 = 24: gira e sobe, volta longa
    tabela("CLIP_DARK_CHUTE_TICK_Q", 24, "chute", 7, 4, [
        (0, "FR_CHUTE_ANT", -2, 1, 99, 99, -6),
        (3, "FR_CHUTE_MEIO", -5, 2, 97, 98, -10),
        (6, "FR_CHUTE2", -7, 3, 95, 97, -13),
        (7, "FR_CHUTE", 8, -1, 104, 101, 12),
        (8, "FR_CHUTE", 10, -3, 106, 103, 15),
        (9, "FR_CHUTE", 9, -4, 105, 104, 16),
        (10, "FR_CHUTE", 8, -3, 104, 103, 14),
        (11, "FR_CHUTE_MEIO", 6, -1, 102, 101, 9),
        (14, "FR_CHUTE_ANT", 4, 0, 101, 100, 5),
        (17, IDLE, 2, 0, 100, 100, 2),
        (20, IDLE, 2, 1, 100, 100, 2),
        (22, IDLE, 1, 0, 100, 100, 1),
        (23, IDLE, 0, 0, 100, 100, 0)], {7, 8, 9, 10, 11})
    # X Treva 10/3/16 = 29: junta as trevas e solta
    # a garra/chama alongada (nunca bola roxa)
    tabela("CLIP_TREVA_TICK_Q", 29, "especial", 10, 3, [
        (0, ANT, -2, 1, 99, 99, -6),
        (3, MEIO, -4, 2, 97, 98, -9),
        (6, ESP2, -6, 2, 95, 98, -12),
        (9, ESP2, -8, 3, 94, 97, -14),
        (10, ESP, 9, 0, 106, 99, 14),
        (11, ESP, 11, -1, 108, 99, 16),
        (12, ESP, 10, 0, 107, 98, 15),
        (13, ESP2, 7, 1, 103, 99, 9),
        (17, MEIO, 5, 1, 102, 99, 6),
        (21, ANT, 3, 1, 101, 100, 3),
        (25, IDLE, 2, 1, 100, 100, 2),
        (27, IDLE, 1, 0, 100, 100, 1),
        (28, IDLE, 0, 0, 100, 100, 0)], {10, 11, 12, 13})
    # Teleporte 6/1/10 = 17: dissolve pra tras e
    # reaparece no tick ativo (a posicao troca no
    # executarUnico, dec == startup, sem mexer aqui)
    tabela("CLIP_TELEPORTE_TICK_Q", 17, "especial", 6, 1, [
        (0, ANT, -2, 0, 99, 100, -5),
        (2, MEIO, -4, 1, 97, 99, -8),
        (5, ESP2, -7, 2, 93, 98, -12),
        (6, ESP, 8, -1, 105, 101, 12),
        (7, ESP2, 6, 0, 103, 100, 8),
        (10, MEIO, 4, 0, 101, 100, 5),
        (13, ANT, 3, 0, 100, 100, 3),
        (15, IDLE, 1, 0, 100, 100, 1),
        (16, IDLE, 0, 0, 100, 100, 0)], {6, 7})
    # Passo Sombrio (tras+X) 3/1/12 = 16: recuo
    # invulneravel, corpo inteiro pra tras
    tabela("CLIP_PASSO_TICK_Q", 16, "especial", 3, 1, [
        (0, ANT, -2, 1, 99, 99, -6),
        (2, ESP2, -6, 2, 96, 98, -11),
        (3, ESP, -9, 1, 102, 99, -14),
        (4, MEIO, -8, 1, 101, 99, -12),
        (7, ANT, -5, 1, 100, 100, -8),
        (10, ANT, -3, 0, 100, 100, -5),
        (13, IDLE, -1, 0, 100, 100, -2),
        (14, IDLE, 1, 0, 100, 100, 1),
        (15, IDLE, 0, 0, 100, 100, 0)], {3, 4})
    # Super/SDM unico 12/6/30 = 48: carga funda,
    # impacto final e recuperacao exausta de 30
    tabela("CLIP_SUPER_TICK_Q", 48, "especial", 12, 6,
           SUPER_INI + [
        (12, ESP, 12, -3, 110, 102, 18),
        (13, ESP, 11, -2, 108, 101, 16),
        (14, ESP2, 9, -1, 105, 100, 12),
        (15, ESP2, 8, 0, 104, 100, 10),
        (16, MEIO, 7, 1, 102, 99, 8),
        (17, MEIO, 6, 1, 102, 99, 7),
        (18, ESP2, 7, 2, 103, 99, 9),
        (24, ANT, 4, 2, 101, 100, 5),
        (30, ANT, 3, 1, 100, 100, 3),
        (36, IDLE, 2, 1, 100, 100, 2),
        (42, IDLE, 3, 0, 100, 100, 3),
        (45, IDLE, 1, 0, 100, 100, 2),
        (46, IDLE, 1, 0, 100, 100, 1),
        (47, IDLE, 0, 0, 100, 100, 0)],
           {12, 13, 14, 15, 16, 17, 18})
    # Super/SDM sequencia 12/42/30 = 84: 5 impactos
    # na grade 12/21/30/39/48, cada ciclo volta,
    # prepara e bate de novo; final maior + rec 30
    ancoras = list(SUPER_INI)
    smear = set()
    for h in range(5):
        t0 = 12 + 9 * h
        dx = [10, 11, 10, 11, 12][h]
        dy = [-1, 1, -2, 0, -3][h]
        esc = [107, 108, 107, 108, 110][h]
        inc = [15, 16, 15, 16, 18][h]
        ancoras += [
            (t0, ESP, dx, dy, esc, 100, inc),
            (t0 + 1, ESP2, dx - 2, dy + 1, esc - 3, 99,
             inc - 5),
            (t0 + 2, ESP2, dx - 4, dy + 2, esc - 5, 99,
             inc - 8)]
        smear |= {t0, t0 + 1}
        if h < 4:
            ancoras += [
                (t0 + 3, MEIO, 4, 1, 101, 99, 5),
                (t0 + 4, ANT, -3, 2, 97, 98, -7),
                (t0 + 5, MEIO, -4, 2, 96, 98, -9),
                (t0 + 6, ESP2, -6, 3, 94, 97, -12),
                (t0 + 7, ESP2, -7, 3, 94, 97, -13),
                (t0 + 8, ESP, 7, 0, 104, 99, 11)]
            smear.add(t0 + 8)
        else:
            ancoras += [
                (t0 + 3, MEIO, 6, 0, 102, 99, 8),
                (t0 + 4, ANT, 5, 1, 101, 100, 6),
                (t0 + 5, MEIO, 5, 1, 102, 99, 7)]
    ancoras += [
        (54, ESP2, 7, 2, 103, 99, 9),
        (60, ANT, 4, 2, 101, 100, 5),
        (66, ANT, 3, 1, 100, 100, 3),
        (72, IDLE, 2, 1, 100, 100, 2),
        (78, IDLE, 2, 0, 100, 100, 2),
        (81, IDLE, 1, 2, 100, 100, 2),
        (82, IDLE, 1, 0, 100, 100, 1),
        (83, IDLE, 0, 0, 100, 100, 0)]
    smear.add(54)
    tabela("CLIP_SUPER_SEQ_TICK_Q", 84, "especial", 12, 42,
           ancoras, smear, super_seq=True)
