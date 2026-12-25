#!/usr/bin/env python3
"""0.139.0 DESENHO NOVO DO ALEX (4/6, opcao D
aprovada pelo Guigo em 2026-12-19 21:22:
sombreado suave, rosto limpo, luz de borda azul
fria): troca SO o frame (e o dx de eixo/escX de
largura) dos clips mais visiveis dele pelos
frames novos alex_f56-f67 da folha D
(tools/gerar_frames_alex_d.py): assinatura
entrada 75/taunt 28/vitoria 27 (poser apontando
-> preparacao baixa -> avanco com fantasmas
azuis -> corte pelas costas -> retorno ->
guarda, como na folha), idle 29 (guarda
respirando; idle dele e 29 ticks, rapido como o
Piu, nao 44), familia especial avanco/sumico/
costas/recuo, super/super-seq (CORTE PELAS
COSTAS) e MAX. Soco/chute/andar/pular/apanhar/
cair ficam nas poses aprovadas harmonizadas pra
paleta D e sem estampa METAL (a folha nao tem
essas poses; nao inventar). A pose suja antiga
FR_ESP (chama laranja + METAL) sai de TODOS os
clips do Alex: o ativo vira o corte D.
Ticks, dy, escY, inclinacao, smear e CAIXAS
(hurt/hit) de cada tick ficam IDENTICOS aos da
tabela anterior -- caixa identica tick a tick
por construcao, frame data/dano intactos.
Assombrado forma-Alex herda pelo quem==5. Os
outros 5 lutadores nao aparecem aqui. Rodar uma
vez sobre a 0.138.0 (backup
tools/main-antes-v139-alex-desenho-d.c.bak)."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"

# frame novo (enum 96-107) -> correcao de dx (eixo
# do corpo fora do centro; ver gerar_frames_alex_d;
# nos quadros largos a correcao ja vem escalada
# pelo teto de escX abaixo, pra o eixo nao andar
# quando a largura e comprimida)
DX = {96: 11, 97: 3, 98: -41, 99: 27, 100: 13,
      101: -1, 102: 17, 103: -41, 104: -9, 105: 3,
      106: 9, 107: -5}
NOME = {96: "FR_AD_ASSINATURA", 97: "FR_AD_PREPARO",
        98: "FR_AD_AVANCO", 99: "FR_AD_CORTE",
        100: "FR_AD_RETORNO", 101: "FR_AD_GUARDA",
        102: "FR_AD_MEIO_ASSIN_PREP",
        103: "FR_AD_MEIO_PREP_AVANCO",
        104: "FR_AD_MEIO_AVANCO_CORTE",
        105: "FR_AD_MEIO_CORTE_RETORNO",
        106: "FR_AD_MEIO_RETORNO_GUARDA",
        107: "FR_AD_MEIO_GUARDA_ASSIN"}
# teto de escX: poses D largas (avanco com
# fantasmas 264px, corte com arco 231px de fonte)
# nao esticam alem da leitura do golpe de sempre
ESCX_MAX = {98: 62, 104: 66, 99: 78, 105: 80,
            100: 92, 106: 94}


def seq(*trechos):
    out = []
    for frame, n in trechos:
        out += [frame] * n
    return out


# assinatura: a sequencia da folha D em ticks reais
ENTRADA = seq((96, 12), (102, 8), (97, 10), (103, 8),
              (98, 8), (104, 6), (99, 5), (105, 5),
              (100, 5), (106, 4), (101, 4))      # 75
TAUNT = seq((101, 4), (107, 4), (96, 8), (102, 3),
            (97, 5), (102, 4))                 # 28
VITORIA = seq((101, 4), (107, 3), (96, 5), (102, 3),
              (97, 3), (103, 3), (98, 3),
              (104, 3))                        # 27 ciclo
assert len(ENTRADA) == 75 and len(TAUNT) == 28
assert len(VITORIA) == 27

IDLE_MAP = {"FR_IDLE": 101, "FR_GUARDA1": 106,
            "FR_IDLE2": 101, "FR_GUARDA2": 107,
            "FR_IDLE3": 101, "FR_IDLE_MEIO": 106,
            "FR_GUARDA3": 107}
MAX_MAP = {"FR_IDLE_MEIO": 101, "FR_TAUNT_MEIO": 107,
           "FR_TAUNT": 96, "FR_TAUNT2": 97,
           "FR_VITORIA_MEIO": 103, "FR_PASSAGEM": 102,
           "FR_GUARDA3": 98, "FR_GUARDA1": 101}
# agachar do MAX fica no frame aprovado limpo
# (pose baixa de verdade; a D nao tem essa pose)


def esp_map(frames):
    """Familia especial (avanco/sumico/costas/
    recuo/super/super-seq): preparacao baixa ->
    avanco com fantasmas azuis -> corte pelas
    costas (ativo) -> retorno -> guarda, pela
    fase do golpe. FR_ESP (chama+METAL) nunca
    sobra: vira FR_AD_CORTE."""
    out, fase = [], 0
    for f in frames:
        if f == "FR_ESP":
            fase = 1
            out.append(99)
        elif fase == 0:
            out.append({"FR_ESP_ANT": 97,
                        "FR_ESP_MEIO": 103,
                        "FR_ESP2": 98}[f])
        else:
            out.append({"FR_ESP2": 100,
                        "FR_ESP_MEIO": 106,
                        "FR_ESP_ANT": 100,
                        "FR_IDLE_MEIO": 101}[f])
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
    texto = transformar(texto, "CLIP_ALEX_ENTRADA_TICK_Q",
                        ENTRADA)
    texto = transformar(texto, "CLIP_ALEX_TAUNT_TICK_Q",
                        TAUNT)
    texto = transformar(texto, "CLIP_ALEX_VITORIA_TICK_Q",
                        VITORIA)
    for tabela, mapa in (
            ("CLIP_ALEX_IDLE_TICK_Q", IDLE_MAP),
            ("CLIP_ALEX_MAX_TICK_Q", MAX_MAP)):
        novos = [mapa.get(f) for f in frames_de(texto, tabela)]
        texto = transformar(texto, tabela, novos)
    for tabela in ("CLIP_ALEX_AVANCO_TICK_Q",
                   "CLIP_ALEX_SUMICO_TICK_Q",
                   "CLIP_ALEX_COSTAS_TICK_Q",
                   "CLIP_ALEX_RECUO_TICK_Q",
                   "CLIP_ALEX_SUPER_TICK_Q",
                   "CLIP_ALEX_SUPER_SEQ_TICK_Q"):
        novos = esp_map(frames_de(texto, tabela))
        texto = transformar(texto, tabela, novos)
    MAIN.write_text(texto)
    print("clips do Alex no desenho D aplicados")
