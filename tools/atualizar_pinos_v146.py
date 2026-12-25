#!/usr/bin/env python3
"""0.146.0 SOMBRA -- topo do README + pinos da
suite (versao, README topo, strings visiveis do
nome novo nos testes que as pinavam). Referencias
historicas ficam. Rodar uma vez, depois de
aplicar_v146_sombra.py."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

README_ENTRADA = """> **0.146.0 (SOMBRA: chefão com nome novo e jogável só depois de zerar o Arcade uma vez; pedido do Guigo):** visível vira **SOMBRA** em tudo (ficha, HUD, VS, seleção, escada, Sobrevivência, ending, créditos, comandos e tela de baixo); interno continua `IDX_ASSOMBRADO`/`assombrado`, então save, PvP v3 (`SNAP_TAM 201`, sem campo novo) e replay antigos não quebram. **Bloqueado em toda seleção do jogador** antes da primeira zerada — solo e time, Arcade, VS, Treino, Desafios, Sobrevivência e PvP local, com a roleta sem parar nele — mostrando cadeado por código (sem PNG novo), "BLOQUEADO · zere o Arcade pra liberar" e som de erro ao tentar confirmar; continua chefão CPU final depois do Darkness penúltimo, onda 7 da Sobrevivência, oponente CPU escolhido/sorteado, demonstração de vitrine e amigo do PvP que já liberou no save dele (nada disso é jogável pelo jogador local). **Zerada conta exatamente uma vez por corrida** ao vencer a etapa final (solo ou time, na transição pro fim da luta e com rede de segurança no ending; round, revanche, tentar de novo, replay, demonstração e PvP não contam) e **salva na hora** em arquivo próprio `RFZE1` no SD (checksum + escrita atômica `.tmp`/`.bak`, padrão dos outros saves; `RFPT3` intacto e versão antiga ignora o arquivo novo). **Save antigo não tem prova de zerada** — o placar registra até abandonando e o padrão já traz o chefão, e desafios/recorde só provam uso — então a migração honesta começa o contador em 0, sem liberar de graça. Contador de zeradas no menu, nas pontuações e no ending; a primeira zerada avisa **SOMBRA LIBERADA!** no fim da luta e na cena final, e aí ele fica jogável nos modos. Folha nova A–E do Sombra ainda **não aprovada** pelo Guigo: nenhuma arte aplicada — auditoria das animações atuais (forma padrão procedural de olhos vermelhos + silhueta do estilo copiado no golpe, clips/frame data/caixas do estilo) e plano de integração em `tools/SOMBRA-FOLHA-NOVA-INTEGRACAO.md` (atlas novo só com letra aprovada e textura medida: hoje ~30,8/32 MB, `SystemMode 64MB`, sem 3D obrigatório, leve no Old 3DS). Frame data/dano/caixas/balanceamento/super de custo 70 com SDM/logo/HUD retrato Opção A/sons intactos, tudo em pt-BR, KOF não Smash. Teste novo `tools/test_sombra_desbloqueio.py` (harness C real: bloqueado, zerou, conta uma vez, libera, persiste, save antigo não libera) + suíte completa verde. Renders-espelho novos guardados sem mostrar (Regra das 3 imagens a cada 3h). Sem devkitARM local, o `.cia` só sai no CI + teste no 3DS real — ainda não é a vez do Guigo testar, sem upload e sem link.

"""


def main():
    readme = BASE / "README.md"
    texto = readme.read_text()
    titulo = "# Aquela Galera - The Fighting Game 3DS\n\n"
    assert texto.startswith(titulo + "> **0.145.0 ")
    readme.write_text(titulo + README_ENTRADA
                      + texto[len(titulo):])
    print("README topo 0.146.0")

    trocas = 0
    for p in sorted((BASE / "tools").glob("test_*.py")):
        if p.name == "test_sombra_desbloqueio.py":
            continue
        t = p.read_text()
        novo = t.replace('VERSAO_JOGO "0.145.0"',
                         'VERSAO_JOGO "0.146.0"')
        novo = re.sub(
            r"(> \*\*)0\.145\.0 (\"\)?\s*\n\s*\")"
            r"\(DESENHO NOVO DO RESTANTE DO CORPO",
            r"\g<1>0.146.0 \g<2>(SOMBRA: chefão com nome "
            r"novo e jogável", novo)
        novo = novo.replace(
            '"> **0.145.0 (DESENHO NOVO DO RESTANTE"',
            '"> **0.146.0 (SOMBRA: chefão com nome novo '
            'e jogável"')
        novo = novo.replace("README topo 0.145.0",
                            "README topo 0.146.0")
        # strings visiveis do nome novo pinadas
        novo = novo.replace(
            '"Darkness penúltimo > Assombrado chefão',
            '"Darkness penúltimo > Sombra chefão')
        novo = novo.replace(
            '"O Assombrado caiu... e está se desfazendo."',
            '"O Sombra caiu... e está se desfazendo."')
        novo = novo.replace('"ONDA %d · ASSOMBRADO"',
                            '"ONDA %d · SOMBRA"')
        if novo != t:
            p.write_text(novo)
            trocas += 1
    print("pinos atualizados em", trocas, "testes")


if __name__ == "__main__":
    main()
