#!/usr/bin/env python3
"""Gera as tabelas VISUAIS tick a tick 0.93.0 do
DARKNESS: as transicoes genericas que sobravam
dele -- VIRAR contextual (em pe/andar/correr/
agachado, 6 tempos cada), DASH FRENTE (13), DASH
TRAS (12), SKID (8), ESQUIVA rolando (27), QUEDA
PENDENTE (12 = 4 faixas de vy da base x 3
subtempos; antes 4 tempos por faixa de vy) e
APANHAR AEREO (20, sobre o tick generico). So
frames aprovados que os clips genericos ja
usavam, hurtbox copiada da base no tempo/faixa
equivalente (caixa real le a base, identica tick
a tick), hitbox zero na tabela visual, smear so
onde a base tinha. Leitura dele: giro mais
estreito e subindo leve, disparo do dash mais
inclinado com voo alto, salto do dash tras mais
alto, freada do skid mais inclinada, tuck da
esquiva fechado no fundo, queda tombando mais e
apanhar aereo tombando fundo antes de abrir.
Imprime as tabelas CQ(...) pra colar em
source/main.c; nao edita nada sozinho.
Recombinacao fina sobre poses aprovadas, nao
desenho a mao KOF 2002, sem arte nova (bracos
cruzados seguem pendentes)."""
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
    return [dict(frame=q[0], ticks=int(q[1]),
                 tr=tuple(int(v) for v in q[2:7]),
                 smear=int(q[7]),
                 hurt=tuple(int(v) for v in q[8:12]))
            for q in linhas]


BASES = {
    "virar": ler_base("CLIP_VIRAR_Q", 6),
    "virar_andar": ler_base("CLIP_VIRAR_ANDAR_Q", 6),
    "virar_correr": ler_base("CLIP_VIRAR_CORRER_Q", 6),
    "virar_agachado": ler_base("CLIP_VIRAR_AGACHADO_Q", 6),
    "dash_frente": ler_base("CLIP_DASH_FRENTE_Q", 13),
    "dash_tras": ler_base("CLIP_DASH_TRAS_Q", 12),
    "skid": ler_base("CLIP_SKID_Q", 8),
    "esquiva": ler_base("CLIP_ESQUIVA_Q", 27),
    "cair": ler_base("CLIP_CAIR_Q", 14),
    "apanhar_aereo": ler_base("CLIP_APANHAR_AEREO_TICK_Q", 20),
}

# faixas de vy da queda pendente (quadroBaseAtual,
# q0..q3 do CLIP_CAIR): (topo exclusivo, fundo
# inclusivo); topo do q0 = lancamento mais alto
# (vy 6,4) e fundo do q3 = terminal da queda
FAIXAS_QUEDA = [(6.4, 1.0), (1.0, -2.0),
                (-2.0, -5.0), (-5.0, -19.5)]

# ajustes da leitura dele por tempo (dx,dy,escX,
# escY,incl) sobre a base; tempo sem ajuste = 0
AJUSTES = {
    # giro em pe: fundo mais estreito, sobe leve
    "virar": {0: (0, 0, -1, 0, 0), 1: (0, -1, -1, 0, 0),
              2: (0, -1, -1, 1, 0), 3: (0, 0, -1, 0, 0),
              4: (0, 0, 0, 0, 1), 5: (0, -1, 0, 0, 0)},
    # giro andando: passagem sobe, fundo estreito
    "virar_andar": {1: (0, -1, 0, 0, 0),
                    2: (0, 0, -1, 0, 0),
                    4: (0, 0, 0, 1, 0),
                    5: (0, 0, 0, 0, 1)},
    # giro correndo: voo alto, fundo estreito/inclinado
    "virar_correr": {1: (0, -1, 0, 0, 0),
                     2: (0, 0, -1, 0, 1),
                     3: (0, 0, 0, 0, 1),
                     4: (0, 0, 0, 1, 0),
                     5: (0, -1, 0, 0, 0)},
    # giro agachado: fundo estreito, assenta subindo
    "virar_agachado": {2: (0, 0, -1, 0, 0),
                       3: (0, 0, 0, 1, 0),
                       5: (0, -1, 0, 0, 0)},
    # dash frente: impulso fundo, disparo inclinado
    # com voo alto (garra a frente), saida subindo
    "dash_frente": {2: (0, 0, 1, 0, 0),
                    4: (0, 0, 0, 0, 1),
                    5: (0, -1, 0, 1, 1),
                    6: (0, 0, 0, 0, 1),
                    12: (0, -1, 0, 0, 0)},
    # dash tras: impulso fundo, salto mais alto e
    # mais tombado pra tras, pouso leve
    "dash_tras": {2: (0, 0, 1, 0, 0),
                  5: (0, 0, 0, 0, -1),
                  6: (0, -1, 0, 1, -1),
                  7: (0, 0, 0, 0, -1),
                  9: (0, -1, 0, 0, 0)},
    # skid dele (4f): freada mais inclinada
    "skid": {0: (0, 0, 1, 0, 1), 1: (0, 0, 0, 0, 1),
             2: (0, -1, 0, 0, 0)},
    # esquiva: tuck fechado (escX+1) e fundo 1 mais
    # baixo no meio do giro, saida subindo leve
    "esquiva": {**{i: (0, 0, 1, 0, 0) for i in range(4, 19)},
                12: (0, -1, 1, 0, 0), 13: (0, -1, 1, 0, 0),
                14: (0, -1, 1, 0, 0), 24: (0, -1, 0, 0, 0)},
    # apanhar aereo: tomba mais fundo no meio, abre
    # esticando e assenta subindo na pose aerea
    "apanhar_aereo": {**{i: (0, 0, 0, 0, -1)
                         for i in range(4, 10)},
                      8: (0, -1, 0, 0, -1),
                      9: (0, -1, 0, 0, -1),
                      17: (0, 0, 0, 1, 0),
                      18: (0, 0, 0, 1, 0),
                      19: (0, -1, 0, 1, 0)},
}


def respirar(out):
    """Onde a base repetiria a transformacao do
    tempo anterior (tuck da esquiva), escY respira
    +-1: o corpo nunca congela dois tempos."""
    for i in range(1, len(out)):
        if out[i][2:7] == out[i - 1][2:7]:
            out[i][5] += 1 if i % 2 else -1
    for i in range(1, len(out)):
        assert out[i][2:7] != out[i - 1][2:7], (i, out[i])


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


def leitura(base):
    """Mesmos tempos/frames/hurtbox/smear da base
    (1 tick cada), transformacao com a leitura
    dele por tempo."""
    out, hurts = [], []
    for i, q in enumerate(BASES[base]):
        aj = AJUSTES[base].get(i, (0, 0, 0, 0, 0))
        tr = [q["tr"][k] + aj[k] for k in range(5)]
        out.append([q["frame"], 1] + tr + [q["smear"]])
        hurts.append(q["hurt"])
    respirar(out)
    # 0.151.0 transicoes (so o frame muda)
    v151 = {"virar_correr": [(2, "FR_CORRER3", "FR_CORRER_RETORNO")],
            "dash_frente": [(12, "FR_CORRER3", "FR_CORRER_RETORNO")],
            "esquiva": [(23, "FR_LEVANTAR", "FR_AGACHAR_RETORNO")],
            "apanhar_aereo": [(3, "FR_APANHAR_MEIO", "FR_APANHAR_FUNDO")]}
    for idx, velho, novo in v151.get(base, []):
        assert out[idx][0] in (velho, novo), (base, idx, out[idx][0])
        out[idx][0] = novo
    return out, hurts


def queda_pendente():
    """12 tempos: 4 faixas de vy (q0..q3 do
    CLIP_CAIR) x 3 subtempos (frame/hurtbox/smear
    da faixa, transformacao interpolando rumo a
    faixa seguinte; a ultima rumo ao impacto do
    cair-chao q0). Leitura dele: subida estica 1
    de escY, descida tomba 1 a mais de incl."""
    qs = BASES["cair"]
    out, hurts = [], []
    for faixa in range(4):
        q = qs[faixa]
        if faixa < 3:
            prox = qs[faixa + 1]["tr"]
        else:  # emenda no impacto do cair-chao
            prox = (-15, 3, 102, 94, -8)
        for sub in range(3):
            f = sub / 3
            tr = [round(q["tr"][k] +
                        (prox[k] - q["tr"][k]) * f)
                  for k in range(5)]
            if faixa == 0:
                tr[3] += 1
            if faixa >= 2:
                tr[4] -= 1
            out.append([q["frame"], 1] + tr + [q["smear"]])
            hurts.append(q["hurt"])
    respirar(out)
    assert out[0][0] in ("FR_HIT3", "FR_CAIR_TOMBANDO")  # 0.151.0
    out[0][0] = "FR_CAIR_TOMBANDO"
    out[1][0] = out[2][0] = "FR_HIT3"  # base generica ja tombando
    return out, hurts


def virar():
    return leitura("virar")


def virar_andar():
    return leitura("virar_andar")


def virar_correr():
    return leitura("virar_correr")


def virar_agachado():
    return leitura("virar_agachado")


def dash_frente():
    return leitura("dash_frente")


def dash_tras():
    return leitura("dash_tras")


def skid():
    return leitura("skid")


def esquiva():
    return leitura("esquiva")


def apanhar_aereo():
    return leitura("apanhar_aereo")


if __name__ == "__main__":
    for nome, fn in (
            ("CLIP_DARK_VIRAR_TICK_Q", virar),
            ("CLIP_DARK_VIRAR_ANDAR_TICK_Q", virar_andar),
            ("CLIP_DARK_VIRAR_CORRER_TICK_Q", virar_correr),
            ("CLIP_DARK_VIRAR_AGACH_TICK_Q", virar_agachado),
            ("CLIP_DARK_DASH_FRENTE_TICK_Q", dash_frente),
            ("CLIP_DARK_DASH_TRAS_TICK_Q", dash_tras),
            ("CLIP_DARK_SKID_TICK_Q", skid),
            ("CLIP_DARK_ESQUIVA_TICK_Q", esquiva),
            ("CLIP_DARK_QUEDA_PEND_TICK_Q", queda_pendente),
            ("CLIP_DARK_APANH_AR_TICK_Q", apanhar_aereo)):
        out, hurts = fn()
        imprimir(nome, out, hurts)
