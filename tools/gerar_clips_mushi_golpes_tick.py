#!/usr/bin/env python3
"""Gera as tabelas VISUAIS tick a tick 0.115.0 dos
golpes do Mushi (soco/chute/Tremor no Chao X/
Arremesso de Judo cima+X/Agarrao de Judo frente+X/
Postura de Judo tras+X/super JUDO QUE JOGA LONGE
+ sequencia SDM) a partir de ancoras de
transformacao sobre os frames aprovados que a base
ja usa. A hurtbox de cada tick copia a do clip
BASE no dec equivalente (CLIP_SOCO/CHUTE/ESPECIAL
via golpeFronteiras + ciclo do super), igual aos
golpes do Darkness (0.89.0), Batuta (0.94.0),
Nuscas (0.100.0), Alex (0.105.0) e Piu (0.110.0):
caixa real le a base, hitbox da tabela visual e
zero. Leitura judo pesada e controlada (mecanica/
ritmo tipo Daimon, sem copiar SNK): base firme e
baixa recolhendo (dy positivo, escY<100), ativo
avancando firme SEM quicar (dy>=0, escY<=100) e
volta longa assentando na guarda com respiracao.
Camiseta vermelha aprovada, SEM avental de
tatuador (conferido f00/f14-f19/f27/f37-f39/f46/
f48-f50: nenhum tem avental; f19/f39 tem energia
azul nas maos, frame aprovado da base, mantido
sem editar sprite), nao musculoso (escX normal
<=105, super <=107), proporcao do Darkness, uma
skin, sem raposa. Imprime as tabelas CQ(...) pra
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
# carga do super dele: agacha fundo na base de
# judo contando o tempo, sem quicar (dy so cresce)
SUPER_INI = [(0, ANT, -2, 1, 99, 99, -6),
             (3, MEIO, -4, 3, 97, 97, -10),
             (6, ESP2, -6, 4, 95, 96, -13),
             (9, ESP2, -7, 5, 94, 95, -15),
             (11, ESP2, -8, 5, 93, 95, -16)]

if __name__ == "__main__":
    # soco de judo 5/3/9 = 17: recolhe baixo na
    # base, avanca firme no ativo, assenta
    tabela("CLIP_MUSHI_SOCO_TICK_Q", 17, "soco", 5, 3, [
        (0, "FR_SOCO_ANT", -2, 1, 99, 99, -6),
        (2, "FR_SOCO_MEIO", -4, 2, 97, 98, -10),
        (4, "FR_SOCO2", -6, 3, 95, 97, -13),
        (5, "FR_SOCO", 7, 1, 104, 99, 12),
        (6, "FR_SOCO", 9, 1, 105, 98, 14),
        (7, "FR_SOCO", 8, 2, 104, 99, 13),
        (8, "FR_SOCO_MEIO", 6, 2, 102, 99, 8),
        (11, "FR_SOCO_ANT", 4, 1, 101, 100, 5),
        (14, IDLE, 2, 0, 100, 100, 2),
        (15, IDLE, 1, 0, 100, 100, 1),
        (16, IDLE, 0, 0, 100, 100, 0)], {5, 6, 7, 8})
    # chute pesado 8/4/14 = 26: preparo longo na
    # base baixa, perna sobe firme sem quicar,
    # desce assentando devagar
    tabela("CLIP_MUSHI_CHUTE_TICK_Q", 26, "chute", 8, 4, [
        (0, "FR_CHUTE_ANT", -2, 1, 99, 99, -6),
        (3, "FR_CHUTE_MEIO", -4, 3, 97, 97, -10),
        (5, "FR_CHUTE_MEIO", -5, 4, 96, 96, -12),
        (7, "FR_CHUTE2", -7, 4, 94, 96, -14),
        (8, "FR_CHUTE", 8, 0, 104, 99, 13),
        (9, "FR_CHUTE", 10, 0, 105, 98, 15),
        (10, "FR_CHUTE", 9, 1, 104, 99, 14),
        (11, "FR_CHUTE", 8, 1, 103, 99, 12),
        (12, "FR_CHUTE_MEIO", 6, 2, 102, 99, 8),
        (16, "FR_CHUTE_ANT", 4, 1, 101, 100, 5),
        (20, IDLE, 3, 0, 100, 100, 3),
        (23, IDLE, 2, 0, 100, 100, 2),
        (24, IDLE, 1, 0, 100, 100, 1),
        (25, IDLE, 0, 0, 100, 100, 0)],
        {8, 9, 10, 11, 12})
    # Tremor no Chao (X) 12/1/20 = 33: carga longa
    # agachando fundo, no dec 12 bate no chao
    # (ativo baixo, dy positivo) e a onda sai;
    # recuperacao longa assentando na base
    tabela("CLIP_MUSHI_TREMOR_TICK_Q", 33, "especial",
           12, 1, [
        (0, ANT, -2, 1, 99, 99, -6),
        (3, MEIO, -4, 3, 97, 97, -10),
        (6, ESP2, -6, 4, 95, 96, -13),
        (9, ESP2, -7, 5, 94, 95, -15),
        (11, ESP2, -8, 5, 93, 95, -16),
        (12, ESP, 9, 4, 105, 96, 15),
        (13, ESP2, 7, 3, 103, 97, 11),
        (16, MEIO, 5, 2, 102, 98, 7),
        (20, ANT, 4, 1, 101, 99, 5),
        (25, IDLE, 3, 0, 100, 100, 3),
        (29, IDLE, 2, 0, 100, 100, 2),
        (31, IDLE, 1, 0, 100, 100, 1),
        (32, IDLE, 0, 0, 100, 100, 0)], {12, 13})
    # Arremesso de Judo (cima+X, 25) 8/6/16 = 30:
    # entra baixo pegando, puxa e lanca pra cima
    # nos ativos (incl cresce, corpo sobe so no
    # fim do lancamento), volta assentando punivel
    tabela("CLIP_MUSHI_ARREMESSO_TICK_Q", 30,
           "especial", 8, 6, [
        (0, ANT, -2, 1, 99, 99, -6),
        (3, MEIO, -4, 3, 97, 97, -10),
        (6, ESP2, -6, 4, 95, 96, -13),
        (7, ESP2, -7, 4, 94, 96, -14),
        (8, ESP, 7, 2, 104, 98, 12),
        (10, ESP, 9, 1, 105, 99, 15),
        (12, ESP, 10, 0, 105, 100, 17),
        (13, ESP, 9, -1, 104, 100, 16),
        (14, ESP2, 7, 1, 102, 99, 10),
        (18, MEIO, 5, 1, 101, 100, 6),
        (23, ANT, 3, 0, 100, 100, 4),
        (26, IDLE, 2, 0, 101, 100, 2),
        (27, IDLE, 2, 0, 100, 100, 2),
        (28, IDLE, 1, 0, 100, 100, 1),
        (29, IDLE, 0, 0, 100, 100, 0)],
        {8, 9, 10, 11, 12, 13, 14})
    # Agarrao de Judo (frente+X, 20) 6/5/13 = 24:
    # passo firme avancando (o avanco real e do
    # dirVel), agarra e lanca nos ativos, freia
    # assentando na base
    tabela("CLIP_MUSHI_AGARRAO_TICK_Q", 24,
           "especial", 6, 5, [
        (0, ANT, -2, 1, 99, 99, -6),
        (3, MEIO, -5, 3, 96, 97, -11),
        (5, ESP2, -6, 4, 95, 96, -13),
        (6, ESP, 8, 2, 104, 98, 13),
        (8, ESP, 10, 1, 105, 98, 15),
        (10, ESP, 9, 1, 104, 99, 14),
        (11, ESP2, 7, 2, 102, 99, 9),
        (15, MEIO, 5, 1, 101, 100, 6),
        (19, ANT, 3, 0, 100, 100, 4),
        (21, IDLE, 2, 0, 100, 100, 2),
        (22, IDLE, 1, 0, 100, 100, 1),
        (23, IDLE, 0, 0, 100, 100, 0)],
        {6, 7, 8, 9, 10, 11})
    # Postura de Judo (tras+X, 20) 5/4/10 = 19:
    # recua firme e baixo (dx negativo no ativo,
    # escudo ligado), assenta na guarda; o
    # empurrao de quem encosta e o contrato
    # corrigido na 0.115.0 (respeita estados)
    tabela("CLIP_MUSHI_POSTURA_TICK_Q", 19,
           "especial", 5, 4, [
        (0, ANT, -2, 1, 99, 99, -6),
        (2, MEIO, -4, 2, 97, 98, -10),
        (4, ESP2, -6, 3, 95, 97, -13),
        (5, ESP, -9, 2, 102, 98, -14),
        (6, ESP, -10, 2, 103, 98, -15),
        (7, ESP, -9, 3, 102, 97, -14),
        (8, ESP, -8, 3, 101, 98, -12),
        (9, ESP2, -6, 2, 101, 99, -8),
        (12, MEIO, -4, 1, 100, 100, -5),
        (15, IDLE, -2, 0, 100, 100, -3),
        (17, IDLE, -1, 0, 100, 100, -1),
        (18, IDLE, 0, 0, 100, 100, 0)],
        {5, 6, 7, 8, 9})
    # Super/SDM unico JUDO QUE JOGA LONGE
    # 12/6/30 = 48: carga funda na base, lanca
    # firme pra longe e volta exausto assentando
    tabela("CLIP_MUSHI_SUPER_TICK_Q", 48, "especial",
           12, 6, SUPER_INI + [
        (12, ESP, 10, 2, 106, 98, 16),
        (13, ESP, 11, 1, 107, 98, 17),
        (14, ESP, 10, 1, 106, 99, 16),
        (15, ESP2, 8, 2, 104, 98, 12),
        (16, MEIO, 7, 2, 103, 98, 9),
        (17, MEIO, 7, 2, 102, 99, 8),
        (18, ESP2, 6, 3, 101, 98, 6),
        (24, ANT, 5, 2, 101, 99, 5),
        (30, ANT, 3, 1, 100, 100, 3),
        (36, IDLE, 2, 0, 100, 100, 2),
        (42, IDLE, 2, 0, 100, 100, 2),
        (44, IDLE, 2, 0, 101, 100, 2),
        (45, IDLE, 1, 0, 101, 100, 1),
        (46, IDLE, 1, 0, 100, 100, 1),
        (47, IDLE, 0, 0, 100, 100, 0)],
           {12, 13, 14, 15, 16, 17, 18})
    # Super/SDM sequencia 12/42/30 = 84: 5
    # lancamentos na grade 12/21/30/39/48, cada
    # ciclo recolhe baixo na base e lanca firme
    # de novo (mesma grade, sem quicar)
    tabela("CLIP_MUSHI_SUPER_SEQ_TICK_Q", 84,
           "especial", 12, 42, SUPER_INI + [
        (12, ESP, 10, 2, 106, 98, 16),
        (13, ESP, 9, 2, 105, 98, 14),
        (14, ESP2, 6, 3, 102, 98, 9),
        (15, MEIO, 3, 4, 99, 97, 4),
        (16, ANT, 0, 4, 97, 96, -2),
        (17, ANT, -3, 5, 95, 96, -8),
        (18, ESP2, -5, 5, 94, 95, -12),
        (19, ESP2, -6, 5, 94, 95, -14),
        (20, ESP2, -7, 5, 93, 95, -15),
        (21, ESP, 10, 2, 106, 98, 16),
        (22, ESP, 9, 2, 105, 98, 14),
        (23, ESP2, 6, 3, 102, 98, 9),
        (24, MEIO, 3, 4, 99, 97, 4),
        (25, ANT, 0, 4, 97, 96, -2),
        (26, ANT, -3, 5, 95, 96, -8),
        (27, ESP2, -5, 5, 94, 95, -12),
        (28, ESP2, -6, 5, 94, 95, -14),
        (29, ESP2, -7, 5, 93, 95, -15),
        (30, ESP, 10, 2, 106, 98, 16),
        (31, ESP, 9, 2, 105, 98, 14),
        (32, ESP2, 6, 3, 102, 98, 9),
        (33, MEIO, 3, 4, 99, 97, 4),
        (34, ANT, 0, 4, 97, 96, -2),
        (35, ANT, -3, 5, 95, 96, -8),
        (36, ESP2, -5, 5, 94, 95, -12),
        (37, ESP2, -6, 5, 94, 95, -14),
        (38, ESP2, -7, 5, 93, 95, -15),
        (39, ESP, 10, 2, 106, 98, 16),
        (40, ESP, 9, 2, 105, 98, 14),
        (41, ESP2, 6, 3, 102, 98, 9),
        (42, MEIO, 3, 4, 99, 97, 4),
        (43, ANT, 0, 4, 97, 96, -2),
        (44, ANT, -3, 5, 95, 96, -8),
        (45, ESP2, -5, 5, 94, 95, -12),
        (46, ESP2, -6, 5, 94, 95, -14),
        (47, ESP2, -7, 5, 93, 95, -15),
        (48, ESP, 11, 1, 107, 98, 17),
        (49, ESP, 10, 1, 106, 99, 15),
        (50, ESP, 9, 2, 104, 99, 13),
        (51, ESP2, 7, 2, 103, 98, 10),
        (52, MEIO, 6, 2, 102, 99, 8),
        (53, MEIO, 6, 2, 102, 99, 7),
        (54, ESP2, 6, 3, 101, 98, 6),
        (60, ANT, 5, 2, 101, 99, 5),
        (66, ANT, 3, 1, 100, 100, 3),
        (72, IDLE, 2, 0, 100, 100, 2),
        (78, IDLE, 2, 0, 100, 100, 2),
        (80, IDLE, 2, 0, 101, 100, 2),
        (81, IDLE, 1, 0, 101, 100, 1),
        (82, IDLE, 1, 0, 100, 100, 1),
        (83, IDLE, 0, 0, 100, 100, 0)],
           {12, 13, 21, 22, 30, 31, 39, 40, 48, 49,
            50, 51, 52, 53, 54}, super_seq=True)
