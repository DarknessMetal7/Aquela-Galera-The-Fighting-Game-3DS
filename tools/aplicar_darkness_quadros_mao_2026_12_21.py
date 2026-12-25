#!/usr/bin/env python3
"""Liga os quadros intermediarios do Darkness (3DS,
2026-12-21) nos clips proprios dele onde a mesma pose
repetia em sequencia. SO o token do frame muda em cada
CQ: ticks/dx/dy/escala/inclinacao/smear/hurt/hit de cada
subquadro ficam identicos (frame data/dano/caixas/super/
save 3 slots/PvP/replay/SOCD/Terror intactos por
construcao).

FR_D_GARRAS_AGACH_MAO = darkness_f19 repintado: intermediario
          garras->agachado da folha D (sem efeito roxo).
FR_D_CRUZADO2_MAO = darkness_f39 repintado: intermediario do
          cruzado2 da folha D (sem esfera roxa).
Os dois tokens so aparecem em clips do estilo Darkness;
f19/f39 dos outros lutadores nao foram tocados.
O resto reaproveita frames distintos ja existentes da
mesma familia de pose (agachar/levantar/cair/idle-meio).
"""
import re
from pathlib import Path

MAIN = Path(__file__).resolve().parent.parent / "source" / "main.c"

ESP, ESP2 = "FR_D_GARRAS_AGACH_MAO", "FR_D_CRUZADO2_MAO"
# clip -> {indice do subquadro: frame novo}
TROCAS = {
    "CLIP_GARRA1_TICK": {16: ESP2},
    "CLIP_GARRA2_TICK": {17: ESP2},
    "CLIP_GARRA3_TICK": {22: ESP2, 24: ESP2},
    "CLIP_DARK_SOCO_TICK": {1: ESP, 13: ESP2},
    "CLIP_TREVA_TICK": {1: ESP, 7: ESP, 14: ESP, 22: ESP,
                        26: ESP2, 28: ESP2},
    "CLIP_TELEPORTE_TICK": {3: ESP, 8: ESP, 11: ESP},
    "CLIP_PASSO_TICK": {5: ESP, 9: ESP, 11: ESP, 14: ESP2},
    "CLIP_SUPER_TICK": {1: ESP, 7: ESP, 9: ESP, 19: ESP,
                        21: ESP, 26: ESP, 29: ESP, 32: ESP,
                        38: ESP2, 41: ESP2, 44: ESP2},
    "CLIP_DARK_ENTRADA_TICK": {42: ESP, 45: ESP, 56: ESP,
                               58: ESP},
    "CLIP_DARK_TAUNT_TICK": {2: ESP2, 4: ESP2, 12: ESP,
                             21: ESP},
    "CLIP_DARK_VITORIA_TICK": {2: ESP2, 9: ESP, 16: ESP},
    "CLIP_DARK_IDLE_TICK": {7: ESP2, 19: ESP2, 21: ESP2,
                            37: ESP2},
    "CLIP_DARK_MAX_TICK": {8: ESP, 11: ESP},
    "CLIP_DARK_ESQUIVA_TICK": {
        1: "FR_AGACHAR_INICIO", 2: "FR_AGACHAR_MEIO",
        3: "FR_CAIR_MEIO", 5: "FR_AGACHAR_MEIO",
        6: "FR_AGACHAR", 8: "FR_AGACHAR_MEIO",
        10: "FR_LEVANTAR_MEIO2", 11: "FR_LEVANTAR_MEIO",
        13: "FR_LEVANTAR_MEIO", 15: "FR_AGACHAR_MEIO",
        17: "FR_AGACHAR", 20: "FR_LEVANTAR_MEIO",
        25: "FR_IDLE_MEIO"},
    "CLIP_DARK_ROLAMENTO_TICK": {7: "FR_CAIR",
                                 15: "FR_LEVANTAR_MEIO2"},
    "CLIP_DARK_DASH_TRAS_TICK": {1: "FR_AGACHAR_MEIO",
                                 5: "FR_CAIR_MEIO",
                                 7: "FR_PULO_MEIO",
                                 10: "FR_AGACHAR_MEIO"},
    "CLIP_DARK_CHUTE_TICK": {20: "FR_D_MEIO_CRUZADOS",
                             22: ESP2},
    "CLIP_DARK_ANDAR_TICK": {2: "FR_ANDAR_MEIO",
                             9: "FR_ANDAR_MEIO",
                             17: "FR_ANDAR_MEIO",
                             24: "FR_ANDAR_MEIO"},
    "CLIP_DARK_BLOQUEAR_AGACH_TICK": {4: "FR_BLOQUEAR_INICIO",
                                      13: "FR_AGACHAR_INICIO"},
    "CLIP_DARK_APANH_AGACH_TICK": {3: "FR_AGACHAR_INICIO",
                                   14: "FR_AGACHAR_RETORNO"},
    "CLIP_DARK_VIRAR_AGACH_TICK": {0: "FR_AGACHAR_INICIO",
                                   4: "FR_AGACHAR_RETORNO"},
    "CLIP_DARK_CAIR_CHAO_TICK": {20: "FR_CAIR_MEIO",
                                 28: "FR_CAIR_MEIO"},
    "CLIP_DARK_TONTO_TICK": {1: "FR_APANHAR_MEIO",
                             19: "FR_IDLE_MEIO"},
}
# super sequencial: meio das sequencias longas de
# garras/agachado/cruzado2 ganha o intermediario
SUPER_SEQ_ALVO = {"FR_D_GARRAS": ESP,
                  "FR_D_AGACHADO_GARRA": ESP,
                  "FR_D_CRUZADO2": ESP2}


def trocar_clip(corpo, trocas):
    partes = re.split(r"(CQ\(FR_\w+)", corpo)
    # partes impares sao os CQ(FR_* na ordem
    idx = -1
    for i in range(1, len(partes), 2):
        idx += 1
        if idx in trocas:
            partes[i] = "CQ(" + trocas[idx]
    assert idx + 1 >= max(trocas) + 1
    return "".join(partes)


def trocas_super_seq(corpo):
    toks = re.findall(r"CQ\((FR_\w+)", corpo)
    trocas, i = {}, 0
    while i < len(toks):
        j = i
        while j < len(toks) and toks[j] == toks[i]:
            j += 1
        if toks[i] in SUPER_SEQ_ALVO and j - i >= 3:
            for k in range(i + 1, j - 1, 2):
                trocas[k] = SUPER_SEQ_ALVO[toks[i]]
        i = j
    return trocas


def main():
    s = MAIN.read_text()
    total = 0
    for nome, trocas in list(TROCAS.items()):
        padrao = re.compile(
            r"(static const ClipQuadro " + nome +
            r"_Q\[\d+\]=\{)(.*?)(\};)", re.S)
        m = padrao.search(s)
        assert m, nome
        novo = trocar_clip(m.group(2), trocas)
        s = s[:m.start(2)] + novo + s[m.end(2):]
        total += len(trocas)
        print(nome, len(trocas), "subquadros com quadro novo")
    nome = "CLIP_SUPER_SEQ_TICK"
    padrao = re.compile(
        r"(static const ClipQuadro " + nome +
        r"_Q\[\d+\]=\{)(.*?)(\};)", re.S)
    m = padrao.search(s)
    trocas = trocas_super_seq(m.group(2))
    novo = trocar_clip(m.group(2), trocas)
    s = s[:m.start(2)] + novo + s[m.end(2):]
    total += len(trocas)
    print(nome, len(trocas), "subquadros com quadro novo")
    # Sombra forma padrao acompanha a esquiva nova
    velho = ("  return pose==FR_CAIR2?FR_SD_CAIR2:\n"
             "   pose==FR_LEVANTAR?FR_SD_AGACHAR_RETORNO:\n"
             "   pose==FR_IDLE2?FR_SD_GUARDA:FR_SD_AGACHAR;")
    novo_txt = ("  return pose==FR_CAIR2||pose==FR_CAIR_MEIO?\n"
                "   FR_SD_CAIR2:\n"
                "   pose==FR_LEVANTAR||pose==FR_LEVANTAR_MEIO||\n"
                "   pose==FR_LEVANTAR_MEIO2?\n"
                "   FR_SD_AGACHAR_RETORNO:\n"
                "   pose==FR_IDLE2||pose==FR_IDLE_MEIO?\n"
                "   FR_SD_GUARDA:FR_SD_AGACHAR;")
    if velho in s:
        s = s.replace(velho, novo_txt)
        print("sombraFrameDoEstado esquiva: meios mapeados")
    MAIN.write_text(s)
    print("total", total, "subquadros religados")


if __name__ == "__main__":
    main()
