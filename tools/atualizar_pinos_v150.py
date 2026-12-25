#!/usr/bin/env python3
"""0.150.0 SOMBRA LETRA D -- topo do README +
pinos da suite (versao 0.149.0 -> 0.150.0 nos
pinos de VERSAO_JOGO/README topo e gfx.zip
468 -> 499 nas contagens). Referencias
historicas ficam. Rodar uma vez, depois de
aplicar_v150_sombra_d.py e gerar os frames."""
import shutil
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

README_ENTRADA = """> **0.150.0 (SOMBRA LETRA D aprovada pelo Guigo em 2026-12-20, corpo inteiro):** o Sombra ganhou desenho novo na direção D (capuz pontudo, rosto vazio preto, só dois olhos vermelhos em fenda, manto roxo rasgado, mãos sempre em garra, magrinho na proporção do Darkness, uma skin, sem raposa) — **27 frames novos `sombra_f132-f158`** no atlas próprio `sombra` (RGBA5551, carregado por último; sem ele a forma padrão cai na silhueta procedural de antes, sem crash): guarda/guarda2 da folha D, assinatura e meio, **andar x3, correr x3 (dash lê os mesmos), pular subir/topo/cair, apanhar x2, cair x2/chão/deitado/levantar/levantar2, agachar (esquiva lê o mesmo), bloquear, virar de costas, tonto** e garra/retorno da folha D, das folhas de corpo na direção D em `opcoes/desenho-novo-sombra/` (recorte por gradiente, fundo roxo saturado; altura de referência 168 igual aos seis). A **forma padrão** (seleção, VS, retrato do HUD recortado da guarda, escada, ending, vitória e a luta fora do golpe, com rastro e reflexo) desenha o frame do estado pelo clip/pose que já existiam; **no golpe continua a silhueta escura do estilo copiado** com borda roxa e olhos vermelhos — é a identidade dele e preserva frame data/caixas/leitura de todos os golpes. Troca de estilo a cada 480f/terços de vida, super 70 do estilo, chefão vida x1,6/dano +25%, Darkness penúltimo + Sombra chefão, save em slots com desbloqueio global, PvP v3 (`SNAP_TAM 201`) e replay intactos, sem campo novo. **Textura:** o atlas do Sombra (+2,0 MB estimado) não cabia nos ~30,6/32 MB, então `piu2`/`nuscas2`/`alex2` foram divididos após o f34 (`piu5`/`nuscas5`/`alex5`, mesmos PNGs sem tocar pixel, padrão da 0.148.0): total empacotado estimado **~30,4/32 MB**, `gfx.zip` **499** íntegro. **Honestidade:** folhas geradas na direção D aprovada com poses selecionadas/recortadas + transformação tick a tick dos clips de sempre sobre elas; não é desenho à mão quadro a quadro padrão KOF 2002, não é 100% nem igual ao vídeo ainda. Teste novo `tools/test_sombra_desenho_d.py` + suíte completa verde. Sem devkitARM local o `.cia` só sai no CI + teste no 3DS real — **ainda não é a vez do Guigo testar**, sem upload e sem link.

"""


def main():
    readme = BASE / "README.md"
    texto = readme.read_text()
    titulo = "# Aquela Galera - The Fighting Game 3DS\n\n"
    if texto.startswith(titulo + "> **0.149.0 "):
        readme.write_text(titulo + README_ENTRADA
                          + texto[len(titulo):])
        print("README topo 0.150.0")

    trocas = 0
    for p in sorted((BASE / "tools").glob("test_*.py")):
        t = p.read_text()
        novo = t.replace('VERSAO_JOGO "0.149.0"',
                         'VERSAO_JOGO "0.150.0"')
        novo = novo.replace(
            '\"> **0.149.0 (SOMBRA GLOBAL: liberou uma vez, '
            'fica liberado em todos os slots\"',
            '\"> **0.150.0 (SOMBRA LETRA D aprovada pelo '
            'Guigo em 2026-12-20, corpo inteiro)\"')
        novo = novo.replace(
            '"(SOMBRA GLOBAL: liberou uma vez, fica '
            'liberado em todos os slots"',
            '"(SOMBRA LETRA D aprovada pelo Guigo em '
            '2026-12-20, corpo inteiro)"')
        novo = novo.replace('> **0.149.0 "',
                            '> **0.150.0 "')
        novo = novo.replace("README topo 0.149.0",
                            "README topo 0.150.0")
        novo = novo.replace("versao 0.149.0",
                            "versao 0.150.0")
        novo = novo.replace("versão 0.149.0",
                            "versão 0.150.0")
        # gfx.zip 468 -> 499 (contagens e rotulos;
        # nome de render 468-*.png fica)
        novo = novo.replace("== 468", "== 499")
        novo = novo.replace("==468", "==499")
        novo = novo.replace("gfx.zip 468", "gfx.zip 499")
        novo = novo.replace("468 integro", "499 integro")
        novo = novo.replace("468 íntegro", "499 íntegro")
        # hash do gfx.zip novo e teto de frame 158
        novo = novo.replace(
            "7fdf771c5d60675b492f4ae98c2b4085966fdfc0941bc8fc",
            "e24affa20b938a72fcc595bcb859fe03714fe69011f0eda")
        novo = novo.replace(
            '"5efa648047e283ea"',
            '"22dd7ea22caf90f20"')
        novo = novo.replace("frame>131)frame=131",
                            "frame>158)frame=158")
        novo = novo.replace("pose>131", "pose>158")
        if novo != t:
            p.write_text(novo)
            trocas += 1
    print("pinos atualizados em", trocas, "testes")


if __name__ == "__main__":
    main()
