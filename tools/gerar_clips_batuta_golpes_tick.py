#!/usr/bin/env python3
"""Gera as tabelas VISUAIS tick a tick 0.94.0 dos
golpes do Batuta (soco/chute/Punho Sismico/Prensa
Potente/Guarda Potente/Agarrao Potente/super ONDA
SISMICA GIGANTE + sequencia SDM) a partir de
ancoras de transformacao sobre os frames aprovados
que a base ja usa. A hurtbox de cada tick copia a
do clip BASE no dec equivalente (CLIP_SOCO/CHUTE/
ESPECIAL via golpeFronteiras + ciclo do super),
igual aos golpes do Darkness da 0.89.0: caixa real
le a base, hitbox da tabela visual e zero. Leitura
pesada de tank (fundo mais agachado, impacto mais
largo/baixo, volta longa assentando), sem pose
nova. Imprime as tabelas CQ(...) pra colar em
source/main.c; nao edita nada sozinho.
Recombinacao fina, nao desenho a mao KOF 2002."""
import importlib.util
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location(
    "gerador_darkness", BASE / "tools"
    / "gerar_clips_darkness_golpes_tick.py")
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)
HURT, fronteiras, base_q, montar = (
    G.HURT, G.fronteiras, G.base_q, G.montar)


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
# carga do super dele: mais funda que a do Darkness
SUPER_INI = [(0, ANT, -2, 1, 99, 99, -6),
             (3, MEIO, -5, 3, 96, 97, -10),
             (6, ESP2, -7, 4, 94, 96, -13),
             (9, ESP2, -8, 5, 92, 96, -15),
             (11, ESP2, -9, 5, 91, 95, -17)]

if __name__ == "__main__":
    # soco potente 6/4/12 = 22: fundo agachado,
    # socao baixo e largo, volta longa assentando
    tabela("CLIP_BATUTA_SOCO_TICK_Q", 22, "soco", 6, 4, [
        (0, "FR_SOCO_ANT", -2, 1, 99, 99, -5),
        (3, "FR_SOCO_MEIO", -5, 2, 97, 98, -9),
        (5, "FR_SOCO2", -8, 3, 95, 97, -13),
        (6, "FR_SOCO", 8, 2, 106, 98, 12),
        (7, "FR_SOCO", 10, 2, 108, 97, 14),
        (8, "FR_SOCO", 9, 3, 107, 97, 14),
        (9, "FR_SOCO", 8, 3, 106, 98, 13),
        (10, "FR_SOCO_MEIO", 6, 2, 104, 99, 9),
        (13, "FR_SOCO_ANT", 4, 2, 102, 99, 6),
        (16, "FR_SOCO_ANT", 3, 1, 101, 100, 4),
        (19, IDLE, 2, 0, 100, 100, 2),
        (20, IDLE, 1, 0, 100, 100, 1),
        (21, IDLE, 0, 0, 100, 100, 0)], {6, 7, 8, 9, 10})
    # chute potente 10/4/18 = 32: preparo longo
    # agachando, chute baixo pesado (nao sobe igual
    # ao do Darkness), recuperacao de 18 assentando
    tabela("CLIP_BATUTA_CHUTE_TICK_Q", 32, "chute", 10, 4, [
        (0, "FR_CHUTE_ANT", -2, 2, 99, 98, -6),
        (3, "FR_CHUTE_MEIO", -4, 3, 97, 97, -9),
        (6, "FR_CHUTE_MEIO", -6, 3, 96, 97, -11),
        (9, "FR_CHUTE2", -8, 4, 94, 96, -14),
        (10, "FR_CHUTE", 9, 1, 107, 97, 14),
        (11, "FR_CHUTE", 11, 1, 109, 96, 16),
        (12, "FR_CHUTE", 10, 2, 108, 97, 16),
        (13, "FR_CHUTE", 9, 2, 107, 97, 15),
        (14, "FR_CHUTE_MEIO", 6, 1, 104, 99, 10),
        (18, "FR_CHUTE_ANT", 4, 1, 102, 100, 5),
        (22, "FR_CHUTE_ANT", 3, 1, 101, 100, 4),
        (26, IDLE, 3, 1, 101, 100, 3),
        (28, IDLE, 2, 1, 100, 99, 2),
        (29, IDLE, 2, 0, 100, 100, 2),
        (30, IDLE, 1, 0, 100, 100, 1),
        (31, IDLE, 0, 0, 100, 100, 0)],
        {10, 11, 12, 13, 14})
    # Punho Sismico (X) 11/1/20 = 32: junta a onda
    # agachado fundo, solta no tick 11 (a onda sai
    # no dispararProjetil, sem mexer aqui) e volta
    # exausto em 20 ticks
    tabela("CLIP_BATUTA_PUNHO_TICK_Q", 32, "especial",
           11, 1, [
        (0, ANT, -2, 1, 99, 99, -6),
        (3, MEIO, -4, 2, 97, 98, -9),
        (6, ESP2, -6, 3, 95, 97, -12),
        (9, ESP2, -8, 4, 93, 96, -14),
        (10, ESP2, -9, 4, 93, 96, -15),
        (11, ESP, 11, 1, 109, 98, 17),
        (12, ESP2, 8, 2, 105, 99, 12),
        (15, ESP2, 6, 2, 103, 99, 8),
        (19, MEIO, 4, 1, 101, 100, 5),
        (23, ANT, 3, 1, 101, 100, 3),
        (27, IDLE, 2, 0, 100, 100, 2),
        (29, IDLE, 2, 0, 100, 100, 2),
        (30, IDLE, 1, 0, 100, 100, 1),
        (31, IDLE, 0, 0, 100, 100, 0)], {11, 12})
    # Prensa Potente (frente+X) 7/5/12 = 24: ombrada
    # com armadura -- fundo curto, corpo inteiro
    # avancando sustentado no ativo, volta firme
    tabela("CLIP_BATUTA_PRENSA_TICK_Q", 24, "especial",
           7, 5, [
        (0, ANT, -2, 1, 99, 99, -6),
        (3, MEIO, -5, 2, 97, 98, -10),
        (6, ESP2, -7, 3, 95, 97, -12),
        (7, ESP, 9, 2, 107, 97, 13),
        (8, ESP, 11, 2, 109, 96, 15),
        (9, ESP, 12, 3, 109, 96, 16),
        (10, ESP, 11, 3, 108, 97, 15),
        (11, ESP, 10, 3, 107, 97, 14),
        (12, ESP2, 7, 2, 104, 99, 10),
        (15, MEIO, 5, 1, 102, 100, 6),
        (18, ANT, 3, 1, 101, 100, 3),
        (20, IDLE, 2, 1, 100, 99, 2),
        (21, IDLE, 2, 0, 100, 100, 2),
        (22, IDLE, 1, 0, 100, 100, 1),
        (23, IDLE, 0, 0, 100, 100, 0)],
        {7, 8, 9, 10, 11, 12})
    # Guarda Potente (tras+X) 5/4/10 = 19: recua em
    # postura firme (pose TAUNT na base CLIP_ESPECIAL),
    # corpo pra tras segurando, volta assentando
    tabela("CLIP_BATUTA_GUARDA_TICK_Q", 19, "especial",
           5, 4, [
        (0, ANT, -2, 1, 99, 99, -6),
        (2, MEIO, -4, 1, 98, 99, -9),
        (4, ESP2, -6, 2, 96, 98, -12),
        (5, ESP, -9, 1, 102, 100, -14),
        (6, ESP, -10, 1, 103, 100, -15),
        (7, ESP, -9, 2, 102, 99, -14),
        (8, ESP, -8, 2, 101, 99, -13),
        (9, ESP2, -6, 1, 101, 100, -9),
        (12, MEIO, -4, 1, 100, 100, -5),
        (15, ANT, -2, 0, 100, 100, -2),
        (17, IDLE, 1, 0, 100, 100, 1),
        (18, IDLE, 0, 0, 100, 100, 0)], {5, 6, 7, 8, 9})
    # Agarrao Potente (cima+X) 7/5/14 = 26: fundo
    # agachado, agarra avancando e puxa na volta
    # (o avanco/lancamento reais nao mudam aqui)
    tabela("CLIP_BATUTA_AGARRAO_TICK_Q", 26, "especial",
           7, 5, [
        (0, ANT, -2, 1, 99, 99, -6),
        (3, MEIO, -5, 2, 97, 98, -10),
        (6, ESP2, -8, 3, 94, 96, -13),
        (7, ESP, 9, 2, 107, 97, 13),
        (8, ESP, 11, 2, 108, 97, 15),
        (9, ESP, 11, 3, 108, 96, 15),
        (10, ESP, 10, 3, 107, 97, 14),
        (11, ESP, 9, 3, 106, 97, 13),
        (12, ESP2, 6, 2, 103, 99, 8),
        (15, MEIO, 5, 1, 102, 100, 6),
        (18, ANT, 3, 1, 101, 100, 3),
        (22, IDLE, 2, 0, 100, 100, 2),
        (24, IDLE, 1, 0, 100, 100, 1),
        (25, IDLE, 0, 0, 100, 100, 0)],
        {7, 8, 9, 10, 11, 12})
    # Super/SDM unico ONDA SISMICA GIGANTE 12/6/30
    # = 48: carga funda, impacto final largo/baixo
    # e recuperacao exausta de 30
    tabela("CLIP_BATUTA_SUPER_TICK_Q", 48, "especial",
           12, 6, SUPER_INI + [
        (12, ESP, 13, 0, 112, 99, 19),
        (13, ESP, 12, 1, 110, 98, 17),
        (14, ESP2, 10, 1, 107, 99, 13),
        (15, ESP2, 9, 2, 105, 99, 11),
        (16, MEIO, 7, 2, 103, 99, 9),
        (17, MEIO, 7, 2, 103, 99, 8),
        (18, ESP2, 8, 3, 104, 98, 10),
        (24, ANT, 5, 2, 101, 100, 6),
        (30, ANT, 3, 1, 100, 100, 3),
        (36, IDLE, 2, 1, 100, 100, 2),
        (42, IDLE, 3, 0, 100, 100, 3),
        (45, IDLE, 1, 0, 100, 100, 2),
        (46, IDLE, 1, 0, 100, 100, 1),
        (47, IDLE, 0, 0, 100, 100, 0)],
           {12, 13, 14, 15, 16, 17, 18})
    # Super/SDM sequencia 12/42/30 = 84: 5 impactos
    # na grade 12/21/30/39/48 (15/15/20/20/30%),
    # cada ciclo volta, prepara e bate de novo;
    # final maior + recuperacao de 30
    ancoras = list(SUPER_INI)
    smear = set()
    for h in range(5):
        t0 = 12 + 9 * h
        dx = [11, 12, 11, 12, 13][h]
        dy = [1, 2, 0, 1, 0][h]
        esc = [109, 110, 109, 110, 112][h]
        inc = [16, 17, 16, 17, 19][h]
        ancoras += [
            (t0, ESP, dx, dy, esc, 98, inc),
            (t0 + 1, ESP2, dx - 2, dy + 1, esc - 3, 98,
             inc - 5),
            (t0 + 2, ESP2, dx - 4, dy + 2, esc - 5, 99,
             inc - 8)]
        smear |= {t0, t0 + 1}
        if h < 4:
            ancoras += [
                (t0 + 3, MEIO, 4, 2, 101, 99, 6),
                (t0 + 4, ANT, -4, 3, 96, 97, -8),
                (t0 + 5, MEIO, -5, 3, 95, 97, -10),
                (t0 + 6, ESP2, -7, 4, 93, 96, -13),
                (t0 + 7, ESP2, -7, 4, 93, 96, -14),
                (t0 + 8, ESP, 8, 1, 105, 98, 12)]
            smear.add(t0 + 8)
        else:
            ancoras += [
                (t0 + 3, MEIO, 7, 1, 103, 99, 9),
                (t0 + 4, ANT, 5, 2, 101, 100, 6),
                (t0 + 5, MEIO, 5, 2, 102, 99, 7)]
    ancoras += [
        (54, ESP2, 8, 3, 104, 98, 10),
        (60, ANT, 5, 2, 101, 100, 6),
        (66, ANT, 3, 1, 100, 100, 3),
        (72, IDLE, 2, 1, 100, 100, 2),
        (78, IDLE, 2, 0, 100, 100, 2),
        (81, IDLE, 1, 2, 100, 100, 2),
        (82, IDLE, 1, 0, 100, 100, 1),
        (83, IDLE, 0, 0, 100, 100, 0)]
    smear.add(54)
    tabela("CLIP_BATUTA_SUPER_SEQ_TICK_Q", 84,
           "especial", 12, 42, ancoras, smear,
           super_seq=True)
