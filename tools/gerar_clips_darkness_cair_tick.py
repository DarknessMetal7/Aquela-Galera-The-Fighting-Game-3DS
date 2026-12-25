#!/usr/bin/env python3
"""Gera as tabelas VISUAIS tick a tick 0.120.0 do
DARKNESS que ainda eram genericas: APANHAR (20),
APANHAR AGACHADO (20), BLOQUEAR (16), BLOQUEAR
AGACHADO (16), CAIR NO CHAO (38), CAIR K.O. (38)
e LEVANTAR (14) -- 7 clips, 162 tempos de 1 tick.
Ele era o unico dos 6 sem leitura propria nessas
reacoes (os outros ganharam nas levas de corpo
0.95-0.116; o apanhar aereo dele ja era proprio
desde a 0.93.0). So frames aprovados que os clips
genericos ja usavam, hurtbox/smear copiados do
generico no mesmo tempo (caixa real le a base,
identica tick a tick), hitbox zero na tabela
visual. Leitura dele: magrinho (escX nunca acima
da fonte), tomba mais fundo no impacto/caida
(incl-1 no meio, igual ao apanhar aereo dele),
assenta no chao (dy+1) e levanta subindo leve
esticando (dy-1, escY+1, garra a frente incl+1),
emendas iguais a base pra nao saltar pro clip
seguinte. Imprime as tabelas CQ(...) pra colar em
source/main.c; nao edita nada sozinho.
Recombinacao fina sobre poses aprovadas, NAO
desenho a mao quadro a quadro KOF 2002, sem arte
nova (bracos cruzados seguem pendentes de
aprovacao do Guigo)."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()


def ler(nome):
    m = re.search(rf"{nome}\[(\d+)\]=\{{(.*?)}};", D, re.S)
    assert m, nome
    linhas = re.findall(
        r"CQ\((\w+),(\d+),(-?\d+),(-?\d+),(\d+),(\d+),"
        r"(-?\d+),(\d+),(-?\d+),(-?\d+),(-?\d+),(-?\d+),"
        r"(-?\d+),(-?\d+),(-?\d+),(-?\d+)\)", m.group(2))
    assert len(linhas) == int(m.group(1)), nome
    return [dict(frame=q[0], ticks=int(q[1]),
                 tr=[int(v) for v in q[2:7]],
                 smear=int(q[7]),
                 hurt=tuple(int(v) for v in q[8:12]),
                 hit=tuple(int(v) for v in q[12:16]))
            for q in linhas]


ESPEC = [
    ("CLIP_DARK_APANHAR_TICK_Q",
     "CLIP_APANHAR_TICK_Q", "impacto"),
    ("CLIP_DARK_APANH_AGACH_TICK_Q",
     "CLIP_APANHAR_AGACH_TICK_Q", "impacto"),
    ("CLIP_DARK_BLOQUEAR_TICK_Q",
     "CLIP_BLOQUEAR_TICK_Q", "defesa"),
    ("CLIP_DARK_BLOQUEAR_AGACH_TICK_Q",
     "CLIP_BLOQUEAR_AGACH_TICK_Q", "defesa"),
    ("CLIP_DARK_CAIR_CHAO_TICK_Q",
     "CLIP_CAIR_CHAO_Q", "cair"),
    ("CLIP_DARK_CAIR_KO_TICK_Q",
     "CLIP_CAIR_KO_Q", "cair"),
    ("CLIP_DARK_LEVANTAR_TICK_Q",
     "CLIP_LEVANTAR_Q", "levantar"),
]


def nivel(i, n, modo):
    """Forca do ajuste: cheia no meio/impacto,
    assentando nas emendas (igual as levas dos
    outros personagens)."""
    if modo == "cair":
        d = n - 1 - i
        return 0 if d < 2 else 1 if d < 6 else 2
    if modo == "levantar":
        d = min(i, n - 1 - i)
        return 0 if d == 0 else 1 if d < 3 else 2
    d = n - 1 - i
    return 0 if d == 0 else 1 if d < 3 else 2


def ajustar(tr, i, n, modo):
    dx, dy, ex, ey, inc = tr
    nv = nivel(i, n, modo)
    if nv == 0:
        return list(tr)
    if modo == "impacto":
        # tomba mais fundo no meio (incl-1, igual
        # ao apanhar aereo dele), corpo estreito
        # de magrinho, volta subindo leve
        return [dx, dy - (1 if nv == 1 else 0),
                max(ex - 1, 86), ey + (1 if nv == 1 else 0),
                inc - 1]
    if modo == "defesa":
        # garra segurando: estreito e firme,
        # recua 1 de incl, assenta subindo no fim
        return [dx, dy - (1 if nv == 1 else 0),
                max(ex - 1, 86), ey, inc - 1]
    if modo == "cair":
        # cai tombando fundo e assenta no chao
        # (dy+1), estreito; respira no deitado
        resp = [0, 0, 1, 1, 0, 0, -1, -1][i % 8]
        return [dx, dy + 1, max(ex - 1, 86),
                max(ey - 1, 86), inc - 1 + (resp if nv == 2
                                           else 0)]
    # levantar: sobe leve esticando, garra a
    # frente (incl+1), sem sair do timer real
    return [dx, dy - 1, max(ex - 1, 86),
            ey + 1, inc + 1]


def gerar(fonte_nome, modo):
    fonte = ler(fonte_nome)
    out = []
    for i, q in enumerate(fonte):
        out.append(dict(frame=q["frame"], ticks=1,
                        tr=ajustar(q["tr"], i,
                                   len(fonte), modo),
                        smear=q["smear"],
                        hurt=q["hurt"], hit=(0, 0, 0, 0)))
    # nenhum tempo congela igual ao anterior
    for i in range(1, len(out)):
        if out[i]["tr"] == out[i - 1]["tr"]:
            out[i]["tr"][3] += 1 if i % 2 else -1
    for i in range(1, len(out)):
        assert out[i]["tr"] != out[i - 1]["tr"], i
    # magrinho: escX nunca acima da fonte
    for q, f in zip(out, fonte):
        assert q["tr"][2] <= f["tr"][2]
        assert q["frame"] == f["frame"]
        assert q["hurt"] == f["hurt"]
        assert q["smear"] == f["smear"]
    # 0.151.0 transicoes (so o frame muda)
    v151 = {"CLIP_APANHAR_TICK_Q": [(3, "FR_HIT", "FR_APANHAR_FUNDO")],
            "CLIP_BLOQUEAR_TICK_Q": [(0, "FR_GUARDA3", "FR_BLOQUEAR_INICIO"),
                                     (15, "FR_IDLE_MEIO", "FR_BLOQUEAR_RETORNO")],
            "CLIP_CAIR_CHAO_Q": [(0, "FR_CAIR2", "FR_CAIR_TOMBANDO")],
            "CLIP_CAIR_KO_Q": [(3, "FR_CAIR2", "FR_CAIR_TOMBANDO")],
            "CLIP_LEVANTAR_Q": [(3, "FR_LEVANTAR", "FR_LEVANTAR_MEIO2")]}
    for idx, velho, novo in v151.get(fonte_nome, []):
        assert out[idx]["frame"] in (velho, novo), (fonte_nome, idx)
        out[idx]["frame"] = novo
    return out


def imprimir(nome, linhas):
    print(f"static const ClipQuadro {nome}"
          f"[{len(linhas)}]={{")
    for dec, q in enumerate(linhas):
        h = q["hurt"]
        print(" CQ(%s,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,"
              "0,0,0,0)%s" % (
                  q["frame"], q["ticks"], q["tr"][0],
                  q["tr"][1], q["tr"][2], q["tr"][3],
                  q["tr"][4], q["smear"], h[0], h[1],
                  h[2], h[3],
                  "," if dec < len(linhas) - 1
                  else "};"))


if __name__ == "__main__":
    for nome, fonte, modo in ESPEC:
        imprimir(nome, gerar(fonte, modo))
