#!/usr/bin/env python3
"""0.137.0 DESENHO NOVO DO NUSCAS (3/6, opcao D
aprovada pelo Guigo em 2026-12-19 20:52: luz de
borda fria azulada, sombreado suave, rosto
limpo): troca SO o frame (e o dx de eixo/escX de
largura) dos clips mais visiveis dele pelos
frames novos nuscas_f60-f71 da folha D
(tools/gerar_frames_nuscas_d.py): assinatura
entrada 75/taunt 28/vitoria 27 (chamando com a
mao aberta -> preparacao torcendo -> giro baixo
com folhas -> giro alto com anel de folhas ->
retorno -> guarda, como na folha), idle 44
(guarda respirando), chute, chute giratorio,
giro/agarrao giratorio (familia especial),
super/super-seq (GIRO SAMAMBAIA TOTAL) e MAX.
Soco/recuo/andar/pular/apanhar/cair ficam nas
poses aprovadas harmonizadas pra paleta D (a
folha nao tem essas poses; nao inventar).
Ticks, dy, escY, inclinacao, smear e CAIXAS
(hurt/hit) de cada tick ficam IDENTICOS aos da
tabela anterior -- caixa identica tick a tick
por construcao, frame data/dano intactos.
Assombrado forma-Nuscas herda pelo quem==2. Os
outros 5 lutadores nao aparecem aqui. Rodar uma
vez sobre a 0.136.0 (backup
tools/main-antes-v137-nuscas-desenho-d.c.bak)."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"

# frame novo (enum 84-95) -> correcao de dx (eixo
# do corpo fora do centro; ver gerar_frames_nuscas_d;
# nos quadros largos do giro a correcao ja vem
# escalada pelo teto de escX abaixo, pra o eixo
# nao andar quando a largura e comprimida)
DX = {84: 19, 85: 12, 86: 22, 87: 16, 88: 1,
      89: -2, 90: 22, 91: 26, 92: 24, 93: 0,
      94: -1, 95: 15}
NOME = {84: "FR_ND_ASSINATURA", 85: "FR_ND_PREPARO",
        86: "FR_ND_GIRO_BAIXO", 87: "FR_ND_GIRO_ALTO",
        88: "FR_ND_RETORNO", 89: "FR_ND_GUARDA",
        90: "FR_ND_MEIO_ASSIN_PREP",
        91: "FR_ND_MEIO_PREP_GIRO_BAIXO",
        92: "FR_ND_MEIO_GIRO_BAIXO_ALTO",
        93: "FR_ND_MEIO_GIRO_ALTO_RETORNO",
        94: "FR_ND_MEIO_RETORNO_GUARDA",
        95: "FR_ND_MEIO_GUARDA_ASSIN"}
# teto de escX: poses D largas (giro com anel de
# folhas, 215-245px de fonte) nao esticam alem
# da leitura do golpe de sempre
ESCX_MAX = {86: 70, 87: 72, 92: 66, 93: 72,
            88: 92, 94: 94, 85: 97, 91: 97}


def seq(*trechos):
    out = []
    for frame, n in trechos:
        out += [frame] * n
    return out


# assinatura: a sequencia da folha D em ticks reais
ENTRADA = seq((84, 12), (90, 8), (85, 10), (91, 8),
              (86, 8), (92, 6), (87, 5), (93, 5),
              (88, 5), (94, 4), (89, 4))      # 75
TAUNT = seq((89, 4), (95, 4), (84, 8), (90, 3),
            (85, 5), (90, 4))                 # 28
VITORIA = seq((89, 4), (95, 3), (84, 5), (90, 3),
              (85, 3), (91, 3), (86, 3),
              (92, 3))                        # 27 ciclo
assert len(ENTRADA) == 75 and len(TAUNT) == 28
assert len(VITORIA) == 27

IDLE_MAP = {"FR_IDLE": 89, "FR_GUARDA1": 94,
            "FR_IDLE2": 89, "FR_GUARDA2": 95,
            "FR_IDLE3": 89, "FR_IDLE_MEIO": 94,
            "FR_GUARDA3": 95}
# super/super-seq: ciclos de giro repetidos, mapa
# por nome (a recuperacao de um ciclo e a
# preparacao do proximo)
SUPER_MAP = {"FR_ESP_ANT": 85, "FR_ESP_MEIO": 91,
             "FR_ESP2": 86, "FR_ESP": 87,
             "FR_IDLE_MEIO": 89}
MAX_MAP = {"FR_IDLE_MEIO": 89, "FR_TAUNT_MEIO": 95,
           "FR_TAUNT": 84, "FR_TAUNT2": 85,
           "FR_VITORIA_MEIO": 91, "FR_PASSAGEM": 90,
           "FR_GUARDA3": 86, "FR_GUARDA1": 89}
# agachar do MAX fica no frame aprovado (pose baixa
# de verdade; a D nao tem essa pose)


def esp_map(frames):
    """Giro/agarrao giratorio: preparacao torcendo
    -> giro baixo (folhas) -> giro alto (ativo) ->
    retorno -> guarda, pela fase do golpe."""
    out, fase = [], 0
    for f in frames:
        if f == "FR_ESP":
            fase = 1
            out.append(87)
        elif fase == 0:
            out.append({"FR_ESP_ANT": 85,
                        "FR_ESP_MEIO": 91,
                        "FR_ESP2": 86}[f])
        else:
            out.append({"FR_ESP2": 88,
                        "FR_ESP_MEIO": 94,
                        "FR_ESP_ANT": 89,
                        "FR_IDLE_MEIO": 89}[f])
    return out


def chute_map(frames):
    """Chute/chute giratorio: preparacao -> giro
    baixo -> chute alto (ativo) -> retorno ->
    guarda."""
    out, fase = [], 0
    for f in frames:
        if f == "FR_CHUTE":
            fase = 1
            out.append(87)
        elif fase == 0:
            out.append({"FR_CHUTE_ANT": 85,
                        "FR_CHUTE_MEIO": 91,
                        "FR_CHUTE2": 86}[f])
        else:
            out.append({"FR_CHUTE_MEIO": 93,
                        "FR_CHUTE_ANT": 88,
                        "FR_IDLE_MEIO": 89}[f])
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
    texto = transformar(texto, "CLIP_NUSCAS_ENTRADA_TICK_Q",
                        ENTRADA)
    texto = transformar(texto, "CLIP_NUSCAS_TAUNT_TICK_Q",
                        TAUNT)
    texto = transformar(texto, "CLIP_NUSCAS_VITORIA_TICK_Q",
                        VITORIA)
    for tabela, mapa in (
            ("CLIP_NUSCAS_IDLE_TICK_Q", IDLE_MAP),
            ("CLIP_NUSCAS_SUPER_TICK_Q", SUPER_MAP),
            ("CLIP_NUSCAS_SUPER_SEQ_TICK_Q", SUPER_MAP),
            ("CLIP_NUSCAS_MAX_TICK_Q", MAX_MAP)):
        novos = [mapa.get(f) for f in frames_de(texto, tabela)]
        texto = transformar(texto, tabela, novos)
    for tabela in ("CLIP_NUSCAS_GIRO_TICK_Q",
                   "CLIP_NUSCAS_AGARRAO_TICK_Q"):
        novos = esp_map(frames_de(texto, tabela))
        texto = transformar(texto, tabela, novos)
    for tabela in ("CLIP_NUSCAS_CHUTE_TICK_Q",
                   "CLIP_NUSCAS_CHUTE_GIR_TICK_Q"):
        novos = chute_map(frames_de(texto, tabela))
        texto = transformar(texto, tabela, novos)
    MAIN.write_text(texto)
    print("clips do Nuscas no desenho D aplicados")
