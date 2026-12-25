#!/usr/bin/env python3
"""Gera as tabelas VISUAIS tick a tick 0.100.0 dos
golpes do Nuscas (soco/chute/Giro Samambaia X/
Agarrao Giratorio cima+X/Chute Giratorio frente+X/
Recuo Giratorio tras+X/super GIRO SAMAMBAIA TOTAL
+ sequencia SDM) a partir de ancoras de
transformacao sobre os frames aprovados que a base
ja usa. A hurtbox de cada tick copia a do clip BASE
no dec equivalente (CLIP_SOCO/CHUTE/ESPECIAL via
golpeFronteiras + ciclo do super), igual aos golpes
do Darkness (0.89.0) e do Batuta (0.94.0): caixa
real le a base, hitbox da tabela visual e zero.
Leitura leve giratoria (ritmo tipo Ramon, sem copiar
SNK): fundo curto enrolando estreito (escX 92-96),
ativo girando com incl oscilando e corpo subindo
(dy negativo, escY>100), volta desenrolando ate a
guarda. Camiseta verde/oliva, sem casaco/touca, sem
computador/erro. Imprime as tabelas CQ(...) pra
colar em source/main.c; nao edita nada sozinho.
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
# carga do super dele: enrola estreito e leve,
# subindo um pouco (o oposto do fundo do Batuta)
SUPER_INI = [(0, ANT, -2, 0, 98, 100, -7),
             (3, MEIO, -4, -1, 96, 101, -11),
             (6, ESP2, -6, -1, 94, 102, -14),
             (9, ESP2, -7, -2, 93, 102, -16),
             (11, ESP2, -8, -2, 92, 103, -17)]

if __name__ == "__main__":
    # soco leve 4/3/8 = 15: fundo curto enrolando,
    # soco rapido subindo, volta desenrolando
    tabela("CLIP_NUSCAS_SOCO_TICK_Q", 15, "soco", 4, 3, [
        (0, "FR_SOCO_ANT", -2, 0, 98, 100, -6),
        (3, "FR_SOCO2", -6, -1, 95, 101, -12),
        (4, "FR_SOCO", 8, -1, 105, 101, 12),
        (5, "FR_SOCO", 10, -2, 107, 102, 14),
        (6, "FR_SOCO", 9, -1, 106, 101, 13),
        (7, "FR_SOCO_MEIO", 6, 0, 103, 100, 8),
        (10, "FR_SOCO_ANT", 3, 0, 101, 100, 4),
        (12, IDLE, 2, 0, 100, 100, 2),
        (13, IDLE, 1, 0, 100, 100, 1),
        (14, IDLE, 0, 0, 100, 100, 0)], {4, 5, 6, 7})
    # chute 7/4/12 = 23: sobe girando (dy-4 no
    # ativo, incl oscila), desce desenrolando
    tabela("CLIP_NUSCAS_CHUTE_TICK_Q", 23, "chute", 7, 4, [
        (0, "FR_CHUTE_ANT", -2, 0, 98, 100, -6),
        (3, "FR_CHUTE_MEIO", -4, -1, 96, 101, -10),
        (6, "FR_CHUTE2", -7, -1, 94, 102, -14),
        (7, "FR_CHUTE", 9, -3, 105, 103, 14),
        (8, "FR_CHUTE", 11, -4, 104, 104, 6),
        (9, "FR_CHUTE", 10, -4, 103, 104, -6),
        (10, "FR_CHUTE", 9, -3, 104, 103, 8),
        (11, "FR_CHUTE_MEIO", 6, -2, 102, 101, 9),
        (14, "FR_CHUTE_ANT", 4, -1, 101, 100, 5),
        (16, IDLE, 3, 0, 100, 100, 3),
        (19, IDLE, 2, 0, 101, 100, 2),
        (20, IDLE, 1, 0, 100, 101, 1),
        (21, IDLE, 1, 0, 100, 100, 1),
        (22, IDLE, 0, 0, 100, 100, 0)],
        {7, 8, 9, 10, 11})
    # Giro Samambaia (X) 8/8/12 = 28: enrola no
    # startup e gira os 8 ticks ativos avancando
    # (incl oscila +16 -> -16 -> +14, escX estreita
    # de lado), desenrola na volta
    tabela("CLIP_NUSCAS_GIRO_TICK_Q", 28, "especial",
           8, 8, [
        (0, ANT, -2, 0, 98, 100, -6),
        (3, MEIO, -4, -1, 96, 101, -10),
        (6, ESP2, -6, -1, 94, 102, -13),
        (7, ESP2, -7, -2, 93, 102, -15),
        (8, ESP, 9, -2, 104, 102, 16),
        (9, ESP, 11, -3, 100, 103, 6),
        (10, ESP, 12, -4, 96, 104, -8),
        (11, ESP, 12, -4, 95, 104, -16),
        (12, ESP, 12, -3, 97, 103, -6),
        (13, ESP, 11, -3, 101, 103, 6),
        (14, ESP, 11, -2, 104, 102, 14),
        (15, ESP, 10, -2, 104, 102, 10),
        (16, ESP2, 7, -1, 102, 101, 7),
        (19, MEIO, 5, 0, 101, 100, 5),
        (22, ANT, 3, 0, 100, 100, 3),
        (24, IDLE, 2, 0, 101, 100, 2),
        (25, IDLE, 1, 0, 100, 101, 1),
        (26, IDLE, 1, 0, 100, 100, 1),
        (27, IDLE, 0, 0, 100, 100, 0)],
        {8, 9, 10, 11, 12, 13, 14, 15, 16})
    # Agarrao Giratorio (cima+X) 7/6/12 = 25:
    # enrola, agarra avancando e PUXA girando na
    # volta (incl volta negativa no inicio da
    # recuperacao; o avanco/lancamento reais nao
    # mudam aqui)
    tabela("CLIP_NUSCAS_AGARRAO_TICK_Q", 25,
           "especial", 7, 6, [
        (0, ANT, -2, 0, 98, 100, -6),
        (3, MEIO, -5, -1, 96, 101, -11),
        (6, ESP2, -7, -1, 94, 102, -14),
        (7, ESP, 9, -2, 105, 102, 14),
        (8, ESP, 11, -2, 106, 102, 12),
        (9, ESP, 11, -3, 104, 103, 6),
        (10, ESP, 10, -3, 102, 103, -4),
        (11, ESP, 10, -2, 103, 102, -8),
        (12, ESP, 9, -2, 104, 102, -6),
        (13, ESP2, 5, -1, 101, 101, -4),
        (16, MEIO, 3, 0, 100, 100, -2),
        (19, ANT, 2, 0, 100, 100, 1),
        (21, IDLE, 2, 0, 101, 100, 2),
        (22, IDLE, 1, 0, 100, 101, 1),
        (23, IDLE, 1, 0, 100, 100, 1),
        (24, IDLE, 0, 0, 100, 100, 0)],
        {7, 8, 9, 10, 11, 12, 13})
    # Chute Giratorio (frente+X) 6/6/10 = 22: sobe
    # girando de verdade (vy real; o dy visual
    # acompanha a subida/descida sem mexer fisica),
    # pico no meio do ativo, pousa desenrolando
    tabela("CLIP_NUSCAS_CHUTE_GIR_TICK_Q", 22,
           "chute", 6, 6, [
        (0, "FR_CHUTE_ANT", -2, 0, 98, 100, -6),
        (3, "FR_CHUTE_MEIO", -5, -1, 96, 101, -11),
        (5, "FR_CHUTE2", -7, -2, 94, 102, -14),
        (6, "FR_CHUTE", 9, -4, 105, 103, 14),
        (7, "FR_CHUTE", 11, -6, 103, 104, 5),
        (8, "FR_CHUTE", 12, -7, 100, 105, -7),
        (9, "FR_CHUTE", 12, -7, 98, 105, -14),
        (10, "FR_CHUTE", 11, -6, 101, 104, -4),
        (11, "FR_CHUTE", 10, -4, 104, 103, 9),
        (12, "FR_CHUTE_MEIO", 7, -2, 102, 101, 8),
        (15, "FR_CHUTE_ANT", 4, -1, 101, 100, 4),
        (18, IDLE, 2, 0, 101, 100, 2),
        (19, IDLE, 1, 0, 100, 101, 1),
        (20, IDLE, 1, 0, 100, 100, 1),
        (21, IDLE, 0, 0, 100, 100, 0)],
        {6, 7, 8, 9, 10, 11, 12})
    # Recuo Giratorio (tras+X) 4/1/10 = 15: gira
    # pra tras invuln curto, corpo inteiro recuando
    # estreito, volta desenrolando
    tabela("CLIP_NUSCAS_RECUO_TICK_Q", 15, "especial",
           4, 1, [
        (0, ANT, -2, 0, 98, 100, -6),
        (2, MEIO, -5, -1, 96, 101, -11),
        (3, ESP2, -7, -1, 94, 102, -14),
        (4, ESP, -10, -2, 96, 103, -16),
        (5, ESP2, -9, -2, 97, 102, -13),
        (7, MEIO, -7, -1, 98, 101, -9),
        (10, ANT, -4, 0, 99, 100, -5),
        (12, IDLE, -2, 0, 100, 100, -2),
        (13, IDLE, -1, 0, 100, 100, -1),
        (14, IDLE, 0, 0, 100, 100, 0)], {4, 5})
    # Super/SDM unico GIRO SAMAMBAIA TOTAL 12/6/30
    # = 48: enrola fundo, impacto girando largo e
    # recuperacao longa desenrolando
    tabela("CLIP_NUSCAS_SUPER_TICK_Q", 48, "especial",
           12, 6, SUPER_INI + [
        (12, ESP, 13, -3, 110, 103, 18),
        (13, ESP, 12, -4, 106, 104, 8),
        (14, ESP, 12, -4, 102, 104, -6),
        (15, ESP2, 10, -3, 103, 103, -2),
        (16, MEIO, 8, -2, 102, 102, 5),
        (17, MEIO, 8, -2, 102, 102, 6),
        (18, ESP2, 8, -1, 102, 101, 7),
        (24, ANT, 5, 0, 101, 100, 4),
        (30, ANT, 3, 0, 100, 100, 3),
        (36, IDLE, 2, 0, 100, 100, 2),
        (42, IDLE, 2, 0, 100, 100, 2),
        (44, IDLE, 2, 0, 101, 100, 2),
        (45, IDLE, 1, 0, 100, 101, 1),
        (46, IDLE, 1, 0, 100, 100, 1),
        (47, IDLE, 0, 0, 100, 100, 0)],
           {12, 13, 14, 15, 16, 17, 18})
    # Super/SDM sequencia 12/42/30 = 84: 5 impactos
    # girando na grade 12/21/30/39/48 (15/15/20/20/
    # 30%), cada ciclo enrola de novo e gira;
    # final maior + recuperacao de 30
    ancoras = list(SUPER_INI)
    smear = set()
    for h in range(5):
        t0 = 12 + 9 * h
        dx = [11, 12, 11, 12, 13][h]
        esc = [107, 108, 107, 108, 110][h]
        inc = [16, 17, 16, 17, 18][h]
        ancoras += [
            (t0, ESP, dx, -3, esc, 103, inc),
            (t0 + 1, ESP, dx, -4, esc - 4, 104, 6),
            (t0 + 2, ESP2, dx - 2, -3, esc - 6, 103, -6)]
        smear |= {t0, t0 + 1}
        if h < 4:
            ancoras += [
                (t0 + 3, MEIO, 4, -1, 100, 101, 4),
                (t0 + 4, ANT, -4, -1, 96, 101, -9),
                (t0 + 5, MEIO, -5, -1, 95, 102, -11),
                (t0 + 6, ESP2, -7, -2, 93, 102, -14),
                (t0 + 7, ESP2, -7, -2, 93, 102, -15),
                (t0 + 8, ESP, 8, -2, 103, 102, 12)]
            smear.add(t0 + 8)
        else:
            ancoras += [
                (t0 + 3, MEIO, 7, -2, 102, 102, 6),
                (t0 + 4, ANT, 5, 0, 101, 100, 4),
                (t0 + 5, MEIO, 5, 0, 101, 100, 5)]
    ancoras += [
        (54, ESP2, 8, -1, 102, 101, 7),
        (60, ANT, 5, 0, 101, 100, 4),
        (66, ANT, 3, 0, 100, 100, 3),
        (72, IDLE, 2, 0, 100, 100, 2),
        (78, IDLE, 2, 0, 100, 100, 2),
        (80, IDLE, 2, 0, 101, 100, 2),
        (81, IDLE, 1, 0, 100, 101, 1),
        (82, IDLE, 1, 0, 100, 100, 1),
        (83, IDLE, 0, 0, 100, 100, 0)]
    smear.add(54)
    tabela("CLIP_NUSCAS_SUPER_SEQ_TICK_Q", 84,
           "especial", 12, 42, ancoras, smear,
           super_seq=True)
