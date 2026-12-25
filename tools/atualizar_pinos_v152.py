#!/usr/bin/env python3
"""0.152.0 PARIDADE FINA -- topo do README + pinos
da suite (versao 0.151.0 -> 0.152.0, hash do
gfx.zip novo; contagem 569 igual). Referencias
historicas ficam. Rodar uma vez, depois de
aplicar_v152_paridade.py + harmonizar_batuta."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

README_ENTRADA = """> **0.152.0 (PARIDADE FINA com Mobile 0.157.0/R36S v2.33.0):** auditoria de paridade achou 3 buracos. **(1) Vitória limpa nas telas:** o clip da luta já evitava o f28, mas vitória/time/Sobrevivência/ending desenhavam `FR_VITORIA` direto — o Nuscas aparecia com a **janela verde de computador** e o Mushi com o **raio azul**, contra a regra (Nuscas sem negócio de computador/erro; Mushi de camiseta vermelha sem avental/raio) e contra o Mobile 0.157.0, que matou a janela. Agora `frameVitoriaTela` troca Nuscas/Mushi pro `FR_VITORIA2` limpo e `frameVitoriaEnding` alterna `VITORIA2/TAUNT2` pra eles, com a alternância do ending preservada pros outros quatro. **(2) Sombra troca de estilo com clip de transição de 18f** (R36S v2.32.0): derivado dos primeiros 18f do aviso `SOMBRA COPIA` que já viaja no snapshot PvP v3 — **sem campo novo**, convidado e replay derivam igual; o corpo D aperta de perfil até escX 0,72 no meio, ghost roxo dos dois lados e assenta no estilo novo, só desenho e sem trava nova. **(3) Batuta chute/agachar na paleta aprovada** (R36S v2.33.0): f23/f38/f49 mediam sat 0,50–0,52/lum 75–78 contra a guarda 0,35/48; harmonizados por código pra sat 0,37/lum 48–53, mesmo canvas/alfa/silhueta, conferidos visualmente (barba/rosto limpos). Nenhum PNG novo, `gfx.zip` **569** íntegro e igual ao disco, textura empacotada estimada **~30,4/32 MB** igual. Frame data/dano/caixas/super 70/HUD retrato Opção A/logo/save 3 slots + desbloqueio global/autosave/PvP v3 (`SNAP_TAM 201`)/sons intactos; todos os modelos 3DS, sem New-only/3D, pt-BR, Sombra D, uma skin, magrinhos, sem raposa, Darkness só garra penúltimo + Sombra chefão. **Honestidade:** paridade fina de desenho/código, não é desenho à mão quadro a quadro padrão KOF 2002, não é 100% nem igual ao vídeo ainda. Teste novo `tools/test_paridade_v152.py` + suíte completa verde, renders-espelho 497–499 guardados. Sem devkitARM local o `.cia` só sai no CI + teste no 3DS real — **ainda não é a vez do Guigo testar**, sem upload e sem link.

"""

TROCAS = [
    ('VERSAO_JOGO "0.151.0"', 'VERSAO_JOGO "0.152.0"'),
    ('"> **0.151.0 (TRANSIÇÕES QUADRO A QUADRO"',
     '"> **0.152.0 (PARIDADE FINA com Mobile"'),
    ('"(TRANSIÇÕES QUADRO A QUADRO"',
     '"(PARIDADE FINA com Mobile"'),
    ('> **0.151.0 "', '> **0.152.0 "'),
    ("README topo 0.151.0", "README topo 0.152.0"),
    ("versao 0.151.0", "versao 0.152.0"),
    ("versão 0.151.0", "versão 0.152.0"),
    ("7fb1c85ab6d0feaf0c42e1e408e7763ea190ab58c3661ddc",
     "1dbf0a2734ac70d7fcab5f9ff89419ad35b1168afd63"),
    ('"f250ff43b9b46aa8"', '"1a44b7cb8e37f27a6452"'),
]


def main():
    readme = BASE / "README.md"
    texto = readme.read_text()
    titulo = "# Aquela Galera - The Fighting Game 3DS\n\n"
    if texto.startswith(titulo + "> **0.151.0 "):
        readme.write_text(titulo + README_ENTRADA
                          + texto[len(titulo):])
        print("README topo 0.152.0")
    trocas = 0
    for p in sorted((BASE / "tools").glob("test_*.py")):
        if p.name == "test_paridade_v152.py":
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
