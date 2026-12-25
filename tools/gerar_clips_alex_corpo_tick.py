#!/usr/bin/env python3
"""Gera as tabelas VISUAIS tick a tick 0.106.0 do
CORPO/TRANSICOES/ASSINATURA do Alex (entrada,
taunt, vitoria, agachar<->em pe, troca de postura
no blockstun, idle, MAX, tonto, andar, correr,
pulo, pouso, rolamento, recuperacao aerea, virar
contextual x4, dash frente/tras, skid, esquiva
rolando, queda pendente, apanhar aereo, apanhar,
apanhar agachado, bloquear, bloquear agachado,
cair no chao, cair K.O. e levantar): 31 clips,
648 tempos de 1 tick (idle 29 no relogio real
dele, tIdle 5 = vel 71, ciclo da base de 29
ticks; pulo 26 pelo impulso de 2 ticks dele,
MECANICAS puloImpulso=2). A hurtbox e o smear de
cada tempo copiam os do clip tick equivalente que
ja existia (o do Darkness 0.90-0.93 ou o generico
0.84-0.87; idle/pulo copiam o degrau da base no
tempo real dele), entao a caixa real -- que le o
clip BASE em quadroBaseAtual -- fica IDENTICA
tick a tick e a hitbox da tabela visual e zero.
So a transformacao muda, com a leitura rapida/
baixa/dramatica dele (ritmo tipo Lin, sem copiar
SNK: dy+1 abaixando, escX-1/-2 estreitando sem
alargar alem da proporcao magrinha do Darkness,
escY-1 agachando, incl mais fundo pra frente;
giro com fundo ainda mais fechado tipo dissolve;
pulo agacha fundo no impulso curto), assentando
nas emendas (taper nos ultimos tempos). Bandana
azul, poser do rock, dramatico, nao musculoso,
sem paleto/chapeu e sem camisa de metal: so
frames aprovados limpos da fonte, sem editar
sprite (a estampa do sprite aprovado segue
pendencia de arte do Guigo). Nenhum frame/PNG
novo. Imprime as tabelas CQ(...) pra colar em
source/main.c; nao edita nada sozinho.
Recombinacao fina sobre poses aprovadas, NAO
desenho a mao quadro a quadro KOF 2002."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
# 0.126.0: a fonte (clips do Darkness) congelou no
# backup pre-desenho-D -- o desenho novo e SO do
# Darkness (1/6); os outros derivaram das poses
# aprovadas da 0.125.0 e nao mudam nesta leva
D = (BASE / "tools"
     / "main-antes-v126-darkness-desenho-d.c.bak"
     ).read_text()


def ler(nome):
    m = re.search(rf"{nome}\[(\d+)\]=\{{(.*?)\}};", D, re.S)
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


# (clip novo, clip fonte tick equivalente, modo, loop)
ESPEC = [
    ("CLIP_ALEX_ENTRADA_TICK_Q",
     "CLIP_DARK_ENTRADA_TICK_Q", "assinatura", 0),
    ("CLIP_ALEX_TAUNT_TICK_Q",
     "CLIP_DARK_TAUNT_TICK_Q", "assinatura", 0),
    ("CLIP_ALEX_VITORIA_TICK_Q",
     "CLIP_DARK_VITORIA_TICK_Q", "ciclo", 1),
    ("CLIP_ALEX_AGACHAR_TICK_Q",
     "CLIP_DARK_AGACHAR_TICK_Q", "agachar", 0),
    ("CLIP_ALEX_BLOQ_TROCA_TICK_Q",
     "CLIP_DARK_BLOQ_TROCA_TICK_Q", "postura", 0),
    ("CLIP_ALEX_IDLE_TICK_Q",
     "CLIP_DARK_IDLE_TICK_Q", "ciclo", 1),
    ("CLIP_ALEX_MAX_TICK_Q",
     "CLIP_DARK_MAX_TICK_Q", "impacto", 0),
    ("CLIP_ALEX_TONTO_TICK_Q",
     "CLIP_DARK_TONTO_TICK_Q", "tonto", 1),
    ("CLIP_ALEX_ANDAR_TICK_Q",
     "CLIP_DARK_ANDAR_TICK_Q", "passo", 1),
    ("CLIP_ALEX_CORRER_TICK_Q",
     "CLIP_DARK_CORRER_TICK_Q", "passo", 1),
    ("CLIP_ALEX_PULAR_TICK_Q",
     "CLIP_DARK_PULAR_TICK_Q", "pular", 0),
    ("CLIP_ALEX_POUSO_TICK_Q",
     "CLIP_DARK_POUSO_TICK_Q", "pouso", 0),
    ("CLIP_ALEX_ROLAMENTO_TICK_Q",
     "CLIP_DARK_ROLAMENTO_TICK_Q", "emenda", 0),
    ("CLIP_ALEX_REC_AEREA_TICK_Q",
     "CLIP_DARK_REC_AEREA_TICK_Q", "emenda", 0),
    ("CLIP_ALEX_VIRAR_TICK_Q",
     "CLIP_DARK_VIRAR_TICK_Q", "virar", 0),
    ("CLIP_ALEX_VIRAR_ANDAR_TICK_Q",
     "CLIP_DARK_VIRAR_ANDAR_TICK_Q", "virar", 0),
    ("CLIP_ALEX_VIRAR_CORRER_TICK_Q",
     "CLIP_DARK_VIRAR_CORRER_TICK_Q", "virar", 0),
    ("CLIP_ALEX_VIRAR_AGACH_TICK_Q",
     "CLIP_DARK_VIRAR_AGACH_TICK_Q", "virar", 0),
    ("CLIP_ALEX_DASH_FRENTE_TICK_Q",
     "CLIP_DARK_DASH_FRENTE_TICK_Q", "dash_frente", 0),
    ("CLIP_ALEX_DASH_TRAS_TICK_Q",
     "CLIP_DARK_DASH_TRAS_TICK_Q", "emenda", 0),
    ("CLIP_ALEX_SKID_TICK_Q",
     "CLIP_DARK_SKID_TICK_Q", "impacto", 0),
    ("CLIP_ALEX_ESQUIVA_TICK_Q",
     "CLIP_DARK_ESQUIVA_TICK_Q", "emenda", 0),
    ("CLIP_ALEX_QUEDA_PEND_TICK_Q",
     "CLIP_DARK_QUEDA_PEND_TICK_Q", "queda", 0),
    ("CLIP_ALEX_APANH_AR_TICK_Q",
     "CLIP_DARK_APANH_AR_TICK_Q", "impacto", 0),
    ("CLIP_ALEX_APANHAR_TICK_Q",
     "CLIP_APANHAR_TICK_Q", "impacto", 0),
    ("CLIP_ALEX_APANH_AGACH_TICK_Q",
     "CLIP_APANHAR_AGACH_TICK_Q", "impacto", 0),
    ("CLIP_ALEX_BLOQUEAR_TICK_Q",
     "CLIP_BLOQUEAR_TICK_Q", "impacto", 0),
    ("CLIP_ALEX_BLOQUEAR_AGACH_TICK_Q",
     "CLIP_BLOQUEAR_AGACH_TICK_Q", "impacto", 0),
    ("CLIP_ALEX_CAIR_CHAO_TICK_Q",
     "CLIP_CAIR_CHAO_Q", "cair", 0),
    ("CLIP_ALEX_CAIR_KO_TICK_Q",
     "CLIP_CAIR_KO_Q", "cair", 0),
    ("CLIP_ALEX_LEVANTAR_TICK_Q",
     "CLIP_LEVANTAR_Q", "emenda", 0),
]


def nivel(i, n, modo):
    """Forca do ajuste leve (0, 1 ou 2) no tempo
    i: cheia no meio/impacto, assentando nas
    emendas pra nao saltar pro clip seguinte."""
    if modo in ("ciclo", "tonto", "passo", "postura",
                "queda"):
        return 2
    if modo == "assinatura":
        d = min(i, n - 1 - i)
        return 0 if d == 0 else 1 if d < 4 else 2
    if modo == "agachar":
        return 0 if i == 0 else 1 if i < 4 else 2
    if modo in ("impacto", "pouso"):
        d = n - 1 - i
        return 0 if d == 0 else 1 if d < 3 else 2
    if modo == "cair":
        d = n - 1 - i
        return 0 if d < 2 else 1 if d < 6 else 2
    if modo == "emenda":
        d = min(i, n - 1 - i)
        return 0 if d == 0 else 1 if d < 3 else 2
    if modo == "dash_frente":
        d = n - 1 - i
        return 0 if i == 0 or d == 0 else 1 if d < 3 else 2
    return 2


def ajustar(tr, i, n, modo):
    dx, dy, ex, ey, inc = tr
    nv = nivel(i, n, modo)
    if modo == "virar":
        # giro dramatico: fundo (tempos 2-3) ainda
        # mais fechado e baixo, tipo dissolve do
        # sumico, sem alargar o corpo
        fundo = i in (2, 3)
        return [dx, dy + 1,
                ex - (4 if fundo else 2), ey - 1, inc]
    if nv == 0:
        return list(tr)
    meio = nv == 1
    if modo in ("ciclo", "tonto", "passo"):
        ex -= 1
        ey -= 1
        dy += 1
        inc += 1
        return [dx, dy, max(ex, 88), max(ey, 88), inc]
    # modos com impacto/emenda: baixo assentando
    ex -= 1 if meio else 2
    ey -= 1
    dy += 1
    inc += 1
    if modo == "queda" and not meio:
        dx -= 1  # queda dramatica: some pra tras
    if modo == "pouso" and i == 0:
        ex -= 1
        ey -= 1
        dy += 1  # pouso dele afunda fundo e levanta
    return [dx, dy, max(ex, 86), max(ey, 86), inc]


def respirar(out, ciclo=False):
    """Nenhum tempo congela igual ao anterior: onde
    o ajuste repetiria a transformacao, escY
    respira +-1 (igual aos geradores anteriores)."""
    for i in range(1, len(out)):
        if out[i]["tr"] == out[i - 1]["tr"]:
            out[i]["tr"][3] += 1 if i % 2 else -1
    if ciclo and out[0]["tr"] == out[-1]["tr"]:
        out[-1]["tr"][3] += 1
    for i in range(1, len(out)):
        assert out[i]["tr"] != out[i - 1]["tr"], i
    if ciclo:
        assert out[0]["tr"] != out[-1]["tr"]


def pular(fonte):
    """26 tempos: impulso de 2 ticks dele
    (puloImpulso=2; hurtbox q0/q1 da base nos 2
    tempos do impulso, igual ao quadroBaseAtual)
    agachando fundo e estreito + as 8 faixas de
    vy x3 da fonte (tempos 3..26 dela) com leitura
    baixa/rapida no ar (escX-1, dy+1, incl+1)."""
    out = []
    # fonte Darkness: 3 tempos de impulso + 24 de ar;
    # o Alex usa 2 de impulso (q0 da base e o fundo
    # agachado q1) e as mesmas 24 faixas de ar
    impulso = [fonte[0], fonte[2]]
    for q in impulso:
        dx, dy, ex, ey, inc = q["tr"]
        tr = [dx, dy + 2, max(ex - 3, 86),
              max(ey - 2, 86), inc - 1]
        out.append(dict(frame=q["frame"], ticks=1, tr=tr,
                        smear=q["smear"], hurt=q["hurt"],
                        hit=(0, 0, 0, 0)))
    for q in fonte[3:]:
        dx, dy, ex, ey, inc = q["tr"]
        tr = [dx, dy + 1, max(ex - 1, 88),
              ey, inc + 1]
        out.append(dict(frame=q["frame"], ticks=1, tr=tr,
                        smear=q["smear"], hurt=q["hurt"],
                        hit=(0, 0, 0, 0)))
    respirar(out)
    return out


def idle(fonte_dark):
    """29 tempos: relogio real dele (tIdle 5 =
    vel 71; ciclo da base CLIP_IDLE soma 29 ticks
    nessa velocidade). Cada tempo copia frame/
    hurtbox/smear do degrau da base naquele tick
    (caixa identica) e a transformacao amostra o
    idle tick do Darkness no mesmo ponto do ciclo
    com a leitura baixa dele (guarda quicando)."""
    base = ler("CLIP_IDLE_Q")
    vel = 5 * 100 // 7
    degraus = []
    for q in base:
        degraus += [q] * max(1, q["ticks"] * vel // 100)
    assert len(degraus) == 29, len(degraus)
    fonte = []
    linhas = []
    for tt, q in enumerate(degraus):
        amostra = fonte_dark[tt * len(fonte_dark) // 29]
        fonte.append(dict(frame=q["frame"], ticks=1,
                          tr=list(amostra["tr"]),
                          smear=q["smear"],
                          hurt=q["hurt"],
                          hit=(0, 0, 0, 0)))
        linhas.append(dict(
            frame=q["frame"], ticks=1,
            tr=ajustar(amostra["tr"], tt, 29, "ciclo"),
            smear=q["smear"], hurt=q["hurt"],
            hit=(0, 0, 0, 0)))
    respirar(linhas, ciclo=True)
    return linhas, fonte


# 0.151.0 transicoes quadro a quadro: so o frame
# muda nestas posicoes (ticks/caixas identicos)
V151_TICK = {
    "CORRER_TICK_Q": [(8, "FR_CORRER3", "FR_CORRER_RETORNO"),
                      (17, "FR_CORRER3", "FR_CORRER_RETORNO")],
    "DASH_FRENTE_TICK_Q": [(12, "FR_CORRER3", "FR_CORRER_RETORNO")],
    "VIRAR_CORRER_TICK_Q": [(2, "FR_CORRER3", "FR_CORRER_RETORNO")],
    "AGACHAR_TICK_Q": [(1, "FR_GUARDA3", "FR_AGACHAR_INICIO"),
                       (29, "FR_AGACHAR", "FR_AGACHAR_RETORNO")],
    "BLOQUEAR_TICK_Q": [(0, "FR_GUARDA3", "FR_BLOQUEAR_INICIO"),
                        (15, "FR_IDLE_MEIO", "FR_BLOQUEAR_RETORNO")],
    "BLOQ_TROCA_TICK_Q": [(2, "FR_GUARDA3", "FR_AGACHAR_INICIO")],
    "PULAR_TICK_Q": [(0, "FR_AGACHAR2", "FR_PULAR_PREPARO")],
    "POUSO_TICK_Q": [(2, "FR_AGACHAR2", "FR_POUSO_MEIO")],
    "APANHAR_TICK_Q": [(3, "FR_HIT", "FR_APANHAR_FUNDO")],
    "APANH_AR_TICK_Q": [(3, "FR_APANHAR_MEIO", "FR_APANHAR_FUNDO")],
    "TONTO_TICK_Q": [(7, "FR_HIT", "FR_APANHAR_FUNDO"),
                     (30, "FR_HIT", "FR_APANHAR_FUNDO")],
    "CAIR_CHAO_TICK_Q": [(0, "FR_CAIR2", "FR_CAIR_TOMBANDO")],
    "CAIR_KO_TICK_Q": [(3, "FR_CAIR2", "FR_CAIR_TOMBANDO")],
    "QUEDA_PEND_TICK_Q": [(0, "FR_HIT3", "FR_CAIR_TOMBANDO")],
    "REC_AEREA_TICK_Q": [(0, "FR_CAIR2", "FR_CAIR_TOMBANDO")],
    "ROLAMENTO_TICK_Q": [(4, "FR_CAIR2", "FR_CAIR_TOMBANDO")],
    "LEVANTAR_TICK_Q": [(3, "FR_LEVANTAR", "FR_LEVANTAR_MEIO2")],
    "ESQUIVA_TICK_Q": [(23, "FR_LEVANTAR", "FR_AGACHAR_RETORNO")],
}


def aplicar_v151(nome, linhas):
    for suf, subs in sorted(V151_TICK.items(),
                            key=lambda kv: -len(kv[0])):
        if nome.endswith("_" + suf):
            for idx, velho, novo in subs:
                assert linhas[idx]["frame"] == velho, (nome, idx, linhas[idx]["frame"])
                linhas[idx]["frame"] = novo
            break
    return linhas


def gerar():
    """{nome_novo: (linhas, fonte, modo, loop)}"""
    res = {}
    for novo, fonte_nome, modo, loop in ESPEC:
        fonte = ler(fonte_nome)
        if modo == "pular":
            linhas = pular(fonte)
            fonte = [fonte[0], fonte[2]] + fonte[3:]
        elif novo == "CLIP_ALEX_IDLE_TICK_Q":
            linhas, fonte = idle(fonte)
        else:
            n = len(fonte)
            linhas = []
            for i, q in enumerate(fonte):
                frame = q["frame"]
                linhas.append(dict(
                    frame=frame, ticks=1,
                    tr=ajustar(q["tr"], i, n, modo),
                    smear=q["smear"], hurt=q["hurt"],
                    hit=(0, 0, 0, 0)))
            respirar(linhas, ciclo=bool(loop))
        aplicar_v151(novo, linhas)
        res[novo] = (linhas, fonte, modo, loop)
    return res


def imprimir(nome, linhas):
    print(f"static const ClipQuadro {nome}[{len(linhas)}]={{")
    for dec, q in enumerate(linhas):
        h = q["hurt"]
        print(" CQ(%s,1,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,"
              "0,0,0,0)%s" % (q["frame"], q["tr"][0],
                              q["tr"][1], q["tr"][2],
                              q["tr"][3], q["tr"][4],
                              q["smear"], h[0], h[1],
                              h[2], h[3],
                              "," if dec < len(linhas) - 1
                              else "};"))


if __name__ == "__main__":
    total = 0
    for nome, (linhas, _f, _m, _l) in gerar().items():
        total += len(linhas)
        imprimir(nome, linhas)
    print(f"/* total {total} subquadros */")
