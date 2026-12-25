#!/usr/bin/env python3
"""0.135.0 DESENHO NOVO DO BATUTA (2/6, opcao D
aprovada pelo Guigo em 2026-12-19 20:28): troca
SO o frame (e o dx de eixo/escX de largura) dos
clips mais visiveis dele pelos frames novos
batuta_f60-f71 da folha D
(tools/gerar_frames_batuta_d.py): assinatura
entrada 75/taunt 28/vitoria 27 (guarda ->
preparacao -> carga agachada -> punho estendido
-> retorno -> guarda, como na folha), idle 44
(guarda respirando), soco, Punho Sismico/
prensa/guarda/agarrão (familia especial), super/
super-seq e MAX. Chute/andar/pular/apanhar/cair
ficam nas poses aprovadas harmonizadas pra
paleta D (a folha nao tem essas poses; nao
inventar). Ticks, dy, escY, inclinacao, smear e
CAIXAS (hurt/hit) de cada tick ficam IDENTICOS
aos da tabela anterior -- caixa identica tick a
tick por construcao, frame data/dano intactos.
Assombrado forma-Batuta herda pelo quem==1. Os
outros 5 lutadores nao aparecem aqui. Rodar uma
vez sobre a 0.134.0 (backup
tools/main-antes-v135-batuta-desenho-d.c.bak)."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"

# frame novo (enum 72-83) -> correcao de dx (eixo
# do corpo fora do centro; ver gerar_frames_batuta_d)
DX = {72: -6, 73: -4, 74: -8, 75: 11, 76: 14,
      77: -5, 78: -3, 79: -6, 80: 13, 81: 8,
      82: -6, 83: -3}
NOME = {72: "FR_BD_GUARDA", 73: "FR_BD_PREPARO",
        74: "FR_BD_CARGA", 75: "FR_BD_PUNHO",
        76: "FR_BD_RETORNO", 77: "FR_BD_GUARDA2",
        78: "FR_BD_MEIO_GUARDA_PREP",
        79: "FR_BD_MEIO_PREP_CARGA",
        80: "FR_BD_MEIO_CARGA_PUNHO",
        81: "FR_BD_MEIO_PUNHO_RETORNO",
        82: "FR_BD_MEIO_RETORNO_GUARDA",
        83: "FR_BD_MEIO_GUARDAS"}
# teto de escX: poses D largas (punho/carga) nao
# esticam alem da leitura do golpe de sempre
ESCX_MAX = {75: 88, 76: 90, 80: 90, 81: 88,
            82: 90, 74: 94, 79: 97}


def seq(*trechos):
    out = []
    for frame, n in trechos:
        out += [frame] * n
    return out


# assinatura: a sequencia da folha D em ticks reais
ENTRADA = seq((72, 12), (78, 8), (73, 10), (79, 8),
              (74, 8), (80, 6), (75, 5), (81, 5),
              (76, 5), (82, 4), (77, 4))      # 75
TAUNT = seq((77, 5), (78, 4), (73, 6), (79, 4),
            (74, 4), (73, 2), (78, 3))        # 28
VITORIA = seq((77, 5), (78, 3), (73, 4), (79, 3),
              (74, 3), (80, 3), (75, 3),
              (81, 3))                        # 27 ciclo
assert len(ENTRADA) == 75 and len(TAUNT) == 28
assert len(VITORIA) == 27

IDLE_MAP = {"FR_IDLE": 72, "FR_GUARDA1": 83,
            "FR_IDLE2": 77, "FR_GUARDA2": 83,
            "FR_IDLE3": 72, "FR_IDLE_MEIO": 83,
            "FR_GUARDA3": 77}
# super/super-seq: ciclos de punho repetidos, mapa
# por nome (a recuperacao de um ciclo e a carga
# do proximo)
SUPER_MAP = {"FR_ESP_ANT": 73, "FR_ESP_MEIO": 79,
             "FR_ESP2": 74, "FR_ESP": 75,
             "FR_IDLE_MEIO": 77}
MAX_MAP = {"FR_IDLE_MEIO": 72, "FR_TAUNT_MEIO": 79,
           "FR_TAUNT": 73, "FR_TAUNT2": 74,
           "FR_VITORIA_MEIO": 81, "FR_PASSAGEM": 78,
           "FR_GUARDA3": 77, "FR_GUARDA1": 72}
# agachar do MAX fica no frame aprovado (pose baixa
# de verdade; a D nao tem essa pose)


def esp_map(frames):
    """Punho Sismico/especial unico: preparacao ->
    carga -> punho estendido (ativo) -> retorno ->
    guarda, pela fase do golpe."""
    out, fase = [], 0
    for f in frames:
        if f == "FR_ESP":
            fase = 1
            out.append(75)
        elif fase == 0:
            out.append({"FR_ESP_ANT": 73,
                        "FR_ESP_MEIO": 79,
                        "FR_ESP2": 74}[f])
        else:
            out.append({"FR_ESP2": 76,
                        "FR_ESP_MEIO": 82,
                        "FR_ESP_ANT": 78,
                        "FR_IDLE_MEIO": 77}[f])
    return out


def soco_map(frames):
    """Soco: meio-guarda -> preparacao -> meio-carga
    -> punho estendido (ativo) -> retorno -> guarda."""
    out, fase = [], 0
    for f in frames:
        if f == "FR_SOCO":
            fase = 1
            out.append(75)
        elif fase == 0:
            out.append({"FR_SOCO_ANT": 78,
                        "FR_SOCO_MEIO": 73,
                        "FR_SOCO2": 79}[f])
        else:
            out.append({"FR_SOCO_MEIO": 81,
                        "FR_SOCO_ANT": 82,
                        "FR_IDLE_MEIO": 77}[f])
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
    texto = transformar(texto, "CLIP_BATUTA_ENTRADA_TICK_Q",
                        ENTRADA)
    texto = transformar(texto, "CLIP_BATUTA_TAUNT_TICK_Q",
                        TAUNT)
    texto = transformar(texto, "CLIP_BATUTA_VITORIA_TICK_Q",
                        VITORIA)
    for tabela, mapa in (
            ("CLIP_BATUTA_IDLE_TICK_Q", IDLE_MAP),
            ("CLIP_BATUTA_SUPER_TICK_Q", SUPER_MAP),
            ("CLIP_BATUTA_SUPER_SEQ_TICK_Q", SUPER_MAP),
            ("CLIP_BATUTA_MAX_TICK_Q", MAX_MAP)):
        novos = [mapa.get(f) for f in frames_de(texto, tabela)]
        texto = transformar(texto, tabela, novos)
    for tabela in ("CLIP_BATUTA_PUNHO_TICK_Q",
                   "CLIP_BATUTA_PRENSA_TICK_Q",
                   "CLIP_BATUTA_GUARDA_TICK_Q",
                   "CLIP_BATUTA_AGARRAO_TICK_Q"):
        novos = esp_map(frames_de(texto, tabela))
        texto = transformar(texto, tabela, novos)
    texto = transformar(
        texto, "CLIP_BATUTA_SOCO_TICK_Q",
        soco_map(frames_de(texto, "CLIP_BATUTA_SOCO_TICK_Q")))
    MAIN.write_text(texto)
    print("clips do Batuta no desenho D aplicados")
