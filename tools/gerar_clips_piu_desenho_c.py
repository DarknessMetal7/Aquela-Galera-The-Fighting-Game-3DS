#!/usr/bin/env python3
"""0.141.0 DESENHO NOVO DO PIU (5/6, opcao C
aprovada pelo Guigo em 2026-12-19 21:47: sombras
mais profundas, um pouco mais escura/contrastada
que a D -- respeitar C): troca SO o frame (e o dx
de eixo/escX de largura) dos clips mais visiveis
dele pelos frames novos piu_f60-f71 da folha C
(tools/gerar_frames_piu_c.py): assinatura entrada
75/taunt 28/vitoria 27 (apontando o dedo relaxado
-> preparacao agachado -> golpe com nota -> ativo
com rastro -> retorno -> guarda, como na folha),
idle 29 (guarda respirando), soco/pandeiro, nota/
trompete, rima (assinatura apontando, bobo do
rap), super/super-seq (BEAT FINAL DA TURMA) e
MAX. Chute/andar/pular/apanhar/cair ficam nas
poses aprovadas harmonizadas pra paleta C (a
folha nao tem essas poses; nao inventar). As poses
sujas antigas FR_ESP (teclado grudado + notas,
f19) e FR_ESP2 (notas ao redor fora do golpe,
f39) saem de TODOS os clips do Piu: nota musical
so nos quadros do golpe C. Ticks, dy, escY,
inclinacao, smear e CAIXAS (hurt/hit) de cada
tick ficam IDENTICOS aos da tabela anterior --
caixa identica tick a tick por construcao, frame
data/dano intactos. Assombrado forma-Piu herda
pelo quem==3. Os outros 5 lutadores nao aparecem
aqui. Rodar uma vez sobre a 0.140.0 (backup
tools/main-antes-v141-piu-desenho-c.c.bak)."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"

# frame novo (enum 108-119) -> correcao de dx
# (eixo do corpo fora do centro; ver
# gerar_frames_piu_c; nos quadros largos do golpe
# a correcao ja vem escalada pelo teto de escX
# abaixo, pra o eixo nao andar quando a largura e
# comprimida)
DX = {108: 12, 109: 3, 110: 12, 111: 14, 112: 1,
      113: -7, 114: 23, 115: -4, 116: 12, 117: 16,
      118: 3, 119: -10}
NOME = {108: "FR_PC_ASSINATURA", 109: "FR_PC_PREPARO",
        110: "FR_PC_GOLPE", 111: "FR_PC_ATIVO",
        112: "FR_PC_RETORNO", 113: "FR_PC_GUARDA",
        114: "FR_PC_MEIO_ASSIN_PREP",
        115: "FR_PC_MEIO_PREP_GOLPE",
        116: "FR_PC_MEIO_GOLPE_ATIVO",
        117: "FR_PC_MEIO_ATIVO_RETORNO",
        118: "FR_PC_MEIO_RETORNO_GUARDA",
        119: "FR_PC_MEIO_GUARDA_ASSIN"}
# fator de escX: poses C largas do golpe (266/259px
# de fonte com a nota, ativo 245/224px com rastro)
# escalam proporcionalmente (teto duro congelava
# tick do super: escX 94->93 virava 64->64), sem
# esticar alem da leitura do golpe de sempre
ESCX_MAX = {110: 64, 116: 66, 111: 72, 117: 78}


def seq(*trechos):
    out = []
    for frame, n in trechos:
        out += [frame] * n
    return out


# assinatura: a sequencia da folha C em ticks reais
ENTRADA = seq((108, 12), (114, 8), (109, 10), (115, 8),
              (110, 8), (116, 6), (111, 5), (117, 5),
              (112, 5), (118, 4), (113, 4))      # 75
TAUNT = seq((113, 4), (119, 4), (108, 8), (114, 3),
            (109, 5), (114, 4))                 # 28
VITORIA = seq((113, 4), (119, 3), (108, 5), (114, 3),
              (109, 3), (115, 3), (110, 3),
              (116, 3))                        # 27 ciclo
assert len(ENTRADA) == 75 and len(TAUNT) == 28
assert len(VITORIA) == 27

IDLE_MAP = {"FR_IDLE": 113, "FR_GUARDA1": 118,
            "FR_IDLE2": 113, "FR_GUARDA2": 119,
            "FR_IDLE3": 113, "FR_IDLE_MEIO": 118,
            "FR_GUARDA3": 119}
MAX_MAP = {"FR_IDLE_MEIO": 113, "FR_TAUNT_MEIO": 119,
           "FR_TAUNT": 108, "FR_TAUNT2": 109,
           "FR_VITORIA_MEIO": 115, "FR_PASSAGEM": 114,
           "FR_GUARDA3": 110, "FR_GUARDA1": 113}
# agachar do MAX fica no frame aprovado limpo
# (pose baixa de verdade; a C nao tem essa pose)
RIMA_MAP = {"FR_ESP_ANT": 109, "FR_ESP_MEIO": 115,
            "FR_ESP2": 114, "FR_TAUNT": 108,
            "FR_TAUNT2": 108, "FR_TAUNT_MEIO": 114,
            "FR_IDLE_MEIO": 113}


def esp_map(frames):
    """Familia especial (nota/trompete/super/
    super-seq) e soco/pandeiro: preparacao
    agachado -> golpe saindo com nota -> ativo com
    rastro de notas -> retorno -> guarda, pela fase
    do golpe. As poses sujas antigas FR_ESP
    (teclado grudado + notas, f19) e FR_ESP2 (notas
    ao redor, f39) nunca sobram: viram golpe/ativo
    C (nota so no golpe). FR_ESP_ANT de recuperacao
    (seguido de idle) vira retorno; o de startup
    (seguido de meio/golpe) vira preparo -- e o que
    separa os ciclos do super-seq da recuperacao
    final."""
    out, fase = [], 0
    for i, f in enumerate(frames):
        prox = next((g for g in frames[i + 1:]
                     if g != f), None)
        if f in ("FR_ESP", "FR_SOCO"):
            fase = 1
            out.append(111)
        elif f in ("FR_ESP2", "FR_SOCO2"):
            out.append(111 if fase else 110)
        elif f in ("FR_ESP_ANT", "FR_SOCO_ANT"):
            if fase and prox == "FR_IDLE_MEIO":
                out.append(112)
            elif fase and prox in ("FR_ESP_MEIO",):
                out.append(112)
            else:
                fase = 0
                out.append(109)
        elif f == "FR_ESP_MEIO":
            out.append(117 if fase else 115)
        elif f == "FR_SOCO_MEIO":
            out.append(117)
        elif f == "FR_IDLE_MEIO":
            out.append(113)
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
    texto = transformar(texto, "CLIP_PIU_ENTRADA_TICK_Q",
                        ENTRADA)
    texto = transformar(texto, "CLIP_PIU_TAUNT_TICK_Q",
                        TAUNT)
    texto = transformar(texto, "CLIP_PIU_VITORIA_TICK_Q",
                        VITORIA)
    for tabela, mapa in (
            ("CLIP_PIU_IDLE_TICK_Q", IDLE_MAP),
            ("CLIP_PIU_MAX_TICK_Q", MAX_MAP),
            ("CLIP_PIU_RIMA_TICK_Q", RIMA_MAP)):
        novos = [mapa.get(f) for f in frames_de(texto, tabela)]
        texto = transformar(texto, tabela, novos)
    for tabela in ("CLIP_PIU_SOCO_TICK_Q",
                   "CLIP_PIU_PANDEIRO_TICK_Q",
                   "CLIP_PIU_NOTA_TICK_Q",
                   "CLIP_PIU_TROMPETE_TICK_Q",
                   "CLIP_PIU_SUPER_TICK_Q",
                   "CLIP_PIU_SUPER_SEQ_TICK_Q"):
        novos = esp_map(frames_de(texto, tabela))
        texto = transformar(texto, tabela, novos)
    MAIN.write_text(texto)
    print("clips do Piu no desenho C aplicados")
