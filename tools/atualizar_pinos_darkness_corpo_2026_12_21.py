#!/usr/bin/env python3
"""Pinos da leva Darkness CORPO 2026-12-21 noite:
gfx.zip 998->1006 entradas (8 PNGs f187-f194 de
corpo fora dos especiais, darkness6 8->16, antigos
byte a byte), sha novo, 34 subquadros religados so
pelo token, teto de frame/pose 186->194. Atualiza
as contagens historicas que essa leva legitimamente
muda; nenhuma checagem de caixa/tick/frame data e
afrouxada."""
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
VELHO_SHA = ("6fc7b34b9fc1beebc73abc1890deaed7614b3db019f6ae76285a",
             "2efb5058c8d0")
NOVO_SHA = ("47db68ecf5d3fc891a1868972f473dd45c1441c837c7c76ac184",
            "9a9c7f671d88")
assert len(NOVO_SHA[0]) == len(VELHO_SHA[0])
assert len(NOVO_SHA[1]) == len(VELHO_SHA[1])

for p in sorted(TOOLS.glob("test_*.py")):
    if p.name == "test_darkness_corpo_2026_12_21.py":
        continue
    s = p.read_text()
    orig = s
    s = s.replace(VELHO_SHA[0] + VELHO_SHA[1],
                  NOVO_SHA[0] + NOVO_SHA[1])
    s = s.replace(VELHO_SHA[0], NOVO_SHA[0])
    s = s.replace(VELHO_SHA[1], NOVO_SHA[1])
    s = s.replace("998", "1006")
    # hash do banner contem 998: nao e contagem
    s = s.replace("3947693ae1006a", "3947693ae998a")
    s = s.replace("pose>186", "pose>194")
    s = s.replace("frame>186)frame=186", "frame>194)frame=194")
    s = s.replace("FR_D_TOMBANDO_MEIO=186 };",
                  "FR_D_LEVANTAR_IMPULSO_MEIO=194 };")
    if s != orig:
        p.write_text(s)
        print(p.name, "pinos gfx.zip/teto")


def troca(nome, pares):
    p = TOOLS / nome
    s = p.read_text()
    for velho, novo in pares:
        if velho in s:
            s = s.replace(velho, novo)
            print(nome, "pino:", velho[:56].replace("\n", " "))
        else:
            print(nome, "NAO ACHOU:", velho[:56].replace("\n", " "))
    p.write_text(s)


# contagens vs backups antigos: +34 tokens desta leva
troca("test_animacao_limpa_v156.py", [
    ('chk("so 12+97+36+60 tokens mudaram, resto do CQ identico",\n'
     '    len(mudados) == 205 and resto, str(mudados))',
     'chk("so 12+97+36+60+34 tokens mudaram, resto do CQ identico",\n'
     '    len(mudados) == 238 and resto, str(mudados))')])
troca("test_paridade_v152.py", [
    ("if a[0] != b[0]) == 205)  # +97+36+60 expansao 2026-12-21",
     "if a[0] != b[0]) == 238)  # +97+36+60+33 liquido 2026-12-21")])
troca("test_darkness_quadros_mao_2026_12_21.py", [
    ('chk("97+36+60 subquadros religados", len(trocados) == 193,',
     'chk("97+36+60+34 subquadros religados", len(trocados) == 226,')])
troca("test_transicoes_v151.py", [
    ('chk("151 transicao +12 limpos +97 mao +36 direcao D +60 expansao, resto identico",\n'
     '    mudados == 356 and resto_igual, f"mudados={mudados}")',
     'chk("151 transicao +12 limpos +97 mao +36 direcao D +60 expansao +34 corpo, resto identico",\n'
     '    mudados == 389 and resto_igual, f"mudados={mudados}")'),
    ('chk("teto frame/pose 186",', 'chk("teto frame/pose 194",')])
troca("test_darkness_direcao_d_2026_12_21.py", [
    ('chk("36+60 subquadros religados (so token)", len(mudados) == 96)',
     'chk("36+60+34 subquadros religados (so token)", len(mudados) == 130)')])
# expansao: backup dela e pre-expansao; agora 60+34 tokens,
# darkness6 com 16 quadros, cair/idle ganham +1 do corpo
troca("test_darkness_expansao_2026_12_21.py", [
    ('chk("60 subquadros religados (so token)", len(mudados) == 60,',
     'chk("60+34 subquadros religados (so token)", len(mudados) == 94,'),
    ('chk("darkness6.t3s rgba5551 com os 8 quadros",',
     'chk("darkness6.t3s rgba5551 com os 16 quadros (expansao+corpo)",'),
    ("f\"darkness_f{n}.png\" for n in range(179, 187)))",
     "f\"darkness_f{n}.png\" for n in range(179, 195)))"),
    ('chk(f"area darkness6 {area}px <= 262144 (512x512)",\n'
     '    area <= 512 * 512)',
     'chk(f"area darkness6 {area}px <= 524288 (1024x512 corpo)",\n'
     '    area <= 1024 * 512)'),
    ('("CLIP_DARK_CAIR_CHAO_TICK", 2),',
     '("CLIP_DARK_CAIR_CHAO_TICK", 3),  # +1 corpo'),
    ('("CLIP_DARK_IDLE_TICK", 1),',
     '("CLIP_DARK_IDLE_TICK", 2),  # +1 corpo')])
print("pinos atualizados")
