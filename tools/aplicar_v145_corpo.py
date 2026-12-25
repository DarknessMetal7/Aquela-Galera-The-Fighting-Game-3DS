#!/usr/bin/env python3
"""0.145.0 DESENHO NOVO DO RESTANTE DO CORPO dos
seis (correr/agachar/bloquear/guarda-virar;
dash/esquiva/tonto fecham pelos mesmos slots) --
edicoes no main.c (cabecalho, VERSAO_JOGO e
FR_FRAC/FR_DY dos slots <30 virando 1/0: os PNGs
novos ja nascem no canvas 168 com pes/chao na
base). Os frames entram por
tools/gerar_frames_corpo_v145.py substituindo os
slots existentes (19 por lutador, Alex 17
fisicos); nenhum clip muda: ticks/caixas
identicos tick a tick por construcao. Rodar uma
vez sobre a 0.144.0 (backup
tools/main-antes-v145-corpo.c.bak)."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"
SLOTS_FRAC = [0, 1, 2, 6, 7, 8, 10, 22, 23]

CABECALHO = """/* 3DS 0.145.0 (DESENHO NOVO DO RESTANTE DO
 * CORPO dos seis: CORRER, AGACHAR, BLOQUEAR e
 * GUARDA/VIRAR, com DASH, ESQUIVA e TONTO
 * fechando pelos mesmos slots -- era o que
 * faltava depois da 0.144.0 andar/pular/
 * apanhar/cair; pedido do Guigo, direcoes
 * aprovadas Darkness D, Batuta D, Nuscas D,
 * Alex D, Piu C, Mushi E; ordem Darkness->
 * Batuta->Nuscas->Alex->Piu->Mushi). Folhas
 * novas opcoes/desenho-novo-<personagem>/
 * corpo-correr-agachar-bloquear-guarda.png
 * (4 linhas x 6 quadros), geradas a partir das
 * folhas da 0.144.0 e conferidas uma a uma.
 * TEXTURA MEDIDA antes (tools/test_orcamento_
 * textura.py): LB 28,6MB, empacotado ~31,1MB
 * de 32MB do heap linear -- atlas novo nao
 * cabia. Entao SUBSTITUI os frames existentes
 * dos mesmos slots (19 por lutador; Alex 17
 * fisicos, f56/f59 dele sao da assinatura e o
 * logico recombina f42/f40 ja novos; 112 PNGs,
 * nenhum arquivo novo, gfx.zip segue 463):
 * correr f07/f08/f35/f34/f10 (q1-q5; f09/f47
 * ja eram da 0.144.0), agachar f56/f42/f23
 * (q2-q4), bloquear f53/f41/f22 (q2-q4),
 * guarda f00/f01/f06/f02-virar/f30/f31
 * (q1-q6) e f46-meio(q1,q2), tonto f59-meio
 * (apanhar q3 da folha 0.144.0, guarda q5).
 * Dash frente/tras, esquiva e virar leem estes
 * slots, entao fecham junto sem clip novo.
 * Intermediarios so nos slots meio que ja havia
 * (f46/f59), deformacao alinhada faixa a faixa,
 * fonte unica sem membro duplo
 * (tools/gerar_frames_corpo_v145.py).
 * Normalizacao: UMA escala por personagem
 * (guarda q1 -> 162px no canvas 168, joelhos
 * dobrados igual pros seis), pes/chao na base,
 * altura igual pra todos na proporcao do
 * Darkness;
 * FR_FRAC/FR_DY dos slots <30 viram 1/0.
 * Identidade conferida: Darkness cabelao roxo
 * cacheado, bigode+cavanhaque, lapis/sombra, so
 * garras sem punho/bola roxa (agachar profundo
 * f23 com o rosto atras do cabelao); Batuta
 * barba/degrade/alargador/tatuagem/regata+
 * bermuda pretas; Nuscas verde/oliva sem
 * computador/janela/casaco/touca; Alex bandana
 * azul, preta lisa sem METAL/paleto/chapeu/
 * chama; Piu cordao reto/centrado, bone pra
 * tras, sem teclado/nota; Mushi vermelha sem
 * avental/raio azul; magrinhos, rosto limpo,
 * uma skin, sem raposa.
 * So desenho: nenhum clip muda -- ticks/caixas
 * identicos tick a tick aos da 0.144.0 (provado
 * contra o backup), frame data/dano/custos/
 * balanceamento/super 70 SDM intactos, PvP v3
 * sem campo novo (SNAP_TAM 201; convidado/replay
 * derivam dos mesmos campos), Assombrado herda
 * a forma pelo quem, Darkness penultimo +
 * Assombrado chefao, logo/icone/HUD retrato A,
 * sons atuais, pt-BR. TEXTURA depois: LB
 * 27,6MB, empacotado ~30,8MB < 32MB -- melhorou
 * sem atlas novo e sem degradar cenario/sprite
 * aprovado; fallback sem crash e o de sempre
 * (imgLut valida indice e cai no equivalente).
 * SystemMode 64MB, sem 3D obrigatorio, leve no
 * Old. Honestidade: folhas geradas +
 * intermediarios derivados, NAO desenho a mao
 * quadro a quadro padrao KOF 2002, nao e 100%
 * nem igual ao video ainda; com esta leva o
 * corpo inteiro dos seis (guarda/andar/correr/
 * pular/agachar/bloquear/apanhar/cair/levantar/
 * virar/dash/esquiva/tonto) esta no desenho
 * novo aprovado, restando golpes/assinatura ja
 * desenhados e vozes reais. Teste novo
 * tools/test_corpo_restante.py. Sem devkitARM
 * local o .cia so sai no CI + 3DS real -- ainda
 * nao e a vez do Guigo testar, sem upload). */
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
    assert "0.145.0 (DESENHO NOVO DO RESTANTE" not in texto
    assert texto.count('#define VERSAO_JOGO "0.144.0"') == 1
    texto = texto.replace('#define VERSAO_JOGO "0.144.0"',
                          '#define VERSAO_JOGO "0.145.0"')
    texto = ajustar_tabela(texto, "FR_FRAC", "1.0000f")
    texto = ajustar_tabela(texto, "FR_DY", "0.0000f")
    MAIN.write_text(CABECALHO + texto)
    print("main.c 0.145.0 corpo restante")
