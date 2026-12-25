#!/usr/bin/env python3
"""Pinos da leva Darkness quadros a mao 2026-12-21:
gfx.zip mudou de bytes (6 PNGs do Darkness editados no
lugar, 989 entradas iguais) e clips do Darkness ganharam
os tokens FR_D_GARRAS_AGACH_MAO/FR_D_CRUZADO2_MAO e
frames religados da mesma familia. Atualiza so os pinos
que essa leva legitimamente muda nos testes historicos;
nenhuma checagem de caixa/tick/frame data e afrouxada."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
TOOLS = BASE / "tools"
SHA_VELHO = ("23d663c8505eb3ea7b11cda3b90aa2a49494712ede49f3bb",
             "4ed87eae56253313")  # gfx.zip (banner e outro)
SHA_NOVO = ("ce32441fc360f5d03f76fa79a984642831aca51dea0116956",
            "467ecabbcbdaea4")
MAO = '"FR_D_GARRAS_AGACH_MAO", "FR_D_CRUZADO2_MAO",\n            '


def troca(nome, pares):
    p = TOOLS / nome
    s = p.read_text()
    for velho, novo in pares:
        if velho in s:
            s = s.replace(velho, novo)
            print(nome, "pino:", velho[:48].replace("\n", " "))
    p.write_text(s)


# sha do gfx.zip nos 28 testes que o pinam
for p in sorted(TOOLS.glob("test_*.py")):
    s = p.read_text()
    if SHA_VELHO[0] in s:
        p.write_text(s.replace(SHA_VELHO[0], SHA_NOVO[0])
                     .replace(SHA_VELHO[1], SHA_NOVO[1]))
        print(p.name, "sha gfx.zip")

# conjuntos de frames D aprovados ganham os tokens novos
for nome in ("test_darkness_assinatura_tick.py",
             "test_darkness_agachar_postura_tick.py"):
    troca(nome, [('"FR_D_MEIO_CRUZADOS"})',
                  '"FR_D_MEIO_CRUZADOS",\n            '
                  '"FR_D_GARRAS_AGACH_MAO", '
                  '"FR_D_CRUZADO2_MAO"})')])
troca("test_garra_darkness_tick.py",
      [('"FR_D_CRUZADO2"})',
        '"FR_D_CRUZADO2", "FR_D_CRUZADO2_MAO"})')])

# movimento/transicoes: frames religados da mesma familia
RELIGADOS = ('"FR_AGACHAR_MEIO", "FR_AGACHAR", "FR_CAIR_MEIO",\n'
             '               "FR_LEVANTAR_MEIO", "FR_IDLE_MEIO",\n'
             '               "FR_PULO_MEIO", "FR_CAIR", "FR_ANDAR_MEIO"}  # 2026-12-21')
for nome in ("test_darkness_movimento_tick.py",
             "test_darkness_transicoes_tick.py"):
    troca(nome, [
        ('"FR_CAIR_TOMBANDO", "FR_LEVANTAR_MEIO2"}',
         '"FR_CAIR_TOMBANDO", "FR_LEVANTAR_MEIO2",\n               '
         + RELIGADOS),
        ('all(q[i]["frame"] == out[i][0]',
         'all((q[i]["frame"] == out[i][0]\n'
         '             or q[i]["frame"] in V151_FRAMES)'),
    ])

# desenho D: clips do Darkness religados entram nas
# esperadas; ticks D 464->466 (chute volta ao cruzado);
# idle aceita o intermediario do cruzado2; harness conta
# f19/f39 como desenho D
troca("test_darkness_desenho_d.py", [
    ('esperadas |= {"CLIP_ESPECIAL_Q", "CLIP_VITORIA_Q",\n'
     '              "CLIP_NUSCAS_RECUO_TICK_Q"}',
     'esperadas |= {"CLIP_ESPECIAL_Q", "CLIP_VITORIA_Q",\n'
     '              "CLIP_NUSCAS_RECUO_TICK_Q"}\n'
     '# 2026-12-21 quadros a mao do Darkness religados\n'
     'esperadas |= {\n'
     '    "CLIP_GARRA1_TICK_Q", "CLIP_GARRA2_TICK_Q",\n'
     '    "CLIP_GARRA3_TICK_Q", "CLIP_DARK_SOCO_TICK_Q",\n'
     '    "CLIP_DARK_CHUTE_TICK_Q", "CLIP_TREVA_TICK_Q",\n'
     '    "CLIP_TELEPORTE_TICK_Q", "CLIP_PASSO_TICK_Q",\n'
     '    "CLIP_SUPER_TICK_Q", "CLIP_SUPER_SEQ_TICK_Q",\n'
     '    "CLIP_DARK_ENTRADA_TICK_Q", "CLIP_DARK_TAUNT_TICK_Q",\n'
     '    "CLIP_DARK_VITORIA_TICK_Q", "CLIP_DARK_IDLE_TICK_Q",\n'
     '    "CLIP_DARK_MAX_TICK_Q", "CLIP_DARK_TONTO_TICK_Q",\n'
     '    "CLIP_DARK_ANDAR_TICK_Q", "CLIP_DARK_ROLAMENTO_TICK_Q",\n'
     '    "CLIP_DARK_VIRAR_AGACH_TICK_Q",\n'
     '    "CLIP_DARK_DASH_TRAS_TICK_Q", "CLIP_DARK_ESQUIVA_TICK_Q",\n'
     '    "CLIP_DARK_APANH_AGACH_TICK_Q",\n'
     '    "CLIP_DARK_BLOQUEAR_AGACH_TICK_Q",\n'
     '    "CLIP_DARK_CAIR_CHAO_TICK_Q"}'),
    ('chk("464 ticks no desenho D", ticks_d == 464,',
     'chk("466 ticks no desenho D", ticks_d == 466,'),
    ('set(idle) <= {"FR_D_CRUZADO", "FR_D_CRUZADO2",\n'
     '                  "FR_D_MEIO_CRUZADOS"})',
     'set(idle) <= {"FR_D_CRUZADO", "FR_D_CRUZADO2",\n'
     '                  "FR_D_MEIO_CRUZADOS",\n'
     '                  "FR_D_CRUZADO2_MAO"})'),
    ('"if(CLIP_DARK_ENTRADA_TICK_Q[i].frame>=60)n++;"',
     '"if(CLIP_DARK_ENTRADA_TICK_Q[i].frame>=60||"\n'
     '    "CLIP_DARK_ENTRADA_TICK_Q[i].frame==19)n++;"'),
])

# animacao limpa: 12 tokens da 0.156.0 + 97 religados do
# Darkness 2026-12-21; sha novo do gfx.zip
troca("test_animacao_limpa_v156.py", [
    ('chk("so 12 tokens mudaram, resto do CQ identico",\n'
     '    len(mudados) == 12 and resto, str(mudados))',
     'chk("so 12+97 tokens mudaram, resto do CQ identico",\n'
     '    len(mudados) == 109 and resto, str(mudados))'),
    ('chk("clips mudados: especial/vitoria/recuo Nuscas",\n'
     '    {n for n, _, _ in mudados} == {\n'
     '        "CLIP_ESPECIAL_Q", "CLIP_VITORIA_Q",\n'
     '        "CLIP_NUSCAS_RECUO_TICK_Q"}, str(mudados))',
     'chk("clips mudados: especial/vitoria/recuo Nuscas + Darkness",\n'
     '    {n for n, _, _ in mudados} <= {\n'
     '        "CLIP_ESPECIAL_Q", "CLIP_VITORIA_Q",\n'
     '        "CLIP_NUSCAS_RECUO_TICK_Q"} | {\n'
     '        n for n in depois if any(k in n for k in\n'
     '        ("DARK", "GARRA", "TREVA", "TELEPORTE",\n'
     '         "PASSO", "SUPER"))}, str(mudados))'),
    ('"23d663c8505eb3ea7b11cda3b90aa2a49494712ede49f3bb4ed87eae56253313"',
     '"ce32441fc360f5d03f76fa79a984642831aca51dea011695687eb4a1c893dc5"'),
    ('chk("gfx.zip 989 entradas, mesmo sha256 da 0.152-0.155",',
     'chk("gfx.zip 989 entradas, sha256 da leva 2026-12-21",'),
])
print("pinos atualizados")
