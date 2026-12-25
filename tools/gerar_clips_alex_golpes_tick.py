#!/usr/bin/env python3
"""Gera as tabelas VISUAIS tick a tick 0.105.0 dos
golpes do Alex (soco/chute/Avanco X/Golpe nas
Costas cima+X/Sumico pras Costas frente+X/Sumir
Recuando tras+X/super CORTE PELAS COSTAS +
sequencia SDM) a partir de ancoras de
transformacao sobre os frames aprovados que a base
ja usa. A hurtbox de cada tick copia a do clip BASE
no dec equivalente (CLIP_SOCO/CHUTE/ESPECIAL via
golpeFronteiras + ciclo do super), igual aos golpes
do Darkness (0.89.0), do Batuta (0.94.0) e do
Nuscas (0.100.0): caixa real le a base, hitbox da
tabela visual e zero. Leitura rapida/baixa/
dramatica (ritmo tipo Lin, sem copiar SNK): fundo
curto agachando (dy positivo, escY<100), sumico
estreitando o corpo (escX 89-90, dissolve antes de
reaparecer atras), corte horizontal longo no ativo
(escX 106-110, incl alto) e volta assentando na
guarda. Bandana azul, poser do rock, nao musculoso
(escX normal <=107), sem paleto/chapeu, sem camisa
de metal, proporcao magrinha do Darkness, uma skin.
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
# carga do super dele: agacha e dissolve estreito
# (sumico dramatico), o oposto do fundo pesado
SUPER_INI = [(0, ANT, -2, 1, 98, 99, -7),
             (3, MEIO, -4, 2, 96, 98, -11),
             (6, ESP2, -6, 3, 94, 97, -14),
             (9, ESP2, -7, 4, 93, 96, -16),
             (11, ESP2, -8, 4, 92, 96, -17)]

if __name__ == "__main__":
    # soco rapidinho 3/3/8 = 14: fundo curto
    # agachando, corte curto pra frente, volta leve
    tabela("CLIP_ALEX_SOCO_TICK_Q", 14, "soco", 3, 3, [
        (0, "FR_SOCO_ANT", -2, 1, 98, 99, -6),
        (2, "FR_SOCO2", -6, 2, 95, 98, -13),
        (3, "FR_SOCO", 9, 1, 106, 99, 14),
        (4, "FR_SOCO", 11, 0, 107, 100, 16),
        (5, "FR_SOCO", 10, 1, 106, 99, 14),
        (6, "FR_SOCO_MEIO", 6, 1, 103, 99, 8),
        (9, "FR_SOCO_ANT", 3, 0, 101, 100, 4),
        (11, IDLE, 2, 0, 100, 100, 2),
        (12, IDLE, 1, 0, 100, 100, 1),
        (13, IDLE, 0, 0, 100, 100, 0)], {3, 4, 5, 6})
    # chute fraco e rapido 7/4/13 = 23: agacha no
    # fundo, perna sobe cortando, desce assentando
    tabela("CLIP_ALEX_CHUTE_TICK_Q", 23, "chute", 7, 3, [
        (0, "FR_CHUTE_ANT", -2, 1, 98, 99, -6),
        (3, "FR_CHUTE_MEIO", -4, 2, 96, 98, -10),
        (6, "FR_CHUTE2", -7, 3, 94, 97, -14),
        (7, "FR_CHUTE", 9, -2, 105, 101, 15),
        (8, "FR_CHUTE", 11, -3, 106, 102, 17),
        (9, "FR_CHUTE", 10, -2, 105, 101, 14),
        (10, "FR_CHUTE_MEIO", 6, 0, 102, 100, 8),
        (13, "FR_CHUTE_ANT", 4, 1, 101, 99, 5),
        (16, IDLE, 3, 1, 100, 100, 3),
        (19, IDLE, 2, 0, 101, 100, 2),
        (20, IDLE, 1, 0, 100, 101, 1),
        (21, IDLE, 1, 0, 100, 100, 1),
        (22, IDLE, 0, 0, 100, 100, 0)],
        {7, 8, 9, 10})
    # Avanco (X) 7/6/12 = 25: encolhe, avanca
    # socando os 6 ticks ativos (o avanco real e do
    # dirVel; aqui o corpo fica esticado pra frente),
    # freia na volta
    tabela("CLIP_ALEX_AVANCO_TICK_Q", 25, "especial",
           7, 6, [
        (0, ANT, -2, 1, 98, 99, -6),
        (3, MEIO, -5, 2, 96, 98, -11),
        (6, ESP2, -7, 3, 94, 97, -15),
        (7, ESP, 10, 1, 106, 99, 15),
        (8, ESP, 12, 0, 107, 100, 17),
        (9, ESP, 13, 0, 107, 100, 16),
        (10, ESP, 13, 1, 106, 99, 15),
        (11, ESP, 12, 1, 106, 99, 14),
        (12, ESP, 11, 2, 105, 98, 12),
        (13, ESP2, 7, 2, 102, 98, 8),
        (16, MEIO, 4, 1, 101, 99, 5),
        (19, ANT, 3, 0, 100, 100, 3),
        (21, IDLE, 2, 0, 101, 100, 2),
        (22, IDLE, 1, 0, 100, 101, 1),
        (23, IDLE, 1, 0, 100, 100, 1),
        (24, IDLE, 0, 0, 100, 100, 0)],
        {7, 8, 9, 10, 11, 12, 13})
    # Golpe nas Costas (cima+X) 6/5/11 = 22: dissolve
    # estreito no startup (invisivel + fumaca, igual
    # antes), reaparece atras cortando no ativo
    tabela("CLIP_ALEX_COSTAS_TICK_Q", 22, "especial",
           6, 5, [
        (0, ANT, -2, 1, 97, 99, -7),
        (2, MEIO, -5, 2, 94, 98, -11),
        (5, ESP2, -8, 3, 90, 97, -16),
        (6, ESP, 11, 0, 107, 100, 17),
        (7, ESP, 12, -1, 108, 101, 18),
        (8, ESP, 12, 0, 107, 100, 16),
        (9, ESP, 11, 1, 106, 99, 14),
        (10, ESP, 10, 1, 105, 99, 12),
        (11, ESP2, 6, 2, 102, 98, 8),
        (14, MEIO, 4, 1, 101, 99, 5),
        (17, ANT, 2, 0, 100, 100, 3),
        (19, IDLE, 2, 0, 101, 100, 2),
        (20, IDLE, 1, 0, 100, 100, 1),
        (21, IDLE, 0, 0, 100, 100, 0)],
        {6, 7, 8, 9, 10, 11})
    # Sumico pras Costas (frente+X, 20) 8/5/11 = 24:
    # dissolve mais longo e estreito que o cima+X,
    # reaparece cortando, volta dramatica assentando
    tabela("CLIP_ALEX_SUMICO_TICK_Q", 24, "especial",
           8, 5, [
        (0, ANT, -2, 1, 97, 99, -7),
        (3, MEIO, -5, 2, 94, 98, -12),
        (6, ESP2, -7, 3, 91, 97, -15),
        (7, ESP2, -8, 4, 89, 96, -17),
        (8, ESP, 10, 0, 106, 100, 16),
        (9, ESP, 12, -1, 107, 101, 18),
        (10, ESP, 12, 0, 107, 100, 16),
        (11, ESP, 11, 1, 106, 99, 14),
        (12, ESP, 10, 1, 105, 99, 12),
        (13, ESP2, 6, 2, 102, 98, 8),
        (16, MEIO, 4, 1, 101, 99, 5),
        (19, ANT, 2, 0, 100, 100, 3),
        (21, IDLE, 2, 0, 101, 100, 2),
        (22, IDLE, 1, 0, 100, 100, 1),
        (23, IDLE, 0, 0, 100, 100, 0)],
        {8, 9, 10, 11, 12, 13})
    # Sumir Recuando (tras+X, 20) 3/1/9 = 13: abaixa
    # fundo (pose agachar, base especial) e some pra
    # tras estreito, levanta assentando na guarda
    tabela("CLIP_ALEX_RECUO_TICK_Q", 13, "especial",
           3, 1, [
        (0, ANT, -2, 2, 97, 97, -8),
        (2, ESP2, -6, 4, 93, 94, -14),
        (3, ESP, -11, 4, 92, 94, -16),
        (4, ESP2, -10, 3, 94, 96, -13),
        (6, MEIO, -7, 2, 97, 98, -9),
        (9, ANT, -4, 1, 99, 99, -5),
        (11, IDLE, -2, 0, 100, 100, -2),
        (12, IDLE, 0, 0, 100, 100, 0)], {3, 4})
    # Super/SDM unico CORTE PELAS COSTAS 12/6/30 =
    # 48: agacha/dissolve fundo, corte largo e
    # recuperacao longa assentando exausto
    tabela("CLIP_ALEX_SUPER_TICK_Q", 48, "especial",
           12, 6, SUPER_INI + [
        (12, ESP, 13, 0, 110, 101, 18),
        (13, ESP, 12, -1, 107, 102, 16),
        (14, ESP, 12, 0, 106, 101, 14),
        (15, ESP2, 10, 1, 104, 100, 11),
        (16, MEIO, 8, 2, 102, 99, 8),
        (17, MEIO, 8, 2, 102, 99, 7),
        (18, ESP2, 8, 2, 102, 99, 6),
        (24, ANT, 5, 1, 101, 100, 4),
        (30, ANT, 3, 1, 100, 100, 3),
        (36, IDLE, 2, 0, 101, 100, 2),
        (42, IDLE, 2, 0, 100, 100, 2),
        (44, IDLE, 2, 0, 101, 100, 2),
        (45, IDLE, 1, 0, 100, 101, 1),
        (46, IDLE, 1, 0, 100, 100, 1),
        (47, IDLE, 0, 0, 100, 100, 0)],
           {12, 13, 14, 15, 16, 17, 18})
    # Super/SDM sequencia 12/42/30 = 84: 5 cortes na
    # grade 12/21/30/39/48, cada ciclo volta/agacha/
    # corta de novo (mesma grade dos outros)
    tabela("CLIP_ALEX_SUPER_SEQ_TICK_Q", 84, "especial",
           12, 42, SUPER_INI + [
        (12, ESP, 12, 0, 108, 101, 17),
        (13, ESP, 11, 0, 106, 100, 14),
        (14, ESP2, 8, 1, 103, 99, 10),
        (15, MEIO, 5, 2, 100, 98, 5),
        (16, ANT, 2, 3, 97, 97, -2),
        (17, ANT, -2, 3, 95, 97, -8),
        (18, ESP2, -5, 3, 93, 97, -13),
        (19, ESP2, -6, 3, 92, 97, -15),
        (20, ESP2, -7, 3, 92, 96, -16),
        (21, ESP, 12, 0, 108, 101, 17),
        (22, ESP, 11, 0, 106, 100, 14),
        (23, ESP2, 8, 1, 103, 99, 10),
        (24, MEIO, 5, 2, 100, 98, 5),
        (25, ANT, 2, 3, 97, 97, -2),
        (26, ANT, -2, 3, 95, 97, -8),
        (27, ESP2, -5, 3, 93, 97, -13),
        (28, ESP2, -6, 3, 92, 97, -15),
        (29, ESP2, -7, 3, 92, 96, -16),
        (30, ESP, 12, 0, 108, 101, 17),
        (31, ESP, 11, 0, 106, 100, 14),
        (32, ESP2, 8, 1, 103, 99, 10),
        (33, MEIO, 5, 2, 100, 98, 5),
        (34, ANT, 2, 3, 97, 97, -2),
        (35, ANT, -2, 3, 95, 97, -8),
        (36, ESP2, -5, 3, 93, 97, -13),
        (37, ESP2, -6, 3, 92, 97, -15),
        (38, ESP2, -7, 3, 92, 96, -16),
        (39, ESP, 12, 0, 108, 101, 17),
        (40, ESP, 11, 0, 106, 100, 14),
        (41, ESP2, 8, 1, 103, 99, 10),
        (42, MEIO, 5, 2, 100, 98, 5),
        (43, ANT, 2, 3, 97, 97, -2),
        (44, ANT, -2, 3, 95, 97, -8),
        (45, ESP2, -5, 3, 93, 97, -13),
        (46, ESP2, -6, 3, 92, 97, -15),
        (47, ESP2, -7, 3, 92, 96, -16),
        (48, ESP, 13, 0, 110, 101, 18),
        (49, ESP, 12, -1, 107, 102, 16),
        (50, ESP, 12, 0, 106, 101, 14),
        (51, ESP2, 10, 1, 104, 100, 11),
        (52, MEIO, 8, 2, 102, 99, 8),
        (53, MEIO, 8, 2, 102, 99, 7),
        (54, ESP2, 8, 2, 102, 99, 6),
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
