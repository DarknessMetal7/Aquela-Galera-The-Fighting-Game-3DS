#!/usr/bin/env python3
"""0.143.0 DESENHO NOVO DO MUSHI (6/6, opcao E
aprovada pelo Guigo em 2026-12-19 22:23: luz de
borda quente dourada, dramatica): troca SO o frame
(e o dx de eixo/escX de largura) dos clips mais
visiveis dele pelos frames novos mushi_f60-f71 da
folha E (tools/gerar_frames_mushi_e.py): assinatura
entrada 75/taunt 28/vitoria 27 (postura de judo de
maos abertas -> preparo agachado -> pegada
segurando/girando -> solta com palma estendida ->
retorno -> guarda, como na folha), idle 44 (guarda
respirando), soco (palma de judo), tremor/
arremesso/agarrao, postura (assinatura segurada),
super/super-seq (JUDO QUE JOGA LONGE) e MAX.
Chute/andar/pular/apanhar/cair ficam nas poses
aprovadas harmonizadas pra direcao E (a folha nao
tem essas poses; nao inventar). Ticks, dy, escY,
inclinacao, smear e CAIXAS (hurt/hit) de cada tick
ficam IDENTICOS aos da tabela anterior -- caixa
identica tick a tick por construcao, frame data/
dano intactos. Assombrado forma-Mushi herda pelo
quem==4. Os outros 5 lutadores nao aparecem aqui.
Rodar uma vez sobre a 0.142.0 (backup
tools/main-antes-v143-mushi-desenho-e.c.bak)."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"

# frame novo (enum 120-131) -> correcao de dx
# (eixo do corpo fora do centro; ver
# gerar_frames_mushi_e; na pegada o eixo fica a
# direita porque a perna estendida vai pra tras)
DX = {120: -6, 121: 9, 122: -19, 123: 2, 124: -9,
      125: 3, 126: 2, 127: -10, 128: -6, 129: 2,
      130: 4, 131: -14}
NOME = {120: "FR_ME_ASSINATURA", 121: "FR_ME_PREPARO",
        122: "FR_ME_PEGADA", 123: "FR_ME_SOLTA",
        124: "FR_ME_RETORNO", 125: "FR_ME_GUARDA",
        126: "FR_ME_MEIO_ASSIN_PREP",
        127: "FR_ME_MEIO_PREP_PEGADA",
        128: "FR_ME_MEIO_PEGADA_SOLTA",
        129: "FR_ME_MEIO_SOLTA_RETORNO",
        130: "FR_ME_MEIO_RETORNO_GUARDA",
        131: "FR_ME_MEIO_GUARDA_ASSIN"}
# fator de escX: solta larga (223px de fonte com o
# braco estendido; meio 219px) escala proporcional,
# sem esticar alem da leitura do golpe de sempre
ESCX_MAX = {123: 78, 129: 80}


def seq(*trechos):
    out = []
    for frame, n in trechos:
        out += [frame] * n
    return out


# assinatura: a sequencia da folha E em ticks reais
ENTRADA = seq((120, 12), (126, 8), (121, 10), (127, 8),
              (122, 8), (128, 6), (123, 5), (129, 5),
              (124, 5), (130, 4), (125, 4))      # 75
TAUNT = seq((125, 4), (131, 4), (120, 8), (126, 3),
            (121, 5), (126, 4))                 # 28
VITORIA = seq((125, 4), (131, 3), (120, 5), (126, 3),
              (121, 3), (127, 3), (122, 3),
              (128, 3))                        # 27 ciclo
# postura de judo: guarda -> assinatura segurada
# (maos abertas) -> guarda, nos 19 ticks de sempre
POSTURA = seq((131, 2), (120, 10), (131, 3),
              (125, 4))                        # 19
assert len(ENTRADA) == 75 and len(TAUNT) == 28
assert len(VITORIA) == 27 and len(POSTURA) == 19

IDLE_MAP = {"FR_IDLE": 125, "FR_GUARDA1": 130,
            "FR_IDLE2": 125, "FR_GUARDA2": 131,
            "FR_IDLE3": 125, "FR_IDLE_MEIO": 130,
            "FR_GUARDA3": 131}
MAX_MAP = {"FR_IDLE_MEIO": 125, "FR_TAUNT_MEIO": 131,
           "FR_TAUNT": 120, "FR_TAUNT2": 121,
           "FR_VITORIA_MEIO": 127, "FR_PASSAGEM": 126,
           "FR_GUARDA3": 123, "FR_GUARDA1": 125}
# agachar do MAX fica no frame aprovado limpo
# (pose baixa de verdade; a E nao tem essa pose)


def soco_map(frames):
    """Soco vira palma de judo: guarda -> meio ->
    assinatura maos abertas -> solta palma
    estendida -> retorno -> guarda, pela fase."""
    out, fase = [], 0
    for f in frames:
        if f == "FR_SOCO":
            fase = 1
            out.append(123)
        elif f == "FR_SOCO2":
            out.append(120)
        elif f == "FR_SOCO_MEIO":
            out.append(129 if fase else 131)
        elif f == "FR_SOCO_ANT":
            out.append(124 if fase else 125)
        elif f == "FR_IDLE_MEIO":
            out.append(125)
        else:
            raise AssertionError(f)
    return out


def esp_map(frames):
    """Familia especial (tremor/arremesso/agarrao/
    super/super-seq): preparo agachado buscando a
    pegada -> pegada segurando -> solta com palma
    estendida (joga longe) -> retorno -> guarda,
    pela fase do golpe. FR_ESP_ANT de recuperacao
    (seguido de idle/meio) vira retorno; o de
    startup vira preparo -- e o que separa os
    ciclos do super-seq da recuperacao final."""
    out, fase = [], 0
    for i, f in enumerate(frames):
        prox = next((g for g in frames[i + 1:]
                     if g != f), None)
        if f == "FR_ESP":
            fase = 1
            out.append(123)
        elif f == "FR_ESP2":
            out.append(123 if fase else 122)
        elif f == "FR_ESP_ANT":
            if fase and prox in ("FR_IDLE_MEIO",
                                 "FR_ESP_MEIO"):
                out.append(124)
            else:
                fase = 0
                out.append(121)
        elif f == "FR_ESP_MEIO":
            out.append(129 if fase else 127)
        elif f == "FR_IDLE_MEIO":
            out.append(125)
        else:
            raise AssertionError(f)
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
                q[4] = str(int(int(q[4])
                                 * ESCX_MAX[novo] / 100))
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
    texto = transformar(texto, "CLIP_MUSHI_ENTRADA_TICK_Q",
                        ENTRADA)
    texto = transformar(texto, "CLIP_MUSHI_TAUNT_TICK_Q",
                        TAUNT)
    texto = transformar(texto, "CLIP_MUSHI_VITORIA_TICK_Q",
                        VITORIA)
    texto = transformar(texto, "CLIP_MUSHI_POSTURA_TICK_Q",
                        POSTURA)
    for tabela, mapa in (
            ("CLIP_MUSHI_IDLE_TICK_Q", IDLE_MAP),
            ("CLIP_MUSHI_MAX_TICK_Q", MAX_MAP)):
        novos = [mapa.get(f) for f in frames_de(texto, tabela)]
        texto = transformar(texto, tabela, novos)
    texto = transformar(
        texto, "CLIP_MUSHI_SOCO_TICK_Q",
        soco_map(frames_de(texto, "CLIP_MUSHI_SOCO_TICK_Q")))
    for tabela in ("CLIP_MUSHI_TREMOR_TICK_Q",
                   "CLIP_MUSHI_ARREMESSO_TICK_Q",
                   "CLIP_MUSHI_AGARRAO_TICK_Q",
                   "CLIP_MUSHI_SUPER_TICK_Q",
                   "CLIP_MUSHI_SUPER_SEQ_TICK_Q"):
        novos = esp_map(frames_de(texto, tabela))
        texto = transformar(texto, tabela, novos)
    MAIN.write_text(texto)
    print("clips do Mushi no desenho E aplicados")
