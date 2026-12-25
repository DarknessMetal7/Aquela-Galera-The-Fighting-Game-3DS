#!/usr/bin/env python3
"""0.144.0 DESENHO NOVO DE ANDAR/PULAR/APANHAR/
CAIR dos seis -- edicoes no main.c (cabecalho,
VERSAO_JOGO e FR_FRAC/FR_DY dos slots de corpo
<30 virando 1/0: os PNGs novos ja nascem no
canvas 168 com pes/chao na base e altura
normalizada igual pra todos, entao a fracao
antiga encolheria o corpo duas vezes). Os frames
entram por tools/gerar_frames_corpo_v144.py
substituindo os slots existentes (22 por
lutador); nenhum clip muda: ticks/caixas
identicos tick a tick por construcao. Rodar uma
vez sobre a 0.143.0 (backup
tools/main-antes-v144-corpo.c.bak)."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"
SLOTS_FRAC = [3, 4, 5, 9, 11, 12, 13, 20, 21, 24, 25, 26]

CABECALHO = """/* 3DS 0.144.0 (DESENHO NOVO DE ANDAR, PULAR,
 * APANHAR E CAIR/LEVANTAR dos seis, pedido do
 * Guigo -- eram recombinacao fina das poses
 * aprovadas; folhas compartilhadas
 * opcoes/desenho-novo-<personagem>/corpo-andar-
 * pular-apanhar-cair.png, 4 linhas x 6 quadros,
 * direcoes aprovadas Darkness D, Batuta D,
 * Nuscas D, Alex D, Piu C, Mushi E; ordem
 * Darkness->Batuta->Nuscas->Alex->Piu->Mushi).
 * TEXTURA MEDIDA antes (tools/test_orcamento_
 * textura.py): LB 25,6MB, empacotado ~31,1MB de
 * 32MB do heap linear -- atlas novo nao cabia.
 * Entao SUBSTITUI os frames existentes dos
 * mesmos slots (22 por lutador, 132 PNGs,
 * nenhum arquivo novo, gfx.zip segue 463):
 * andar f03/f04/f33/f32/f09/f47-meio/f05 na
 * sequencia completa q1-q6 (variacao sutil),
 * pular f36/f51-meio/f12/f11/f13 (q2-q5; q1
 * agachado e q6 guarda sao as fases agachar/
 * guarda que o clip ja tem), apanhar f40/f52-
 * meio/f20/f21 (q2-q5; q1/q6 guarda idem),
 * cair f24/f43/f54-meio/f25/f55-meio/f26
 * (q2-q6; q1 tombando e a fase hit3/cair).
 * Intermediarios so nos slots "meio" que ja
 * havia (f47/f51/f52/f54/f55), por deformacao
 * alinhada faixa a faixa, fonte unica sem membro
 * duplo (tools/gerar_frames_corpo_v144.py).
 * Normalizacao: UMA escala por personagem
 * (altura em pe da folha -> canvas 168, igual ao
 * desenho assinatura; a escala das folhas varia
 * entre os seis), pes/chao na base, altura igual
 * pra todos na proporcao do Darkness; FR_FRAC/
 * FR_DY dos slots <30 viram 1/0 pra nao encolher
 * duas vezes. Ressalvas: cair invertido
 * espelhado (Batuta q3-q5, Nuscas q3-q4, Alex
 * q1-q5; o q6 ajoelhado do Alex ja olha pra
 * frente, espelhar poria de costas -- fica);
 * Piu cordao reto/centrado, bone pra tras, sem
 * teclado/nota fora do golpe. Identidade
 * conferida um a um: Darkness cabelao roxo
 * cacheado, bigode+cavanhaque, lapis/sombra, so
 * garras sem punho/bola roxa; Batuta barba/
 * degrade/alargador/tatuagem/regata+bermuda
 * pretas; Nuscas verde/oliva sem computador/
 * janela/casaco/touca; Alex bandana azul, preta
 * lisa sem METAL/paleto/chapeu/chama; Mushi
 * vermelha sem avental/raio azul; magrinhos,
 * rosto limpo, uma skin, sem raposa.
 * So desenho: nenhum clip muda -- ticks/caixas
 * identicos tick a tick aos da 0.143.0 (provado
 * contra o backup), frame data/dano/custos/
 * balanceamento/super 70 SDM intactos, PvP v3
 * sem campo novo (SNAP_TAM 201; convidado/replay
 * derivam dos mesmos campos), Assombrado herda
 * a forma pelo quem, Darkness penultimo +
 * Assombrado chefao, logo/icone/HUD retrato A,
 * sons atuais, pt-BR. TEXTURA depois: LB
 * 28,6MB (limite inferior grosso por atlas em
 * potencia de 2), empacotado ~31,1MB < 32MB --
 * igual ao de antes, sem atlas novo e sem
 * degradar cenario/sprite aprovado; fallback
 * sem crash e o de sempre (imgLut valida indice
 * e cai no frame equivalente). SystemMode 64MB,
 * sem 3D obrigatorio, leve no Old.
 * Honestidade: folhas geradas + intermediarios
 * derivados, NAO desenho a mao quadro a quadro
 * padrao KOF 2002, nao e 100% nem igual ao
 * video ainda; correr/agachar/bloquear/virar/
 * dash/esquiva/tonto seguem recombinacao fina
 * das poses aprovadas harmonizadas (os slots
 * trocados aparecem neles tambem, com o desenho
 * novo). Teste novo
 * tools/test_corpo_andar_pular_apanhar_cair.py.
 * Sem devkitARM local o .cia so sai no CI + 3DS
 * real -- ainda nao e a vez do Guigo testar, sem
 * upload). */
"""


def ajustar_tabela(texto, nome, valor):
    m = re.search(rf"(static const float {nome}\[6\]\[30\]=\{{)"
                  rf"(.*?)(\}};)", texto, re.S)
    assert m, nome
    linhas = re.findall(r"\{([\d\.,f]+)\}", m.group(2))
    assert len(linhas) == 6, (nome, len(linhas))
    novas = []
    for linha in linhas:
        vals = linha.split(",")
        assert len(vals) == 30, (nome, len(vals))
        for slot in SLOTS_FRAC:
            vals[slot] = valor
        novas.append(" {" + ",".join(vals) + "}")
    corpo = "\n" + ",\n".join(novas) + ",\n"
    return (texto[:m.start()] + m.group(1) + corpo
            + m.group(3) + texto[m.end():])


if __name__ == "__main__":
    texto = MAIN.read_text()
    assert "0.144.0 (DESENHO NOVO DE ANDAR" not in texto
    assert texto.count('#define VERSAO_JOGO "0.143.0"') == 1
    texto = texto.replace('#define VERSAO_JOGO "0.143.0"',
                          '#define VERSAO_JOGO "0.144.0"')
    texto = ajustar_tabela(texto, "FR_FRAC", "1.0000f")
    texto = ajustar_tabela(texto, "FR_DY", "0.0000f")
    MAIN.write_text(CABECALHO + texto)
    print("main.c 0.144.0 corpo andar/pular/apanhar/cair")
