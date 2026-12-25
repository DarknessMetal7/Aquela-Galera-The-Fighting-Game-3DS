#!/usr/bin/env python3
"""Gera as tabelas VISUAIS tick a tick 0.110.0 dos
golpes do Piu (soco/chute/nota X/rima cima+X/
Pandeiro frente+X/Trompete tras+X/super BEAT
FINAL DA TURMA + sequencia SDM) a partir de
ancoras de transformacao sobre os frames aprovados
que a base ja usa. A hurtbox de cada tick copia a
do clip BASE no dec equivalente (CLIP_SOCO/CHUTE/
ESPECIAL via golpeFronteiras + ciclo do super),
igual aos golpes do Darkness (0.89.0), Batuta
(0.94.0), Nuscas (0.100.0) e Alex (0.105.0): caixa
real le a base, hitbox da tabela visual e zero.
Leitura saltitante/boba de rap (ritmo tipo Shingo,
sem copiar SNK): fundo agachando e amassando
(dy positivo, escY<100), ativo quicando pra cima
(dy negativo, escY>100 esticado, incl exagerado),
volta assentando na guarda com respiracao. Azul
detalhado aprovado, nao e roqueiro (nada de chama/
guitarra), nao musculoso (escX normal <=107),
proporcao magrinha do Darkness, uma skin.
Imprime as tabelas CQ(...) pra colar em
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
# carga do super dele: agacha no beat contando o
# tempo (sobe e desce curtinho), fundo amassado
SUPER_INI = [(0, ANT, -2, 1, 98, 98, -7),
             (3, MEIO, -4, 3, 96, 97, -11),
             (6, ESP2, -6, 1, 95, 99, -13),
             (9, ESP2, -7, 4, 94, 96, -15),
             (11, ESP2, -8, 4, 93, 96, -16)]

if __name__ == "__main__":
    # soco rapidinho 3/3/7 = 13: amassa, quica
    # socando pra cima, volta leve
    tabela("CLIP_PIU_SOCO_TICK_Q", 13, "soco", 3, 3, [
        (0, "FR_SOCO_ANT", -2, 1, 98, 98, -7),
        (2, "FR_SOCO2", -6, 3, 95, 97, -14),
        (3, "FR_SOCO", 8, -2, 105, 102, 15),
        (4, "FR_SOCO", 10, -3, 106, 103, 17),
        (5, "FR_SOCO", 9, -2, 105, 102, 15),
        (6, "FR_SOCO_MEIO", 6, 0, 102, 100, 8),
        (8, "FR_SOCO_ANT", 3, 1, 101, 99, 4),
        (10, IDLE, 2, 0, 100, 100, 2),
        (11, IDLE, 1, 0, 100, 100, 1),
        (12, IDLE, 0, 0, 100, 100, 0)], {3, 4, 5, 6})
    # chute 6/3/11 = 20: agacha fundo, perna sobe
    # quicando alto, desce assentando
    tabela("CLIP_PIU_CHUTE_TICK_Q", 20, "chute", 6, 3, [
        (0, "FR_CHUTE_ANT", -2, 1, 98, 98, -7),
        (3, "FR_CHUTE_MEIO", -4, 3, 96, 97, -11),
        (5, "FR_CHUTE2", -7, 4, 94, 96, -15),
        (6, "FR_CHUTE", 8, -3, 104, 102, 16),
        (7, "FR_CHUTE", 10, -4, 105, 103, 18),
        (8, "FR_CHUTE", 9, -3, 104, 102, 15),
        (9, "FR_CHUTE_MEIO", 6, -1, 102, 100, 8),
        (12, "FR_CHUTE_ANT", 4, 1, 101, 99, 5),
        (15, IDLE, 3, 1, 100, 100, 3),
        (17, IDLE, 2, 0, 101, 100, 2),
        (18, IDLE, 1, 0, 100, 101, 1),
        (19, IDLE, 0, 0, 100, 100, 0)],
        {6, 7, 8, 9})
    # Nota (X) 9/3/14 = 26: carrega rimando no
    # beat (sobe/desce), solta a nota quicando no
    # dec 9, volta assentando
    tabela("CLIP_PIU_NOTA_TICK_Q", 26, "especial",
           9, 3, [
        (0, ANT, -2, 1, 98, 98, -7),
        (3, MEIO, -4, 3, 96, 97, -11),
        (5, ESP2, -5, 1, 95, 99, -13),
        (8, ESP2, -7, 4, 93, 96, -16),
        (9, ESP, 9, -2, 105, 102, 16),
        (10, ESP, 11, -3, 106, 103, 18),
        (11, ESP, 10, -2, 105, 102, 15),
        (12, ESP2, 7, 0, 102, 100, 9),
        (15, MEIO, 4, 1, 101, 99, 5),
        (18, ANT, 3, 0, 100, 100, 3),
        (21, IDLE, 2, 0, 101, 100, 2),
        (23, IDLE, 2, 0, 100, 100, 2),
        (24, IDLE, 1, 0, 100, 101, 1),
        (25, IDLE, 0, 0, 100, 100, 0)],
        {9, 10, 11, 12})
    # Rima Atrapalhada (cima+X) 5/1/11 = 17:
    # prepara a rima, no dec 5 a pose vira TAUNT
    # (executarUnico) e ele comemora quicando
    tabela("CLIP_PIU_RIMA_TICK_Q", 17, "especial",
           5, 1, [
        (0, ANT, -2, 1, 98, 98, -7),
        (2, MEIO, -4, 3, 96, 97, -12),
        (4, ESP2, -6, 4, 94, 96, -15),
        (5, "FR_TAUNT", 2, -4, 99, 103, 6),
        (6, "FR_TAUNT2", 3, -5, 98, 104, 8),
        (7, "FR_TAUNT_MEIO", 2, -3, 99, 102, 5),
        (9, "FR_TAUNT", 1, 1, 100, 99, 3),
        (11, IDLE, 2, 0, 100, 100, 2),
        (13, IDLE, 1, 0, 101, 100, 1),
        (14, IDLE, 1, 0, 100, 101, 1),
        (15, IDLE, 1, 0, 100, 100, 1),
        (16, IDLE, 0, 0, 100, 100, 0)], {5, 6})
    # Pandeiro Atrapalhado (frente+X, 20) 3/5/9 =
    # 17: avanca quicando socando os 5 ativos (o
    # avanco real e do dirVel), freia assentando;
    # o tropeco (25%) cai depois do fim, sem
    # telegrafar no desenho
    tabela("CLIP_PIU_PANDEIRO_TICK_Q", 17, "soco",
           3, 5, [
        (0, "FR_SOCO_ANT", -2, 1, 98, 98, -7),
        (2, "FR_SOCO2", -6, 3, 95, 97, -14),
        (3, "FR_SOCO", 8, -2, 105, 102, 15),
        (4, "FR_SOCO", 10, -3, 106, 103, 17),
        (5, "FR_SOCO", 9, -1, 105, 101, 14),
        (6, "FR_SOCO", 10, -3, 106, 103, 16),
        (7, "FR_SOCO", 9, -2, 105, 102, 14),
        (8, "FR_SOCO_MEIO", 6, 0, 102, 100, 8),
        (11, "FR_SOCO_ANT", 3, 1, 101, 99, 4),
        (13, IDLE, 2, 0, 100, 100, 2),
        (14, IDLE, 2, 0, 101, 100, 2),
        (15, IDLE, 1, 0, 100, 101, 1),
        (16, IDLE, 0, 0, 100, 100, 0)],
        {3, 4, 5, 6, 7, 8})
    # Trompete Atrapalhado (tras+X, 20) 4/4/8 =
    # 16: amassa, recua soprando pra tras quicando
    # (dx negativo no ativo), volta assentando
    tabela("CLIP_PIU_TROMPETE_TICK_Q", 16,
           "especial", 4, 4, [
        (0, ANT, -2, 1, 98, 98, -7),
        (3, ESP2, -6, 4, 94, 96, -15),
        (4, ESP, -9, -2, 104, 102, -16),
        (5, ESP, -11, -3, 105, 103, -18),
        (6, ESP, -10, -2, 104, 102, -15),
        (7, ESP, -9, -1, 103, 101, -13),
        (8, ESP2, -6, 0, 101, 100, -8),
        (11, MEIO, -3, 1, 100, 99, -4),
        (13, IDLE, -2, 0, 100, 100, -2),
        (14, IDLE, -1, 0, 100, 101, -1),
        (15, IDLE, 0, 0, 100, 100, 0)],
        {4, 5, 6, 7, 8})
    # Super/SDM unico BEAT FINAL DA TURMA
    # 12/6/30 = 48: conta o beat amassado, solta
    # quicando alto e volta exausto assentando
    tabela("CLIP_PIU_SUPER_TICK_Q", 48, "especial",
           12, 6, SUPER_INI + [
        (12, ESP, 11, -3, 107, 103, 18),
        (13, ESP, 12, -4, 108, 104, 19),
        (14, ESP, 11, -3, 107, 103, 17),
        (15, ESP2, 9, -1, 104, 101, 12),
        (16, MEIO, 7, 1, 102, 99, 8),
        (17, MEIO, 7, 1, 102, 99, 7),
        (18, ESP2, 7, 2, 101, 98, 6),
        (24, ANT, 5, 1, 101, 100, 4),
        (30, ANT, 3, 1, 100, 100, 3),
        (36, IDLE, 2, 0, 101, 100, 2),
        (42, IDLE, 2, 0, 100, 100, 2),
        (44, IDLE, 2, 0, 101, 100, 2),
        (45, IDLE, 1, 0, 100, 101, 1),
        (46, IDLE, 1, 0, 100, 100, 1),
        (47, IDLE, 0, 0, 100, 100, 0)],
           {12, 13, 14, 15, 16, 17, 18})
    # Super/SDM sequencia 12/42/30 = 84: 5 beats
    # na grade 12/21/30/39/48, cada ciclo amassa
    # no ritmo e quica de novo (mesma grade)
    tabela("CLIP_PIU_SUPER_SEQ_TICK_Q", 84,
           "especial", 12, 42, SUPER_INI + [
        (12, ESP, 11, -3, 107, 103, 18),
        (13, ESP, 10, -2, 105, 102, 15),
        (14, ESP2, 7, 0, 102, 100, 9),
        (15, MEIO, 4, 2, 100, 98, 4),
        (16, ANT, 1, 3, 97, 97, -3),
        (17, ANT, -3, 3, 95, 97, -9),
        (18, ESP2, -5, 4, 94, 96, -13),
        (19, ESP2, -6, 4, 93, 96, -15),
        (20, ESP2, -7, 4, 93, 96, -16),
        (21, ESP, 11, -3, 107, 103, 18),
        (22, ESP, 10, -2, 105, 102, 15),
        (23, ESP2, 7, 0, 102, 100, 9),
        (24, MEIO, 4, 2, 100, 98, 4),
        (25, ANT, 1, 3, 97, 97, -3),
        (26, ANT, -3, 3, 95, 97, -9),
        (27, ESP2, -5, 4, 94, 96, -13),
        (28, ESP2, -6, 4, 93, 96, -15),
        (29, ESP2, -7, 4, 93, 96, -16),
        (30, ESP, 11, -3, 107, 103, 18),
        (31, ESP, 10, -2, 105, 102, 15),
        (32, ESP2, 7, 0, 102, 100, 9),
        (33, MEIO, 4, 2, 100, 98, 4),
        (34, ANT, 1, 3, 97, 97, -3),
        (35, ANT, -3, 3, 95, 97, -9),
        (36, ESP2, -5, 4, 94, 96, -13),
        (37, ESP2, -6, 4, 93, 96, -15),
        (38, ESP2, -7, 4, 93, 96, -16),
        (39, ESP, 11, -3, 107, 103, 18),
        (40, ESP, 10, -2, 105, 102, 15),
        (41, ESP2, 7, 0, 102, 100, 9),
        (42, MEIO, 4, 2, 100, 98, 4),
        (43, ANT, 1, 3, 97, 97, -3),
        (44, ANT, -3, 3, 95, 97, -9),
        (45, ESP2, -5, 4, 94, 96, -13),
        (46, ESP2, -6, 4, 93, 96, -15),
        (47, ESP2, -7, 4, 93, 96, -16),
        (48, ESP, 12, -4, 108, 104, 19),
        (49, ESP, 11, -3, 107, 103, 17),
        (50, ESP, 10, -2, 105, 102, 14),
        (51, ESP2, 8, 0, 103, 100, 10),
        (52, MEIO, 7, 1, 102, 99, 8),
        (53, MEIO, 7, 1, 102, 99, 7),
        (54, ESP2, 7, 2, 101, 98, 6),
        (60, ANT, 5, 1, 101, 100, 4),
        (66, ANT, 3, 1, 100, 100, 3),
        (72, IDLE, 2, 0, 101, 100, 2),
        (78, IDLE, 2, 0, 100, 100, 2),
        (80, IDLE, 2, 0, 101, 100, 2),
        (81, IDLE, 1, 0, 100, 101, 1),
        (82, IDLE, 1, 0, 100, 100, 1),
        (83, IDLE, 0, 0, 100, 100, 0)],
           {12, 13, 21, 22, 30, 31, 39, 40, 48, 49,
            50, 51, 52, 53, 54}, super_seq=True)
