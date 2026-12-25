#!/usr/bin/env python3
"""0.151.0 TRANSICOES -- topo do README + pinos
da suite (versao 0.150.0 -> 0.151.0, gfx.zip
499 -> 569 + hash novo, teto frame/pose
158 -> 178, contagens de atlas que cresceram
com os frames novos na folga). Referencias
historicas ficam. Rodar uma vez, depois de
aplicar_v151_transicoes.py e gerar os frames."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

README_ENTRADA = """> **0.151.0 (TRANSIÇÕES QUADRO A QUADRO que faltavam — auditoria dos 7):** auditei os **274 clips / 6105 quadros** dos sete: **3366 pares consecutivos repetem o mesmo frame** mudando só offset/escala/inclinação (derivado, não desenho novo) — os holds maiores são entrada (75t, assinatura aprovada), super-seq (84t) e cair-chão (38t, deitado de propósito). O buraco seguro eram as **poses de transição das folhas aprovadas que nunca entraram**: agora são **10 frames novos por lutador `f159-f168`** (correr retorno, agachar início/retorno, bloquear início/retorno, pular preparo, pouso meio, apanhar fundo, cair tombando, levantar meio2 — folhas das 0.144/0.145 nas direções aprovadas Darkness D, Batuta D, Nuscas D, Alex D, Piu C, Mushi E; Darkness só garras, Nuscas verde sem computador, Alex bandana azul sem METAL, Piu cordão reto, Mushi vermelha sem avental/raio, magrinhos, uma skin, sem raposa) e **10 do Sombra `f169-f178`** (andar/correr meio, pular preparo, pouso meio, agachar/bloquear início/retorno, virar meio, apanhar meio2 — folhas D da 0.150.0, capuz/olhos vermelhos/garras; no golpe segue a silhueta do estilo copiado). **151 quadros** dos clips genéricos e tick dos seis trocam só o frame (correr/dash/virar-correr, agachar, bloquear/troca, pular/pouso, apanhar/tonto, cair/queda/rec-aérea/rolamento, levantar, esquiva) com ticks/offset/escala/inclinação/smear/hurt/hit de cada quadro **idênticos** — frame data/dano/caixas/super 70 intactos por construção; esquiva/rolamento/virar/tonto do Sombra deixam de ser um frame congelado. **Textura:** nenhum atlas novo, os 70 PNGs moram na folga dos atlas existentes (`NOVO151_SHEET/IDX`, fallback pro equivalente), empacotado estimado **~30,4/32 MB igual**, `gfx.zip` **569** íntegro. HUD/logo/save em slots + desbloqueio global/PvP v3 (`SNAP_TAM 201`)/sons intactos. **Honestidade:** folhas geradas nas direções aprovadas com poses selecionadas/recortadas + transformação tick a tick nos holds; não é desenho à mão quadro a quadro padrão KOF 2002, não é 100% nem igual ao vídeo ainda. Teste novo `tools/test_transicoes_v151.py` + suíte completa verde, renders-espelho 494–496 guardados. Sem devkitARM local o `.cia` só sai no CI + teste no 3DS real — **ainda não é a vez do Guigo testar**, sem upload e sem link.

"""

TROCAS = [
    ('VERSAO_JOGO "0.150.0"', 'VERSAO_JOGO "0.151.0"'),
    ('"> **0.150.0 (SOMBRA LETRA D aprovada pelo '
     'Guigo em 2026-12-20, corpo inteiro)"',
     '"> **0.151.0 (TRANSIÇÕES QUADRO A QUADRO"'),
    ('"(SOMBRA LETRA D aprovada pelo Guigo em '
     '2026-12-20, corpo inteiro)"',
     '"(TRANSIÇÕES QUADRO A QUADRO"'),
    ('> **0.150.0 "', '> **0.151.0 "'),
    ("README topo 0.150.0", "README topo 0.151.0"),
    ("versao 0.150.0", "versao 0.151.0"),
    ("versão 0.150.0", "versão 0.151.0"),
    ("== 499", "== 569"),
    ("==499", "==569"),
    ("gfx.zip 499", "gfx.zip 569"),
    ("499 integro", "569 integro"),
    ("499 íntegro", "569 íntegro"),
    ("e24affa20b938a72fcc595bcb859fe03714fe69011f0eda",
     "7fb1c85ab6d0feaf0c42e1e408e7763ea190ab58c3661ddc"),
    ('"22dd7ea22caf90f20"', '"f250ff43b9b46aa8"'),
    ("frame>158)frame=158", "frame>178)frame=178"),
    ("pose>158", "pose>178"),
    ("FR_SD_D_RETORNO=158 };", "FR_SD_APANHAR_MEIO2=178 };"),
    ("ATLAS_ALEX3_N 12", "ATLAS_ALEX3_N 19"),
    ("ATLAS_BATUTA3_N 12", "ATLAS_BATUTA3_N 17"),
    ("ATLAS_DARK3_N 12", "ATLAS_DARK3_N 17"),
    ("ATLAS_MUSHI3_N 12", "ATLAS_MUSHI3_N 17"),
    ("ATLAS_NUSCAS3_N 12", "ATLAS_NUSCAS3_N 17"),
    ("ATLAS_PIU3_N 12", "ATLAS_PIU3_N 16"),
    ("#define ATLAS_DARK5_N 15", "#define ATLAS_DARK5_N 17"),
    ("#define ATLAS_SOMBRA_N 27", "#define ATLAS_SOMBRA_N 29"),
    ("ATLAS_N2[6]={15,25,5,5,21,5}",
     "ATLAS_N2[6]={16,35,6,6,22,6}"),
    ("ATLAS_N5[6]={0,0,20,16,0,21}",
     "ATLAS_N5[6]={0,0,21,19,0,22}"),
]


def main():
    readme = BASE / "README.md"
    texto = readme.read_text()
    titulo = "# Aquela Galera - The Fighting Game 3DS\n\n"
    if texto.startswith(titulo + "> **0.150.0 "):
        readme.write_text(titulo + README_ENTRADA
                          + texto[len(titulo):])
        print("README topo 0.151.0")

    trocas = 0
    for p in sorted((BASE / "tools").glob("test_*.py")):
        if p.name == "test_transicoes_v151.py":
            continue
        t = p.read_text()
        novo = t
        for velho, novo_txt in TROCAS:
            novo = novo.replace(velho, novo_txt)
        if novo != t:
            p.write_text(novo)
            trocas += 1
    print("pinos atualizados em", trocas, "testes")

    # orcamento: LB grosso sobe com os frames na
    # folga (soma de potencias de 2 por atlas);
    # empacotado segue ~30,4MB e e o teto real
    orc = BASE / "tools/test_orcamento_textura.py"
    t = orc.read_text()
    t = t.replace(
        'chk("LB <= 29,5MB (0.150.0 Sombra D; empacotado e o teto real)",\n    lb_total <= 29.5)',
        'chk("LB <= 30,5MB (0.151.0 transicoes na folga; empacotado e o teto real)",\n    lb_total <= 30.5)')
    orc.write_text(t)
    print("orcamento LB atualizado")


if __name__ == "__main__":
    main()
