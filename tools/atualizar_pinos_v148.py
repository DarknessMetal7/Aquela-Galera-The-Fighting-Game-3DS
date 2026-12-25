#!/usr/bin/env python3
"""0.148.0 3 SLOTS + ATLAS DIVIDIDOS -- topo do README
+ pinos da suite (versao 0.147.0 -> 0.148.0 nos pinos
de VERSAO_JOGO/README topo e gfx.zip 463 -> 468, os 5
.t3s novos dos atlas divididos). Referencias
historicas a 0.147.0 ficam. Rodar uma vez, depois de
aplicar_v148_slots_atlas.py e regenerar o gfx.zip."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

README_ENTRADA = """> **0.148.0 (3 SLOTS DE SAVE + ATLAS DIVIDIDOS — corrige o CI que falhou no tex3ds; pedido do Guigo):** o progresso agora mora em **3 slots de save no SD** — zeradas/Sombra `RFZE1`, placar `RFPT3`, desafios `RFDS1` e recorde de Sobrevivência `RFSV1` por slot, todos atômicos com checksum como já eram (opções/controles, acessibilidade `RFAC1`, boneco `RFBG1` e replays seguem globais). **O save atual vira o slot 1 na migração** (arquivos sem sufixo, do jeito que já estavam; slots 2/3 usam sufixo `-2`/`-3`), sem perder o desbloqueio do Sombra nem nada, e o slot ativo fica gravado em arquivo próprio `RFSL1` (atômico + checksum; sem ele vale o slot 1). **Zerou uma vez num slot, o Sombra fica liberado naquele slot pra sempre**; slot vazio começa com ele bloqueado, sem apagar o desbloqueio dos outros. O **salvar automático ao voltar ao menu principal depois do final grava no slot ativo** e avisa qual ("Jogo salvo automaticamente no slot 1 · Sombra liberado"). **Opções → "Carregar jogo salvo"**: esquerda/direita escolhe o slot (1/2/3), a ajuda mostra **ativo/vazio/zeradas/Sombra liberado ou bloqueado** de cada um e **A carrega o slot escolhido** e volta ao menu pra começar de novo; trocar de slot salva o progresso do slot atual antes e, se a zerada não gravar no SD, a troca é cancelada com aviso (nada se perde); da pausa continua não carregando. **Atlas:** o CI (run 50574656904) falhou no tex3ds com "No atlas solution found" no `darkness.t3x` — 30 frames e ~798 mil px não empacotavam em 1024×1024 no empacotador dele, embora a área coubesse; `darkness2` (~803 mil), `mushi` (~817 mil), `piu` (~779 mil) e `nuscas` (~732 mil) estavam na mesma faixa de risco (batuta ~666 mil e alex ~599 mil passaram no mesmo CI). Os 5 foram **divididos em metades lógicas de ~340–430 mil px** (`darkness` f00–f15 + `darkness4` f16–f29; `darkness2` f30–f44 + `darkness5` f45–f58; `nuscas` f00–f19 + `nuscas4` f20–f29/f51–f55; `piu` f00–f20 + `piu4` f21–f29/f51–f59; `mushi` f00–f19 + `mushi4` f20–f29/f51–f59), **mesmos PNGs sem tocar pixel** (nenhum PNG novo, qualidade igual), com o `imgLut` traduzindo frame → atlas/índice e o mesmo fallback de antes; cada metade empacota com folga e a textura estimada segue ~30,6/32 MB (`SystemMode 64MB`, leve no Old 3DS). `gfx.zip` 463 → **468** (5 `.t3s` novos). Folha nova do Sombra segue **não aplicada** (aguardando a letra do Guigo), frame data/dano/caixas/PvP v3 (`SNAP_TAM 201`)/replay/gameplay intactos, tudo em pt-BR. Testes novos `tools/test_slots_save.py` (harness C real: migração slot 1 sem perder desbloqueio, slot vazio bloqueado, zerar libera e fica, autosave no slot ativo, trocar/carregar, SD falhando cancela a troca) e `tools/test_atlas_dividido.py` (cada frame cai no mesmo PNG de antes, nenhum atlas >700 mil px, empacotamento skyline com folga, textura no orçamento) + suíte completa verde. Sem devkitARM local o `.cia` só sai no CI + teste no 3DS real — **ainda não é a vez do Guigo testar**, sem upload e sem link.

"""


def main():
    readme = BASE / "README.md"
    texto = readme.read_text()
    titulo = "# Aquela Galera - The Fighting Game 3DS\n\n"
    assert texto.startswith(titulo + "> **0.147.0 ")
    readme.write_text(titulo + README_ENTRADA
                      + texto[len(titulo):])
    print("README topo 0.148.0")

    trocas = 0
    for p in sorted((BASE / "tools").glob("test_*.py")):
        t = p.read_text()
        novo = t.replace('VERSAO_JOGO "0.147.0"',
                         'VERSAO_JOGO "0.148.0"')
        novo = novo.replace(
            '"> **0.147.0 (SALVAR AUTOMÁTICO ao voltar ao "',
            '"> **0.148.0 (3 SLOTS DE SAVE + ATLAS "')
        novo = re.sub(r'(\*\*)0\.147\.0 \(SALVAR',
                      r'\g<1>0.148.0 (3 SLOTS', novo)
        novo = novo.replace('> **0.147.0 "',
                            '> **0.148.0 "')
        novo = novo.replace(
            '(SALVAR AUTOMÁTICO ao voltar ao menu principal',
            '(3 SLOTS DE SAVE + ATLAS DIVIDIDOS')
        novo = novo.replace("README topo 0.147.0",
                            "README topo 0.148.0")
        novo = novo.replace("versao 0.147.0",
                            "versao 0.148.0")
        novo = novo.replace("versão 0.147.0",
                            "versão 0.148.0")
        # gfx.zip ganhou os 5 .t3s dos atlas divididos
        novo = novo.replace("463", "468")
        if novo != t:
            p.write_text(novo)
            trocas += 1
    print("pinos atualizados em", trocas, "testes")


if __name__ == "__main__":
    main()
