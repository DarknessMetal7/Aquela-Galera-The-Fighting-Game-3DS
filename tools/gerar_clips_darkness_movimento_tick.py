#!/usr/bin/env python3
"""Gera as tabelas VISUAIS tick a tick 0.92.0 do
DARKNESS: ANDAR (30 tempos = os 30 ticks do ciclo
pela fasePasso continua; antes 16 tempos com o
contato congelado 3 tempos), CORRER (18 tempos =
o ciclo inteiro, 1 tempo por tick na velocidade
dele), PULO (27 tempos: 3 do impulso de 3 ticks
dele + 8 faixas de vy da base x 3 subtempos; antes
a subida congelava 7 ticks no q2 e a queda 6 no
q9), POUSO dele (8 tempos, leitura propria sobre
o CLIP_POUSO), ROLAMENTO de recuperacao (18
tempos = os 18f mecanicos; antes 10 tempos) e
RECUPERACAO AEREA (18 tempos; antes 11). So
frames aprovados que os clips genericos ja
usavam, hurtbox copiada da base no tick/faixa/
posicao equivalente (caixa real le a base,
identica tick a tick), hitbox zero na tabela
visual, smear so onde a base tinha (correr3 e
queda rapida do pulo). Imprime as tabelas
CQ(...) pra colar em source/main.c; nao edita
nada sozinho. Recombinacao fina sobre poses
aprovadas, nao desenho a mao KOF 2002, sem arte
nova (bracos cruzados seguem pendentes)."""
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
    "andar": ler_base("CLIP_ANDAR_Q", 16),
    "correr": ler_base("CLIP_CORRER_Q", 16),
    "pular": ler_base("CLIP_PULAR_Q", 14),
    "pouso": ler_base("CLIP_POUSO_Q", 8),
    "rolamento": ler_base("CLIP_ROLAMENTO_Q", 10),
    "rec_aerea": ler_base("CLIP_REC_AEREA_Q", 11),
}

# faixas de vy da base do pulo (quadroBaseAtual),
# q2..q9: (topo exclusivo, fundo inclusivo) na
# descida do vy; topo do q2 = vy inicial dele
# (14,4 x 1,08) e fundo do q9 = terminal da queda
FAIXAS_VY = [(15.552, 6.0), (6.0, 4.5), (4.5, 2.6),
             (2.6, -1.3), (-1.3, -3.4), (-3.4, -5.6),
             (-5.6, -7.8), (-7.8, -19.5)]


def base_q_pos(base, pos):
    """Degrau generico na posicao pos do ciclo
    (ticks desiguais como peso, igual clipQuadroFase/
    clipQuadroProgresso)."""
    inicio = 0
    for i, q in enumerate(BASES[base]):
        if pos < inicio + q["ticks"]:
            return i, inicio
        inicio += q["ticks"]
    return len(BASES[base]) - 1, inicio - BASES[base][-1]["ticks"]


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


def expandir_ciclo(base, total, curva):
    """Andar/correr: 1 tempo por unidade de posicao
    do ciclo (pos = fase x total); frame/hurtbox/
    smear do degrau da base naquela posicao (as
    fronteiras sao inteiras, entao a hurtbox e a da
    base pra QUALQUER fase), transformacao
    interpolada rumo ao degrau seguinte com a curva
    dele (andar desliza suave, correr solta cedo)."""
    qs = BASES[base]
    out, hurts = [], []
    for dec in range(total):
        i, inicio = base_q_pos(base, dec)
        frac = (dec - inicio) / qs[i]["ticks"]
        f = curva(frac)
        prox = qs[(i + 1) % len(qs)]["tr"]
        tr = [round(qs[i]["tr"][k] +
                    (prox[k] - qs[i]["tr"][k]) * f)
              for k in range(5)]
        # leitura dele: passagem do andar sobe 1
        # (garra baixa recolhida), voo do correr
        # estica 1 de escY; dx=0 anti-deslize sempre
        if base == "andar" and qs[i]["frame"] in (
                "FR_PASSAGEM", "FR_ANDAR_MEIO"):
            tr[1] -= 1
        if base == "correr" and qs[i]["frame"] in (
                "FR_CORRER2", "FR_PASSAGEM"):
            tr[3] += 1
        tr[0] = 0
        out.append([qs[i]["frame"], 1] + tr + [qs[i]["smear"]])
        hurts.append(qs[i]["hurt"])
    respirar(out, ciclo=True)
    return out, hurts


def expandir_progresso(base, total):
    """Rolamento/rec. aerea: 1 tempo por tick dos
    18f do aviso; o tick dec desenha com o
    progresso (dec+1)/18 da base, entao frame/
    hurtbox sao os do degrau generico naquele
    tick (identicos tick a tick) e a transformacao
    interpola dentro do degrau."""
    qs = BASES[base]
    tot_ticks = sum(q["ticks"] for q in qs)
    out, hurts = [], []
    for dec in range(total):
        pos = min((dec + 1) / total, 0.999) * tot_ticks
        i, inicio = base_q_pos(base, pos)
        frac = (pos - inicio) / qs[i]["ticks"]
        if i + 1 < len(qs):
            prox = qs[i + 1]["tr"]
        else:  # assenta na pose final da base (o
            # rolamento emenda no cair-chao dx-16 e a
            # rec. aerea no pular dx4, sem salto)
            prox = qs[i]["tr"]
        tr = [round(qs[i]["tr"][k] +
                    (prox[k] - qs[i]["tr"][k]) * frac)
              for k in range(5)]
        # leitura dele: tuck do rolamento inclina
        # mais (volta fechada), cambalhota da rec.
        # aerea sobe 1 no meio do giro
        if base == "rolamento" and qs[i]["frame"] in ("FR_CAIR2", "FR_CAIR_TOMBANDO"):  # 0.151.0
            tr[4] -= 2
        if base == "rec_aerea" and qs[i]["frame"] in (
                "FR_CAIR_MEIO", "FR_CAIR"):
            tr[1] -= 1
        out.append([qs[i]["frame"], 1] + tr + [qs[i]["smear"]])
        hurts.append(qs[i]["hurt"])
    respirar(out)
    return out, hurts


def pulo():
    """27 tempos: 3 do impulso (puloTimer 3/2/1
    dele, hurtbox q0/q0/q1 da base) + 8 faixas de
    vy (q2..q9) x 3 subtempos (frame/hurtbox/
    smear da faixa, transformacao interpolando
    rumo a faixa seguinte; queda rapida estica
    sem virar agachado no ar)."""
    qs = BASES["pular"]
    out, hurts = [], []
    impulso = [
        ("FR_PULAR_PREPARO", 0, 2, 108, 90, 6),  # 0.151.0
        ("FR_AGACHAR2", 0, 3, 109, 89, 5),
        ("FR_AGACHAR", 0, 3, 110, 88, 4),
    ]
    for k, (frame, dx, dy, ex, ey, inc) in enumerate(impulso):
        out.append([frame, 1, dx, dy, ex, ey, inc, 0])
        hurts.append(qs[0 if k < 2 else 1]["hurt"])
    for faixa in range(8):
        q = qs[2 + faixa]
        if faixa < 7:
            prox = qs[3 + faixa]["tr"]
        else:  # q9: estica na queda, nao agacha
            prox = (4, 3, 96, 104, 13)
        for sub in range(3):
            f = sub / 3
            tr = [round(q["tr"][k] +
                        (prox[k] - q["tr"][k]) * f)
                  for k in range(5)]
            # leitura dele: subida estica 1 de escY,
            # descida inclina 1 a mais (garra a frente)
            if faixa <= 2:
                tr[3] += 1
            if faixa >= 5:
                tr[4] += 1
            out.append([q["frame"], 1] + tr + [q["smear"]])
            hurts.append(q["hurt"])
    respirar(out)
    return out, hurts


def pouso():
    """8 tempos do pouso dele sobre o CLIP_POUSO
    (mesmos frames/hurtbox constante da base,
    que e a dos q10..q13 do pular): impacto mais
    fundo 1 de escX/escY e assentamento subindo
    1 a mais no fim, leitura elegante dele."""
    qs = BASES["pouso"]
    ajustes = [(0, 0, 1, -1, 0), (0, 0, 0, 0, 0),
               (0, 0, 0, 0, 0), (0, 0, 0, 0, 0),
               (0, 0, 0, 0, 0), (0, -1, 0, 0, 0),
               (0, -1, 0, 0, 0), (0, -1, 0, 1, 0)]
    out, hurts = [], []
    for q, aj in zip(qs, ajustes):
        tr = [q["tr"][k] + aj[k] for k in range(5)]
        out.append([q["frame"], 1] + tr + [q["smear"]])
        hurts.append(q["hurt"])
    respirar(out)
    assert out[2][0] in ("FR_AGACHAR2", "FR_POUSO_MEIO")  # 0.151.0
    out[2][0] = "FR_POUSO_MEIO"
    return out, hurts


def andar():
    # contato segura e desliza (curva suave)
    return expandir_ciclo(
        "andar", 30, lambda f: f * f * (3 - 2 * f))


def correr():
    # voo solta cedo (curva rapida no comeco)
    out, hurts = expandir_ciclo("correr", 18, lambda f: f ** 0.7)
    for idx in (8, 17):  # 0.151.0 transicao
        assert out[idx][0] in ("FR_CORRER3", "FR_CORRER_RETORNO"), (idx, out[idx][0])
        out[idx][0] = "FR_CORRER_RETORNO"
    return out, hurts


def rolamento():
    out, hurts = expandir_progresso("rolamento", 18)
    assert out[4][0] in ("FR_CAIR2", "FR_CAIR_TOMBANDO")  # 0.151.0
    out[4][0] = "FR_CAIR_TOMBANDO"
    return out, hurts


def rec_aerea():
    out, hurts = expandir_progresso("rec_aerea", 18)
    assert out[0][0] in ("FR_CAIR2", "FR_CAIR_TOMBANDO")  # 0.151.0
    out[0][0] = "FR_CAIR_TOMBANDO"
    return out, hurts


if __name__ == "__main__":
    for nome, fn in (
            ("CLIP_DARK_ANDAR_TICK_Q", andar),
            ("CLIP_DARK_CORRER_TICK_Q", correr),
            ("CLIP_DARK_PULAR_TICK_Q", pulo),
            ("CLIP_DARK_POUSO_TICK_Q", pouso),
            ("CLIP_DARK_ROLAMENTO_TICK_Q", rolamento),
            ("CLIP_DARK_REC_AEREA_TICK_Q", rec_aerea)):
        out, hurts = fn()
        imprimir(nome, out, hurts)
