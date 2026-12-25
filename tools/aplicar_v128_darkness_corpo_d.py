#!/usr/bin/env python3
"""0.128.0 CORPO DO DARKNESS NA DIRECAO D (paridade
Mobile 0.133.0): sobe versao/cabecalho/README e os
pinos de versao dos testes sobre a 0.127.0 (backups
tools/main-antes-v128-darkness-corpo-d.c.bak e
tools/README-antes-v128-darkness-corpo-d.md.bak).
Os sprites f00-f59 foram harmonizados por
tools/gerar_sprites_darkness_corpo_d_v128.py.
Rodar uma vez; cada troca exige ocorrencia unica."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

CABECALHO = """/* 3DS 0.128.0 (DARKNESS 1/6: CORPO NA DIRECAO D
 * -- paridade Mobile 0.133.0, partes dificeis
 * primeiro; folha D aprovada pelo Guigo em
 * 2026-12-19: sombreado suave, rosto limpo).
 * A folha D so tem poses em pe: andar/pular/
 * apanhar/cair desenhados nao existem nela e
 * derivar recortando tronco/perna viraria
 * Frankenstein -- ficam pra folha nova aprovada.
 * A lacuna real era a QUEBRA de cor entre o idle
 * D novo e o corpo restante: medido nos sprites,
 * o roxo das poses aprovadas f00-f59 tinha
 * saturacao mediana 0,67-0,94 (cabelo/chama neon,
 * halo roxo na borda do alfa) contra 0,39-0,52
 * nos quadros D f60-f71. As 60 poses restantes
 * foram harmonizadas pra paleta D sem redesenhar
 * nada (tools/gerar_sprites_darkness_corpo_d_v128.py,
 * mesma formula do Mobile): compressao de croma
 * preservando luma -- roxo mantem 52% do croma no
 * pico, resto saturado 82%, despill de 40% na
 * borda semitransparente; 144439 pixels. Alfa,
 * dimensoes, silhueta, rosto e pose identicos ao
 * backup; quadros D f60-f71 byte a byte e o
 * retrato do HUD recortado do f29 harmonizado
 * (mesmo recorte 64x64 x24 da Opcao A, paleta
 * coerente); cabelo segue roxo sem neon.
 * Saturacao mediana depois: 0,49-0,63 na maioria
 * (chama do super f37/f39 em 0,75/0,69, era
 * 0,94/0,92 -- efeito mantem um fio de punch).
 * Nenhum clip/tick/caixa/frame data/dano/custo/
 * balanceamento/super canonico muda (main.c so
 * cabecalho + VERSAO_JOGO), PvP v3 sem campo novo
 * (SNAP_TAM 201), outros 5 intactos (hashes em
 * tools/hashes-antes-v128.json), HUD retrato
 * Opcao A/logo/banner/icone/magrinho/uma skin/
 * sem raposa/bola roxa/Darkness so garra
 * penultimo + Assombrado chefao intactos.
 * gfx.zip 397 integro reconstruido na mesma
 * ordem, SystemMode 64MB, RGBA5551, linear
 * ~27MB<32MB, sem 3D obrigatorio. Renders-espelho
 * 434-436 guardados sem apresentar (regra 3
 * imagens/3h). Honestidade: nao e desenho novo
 * nem quadro a quadro KOF 2002 -- e a
 * recombinacao fina das poses aprovadas agora na
 * mesma paleta do D; andar/pular/apanhar/cair
 * desenhados dependem de folha nova aprovada,
 * vozes reais e folha D do Batuta (2/6) seguem
 * pendentes; nao e 100% nem igual ao video.
 * Teste novo tools/test_darkness_corpo_d.py.
 * Sem devkitARM local o .cia so sai no CI + 3DS
 * real -- ainda nao e a vez do Guigo testar,
 * sem upload). */
"""

README_TOPO = """> **0.128.0 (DARKNESS 1/6: CORPO NA DIREÇÃO D — paridade Mobile 0.133.0, partes difíceis primeiro):** a folha D aprovada pelo Guigo (2026-12-19 18:00, sombreado suave, rosto limpo) só tem poses em pé — andar/pular/apanhar/cair desenhados não existem nela e derivar recortando tronco/perna viraria Frankenstein, arte inventada que não entra; ficam pra folha nova aprovada. A lacuna real auditada era a **quebra de cor entre o idle D novo e o corpo restante**: medido nos sprites, o roxo das poses aprovadas f00–f59 tinha saturação mediana **0,67–0,94** (cabelo/chama neon, halo roxo na borda do alfa) contra **0,39–0,52** nos quadros D f60–f71 — sair do idle cruzado pra andar/apanhar/cair/bloquear estourava de cor. As **60 poses restantes** foram harmonizadas pra paleta D sem redesenhar nada (`tools/gerar_sprites_darkness_corpo_d_v128.py`, mesma fórmula do Mobile): compressão de croma preservando luma (roxo mantém 52% do croma no pico, resto saturado 82%, despill de 40% na borda semitransparente), **144.439 pixels**; alfa/dimensões/silhueta/rosto/pose idênticos ao backup, quadros D f60–f71 byte a byte e retrato do HUD recortado do f29 harmonizado (mesmo recorte 64×64 x24 da Opção A, paleta coerente), cabelo segue roxo sem neon. Saturação mediana depois: **0,49–0,63** na maioria (chama do super f37/f39 em 0,75/0,69, era 0,94/0,92 — efeito mantém um fio de punch). Nenhum clip/tick/caixa/frame data/dano/custo/balanceamento/super canônico muda, **PvP v3 sem campo novo** (`SNAP_TAM 201`), outros 5 intactos (hashes em `tools/hashes-antes-v128.json`), HUD retrato Opção A/logo/banner/ícone/magrinho/uma skin/sem raposa/bola roxa/Darkness só garra penúltimo + Assombrado chefão intactos. `gfx.zip` **397** íntegro reconstruído na mesma ordem, `SystemMode: 64MB`, RGBA5551, linear ~27MB<32MB, sem 3D obrigatório. Renders-espelho **434–436** guardados sem apresentar (Regra das 3 imagens a cada 3 horas). **Honestidade:** não é desenho novo nem quadro a quadro KOF 2002 — é a recombinação fina das poses aprovadas agora na mesma paleta do D; andar/pular/apanhar/cair desenhados dependem de folha nova aprovada, vozes reais e folha D do Batuta (2/6) seguem pendentes; **não é 100% nem igual ao vídeo ainda**. Teste novo `tools/test_darkness_corpo_d.py`. Sem devkitARM local: `.cia` só no CI + teste no 3DS real — pela Regra, ainda não é a vez do Guigo testar, sem upload.
>
"""


def main():
    main_c = BASE / "source/main.c"
    texto = main_c.read_text()
    assert texto.startswith("/* 3DS 0.127.0 (CPU LE O CANTO")
    assert texto.count('#define VERSAO_JOGO "0.127.0"') == 1
    texto = CABECALHO + texto
    texto = texto.replace('#define VERSAO_JOGO "0.127.0"',
                          '#define VERSAO_JOGO "0.128.0"')
    main_c.write_text(texto)

    readme = BASE / "README.md"
    texto = readme.read_text()
    assert texto.startswith("# Real Fighters 3DS\n\n> **0.127.0 ")
    texto = texto.replace("# Real Fighters 3DS\n\n",
                          "# Real Fighters 3DS\n\n" + README_TOPO, 1)
    readme.write_text(texto)

    pinos = 0
    for teste in sorted((BASE / "tools").glob("test_*.py")):
        t = teste.read_text()
        novo = t.replace('#define VERSAO_JOGO "0.127.0"',
                         '#define VERSAO_JOGO "0.128.0"')
        novo = novo.replace(
            'R.startswith("# Real Fighters 3DS\\n\\n> **0.127.0 "',
            'R.startswith("# Real Fighters 3DS\\n\\n> **0.128.0 "')
        novo = novo.replace(
            'README.startswith("# Real Fighters 3DS\\n\\n> **0.127.0 "',
            'README.startswith("# Real Fighters 3DS\\n\\n> **0.128.0 "')
        if novo != t:
            teste.write_text(novo)
            pinos += 1
    print(f"0.128.0 aplicada; pinos atualizados em {pinos} testes")


if __name__ == "__main__":
    main()
