#!/usr/bin/env python3
"""0.126.0 DESENHO NOVO DO DARKNESS (opcao D):
troca SO o frame (e o dx de eixo/escX de largura)
dos clips mais visiveis dele pelos frames novos
f60-f71 da folha D (tools/gerar_frames_darkness_d.py):
assinatura entrada 75/taunt 28/vitoria 27 (bracos
cruzados abrindo pras garras, como na folha),
idle 44 (cruzados respirando), garras 1/2/3 +
soco, especial/teleporte/passo/super/super-seq e
MAX. Ticks, dy, escY, inclinacao, smear e CAIXAS
(hurt/hit) de cada tick ficam IDENTICOS aos da
tabela anterior -- caixa identica tick a tick por
construcao, frame data/dano intactos. Os outros
5 lutadores nao aparecem aqui. Rodar uma vez sobre
a 0.125.0 (backup tools/main-antes-v126-*.bak)."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"

# frame novo -> correcao de dx (eixo do corpo fora
# do centro da imagem; ver gerar_frames_darkness_d)
DX = {60: -8, 61: -7, 62: -8, 63: -8, 64: -47,
      65: -10, 66: -7, 67: -7, 68: -8, 69: -47,
      70: -47, 71: -10}
NOME = {60: "FR_D_CRUZADO", 61: "FR_D_ABRINDO",
        62: "FR_D_GARRAS", 63: "FR_D_AGACHADO_GARRA",
        64: "FR_D_AVANCO", 65: "FR_D_CRUZADO2",
        66: "FR_D_MEIO_CRUZ_ABRE",
        67: "FR_D_MEIO_ABRE_GARRAS",
        68: "FR_D_MEIO_GARRAS_AGACH",
        69: "FR_D_MEIO_AGACH_AVANCO",
        70: "FR_D_MEIO_AVANCO_CRUZ",
        71: "FR_D_MEIO_CRUZADOS"}
# teto de escX: poses D largas (avanco/garras) nao
# esticam alem da leitura do golpe de sempre
ESCX_MAX = {64: 88, 69: 92, 70: 92, 62: 96, 63: 96,
            67: 97, 68: 97}


def seq(*trechos):
    out = []
    for frame, n in trechos:
        out += [frame] * n
    return out


# assinatura: a sequencia da folha D em ticks reais
ENTRADA = seq((60, 12), (66, 8), (61, 12), (67, 8),
              (62, 8), (68, 6), (63, 6), (69, 6),
              (64, 4), (70, 5))            # 75
TAUNT = seq((65, 6), (66, 4), (62, 6), (68, 4),
            (63, 4), (61, 2), (66, 2))     # 28
VITORIA = seq((65, 5), (66, 3), (62, 4), (68, 3),
              (63, 3), (69, 3), (64, 3),
              (70, 3))                     # 27 ciclo
assert len(ENTRADA) == 75 and len(TAUNT) == 28
assert len(VITORIA) == 27

IDLE_MAP = {"FR_IDLE": 60, "FR_GUARDA1": 71,
            "FR_IDLE2": 65, "FR_GUARDA2": 71,
            "FR_IDLE3": 60, "FR_IDLE_MEIO": 71,
            "FR_GUARDA3": 65}
ESP_MAP = {"FR_ESP_ANT": 62, "FR_ESP_MEIO": 68,
           "FR_ESP2": 63, "FR_ESP": 64,
           "FR_IDLE_MEIO": 65}
MAX_MAP = {"FR_IDLE_MEIO": 60, "FR_TAUNT_MEIO": 68,
           "FR_TAUNT": 62, "FR_TAUNT2": 63,
           "FR_VITORIA_MEIO": 70, "FR_PASSAGEM": 66,
           "FR_GUARDA3": 65, "FR_GUARDA1": 60}
# agachar do MAX fica no frame aprovado (pose baixa
# de verdade; a D nao tem essa pose)


def garra_map(frames):
    """Startup agacha/abre, ativo avanco de garra,
    recuperacao volta pelos intermediarios pros
    cruzados (mao sempre em garra, sem soco)."""
    out, fase = [], 0
    for f in frames:
        if f == "FR_SOCO":
            fase = 1
            out.append(64)
        elif fase == 0:
            out.append({"FR_SOCO_ANT": 63,
                        "FR_SOCO_MEIO": 69,
                        "FR_SOCO2": 69}[f])
        else:
            out.append({"FR_SOCO_MEIO": 70,
                        "FR_SOCO_ANT": 61,
                        "FR_IDLE_MEIO": 65}[f])
    return out


CQ_RE = re.compile(
    r"CQ\((\w+),(\d+),(-?\d+),(-?\d+),(\d+),(\d+),"
    r"(-?\d+),(\d+),(-?\d+),(-?\d+),(-?\d+),(-?\d+),"
    r"(-?\d+),(-?\d+),(-?\d+),(-?\d+)\)")


def transformar(texto, tabela, novos):
    m = re.search(rf"({tabela}\[\d+\]=\{{)(.*?)(\}};)",
                  texto, re.S)
    assert m, tabela
    linhas = list(CQ_RE.finditer(m.group(2)))
    assert len(linhas) == len(novos), (
        tabela, len(linhas), len(novos))
    partes, pos = [], 0
    for linha, novo in zip(linhas, novos):
        partes.append(m.group(2)[pos:linha.start()])
        q = list(linha.groups())
        if novo is not None:
            q[0] = NOME[novo]
            q[2] = str(int(q[2]) + DX[novo])
            if novo in ESCX_MAX:
                q[4] = str(min(int(q[4]), ESCX_MAX[novo]))
        partes.append("CQ(" + ",".join(q) + ")")
        pos = linha.end()
    partes.append(m.group(2)[pos:])
    return (texto[:m.start()] + m.group(1)
            + "".join(partes) + m.group(3)
            + texto[m.end():])


def frames_de(texto, tabela):
    m = re.search(rf"{tabela}\[\d+\]=\{{(.*?)\}};",
                  texto, re.S)
    return [q[0] for q in CQ_RE.findall(m.group(1))]


if __name__ == "__main__":
    texto = MAIN.read_text()
    texto = transformar(texto, "CLIP_DARK_ENTRADA_TICK_Q",
                        ENTRADA)
    texto = transformar(texto, "CLIP_DARK_TAUNT_TICK_Q",
                        TAUNT)
    texto = transformar(texto, "CLIP_DARK_VITORIA_TICK_Q",
                        VITORIA)
    for tabela, mapa in (
            ("CLIP_DARK_IDLE_TICK_Q", IDLE_MAP),
            ("CLIP_TREVA_TICK_Q", ESP_MAP),
            ("CLIP_TELEPORTE_TICK_Q", ESP_MAP),
            ("CLIP_PASSO_TICK_Q", ESP_MAP),
            ("CLIP_SUPER_TICK_Q", ESP_MAP),
            ("CLIP_SUPER_SEQ_TICK_Q", ESP_MAP),
            ("CLIP_DARK_MAX_TICK_Q", MAX_MAP)):
        novos = [mapa.get(f) for f in frames_de(texto, tabela)]
        texto = transformar(texto, tabela, novos)
    for tabela in ("CLIP_GARRA1_TICK_Q", "CLIP_GARRA2_TICK_Q",
                   "CLIP_GARRA3_TICK_Q",
                   "CLIP_DARK_SOCO_TICK_Q"):
        novos = garra_map(frames_de(texto, tabela))
        texto = transformar(texto, tabela, novos)
    MAIN.write_text(texto)
    print("clips do Darkness no desenho D aplicados")
