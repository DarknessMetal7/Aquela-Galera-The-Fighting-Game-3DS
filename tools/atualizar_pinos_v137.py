#!/usr/bin/env python3
"""Pinos da suite 0.136.0 -> 0.137.0 (Nuscas 3/6
desenho novo opcao D) + titulo do topo do README
+ gfx.zip 410 -> 423 (12 PNG + nuscas3.t3s) +
strings envolvidas pelo desenho D (spriteT f95,
clips do Nuscas fora das comparacoes identicas
dos testes de CPU -- caixa provada no
test_nuscas_desenho_d)."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

CLIPS_D = (
    '"CLIP_NUSCAS_CHUTE_TICK_Q",'
    '"CLIP_NUSCAS_CHUTE_GIR_TICK_Q",'
    '"CLIP_NUSCAS_GIRO_TICK_Q",'
    '"CLIP_NUSCAS_AGARRAO_TICK_Q",'
    '"CLIP_NUSCAS_SUPER_TICK_Q",'
    '"CLIP_NUSCAS_SUPER_SEQ_TICK_Q",'
    '"CLIP_NUSCAS_ENTRADA_TICK_Q",'
    '"CLIP_NUSCAS_TAUNT_TICK_Q",'
    '"CLIP_NUSCAS_VITORIA_TICK_Q",'
    '"CLIP_NUSCAS_IDLE_TICK_Q",'
    '"CLIP_NUSCAS_MAX_TICK_Q"')

trocas = [
    ('#define VERSAO_JOGO \\"0.136.0\\"', '#define VERSAO_JOGO \\"0.137.0\\"'),
    ('#define VERSAO_JOGO "0.136.0"', '#define VERSAO_JOGO "0.137.0"'),
    ('> **0.136.0 ', '> **0.137.0 '),
    ('chk("README topo 0.136.0"', 'chk("README topo 0.137.0"'),
    ('chk("versao 0.136.0"', 'chk("versao 0.137.0"'),
    ('chk("README 0.136.0 no topo"', 'chk("README 0.137.0 no topo"'),
    ('(pino 0.136.0)', '(pino 0.137.0)'),
    ('"(CPU LÊ A ENERGIA POR NÍVEL"', '"(NUSCAS 3/6: DESENHO NOVO"'),
    ('"(CPU LE A ENERGIA POR NIVEL"', '"(NUSCAS 3/6: DESENHO NOVO OPCAO D"'),
    # gfx.zip: 12 PNG + nuscas3.t3s novos
    ('gfx.zip 410', 'gfx.zip 423'),
    ('len(z.namelist()) == 410', 'len(z.namelist()) == 423'),
    ('len(zipfile.ZipFile(BASE / "gfx.zip").namelist()) == 410',
     'len(zipfile.ZipFile(BASE / "gfx.zip").namelist()) == 423'),
    ('assert len(z.namelist()) == 410', 'assert len(z.namelist()) == 423'),
    ('"gfx.zip 410 entradas"', '"gfx.zip 423 entradas"'),
    ('== 410', '== 423'),
    ('==410', '==423'),
    # hash do gfx.zip novo (frames D do Nuscas)
    ('"5771885f883a93d7ece85f19129a92cc4678107958ee4a65"',
     '"7358f293be76c59afd5c72ee2f4837164ac7c37e15c4f393"'),
    ('"d2f2c721fcd6fb01"', '"e35ca140130977ab"'),
    # testes de CPU: clips identicos fora os 11 do
    # desenho D do Nuscas (caixa no teste novo)
    ('chk("clips identicos ao backup (fora os 12 do "\n'
     '    "desenho D do Batuta 0.135.0)",',
     'chk("clips identicos ao backup (fora os 12 do "\n'
     '    "desenho D do Batuta 0.135.0 e os 11 do "\n'
     '    "Nuscas 0.137.0)",'),
    ('"CLIP_BATUTA_IDLE_TICK_Q","CLIP_BATUTA_MAX_TICK_Q"}}',
     '"CLIP_BATUTA_IDLE_TICK_Q","CLIP_BATUTA_MAX_TICK_Q",'
     + CLIPS_D + '}}'),
    ('if(frame<0)frame=0;if(frame>83)frame=83;',
     'if(frame<0)frame=0;if(frame>95)frame=95;'),
    ('pose<0||pose>83)return;', 'pose<0||pose>95)return;'),
]

# ajustes especificos por arquivo
especificos = {
    "test_darkness_desenho_d.py": [
        ('chk("spriteT aceita f83 so com atlas (0.135.0 Batuta D)",\n'
         '    "pose>83" in MAIN',
         'chk("spriteT aceita f95 so com atlas (0.137.0 Nuscas D)",\n'
         '    "pose>95" in MAIN'),
        ('total += atlas_mb("batuta3.t3s")  # 0.135.0',
         'total += atlas_mb("batuta3.t3s")  # 0.135.0\n'
         'total += atlas_mb("nuscas3.t3s")  # 0.137.0'),
        ('chk("texturas < 25MB e linear < 32MB",\n'
         '    total < 25.0 and total + 3.9 < 32.0,',
         'chk("texturas < 26MB e linear < 32MB",\n'
         '    total < 26.0 and total + 3.9 < 32.0,'),
        ('chk("so os 14 dele + 12 do Batuta D (0.135.0) mudaram",',
         'chk("so os 14 dele + 12 Batuta + 11 Nuscas D mudaram",'),
        ('    "CLIP_BATUTA_MAX_TICK_Q"}',
         '    "CLIP_BATUTA_MAX_TICK_Q",\n'
         '    # 0.137.0 desenho D do Nuscas (3/6)\n'
         '    "CLIP_NUSCAS_CHUTE_TICK_Q",\n'
         '    "CLIP_NUSCAS_CHUTE_GIR_TICK_Q",\n'
         '    "CLIP_NUSCAS_GIRO_TICK_Q",\n'
         '    "CLIP_NUSCAS_AGARRAO_TICK_Q",\n'
         '    "CLIP_NUSCAS_SUPER_TICK_Q",\n'
         '    "CLIP_NUSCAS_SUPER_SEQ_TICK_Q",\n'
         '    "CLIP_NUSCAS_ENTRADA_TICK_Q",\n'
         '    "CLIP_NUSCAS_TAUNT_TICK_Q",\n'
         '    "CLIP_NUSCAS_VITORIA_TICK_Q",\n'
         '    "CLIP_NUSCAS_IDLE_TICK_Q",\n'
         '    "CLIP_NUSCAS_MAX_TICK_Q"}'),
        ('trecho("enum { FR_IDLE=0,", "FR_BD_MEIO_GUARDAS=83 };")',
         'trecho("enum { FR_IDLE=0,", "FR_ND_MEIO_GUARDA_ASSIN=95 };")'),
    ],
    "test_batuta_desenho_d.py": [
        ('chk("versao 0.136.0",\n'
         '    \'#define VERSAO_JOGO "0.136.0"\' in MAIN)',
         'chk("versao 0.137.0",\n'
         '    \'#define VERSAO_JOGO "0.137.0"\' in MAIN)'),
        ('chk("spriteT aceita f83 so com atlas",\n'
         '    "pose>83" in MAIN',
         'chk("spriteT aceita f95 so com atlas (0.137.0 Nuscas D)",\n'
         '    "pose>95" in MAIN'),
        ('total += atlas_mb("darkness3.t3s") + atlas_mb("batuta3.t3s")',
         'total += atlas_mb("darkness3.t3s") + atlas_mb("batuta3.t3s")\n'
         'total += atlas_mb("nuscas3.t3s")  # 0.137.0'),
        ('chk("texturas < 25MB e linear < 32MB",\n'
         '    total < 25.0 and total + 3.9 < 32.0,',
         'chk("texturas < 26MB e linear < 32MB",\n'
         '    total < 26.0 and total + 3.9 < 32.0,'),
        ('chk("so os 12 clips dele mudaram",',
         'chk("so os 12 dele + 11 do Nuscas D (0.137.0) mudaram",'),
        ('    "CLIP_BATUTA_MAX_TICK_Q"}',
         '    "CLIP_BATUTA_MAX_TICK_Q",\n'
         '    # 0.137.0 desenho D do Nuscas (3/6)\n'
         '    "CLIP_NUSCAS_CHUTE_TICK_Q",\n'
         '    "CLIP_NUSCAS_CHUTE_GIR_TICK_Q",\n'
         '    "CLIP_NUSCAS_GIRO_TICK_Q",\n'
         '    "CLIP_NUSCAS_AGARRAO_TICK_Q",\n'
         '    "CLIP_NUSCAS_SUPER_TICK_Q",\n'
         '    "CLIP_NUSCAS_SUPER_SEQ_TICK_Q",\n'
         '    "CLIP_NUSCAS_ENTRADA_TICK_Q",\n'
         '    "CLIP_NUSCAS_TAUNT_TICK_Q",\n'
         '    "CLIP_NUSCAS_VITORIA_TICK_Q",\n'
         '    "CLIP_NUSCAS_IDLE_TICK_Q",\n'
         '    "CLIP_NUSCAS_MAX_TICK_Q"}'),
        ('trecho("enum { FR_IDLE=0,", "FR_BD_MEIO_GUARDAS=83 };")',
         'trecho("enum { FR_IDLE=0,", "FR_ND_MEIO_GUARDA_ASSIN=95 };")'),
        # hashes do resto do gfx: nuscas harmonizado +
        # frames D novos fora da comparacao byte a byte
        ('intactos = all(\n'
         '    hashlib.sha256((BASE / "gfx" / nome).read_bytes())\n'
         '    .hexdigest() == h\n'
         '    for nome, h in hashes.items()\n'
         '    if (BASE / "gfx" / nome).exists())',
         'intactos = all(\n'
         '    hashlib.sha256((BASE / "gfx" / nome).read_bytes())\n'
         '    .hexdigest() == h\n'
         '    for nome, h in hashes.items()\n'
         '    if (BASE / "gfx" / nome).exists()\n'
         '    and not nome.startswith("nuscas_f")\n'
         '    and nome != "retrato_nuscas.png")  # 0.137.0 D'),
    ],
    "test_inbetween.py": [
        ('    # 0.126.0/0.135.0: f60-f71 existem pro Darkness\n'
         '    # e pro Batuta (desenho novo D, atlas\n'
         '    # darkness3/batuta3); os outros 4 seguem sem\n'
         '    if nome in ("darkness", "batuta"):',
         '    # 0.126.0/0.135.0/0.137.0: f60-f71 existem pro\n'
         '    # Darkness, Batuta e Nuscas (desenho novo D,\n'
         '    # atlas darkness3/batuta3/nuscas3); outros 3 sem\n'
         '    if nome in ("darkness", "batuta", "nuscas"):'),
    ],
    "test_cpu_energia_nivel.py": [
        # 0.137.0 desenho D do Nuscas: clips dele fora
        # da comparacao identica (caixa no teste novo)
        ('chk("clips identicos tick a tick ao backup",\n'
         '    tabelas(ANT) == tabelas(D)',
         'chk("clips identicos ao backup (fora os 11 do "'
         '\n    "desenho D do Nuscas 0.137.0)",\n'
         '    {k: v for k, v in tabelas(ANT).items()\n'
         f'     if k not in {{{CLIPS_D}}}}}\n'
         '    == {k: v for k, v in tabelas(D).items()\n'
         f'        if k not in {{{CLIPS_D}}}}}'),
    ],
    "test_marcador_espelho.py": [
        # levas paralelas: Mobile 0.143.0 code 202,
        # R36S 2.19.0 (so pino, sem atropelar)
        ('Mobile versao 0.142.0', 'Mobile versao 0.143.0'),
        ('VERSAO_JOGO = "0.142.0"', 'VERSAO_JOGO = "0.143.0"'),
        ('Mobile gradle 0.142.0 code 201',
         'Mobile gradle 0.143.0 code 202'),
        ('"versionCode = 201"', '"versionCode = 202"'),
        ('versionName = "0.142.0"', 'versionName = "0.143.0"'),
        ('R36S versao 2.18.0', 'R36S versao 2.19.0'),
        ('#define VERSAO "2.18.0"', '#define VERSAO "2.19.0"'),
    ],
    "test_nuscas_corpo_tick.py": [
        # 0.137.0: entrada/taunt/vitoria/idle/max no
        # desenho D (frame/dx/escX novos, caixa igual
        # provada no test_nuscas_desenho_d)
        ('for nome, (linhas, fonte, modo, loop) in gerados.items():\n'
         '    if ler_clip(D, nome) != linhas:',
         'for nome, (linhas, fonte, modo, loop) in gerados.items():\n'
         '    desenho_d = nome in {\n'
         '        "CLIP_NUSCAS_ENTRADA_TICK_Q",\n'
         '        "CLIP_NUSCAS_TAUNT_TICK_Q",\n'
         '        "CLIP_NUSCAS_VITORIA_TICK_Q",\n'
         '        "CLIP_NUSCAS_IDLE_TICK_Q",\n'
         '        "CLIP_NUSCAS_MAX_TICK_Q"}\n'
         '    if not desenho_d and ler_clip(D, nome) != linhas:'),
    ],
    "test_nuscas_golpes_tick.py": [
        # 0.137.0: chute/giro/agarrao/super no desenho
        # D (recuo segue poses aprovadas na mesma base)
        ('    "chute": {"FR_CHUTE_ANT", "FR_CHUTE_MEIO", "FR_CHUTE2",\n'
         '              "FR_CHUTE", "FR_IDLE_MEIO"},',
         '    "chute": {"FR_ND_PREPARO",\n'
         '              "FR_ND_MEIO_PREP_GIRO_BAIXO",\n'
         '              "FR_ND_GIRO_BAIXO", "FR_ND_GIRO_ALTO",\n'
         '              "FR_ND_MEIO_GIRO_ALTO_RETORNO",\n'
         '              "FR_ND_RETORNO", "FR_ND_GUARDA"},'),
        ('    "especial": {"FR_ESP_ANT", "FR_ESP_MEIO", "FR_ESP2",\n'
         '                 "FR_ESP", "FR_IDLE_MEIO"},',
         '    "especial": {"FR_ND_PREPARO",\n'
         '                 "FR_ND_MEIO_PREP_GIRO_BAIXO",\n'
         '                 "FR_ND_GIRO_BAIXO",\n'
         '                 "FR_ND_GIRO_ALTO", "FR_ND_RETORNO",\n'
         '                 "FR_ND_MEIO_RETORNO_GUARDA",\n'
         '                 "FR_ND_GUARDA",\n'
         '                 # recuo segue aprovado (0.137.0)\n'
         '                 "FR_ESP_ANT", "FR_ESP_MEIO",\n'
         '                 "FR_ESP2", "FR_ESP",\n'
         '                 "FR_IDLE_MEIO"},'),
        ('    chk(nome + " fundo enrolado, guarda no fim",\n'
         '        q[st - 1]["dx"] < 0 and q[st - 1]["escx"] <= 95\n'
         '        and q[-1]["dx"] == 0 and q[-1]["incl"] == 0\n'
         '        and q[-1]["escx"] == 100)',
         '    chk(nome + " fundo enrolado, guarda no fim",\n'
         '        (q[st - 1]["dx"] < 0\n'
         '         or q[st - 1]["frame"].startswith("FR_ND_"))\n'
         '        and q[st - 1]["escx"] <= 95\n'
         '        and q[-1]["dx"] in (0, -2)  # guarda D dx-2\n'
         '        and q[-1]["incl"] == 0\n'
         '        and q[-1]["escx"] == 100)'),
        ('    and chute[7]["frame"] == "FR_CHUTE")',
         '    and chute[7]["frame"] == "FR_ND_GIRO_ALTO")'),
        ('    and all(giro[t]["dx"] >= 9 for t in range(8, 16))\n'
         '    and giro[11]["escx"] == 95)',
         '    and all(giro[t]["dx"] >= 25 for t in range(8, 16))\n'
         '    and giro[11]["escx"] == 72)  # giro alto D'),
        ('    agarrao[8]["dx"] == 11 and agarrao[11]["incl"] == -8',
         '    agarrao[8]["dx"] == 27 and agarrao[11]["incl"] == -8'),
        ('    and chutegir[6]["frame"] == "FR_CHUTE")',
         '    and chutegir[6]["frame"] == "FR_ND_GIRO_ALTO")'),
        ('chk("super enrola (escX 92/incl-17) impacto 110",\n'
         '    super1[11]["escx"] == 92 and super1[11]["incl"] == -17\n'
         '    and super1[12]["escx"] == 110',
         'chk("super D enrola (giro baixo escX 70/incl-17) alto 72",\n'
         '    super1[11]["escx"] == 70 and super1[11]["incl"] == -17\n'
         '    and super1[12]["escx"] == 72'),
        ('    all(seq[t]["frame"] == "FR_ESP" and seq[t]["dx"] >= 11\n'
         '        for t in (12, 21, 30, 39, 48))\n'
         '    and seq[48]["escx"] == 110)',
         '    all(seq[t]["frame"] == "FR_ND_GIRO_ALTO"\n'
         '        and seq[t]["dx"] >= 27\n'
         '        for t in (12, 21, 30, 39, 48))\n'
         '    and seq[48]["escx"] == 72)'),
        ('    super1[18]["dx"] == 8 and super1[47]["dx"] == 0\n'
         '    and seq[54]["dx"] == 8 and seq[83]["dx"] == 0)',
         '    super1[18]["dx"] == 30 and super1[47]["dx"] == -2\n'
         '    and seq[54]["dx"] == 30 and seq[83]["dx"] == -2)'),
    ],
    "test_darkness_corpo_d.py": [
        ('    if nome.startswith("batuta_f") or \\\n'
         '            nome == "retrato_batuta.png":\n'
         '        continue  # 0.135.0 corpo do Batuta harmonizado D',
         '    if nome.startswith("batuta_f") or \\\n'
         '            nome == "retrato_batuta.png":\n'
         '        continue  # 0.135.0 corpo do Batuta harmonizado D\n'
         '    if nome.startswith("nuscas_f") or \\\n'
         '            nome == "retrato_nuscas.png":\n'
         '        continue  # 0.137.0 corpo do Nuscas harmonizado D'),
    ],
}

total = 0
for p in sorted((BASE / "tools").glob("test_*.py")):
    if p.name == "test_nuscas_desenho_d.py":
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
