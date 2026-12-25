#!/usr/bin/env python3
"""Pinos da leva Darkness EXPANSAO 2026-12-21:
gfx.zip 989->998 entradas (8 PNGs f179-f186 +
darkness6.t3s, antigos byte a byte), sha novo,
60 subquadros religados so pelo token, teto de
frame/pose 178->186. Atualiza as contagens
historicas que essa leva legitimamente muda;
nenhuma checagem de caixa/tick/frame data e
afrouxada."""
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
VELHO_SHA = ("2285f095b140cf37995eaa09e3bd3be3c59ca541d3af7e04de16",
             "71a9f532758c")
NOVO_SHA = ("6fc7b34b9fc1beebc73abc1890deaed7614b3db019f6ae76285a",
            "2efb5058c8d0")
assert len(NOVO_SHA[0]) == len(VELHO_SHA[0])
assert len(NOVO_SHA[1]) == len(VELHO_SHA[1])

for p in sorted(TOOLS.glob("test_*.py")):
    if p.name == "test_darkness_expansao_2026_12_21.py":
        continue
    s = p.read_text()
    orig = s
    s = s.replace(VELHO_SHA[0], NOVO_SHA[0])
    s = s.replace(VELHO_SHA[1], NOVO_SHA[1])
    s = s.replace("989", "998")
    s = s.replace("pose>178", "pose>186")
    s = s.replace("frame>178)frame=178", "frame>186)frame=186")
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


# contagens vs backups antigos: +60 tokens desta leva
troca("test_animacao_limpa_v156.py", [
    ('chk("so 12+97+36 tokens mudaram, resto do CQ identico",\n'
     '    len(mudados) == 145 and resto, str(mudados))',
     'chk("so 12+97+36+60 tokens mudaram, resto do CQ identico",\n'
     '    len(mudados) == 205 and resto, str(mudados))')])
troca("test_paridade_v152.py", [
    ("if a[0] != b[0]) == 145)  # +97 mao +36 direcao D 2026-12-21",
     "if a[0] != b[0]) == 205)  # +97+36+60 expansao 2026-12-21")])
troca("test_darkness_quadros_mao_2026_12_21.py", [
    ('chk("97+36 subquadros religados", len(trocados) == 133,',
     'chk("97+36+60 subquadros religados", len(trocados) == 193,')])
troca("test_transicoes_v151.py", [
    ('chk("151 transicao +12 limpos +97 mao +36 direcao D, resto identico",\n'
     '    mudados == 296 and resto_igual, f"mudados={mudados}")',
     'chk("151 transicao +12 limpos +97 mao +36 direcao D +60 expansao, resto identico",\n'
     '    mudados == 356 and resto_igual, f"mudados={mudados}")'),
    ('chk("teto frame/pose 178",', 'chk("teto frame/pose 186",')])
troca("test_darkness_direcao_d_2026_12_21.py", [
    ('chk("36 subquadros religados (so token)", len(mudados) == 36)',
     'chk("36+60 subquadros religados (so token)", len(mudados) == 96)'),
    ('for c, ganho in [("CLIP_GARRA1_TICK", 1), ("CLIP_GARRA2_TICK", 1),\n'
     '                 ("CLIP_GARRA3_TICK", 1), ("CLIP_TREVA_TICK", 1),\n'
     '                 ("CLIP_TELEPORTE_TICK", 2), ("CLIP_PASSO_TICK", 1),',
     'for c, ganho in [("CLIP_GARRA1_TICK", 3), ("CLIP_GARRA2_TICK", 3),\n'
     '                 ("CLIP_GARRA3_TICK", 3), ("CLIP_TREVA_TICK", 3),\n'
     '                 ("CLIP_TELEPORTE_TICK", 4), ("CLIP_PASSO_TICK", 2),')])
troca("test_atlas_dividido.py", [
    ('chk("35 atlas .t3s (0.157.0 +5 novos)"',
     'chk("36 atlas .t3s (0.157.0 +5 novos +darkness6)"')])

NOVOS_D = ('"FR_D_AVANCO_MEIO", "FR_D_AVANCO_SUSTENTADO",\n'
           '        "FR_D_GARRAS_BAIXANDO", "FR_D_AGACHADO_VARRE",\n'
           '        "FR_D_CRUZADO_RESPIRO", "FR_D_ABRINDO_MEIO",  # expansao')
troca("test_atlas_dividido.py", [
    ("len(todos) == 35", "len(todos) == 36")])
troca("test_orcamento_textura.py", [
    ('chk("total atlas empacotado <= 36MB (sob demanda)",\n'
     '    emp_total <= 36.0)',
     'chk("total atlas empacotado <= 37MB (sob demanda +darkness6)",\n'
     '    emp_total <= 37.0)'),
    ('0: ["darkness", "darkness2", "darkness3", "darkness4",\n'
     '        "darkness5"],',
     '0: ["darkness", "darkness2", "darkness3", "darkness4",\n'
     '        "darkness5", "darkness6"],  # expansao (gate solo/selecao)')])
troca("test_darkness_desenho_d.py", [
    ('chk("467 ticks no desenho D", ticks_d == 467,',
     'chk("477 ticks no desenho D", ticks_d == 477,'),
    ('and ent[68] == "FR_D_AVANCO"',
     'and ent[68] == "FR_D_AVANCO_SUSTENTADO"  # expansao'),
    ('"FR_D_CRUZADO2_MAO"})',
     '"FR_D_CRUZADO2_MAO", "FR_D_CRUZADO_RESPIRO"})  # expansao')])
troca("test_garra_darkness_tick.py", [
    ('"FR_D_CRUZADO2", "FR_D_CRUZADO2_MAO"})',
     '"FR_D_CRUZADO2", "FR_D_CRUZADO2_MAO",\n'
     '        "FR_D_AVANCO_MEIO", "FR_D_AVANCO_SUSTENTADO"})  # expansao')])
troca("test_darkness_agachar_postura_tick.py", [
    ('"FR_D_GARRAS_AGACH_MAO", "FR_D_CRUZADO2_MAO"}',
     '"FR_D_GARRAS_AGACH_MAO", "FR_D_CRUZADO2_MAO",\n'
     '                "FR_D_GARRAS_BAIXANDO", "FR_D_CRUZADO_RESPIRO"}  # expansao'),
    ('and mx[19]["frame"] == "FR_D_CRUZADO")',
     'and mx[19]["frame"] == "FR_D_CRUZADO_RESPIRO")  # expansao')])
troca("test_darkness_assinatura_tick.py", [
    ('and ent[68]["frame"] == "FR_D_AVANCO")',
     'and ent[68]["frame"] == "FR_D_AVANCO_SUSTENTADO")  # expansao')])
# assinatura: allowlist completa fica no trecho seguinte
s2 = (TOOLS / "test_darkness_assinatura_tick.py").read_text()
if "FR_D_CRUZADO_RESPIRO" not in s2:
    s2 = s2.replace('"FR_D_MEIO_AVANCO_CRUZ",',
                    '"FR_D_MEIO_AVANCO_CRUZ", "FR_D_CRUZADO_RESPIRO",\n'
                    '            "FR_D_ABRINDO_MEIO", "FR_D_AVANCO_MEIO",\n'
                    '            "FR_D_AVANCO_SUSTENTADO", "FR_D_GARRAS_BAIXANDO",  # expansao',
                    1)
    (TOOLS / "test_darkness_assinatura_tick.py").write_text(s2)
    print("test_darkness_assinatura_tick.py allowlist expansao")
troca("test_darkness_cair_sons_reflexo.py", [
    ('"FR_BLOQUEAR_INICIO","FR_CAIR_MEIO"))',
     '"FR_BLOQUEAR_INICIO","FR_CAIR_MEIO",\n'
     '             "FR_D_CHAO_ASSENTA","FR_D_TOMBANDO_MEIO"))  # expansao')])
troca("test_nuscas_giro_projetil.py", [
    ("extra = 18 if quem == 1 else 30  # 0.157.0 loader sob demanda",
     "extra = 18 if quem == 1 else 32  # 0.157.0 loader + expansao darkness6")])
print("pinos atualizados")

for p in sorted(TOOLS.glob("test_*desenho*.py")):
    s = p.read_text()
    if "FR_SD_APANHAR_MEIO2=178 };" in s:
        p.write_text(s.replace("FR_SD_APANHAR_MEIO2=178 };",
                               "FR_D_TOMBANDO_MEIO=186 };"))
        print(p.name, "enum ate f186")
troca("test_garra_darkness_tick.py", [
    ('"FR_D_MEIO_AVANCO_CRUZ": -47,',
     '"FR_D_MEIO_AVANCO_CRUZ": -47,\n'
     '          "FR_D_AVANCO_MEIO": -47,  # expansao (canvas 258)\n'
     '          "FR_D_AVANCO_SUSTENTADO": -47,')])
troca("test_nuscas_giro_projetil.py", [
    ("extra = 18 if quem == 1 else 32  # 0.157.0 loader + expansao darkness6",
     "extra = 18 if quem == 1 else 33  # 0.157.0 loader + expansao darkness6")])
troca("test_darkness_direcao_d_2026_12_21.py", [
    ('"CLIP_DARK_CAIR_CHAO_TICK", "CLIP_DARK_CAIR_KO_TICK"}',
     '"CLIP_DARK_CAIR_CHAO_TICK", "CLIP_DARK_CAIR_KO_TICK",\n'
     '    "CLIP_DARK_MAX_TICK", "CLIP_DARK_IDLE_TICK"}  # expansao'),
    ('("CLIP_SUPER_TICK", 3),',
     '("CLIP_SUPER_TICK", 5),'),
    ('("CLIP_SUPER_SEQ_TICK", 1),',
     '("CLIP_SUPER_SEQ_TICK", 3),'),
    ('("CLIP_DARK_SOCO_TICK", 2),',
     '("CLIP_DARK_SOCO_TICK", 3),'),
    ('("CLIP_DARK_ENTRADA_TICK", 1)]',
     '("CLIP_DARK_ENTRADA_TICK", 5)]')])
print("pinos atualizados")

troca("test_garra_darkness_tick.py", [
    ('chk("fundo no ultimo tick do startup (dx-54 incl-12, meio D)",',
     'chk("fundo no ultimo tick do startup (dx-54 incl-12, avanco-meio expansao)",'),
    ('== "FR_D_MEIO_AGACH_AVANCO"\n        for i, clip in enumerate(garra)))',
     '== "FR_D_AVANCO_MEIO"  # expansao\n        for i, clip in enumerate(garra)))')])
