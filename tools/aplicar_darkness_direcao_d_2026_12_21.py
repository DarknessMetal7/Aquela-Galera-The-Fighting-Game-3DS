#!/usr/bin/env python3
"""Liga meios distintos da familia D nos clips do
Darkness onde a mesma pose repetia em sequencia
(2026-12-21, direcao D aprovada pelo Guigo).
ESPECIAIS PRIMEIRO (garra1/2/3, treva, teleporte,
passo, super, super sequencial, soco, chute),
depois idle/entrada/taunt/vitoria/cair/K.O.
SO o token do frame muda em cada CQ: ticks/dx/dy/
escala/inclinacao/smear/hurt/hit identicos (frame
data/dano/caixas/save 3 slots/PvP/replay/SOCD/
Terror intactos por construcao). Nenhum frame novo
de atlas: meios D ja existentes (f66-f71, f19/f39
da leva anterior) e poses vizinhas da mesma familia.
Idempotente a partir do backup datado.
"""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source" / "main.c"
BACKUP = (BASE / "tools" / "backup-darkness-direcao-d-2026-12-21"
          / "source" / "main.c")

G = "FR_D_MEIO_GARRAS_AGACH"
A = "FR_D_MEIO_AGACH_AVANCO"
C = "FR_D_MEIO_CRUZ_ABRE"
B = "FR_D_MEIO_ABRE_GARRAS"
M = "FR_D_MEIO_CRUZADOS"
MAO = "FR_D_GARRAS_AGACH_MAO"

TROCAS = {
    # --- especiais primeiro ---
    "CLIP_GARRA1_TICK": {13: C},
    "CLIP_GARRA2_TICK": {14: C},
    "CLIP_GARRA3_TICK": {17: C},
    "CLIP_TREVA_TICK": {11: A, 18: MAO},
    "CLIP_TELEPORTE_TICK": {0: B, 15: C},
    "CLIP_PASSO_TICK": {1: B},
    "CLIP_SUPER_TICK": {4: MAO, 13: A, 37: M, 40: C},
    "CLIP_SUPER_SEQ_TICK": {19: G, 28: G, 37: G, 46: G,
                            82: M},
    "CLIP_DARK_SOCO_TICK": {2: G, 11: C},
    "CLIP_DARK_CHUTE_TICK": {23: "FR_D_CRUZADO2"},
    # --- idle/entrada/taunt/vitoria/cair/K.O. ---
    "CLIP_DARK_IDLE_TICK": {41: "FR_D_CRUZADO"},
    "CLIP_DARK_ENTRADA_TICK": {4: M, 8: M, 14: "FR_D_CRUZADO",
                               24: B, 36: "FR_D_GARRAS",
                               50: "FR_D_AGACHADO_GARRA",
                               63: "FR_D_AVANCO",
                               72: "FR_D_AVANCO"},
    "CLIP_DARK_TAUNT_TICK": {8: "FR_D_ABRINDO", 13: B,
                             18: "FR_D_AGACHADO_GARRA"},
    "CLIP_DARK_VITORIA_TICK": {6: "FR_D_ABRINDO"},
    "CLIP_DARK_CAIR_CHAO_TICK": {12: "FR_CAIR_MEIO"},
    "CLIP_DARK_CAIR_KO_TICK": {1: "FR_APANHAR_FUNDO",
                               10: "FR_CAIR_TOMBANDO"},
}


def trocar_clip(corpo, trocas):
    partes = re.split(r"(CQ\(FR_\w+)", corpo)
    idx = -1
    for i in range(1, len(partes), 2):
        idx += 1
        if idx in trocas:
            partes[i] = "CQ(" + trocas[idx]
    assert idx + 1 >= max(trocas) + 1
    return "".join(partes)


if __name__ == "__main__":
    s = BACKUP.read_text()
    total = 0
    for nome, trocas in TROCAS.items():
        padrao = re.compile(
            r"(static const ClipQuadro " + nome +
            r"_Q\[\d+\]=\{)(.*?)(\};)", re.S)
        m = padrao.search(s)
        assert m, nome
        novo = trocar_clip(m.group(2), trocas)
        s = s[:m.start(2)] + novo + s[m.end(2):]
        total += len(trocas)
        print(nome, len(trocas), "tokens")
    MAIN.write_text(s)
    print("total", total, "subquadros religados (so token)")
