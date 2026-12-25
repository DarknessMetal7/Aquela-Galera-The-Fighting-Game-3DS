#!/usr/bin/env python3
"""0.149.0 SOMBRA GLOBAL -- topo do README + pinos da
suite (versao 0.148.0 -> 0.149.0 nos pinos de
VERSAO_JOGO/README topo). Referencias historicas a
0.148.0 (slots/atlas) ficam. Rodar uma vez, depois de
aplicar_v149_sombra_global.py."""
import shutil
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

README_ENTRADA = """> **0.149.0 (SOMBRA GLOBAL: liberou uma vez, fica liberado em todos os slots — esclarecimento do Guigo, igual Mobile/R36S):** corrige a inconsistência da 0.148.0, que liberava o Sombra **por slot** (trocar pra um slot vazio bloqueava de novo). Agora o **desbloqueio e o contador de zeradas são globais e monotônicos**: vale a **maior zeradas entre os arquivos `RFZE1` dos 3 slots e a sessão**, e o contador **nunca diminui** — slot vazio, arquivo com `zeradas=0`/corrompido ou troca de slot **nunca relockam** o Sombra. Gravar continua no arquivo do **slot ativo** (atômico + checksum como já era, sempre com o valor global, sem criar arquivo nos outros slots pra slot vazio seguir vazio), sincronizando o máximo do SD antes pra nunca gravar por cima de um contador maior nem perder a zerada nova. **Progresso por slot mantido**: placar `RFPT3`, desafios `RFDS1` e recorde de Sobrevivência `RFSV1` seguem de cada slot (slot vazio começa do zero neles, trocar restaura os dele); opções/controles, acessibilidade, boneco e replays seguem globais. **Migração sem perder**: nenhum formato novo — save de hoje com `zeradas>=1` em qualquer slot (slot 1 sem sufixo incluso) já libera global na primeira leitura. Trocar de slot só cancela se houver zerada ainda não gravada em slot nenhum e o SD falhar. A **UI reflete o global**: a ajuda das Opções mostra ativo/vazio do slot + **zeradas (geral)** + "Sombra liberado pra sempre"/bloqueado, menu e pontuações mostram zeradas (geral) e os avisos de carregar/bloqueado dizem **uma vez pra sempre**. Folha nova do Sombra segue **não aplicada** (aguardando a letra do Guigo), nenhum PNG novo (`gfx.zip` **468**), frame data/dano/caixas/PvP v3 (`SNAP_TAM 201`)/replay/gameplay intactos, tudo em pt-BR. Teste novo `tools/test_sombra_global_slots.py` (harness C real: maior zeradas entre slots, slot vazio não relocka, `zeradas=0` não relocka, progresso por slot mantido, migração, SD falhando) + suíte completa verde. Sem devkitARM local o `.cia` só sai no CI + teste no 3DS real — **ainda não é a vez do Guigo testar**, sem upload e sem link.

"""


def main():
    readme = BASE / "README.md"
    shutil.copyfile(
        readme, BASE / "tools/README-antes-v149-sombra-global.md.bak")
    texto = readme.read_text()
    titulo = "# Aquela Galera - The Fighting Game 3DS\n\n"
    assert texto.startswith(titulo + "> **0.148.0 ")
    readme.write_text(titulo + README_ENTRADA
                      + texto[len(titulo):])
    print("README topo 0.149.0")

    trocas = 0
    for p in sorted((BASE / "tools").glob("test_*.py")):
        t = p.read_text()
        novo = t.replace('VERSAO_JOGO "0.148.0"',
                         'VERSAO_JOGO "0.149.0"')
        novo = novo.replace(
            '"> **0.148.0 (3 SLOTS DE SAVE + ATLAS DIVIDIDOS"',
            '"> **0.149.0 (SOMBRA GLOBAL: liberou uma vez, '
            'fica liberado em todos os slots"')
        novo = novo.replace('> **0.148.0 "',
                            '> **0.149.0 "')
        # fragmento do topo quebrado em duas linhas
        novo = novo.replace(
            '"(3 SLOTS DE SAVE + ATLAS DIVIDIDOS"',
            '"(SOMBRA GLOBAL: liberou uma vez, fica '
            'liberado em todos os slots"')
        novo = novo.replace("README topo 0.148.0",
                            "README topo 0.149.0")
        novo = novo.replace("versao 0.148.0",
                            "versao 0.149.0")
        novo = novo.replace("versão 0.148.0",
                            "versão 0.149.0")
        if novo != t:
            p.write_text(novo)
            trocas += 1
    print("pinos atualizados em", trocas, "testes")


if __name__ == "__main__":
    main()
