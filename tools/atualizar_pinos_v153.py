#!/usr/bin/env python3
"""0.153.0 PRACA DA ROLDAO -- topo do README + pinos
da suite (versao 0.152.0 -> 0.153.0, nome visivel
do cenario idx 4; gfx.zip igual, 569). Referencias
historicas ficam. Rodar uma vez."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

README_ENTRADA = """> **0.153.0 (PRAÇA DA ROLDÃO — renomeação visível do cenário):** o palco jogável idx 4, antes **Praça da Turma**, passa a se chamar **Praça da Roldão** em todas as telas: nome central do cenário (tela VS e canto da luta), faixa do coreto (a placa no palco), **Opções > Cenário**, linha de **Comandos** e nome curto da lista de replays (**Roldão**, pra não encostar no selo FIXO). Só texto visível: **ID 4 igual**, faixa do save 0..4, snapshot/COMECAR/replay aceitando 4, PvP v3 (`SNAP_TAM 201`), decisão do cenário (opção fixa manda, Sobrevivência alterna 4/1, Arcade penúltima no idx 4 e chefão na Usina, sorteio 1..4), tema musical 4 e palco por código/textura intactos — nenhum PNG novo, `gfx.zip` **569** com o mesmo sha256 da 0.152.0; save antigo e replay antigo abrem igual, só o nome na tela muda. O super **BEAT FINAL DA TURMA** não é o cenário e fica intacto. Frame data/dano/caixas/super 70/HUD retrato Opção A/logo/banner/ícone/save 3 slots + desbloqueio global/autosave/sons intactos; todos os modelos 3DS, sem New-only/3D, pt-BR, Sombra D, uma skin, magrinhos, sem raposa, Darkness só garra penúltimo + Sombra chefão. **Honestidade:** renomeação de texto, não é desenho à mão quadro a quadro padrão KOF 2002, não é 100% nem igual ao vídeo ainda. Teste novo `tools/test_praca_roldao.py` + suíte completa verde, render-espelho 500 guardado e conferido (nome cabe na faixa do coreto). Sem devkitARM local o `.cia` só sai no CI + teste no 3DS real — **ainda não é a vez do Guigo testar**, sem upload e sem link.

"""

TROCAS = [
    ('VERSAO_JOGO "0.152.0"', 'VERSAO_JOGO "0.153.0"'),
    ('"> **0.152.0 (PARIDADE FINA com Mobile"',
     '"> **0.153.0 (PRAÇA DA ROLDÃO"'),
    ('"(PARIDADE FINA com Mobile"',
     '"(PRAÇA DA ROLDÃO"'),
    ('> **0.152.0 "', '> **0.153.0 "'),
    ("README topo 0.152.0", "README topo 0.153.0"),
    ("versao 0.152.0", "versao 0.153.0"),
    ("versão 0.152.0", "versão 0.153.0"),
    # nome visivel do cenario nos asserts antigos
    ('idx==4?"PRAÇA DA TURMA"', 'idx==4?"PRAÇA DA ROLDÃO"'),
    ('"Praça da Turma"); /* 0.73.0 */',
     '"Praça da Roldão"); /* 0.73.0 palco; nome 0.153.0 */'),
    ("controles/acessibilidade/Praça\"",
     "controles/acessível/Praça da Roldão\""),
    ('textoM("PRAÇA DA TURMA",cx,289',
     'textoM("PRAÇA DA ROLDÃO",cx,289'),
]


def main():
    readme = BASE / "README.md"
    texto = readme.read_text()
    titulo = "# Aquela Galera - The Fighting Game 3DS\n\n"
    if texto.startswith(titulo + "> **0.152.0 "):
        readme.write_text(titulo + README_ENTRADA
                          + texto[len(titulo):])
        print("README topo 0.153.0")
    trocas = 0
    for p in sorted((BASE / "tools").glob("test_*.py")):
        if p.name == "test_praca_roldao.py":
            continue
        t = p.read_text()
        novo = t
        for velho, novo_txt in TROCAS:
            novo = novo.replace(velho, novo_txt)
        if novo != t:
            p.write_text(novo)
            trocas += 1
    print("pinos atualizados em", trocas, "testes")


if __name__ == "__main__":
    main()
