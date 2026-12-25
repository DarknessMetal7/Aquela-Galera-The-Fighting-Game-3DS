#!/usr/bin/env python3
"""Pinos da leva Darkness direcao D 2026-12-21:
gfx.zip mudou de bytes (9 PNGs do Darkness
repintados dentro do alfa, 989 entradas iguais) e
36 subquadros de clips do Darkness religados pra
meios distintos da familia D (so token). Atualiza
o sha do gfx.zip e as contagens historicas que
essa leva legitimamente muda (tokens vs backups
antigos, ticks FR_D_, isenção dos PNGs editados
nos testes de desenho dos outros lutadores,
correcao de pivo do meio garras->agachado nas
garras); nenhuma checagem de caixa/tick/frame
data e afrouxada."""
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
VELHOS = [("ce32441fc360f5d03f76fa79a984642831aca51dea0116956",
           "467ecabbcbdaea4"),
          ("b926642fec8fb73850676f1a50511fe665abad81fe04b4c0538",
           "f10dbdefc48c4"),
          ("1024942364bb5b0ead9b9e2149cf5c34579551b9953f5663d67",
           "b24e4602604d5"),
          ("82d331cca508ccf94433f6afc851fe889f4e5f4b33898e46990941",
           "dfdefc984b")]
NOVO = ("2285f095b140cf37995eaa09e3bd3be3c59ca541d3af7e04de16",
        "71a9f532758c")
EDITADOS = ("darkness_f69.png", "darkness_f70.png",
            "darkness_f15.png", "darkness_f37.png",
            "darkness_f46.png", "darkness_f57.png",
            "darkness_f58.png", "darkness_f54.png",
            "darkness_f167.png")

for p in sorted(TOOLS.glob("test_*.py")):
    s = p.read_text()
    orig = s
    for velho in VELHOS:
        s = s.replace(velho[0], NOVO[0]).replace(velho[1], NOVO[1])
    if s != orig:
        p.write_text(s)
        print(p.name, "sha gfx.zip")


def troca(nome, pares):
    p = TOOLS / nome
    s = p.read_text()
    for velho, novo in pares:
        if velho in s:
            s = s.replace(velho, novo)
            print(nome, "pino:", velho[:48].replace("\n", " "))
    p.write_text(s)


# contagens vs backups antigos: +39 tokens desta leva
troca("test_animacao_limpa_v156.py", [
    ('chk("so 12+97 tokens mudaram, resto do CQ identico",\n'
     '    len(mudados) == 109 and resto, str(mudados))',
     'chk("so 12+97+36 tokens mudaram, resto do CQ identico",\n'
     '    len(mudados) == 145 and resto, str(mudados))')])
troca("test_paridade_v152.py", [
    ("if a[0] != b[0]) == 109)  # +97 Darkness mao 2026-12-21",
     "if a[0] != b[0]) == 145)  # +97 mao +36 direcao D 2026-12-21")])
troca("test_darkness_quadros_mao_2026_12_21.py", [
    ('chk("97 subquadros religados", len(trocados) == 97,',
     'chk("97+36 subquadros religados", len(trocados) == 133,')])
troca("test_transicoes_v151.py", [
    ('chk("151 transicao +12 limpos +97 Darkness mao, resto identico",\n'
     '    mudados == 260 and resto_igual, f"mudados={mudados}")',
     'chk("151 transicao +12 limpos +97 mao +36 direcao D, resto identico",\n'
     '    mudados == 296 and resto_igual, f"mudados={mudados}")')])
troca("test_darkness_desenho_d.py", [
    ('chk("466 ticks no desenho D", ticks_d == 466,',
     'chk("467 ticks no desenho D", ticks_d == 467,')])
# pivo do meio garras->agachado nas garras (mesmo
# canvas/correcao do agachado, f68/f63 148px)
troca("test_garra_darkness_tick.py", [
    ('CORR_D = {"FR_D_AGACHADO_GARRA": -8,',
     'CORR_D = {"FR_D_AGACHADO_GARRA": -8,\n'
     '          "FR_D_MEIO_GARRAS_AGACH": -8,  # direcao D\n'
     '          "FR_D_MEIO_CRUZ_ABRE": -7,')])
# PNGs editados isentos do byte-a-byte nos desenhos
# dos outros lutadores (so arquivos do Darkness)
lista = ", ".join(f'"{n}"' for n in EDITADOS)
for nome in ("test_batuta_desenho_d.py", "test_nuscas_desenho_d.py",
             "test_alex_desenho_d.py", "test_piu_desenho_c.py"):
    troca(nome, [
        ('and nome not in ("darkness_f19.png", "darkness_f39.png")'
         '  # 2026-12-21',
         'and nome not in ("darkness_f19.png", "darkness_f39.png")'
         '  # 2026-12-21\n'
         f'    and nome not in ({lista})  # direcao D')])
lista_gfx = ", ".join(f'"gfx/{n}"' for n in EDITADOS)
troca("test_mushi_desenho_e.py", [
    ('mudados_ok |= {"gfx/darkness_f19.png", "gfx/darkness_f39.png"}'
     '  # 2026-12-21',
     'mudados_ok |= {"gfx/darkness_f19.png", "gfx/darkness_f39.png"}'
     '  # 2026-12-21\n'
     f'mudados_ok |= {{{lista_gfx}}}  # direcao D')])
print("pinos atualizados")
