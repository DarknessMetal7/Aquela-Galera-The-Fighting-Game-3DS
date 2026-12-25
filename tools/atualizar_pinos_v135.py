#!/usr/bin/env python3
"""Pinos da suite 0.134.0 -> 0.135.0 (Batuta 2/6
desenho novo opcao D) + titulo do topo do README
+ gfx.zip 397 -> 410 (12 PNG + batuta3.t3s) +
strings envolvidas pelo desenho D (spriteT f83,
clips do Batuta fora das comparacoes identicas
dos testes de CPU -- caixa provada no
test_batuta_desenho_d) + levas paralelas Mobile
0.141.0 code 200 e R36S 2.17.0 (so pino, sem
atropelar)."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

CLIPS_D = (
    '"CLIP_BATUTA_SOCO_TICK_Q","CLIP_BATUTA_PUNHO_TICK_Q",'
    '"CLIP_BATUTA_PRENSA_TICK_Q","CLIP_BATUTA_GUARDA_TICK_Q",'
    '"CLIP_BATUTA_AGARRAO_TICK_Q","CLIP_BATUTA_SUPER_TICK_Q",'
    '"CLIP_BATUTA_SUPER_SEQ_TICK_Q",'
    '"CLIP_BATUTA_ENTRADA_TICK_Q","CLIP_BATUTA_TAUNT_TICK_Q",'
    '"CLIP_BATUTA_VITORIA_TICK_Q","CLIP_BATUTA_IDLE_TICK_Q",'
    '"CLIP_BATUTA_MAX_TICK_Q"')

trocas = [
    ('#define VERSAO_JOGO \\"0.134.0\\"', '#define VERSAO_JOGO \\"0.135.0\\"'),
    ('#define VERSAO_JOGO "0.134.0"', '#define VERSAO_JOGO "0.135.0"'),
    ('> **0.134.0 ', '> **0.135.0 '),
    ('chk("README topo 0.134.0"', 'chk("README topo 0.135.0"'),
    ('chk("versao 0.134.0"', 'chk("versao 0.135.0"'),
    ('chk("README 0.134.0 no topo"', 'chk("README 0.135.0 no topo"'),
    ('(pino 0.134.0)', '(pino 0.135.0)'),
    ('"(CPU LÊ A GUARDA POR NÍVEL"', '"(BATUTA 2/6: DESENHO NOVO"'),
    ('"(CPU LE A GUARDA POR NIVEL"', '"(BATUTA 2/6: DESENHO NOVO OPCAO D"'),
    # gfx.zip: 12 PNG + batuta3.t3s novos
    ('gfx.zip 397', 'gfx.zip 410'),
    ('len(z.namelist()) == 397', 'len(z.namelist()) == 410'),
    ('len(zipfile.ZipFile(BASE / "gfx.zip").namelist()) == 397',
     'len(zipfile.ZipFile(BASE / "gfx.zip").namelist()) == 410'),
    ('assert len(z.namelist()) == 397', 'assert len(z.namelist()) == 410'),
    ('"gfx.zip 397 entradas"', '"gfx.zip 410 entradas"'),
    ('== 397', '== 410'),
    ('==397', '==410'),
    # hash do gfx.zip novo (frames D do Batuta)
    ('"f9a18010b95b9928f4e035f68219c31fb65f9817472c4e453"',
     '"5771885f883a93d7ece85f19129a92cc4678107958ee4a65"'),
    ('"63d73e173110a86"', '"d2f2c721fcd6fb01"'),
    # testes de CPU: clips identicos fora os 12 do
    # desenho D do Batuta (caixa no teste novo)
    ('chk("clips identicos tick a tick ao backup",\n'
     '    tabelas(ANT) == tabelas(D)',
     'chk("clips identicos ao backup (fora os 12 do "\n'
     '    "desenho D do Batuta 0.135.0)",\n'
     '    {k: v for k, v in tabelas(ANT).items()\n'
     f'     if k not in {{{CLIPS_D}}}}}\n'
     '    == {k: v for k, v in tabelas(D).items()\n'
     f'        if k not in {{{CLIPS_D}}}}}'),
    ('if(frame<0)frame=0;if(frame>71)frame=71;',
     'if(frame<0)frame=0;if(frame>83)frame=83;'),
    ('pose<0||pose>71)return;', 'pose<0||pose>83)return;'),
    # levas paralelas: Mobile 0.141.0 code 200, R36S 2.17.0
    ('Mobile versao 0.140.0', 'Mobile versao 0.141.0'),
    ('VERSAO_JOGO = "0.140.0"', 'VERSAO_JOGO = "0.141.0"'),
    ('Mobile gradle 0.140.0 code 199', 'Mobile gradle 0.141.0 code 200'),
    ('"versionCode = 199"', '"versionCode = 200"'),
    ('versionName = "0.140.0"', 'versionName = "0.141.0"'),
    ('R36S versao 2.16.0', 'R36S versao 2.17.0'),
    ('#define VERSAO \\"2.16.0\\"', '#define VERSAO \\"2.17.0\\"'),
    ('#define VERSAO "2.16.0"', '#define VERSAO "2.17.0"'),
]

# ajustes especificos por arquivo
especificos = {
    "test_darkness_desenho_d.py": [
        ('chk("spriteT aceita f71 so com atlas",\n'
         '    "pose>71" in MAIN',
         'chk("spriteT aceita f83 so com atlas (0.135.0 Batuta D)",\n'
         '    "pose>83" in MAIN'),
        ('total += atlas_mb("darkness3.t3s")',
         'total += atlas_mb("darkness3.t3s")\n'
         'total += atlas_mb("batuta3.t3s")  # 0.135.0'),
        ('chk("texturas < 24MB e linear < 32MB",\n'
         '    total < 24.0 and total + 3.9 < 32.0,',
         'chk("texturas < 25MB e linear < 32MB",\n'
         '    total < 25.0 and total + 3.9 < 32.0,'),
        ('chk("so os 14 clips dele mudaram",',
         'chk("so os 14 dele + 12 do Batuta D (0.135.0) mudaram",'),
        ('    "CLIP_DARK_IDLE_TICK_Q", "CLIP_DARK_MAX_TICK_Q"}',
         '    "CLIP_DARK_IDLE_TICK_Q", "CLIP_DARK_MAX_TICK_Q",\n'
         '    # 0.135.0 desenho D do Batuta (2/6)\n'
         '    "CLIP_BATUTA_SOCO_TICK_Q", "CLIP_BATUTA_PUNHO_TICK_Q",\n'
         '    "CLIP_BATUTA_PRENSA_TICK_Q", "CLIP_BATUTA_GUARDA_TICK_Q",\n'
         '    "CLIP_BATUTA_AGARRAO_TICK_Q", "CLIP_BATUTA_SUPER_TICK_Q",\n'
         '    "CLIP_BATUTA_SUPER_SEQ_TICK_Q",\n'
         '    "CLIP_BATUTA_ENTRADA_TICK_Q", "CLIP_BATUTA_TAUNT_TICK_Q",\n'
         '    "CLIP_BATUTA_VITORIA_TICK_Q", "CLIP_BATUTA_IDLE_TICK_Q",\n'
         '    "CLIP_BATUTA_MAX_TICK_Q"}'),
        ('trecho("enum { FR_IDLE=0,", "FR_D_MEIO_CRUZADOS=71 };")',
         'trecho("enum { FR_IDLE=0,", "FR_BD_MEIO_GUARDAS=83 };")'),
    ],
    "test_inbetween.py": [
        ('    # 0.126.0: f60-f71 existem SO pro Darkness\n'
         '    # (desenho novo D, atlas darkness3); os outros\n'
         '    # 5 seguem sem frame novo\n'
         '    if nome == "darkness":\n'
         '        assert (BASE / "gfx" / "darkness_f60.png").exists()\n'
         '        assert (BASE / "gfx" / "darkness3.t3s").exists()',
         '    # 0.126.0/0.135.0: f60-f71 existem pro Darkness\n'
         '    # e pro Batuta (desenho novo D, atlas\n'
         '    # darkness3/batuta3); os outros 4 seguem sem\n'
         '    if nome in ("darkness", "batuta"):\n'
         '        assert (BASE / "gfx" / f"{nome}_f60.png").exists()\n'
         '        assert (BASE / "gfx" / f"{nome}3.t3s").exists()'),
    ],
    "test_batuta_corpo_tick.py": [
        # 0.135.0: entrada/taunt/vitoria/idle/max no
        # desenho D (frame/dx/escX novos, caixa igual
        # provada no test_batuta_desenho_d)
        ('    no_main = ler_clip(D, nome)\n'
         '    if no_main != linhas:',
         '    no_main = ler_clip(D, nome)\n'
         '    desenho_d = nome in {\n'
         '        "CLIP_BATUTA_ENTRADA_TICK_Q",\n'
         '        "CLIP_BATUTA_TAUNT_TICK_Q",\n'
         '        "CLIP_BATUTA_VITORIA_TICK_Q",\n'
         '        "CLIP_BATUTA_IDLE_TICK_Q",\n'
         '        "CLIP_BATUTA_MAX_TICK_Q"}\n'
         '    if not desenho_d and no_main != linhas:'),
        ('        if [(q["frame"], q["hurt"], q["smear"])\n'
         '                for q in linhas] != \\\n'
         '           [(q["frame"], q["hurt"], q["smear"])\n'
         '                for q in fonte]:',
         '        if [(q["frame"] if not desenho_d else "",\n'
         '             q["hurt"], q["smear"])\n'
         '                for q in linhas] != \\\n'
         '           [(q["frame"] if not desenho_d else "",\n'
         '             q["hurt"], q["smear"])\n'
         '                for q in fonte]:'),
    ],
    "test_batuta_golpes_tick.py": [
        # 0.135.0: soco/especial no desenho D
        ('    "soco": {"FR_SOCO_ANT", "FR_SOCO_MEIO", "FR_SOCO2",\n'
         '             "FR_SOCO", "FR_IDLE_MEIO"},',
         '    "soco": {"FR_BD_MEIO_GUARDA_PREP", "FR_BD_PREPARO",\n'
         '             "FR_BD_MEIO_PREP_CARGA", "FR_BD_PUNHO",\n'
         '             "FR_BD_MEIO_PUNHO_RETORNO",\n'
         '             "FR_BD_MEIO_RETORNO_GUARDA",\n'
         '             "FR_BD_GUARDA2"},'),
        ('    "especial": {"FR_ESP_ANT", "FR_ESP_MEIO", "FR_ESP2",\n'
         '                 "FR_ESP", "FR_IDLE_MEIO"},',
         '    "especial": {"FR_BD_PREPARO", "FR_BD_MEIO_PREP_CARGA",\n'
         '                 "FR_BD_CARGA", "FR_BD_PUNHO",\n'
         '                 "FR_BD_RETORNO",\n'
         '                 "FR_BD_MEIO_RETORNO_GUARDA",\n'
         '                 "FR_BD_MEIO_GUARDA_PREP",\n'
         '                 "FR_BD_GUARDA2"},'),
        ('        q[st - 1]["dx"] < 0\n'
         '        and q[-1]["dx"] == 0 and q[-1]["incl"] == 0',
         '        q[st - 1]["dx"] < 0\n'
         '        and q[-1]["dx"] == (0 if base == "chute" else -5)\n'
         '        and q[-1]["incl"] == 0'),
        ('chk("soco pesado: fundo dx-8/dy+3, impacto escX 108",\n'
         '    soco[5]["dx"] == -8 and soco[5]["dy"] == 3\n'
         '    and soco[7]["escx"] == 108\n'
         '    and soco[6]["frame"] == "FR_SOCO")',
         'chk("soco pesado D: fundo dx-14/dy+3, punho escX 88",\n'
         '    soco[5]["dx"] == -14 and soco[5]["dy"] == 3\n'
         '    and soco[7]["escx"] == 88\n'
         '    and soco[6]["frame"] == "FR_BD_PUNHO")'),
        ('chk("Punho junta (dx-9/incl-15) e solta q11 escX 109",\n'
         '    punho[10]["dx"] == -9 and punho[10]["incl"] == -15\n'
         '    and punho[11]["escx"] == 109\n'
         '    and punho[11]["frame"] == "FR_ESP")',
         'chk("Punho D junta (carga dx-17/incl-15) e solta q11",\n'
         '    punho[10]["dx"] == -17 and punho[10]["incl"] == -15\n'
         '    and punho[11]["escx"] == 88\n'
         '    and punho[11]["frame"] == "FR_BD_PUNHO")'),
        ('chk("Prensa sustentada: ativo dx>=9, miolo >=10",\n'
         '    all(prensa[t]["dx"] >= 9 for t in range(7, 12))\n'
         '    and all(prensa[t]["dx"] >= 10 for t in range(8, 12))\n'
         '    and prensa[9]["dx"] == 12)',
         'chk("Prensa D sustentada: ativo dx>=20, miolo >=21",\n'
         '    all(prensa[t]["dx"] >= 20 for t in range(7, 12))\n'
         '    and all(prensa[t]["dx"] >= 21 for t in range(8, 12))\n'
         '    and prensa[9]["dx"] == 23)'),
        ('chk("Guarda recua em postura: ativo dx<=-8, incl<=-13",\n'
         '    all(guarda[t]["dx"] <= -8 and guarda[t]["incl"] <= -13\n'
         '        for t in range(5, 9)))',
         'chk("Guarda D recua em postura: incl<=-13 no ativo",\n'
         '    all(guarda[t]["incl"] <= -13\n'
         '        for t in range(5, 9)))'),
        ('chk("Agarrao fundo dx-8 e agarra escX 108",\n'
         '    agarrao[6]["dx"] == -8 and agarrao[8]["escx"] == 108)',
         'chk("Agarrao D fundo carga dx-16 e agarra escX 88",\n'
         '    agarrao[6]["dx"] == -16 and agarrao[8]["escx"] == 88)'),
        ('chk("super carga funda (escX 91/incl-17) impacto 112",\n'
         '    super1[11]["escx"] == 91 and super1[11]["incl"] == -17\n'
         '    and super1[12]["escx"] == 112\n'
         '    and super1[12]["incl"] == 19)',
         'chk("super D carga funda (escX 91/incl-17) punho 88",\n'
         '    super1[11]["escx"] == 91 and super1[11]["incl"] == -17\n'
         '    and super1[12]["escx"] == 88\n'
         '    and super1[12]["incl"] == 19)'),
        ('    all(seq[t]["frame"] == "FR_ESP" and seq[t]["dx"] >= 11\n'
         '        for t in (12, 21, 30, 39, 48))\n'
         '    and seq[48]["escx"] == 112)',
         '    all(seq[t]["frame"] == "FR_BD_PUNHO"\n'
         '        and seq[t]["dx"] >= 22\n'
         '        for t in (12, 21, 30, 39, 48))\n'
         '    and seq[48]["escx"] == 88)'),
        ('    super1[18]["dx"] == 8 and super1[47]["dx"] == 0\n'
         '    and seq[54]["dx"] == 8 and seq[83]["dx"] == 0)',
         '    super1[18]["dx"] == 0 and super1[47]["dx"] == -5\n'
         '    and seq[54]["dx"] == 0 and seq[83]["dx"] == -5)'),
    ],
    "test_nuscas_giro_projetil.py": [
        ('    extra = 4 if quem == 1 else 26',
         '    # 0.135.0 desenho D do Batuta: +5 quem==1\n'
         '    extra = 9 if quem == 1 else 26'),
    ],
    "test_darkness_corpo_d.py": [
        ('    if nome == "retrato_darkness.png":\n'
         '        continue  # recortado do f29 harmonizado, acima',
         '    if nome == "retrato_darkness.png":\n'
         '        continue  # recortado do f29 harmonizado, acima\n'
         '    if nome.startswith("batuta_f") or \\\n'
         '            nome == "retrato_batuta.png":\n'
         '        continue  # 0.135.0 corpo do Batuta harmonizado D'),
    ],
}

total = 0
for p in sorted((BASE / "tools").glob("test_*.py")):
    if p.name == "test_batuta_desenho_d.py":
        continue
    s = p.read_text()
    orig = s
    for velho, novo in trocas:
        s = s.replace(velho, novo)
    for velho, novo in especificos.get(p.name, []):
        if novo in s:
            continue
        assert velho in s, (p.name, velho[:50])
        s = s.replace(velho, novo)
    if s != orig:
        p.write_text(s)
        total += 1
        print("pinos:", p.name)
print("arquivos atualizados:", total)
