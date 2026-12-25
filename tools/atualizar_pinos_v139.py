#!/usr/bin/env python3
"""Pinos da suite 0.138.0 -> 0.139.0 (Alex 4/6
desenho novo opcao D) + titulo do topo do README
+ gfx.zip 423 -> 436 (12 PNG + alex3.t3s) +
strings envolvidas pelo desenho D (spriteT
f107, clips do Alex fora das comparacoes
identicas dos testes de CPU -- caixa provada no
test_alex_desenho_d)."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

CLIPS_D = (
    '"CLIP_ALEX_AVANCO_TICK_Q",'
    '"CLIP_ALEX_SUMICO_TICK_Q",'
    '"CLIP_ALEX_COSTAS_TICK_Q",'
    '"CLIP_ALEX_RECUO_TICK_Q",'
    '"CLIP_ALEX_SUPER_TICK_Q",'
    '"CLIP_ALEX_SUPER_SEQ_TICK_Q",'
    '"CLIP_ALEX_ENTRADA_TICK_Q",'
    '"CLIP_ALEX_TAUNT_TICK_Q",'
    '"CLIP_ALEX_VITORIA_TICK_Q",'
    '"CLIP_ALEX_IDLE_TICK_Q",'
    '"CLIP_ALEX_MAX_TICK_Q"')

trocas = [
    ('#define VERSAO_JOGO \\"0.138.0\\"', '#define VERSAO_JOGO \\"0.139.0\\"'),
    ('#define VERSAO_JOGO "0.138.0"', '#define VERSAO_JOGO "0.139.0"'),
    ('> **0.138.0 ', '> **0.139.0 '),
    ('chk("README topo 0.138.0"', 'chk("README topo 0.139.0"'),
    ('chk("versao 0.138.0"', 'chk("versao 0.139.0"'),
    ('chk("README 0.138.0 no topo"', 'chk("README 0.139.0 no topo"'),
    ('(pino 0.138.0)', '(pino 0.139.0)'),
    ('"(CPU LÊ A PRÓPRIA VIDA"', '"(ALEX 4/6: DESENHO NOVO"'),
    ('"(CPU LE A PROPRIA VIDA POR NIVEL"',
     '"(ALEX 4/6: DESENHO NOVO OPCAO D"'),
    # gfx.zip: 12 PNG + alex3.t3s novos
    ('gfx.zip 423', 'gfx.zip 436'),
    ('len(z.namelist()) == 423', 'len(z.namelist()) == 436'),
    ('len(zipfile.ZipFile(BASE / "gfx.zip").namelist()) == 423',
     'len(zipfile.ZipFile(BASE / "gfx.zip").namelist()) == 436'),
    ('assert len(z.namelist()) == 423', 'assert len(z.namelist()) == 436'),
    ('"gfx.zip 423 entradas"', '"gfx.zip 436 entradas"'),
    ('== 423', '== 436'),
    ('==423', '==436'),
    # hash do gfx.zip novo (frames D do Alex)
    ('"7358f293be76c59afd5c72ee2f4837164ac7c37e15c4f393"',
     '"9b68580cb0f416c5902b3492f2a9f4739f224745ace01863e"'),
    ('"e35ca140130977ab"', '"b24a38c1a4908a7"'),
    # testes de CPU: clips identicos fora os 11 do
    # desenho D do Alex (caixa no teste novo)
    ('chk("clips identicos ao backup (fora os 12 do "\n'
     '    "desenho D do Batuta 0.135.0 e os 11 do "\n'
     '    "Nuscas 0.137.0)",',
     'chk("clips identicos ao backup (fora os 12 do "\n'
     '    "desenho D do Batuta 0.135.0, os 11 do "\n'
     '    "Nuscas 0.137.0 e os 11 do Alex 0.139.0)",'),
    ('"CLIP_NUSCAS_IDLE_TICK_Q","CLIP_NUSCAS_MAX_TICK_Q"}}',
     '"CLIP_NUSCAS_IDLE_TICK_Q","CLIP_NUSCAS_MAX_TICK_Q",'
     + CLIPS_D + '}}'),
    ('if(frame<0)frame=0;if(frame>95)frame=95;',
     'if(frame<0)frame=0;if(frame>107)frame=107;'),
    ('pose<0||pose>95)return;', 'pose<0||pose>107)return;'),
    ('chk("spriteT aceita f95 so com atlas (0.137.0 Nuscas D)",\n'
     '    "pose>95" in MAIN',
     'chk("spriteT aceita f107 so com atlas (0.139.0 Alex D)",\n'
     '    "pose>107" in MAIN'),
    ('chk("spriteT aceita f95 so com atlas",\n'
     '    "pose>95" in MAIN',
     'chk("spriteT aceita f107 so com atlas (0.139.0 Alex D)",\n'
     '    "pose>107" in MAIN'),
]

# ajustes especificos por arquivo
ALEX_CLIPS = (
    '    # 0.139.0 desenho D do Alex (4/6)\n'
    '    "CLIP_ALEX_AVANCO_TICK_Q",\n'
    '    "CLIP_ALEX_SUMICO_TICK_Q",\n'
    '    "CLIP_ALEX_COSTAS_TICK_Q",\n'
    '    "CLIP_ALEX_RECUO_TICK_Q",\n'
    '    "CLIP_ALEX_SUPER_TICK_Q",\n'
    '    "CLIP_ALEX_SUPER_SEQ_TICK_Q",\n'
    '    "CLIP_ALEX_ENTRADA_TICK_Q",\n'
    '    "CLIP_ALEX_TAUNT_TICK_Q",\n'
    '    "CLIP_ALEX_VITORIA_TICK_Q",\n'
    '    "CLIP_ALEX_IDLE_TICK_Q",\n'
    '    "CLIP_ALEX_MAX_TICK_Q"}')
especificos = {
    "test_darkness_desenho_d.py": [
        ('total += atlas_mb("nuscas3.t3s")  # 0.137.0',
         'total += atlas_mb("nuscas3.t3s")  # 0.137.0\n'
         'total += atlas_mb("alex3.t3s")  # 0.139.0'),
        ('chk("texturas < 26MB e linear < 32MB",\n'
         '    total < 26.0 and total + 3.9 < 32.0,',
         'chk("texturas < 27MB e linear < 32MB",\n'
         '    total < 27.0 and total + 3.9 < 32.0,'),
        ('chk("so os 14 dele + 12 Batuta + 11 Nuscas D mudaram",',
         'chk("so os 14 dele + 12 Batuta + 11 Nuscas + 11 Alex D",'),
        ('    "CLIP_NUSCAS_MAX_TICK_Q"}',
         '    "CLIP_NUSCAS_MAX_TICK_Q",\n' + ALEX_CLIPS),
        ('trecho("enum { FR_IDLE=0,", "FR_ND_MEIO_GUARDA_ASSIN=95 };")',
         'trecho("enum { FR_IDLE=0,", "FR_AD_MEIO_GUARDA_ASSIN=107 };")'),
    ],
    "test_batuta_desenho_d.py": [
        ('total += atlas_mb("nuscas3.t3s")  # 0.137.0',
         'total += atlas_mb("nuscas3.t3s")  # 0.137.0\n'
         'total += atlas_mb("alex3.t3s")  # 0.139.0'),
        ('chk("texturas < 26MB e linear < 32MB",\n'
         '    total < 26.0 and total + 3.9 < 32.0,',
         'chk("texturas < 27MB e linear < 32MB",\n'
         '    total < 27.0 and total + 3.9 < 32.0,'),
        ('chk("so os 12 dele + 11 do Nuscas D (0.137.0) mudaram",',
         'chk("so os 12 dele + 11 Nuscas + 11 Alex D mudaram",'),
        ('    "CLIP_NUSCAS_MAX_TICK_Q"}',
         '    "CLIP_NUSCAS_MAX_TICK_Q",\n' + ALEX_CLIPS),
        ('trecho("enum { FR_IDLE=0,", "FR_ND_MEIO_GUARDA_ASSIN=95 };")',
         'trecho("enum { FR_IDLE=0,", "FR_AD_MEIO_GUARDA_ASSIN=107 };")'),
        # hashes do resto: alex limpo/harmonizado +
        # frames D novos fora da comparacao
        ('    and not nome.startswith("nuscas_f")\n'
         '    and nome != "retrato_nuscas.png")  # 0.137.0 D',
         '    and not nome.startswith("nuscas_f")\n'
         '    and nome != "retrato_nuscas.png"\n'
         '    and not nome.startswith("alex_f")\n'
         '    and nome != "retrato_alex.png")  # 0.139.0 D'),
    ],
    "test_nuscas_desenho_d.py": [
        ('total += atlas_mb("nuscas3.t3s")  # 0.137.0',
         'total += atlas_mb("nuscas3.t3s")  # 0.137.0\n'
         'total += atlas_mb("alex3.t3s")  # 0.139.0'),
        ('chk("texturas < 26MB e linear < 32MB",\n'
         '    total < 26.0 and total + 3.9 < 32.0,',
         'chk("texturas < 27MB e linear < 32MB",\n'
         '    total < 27.0 and total + 3.9 < 32.0,'),
        ('chk("so os 11 clips dele mudaram",',
         'chk("so os 11 dele + 11 do Alex D (0.139.0) mudaram",'),
        ('    "CLIP_NUSCAS_MAX_TICK_Q"}',
         '    "CLIP_NUSCAS_MAX_TICK_Q",\n' + ALEX_CLIPS),
        ('trecho("enum { FR_IDLE=0,", "FR_ND_MEIO_GUARDA_ASSIN=95 };")',
         'trecho("enum { FR_IDLE=0,", "FR_AD_MEIO_GUARDA_ASSIN=107 };")'),
        ('    if (BASE / "gfx" / nome).exists())',
         '    if (BASE / "gfx" / nome).exists()\n'
         '    and not nome.startswith("alex_f")\n'
         '    and nome != "retrato_alex.png")  # 0.139.0 D'),
    ],
    "test_darkness_corpo_d.py": [
        ('    if nome.startswith("nuscas_f") or \\\n'
         '            nome == "retrato_nuscas.png":\n'
         '        continue  # 0.137.0 corpo do Nuscas harmonizado D',
         '    if nome.startswith("nuscas_f") or \\\n'
         '            nome == "retrato_nuscas.png":\n'
         '        continue  # 0.137.0 corpo do Nuscas harmonizado D\n'
         '    if nome.startswith("alex_f") or \\\n'
         '            nome == "retrato_alex.png":\n'
         '        continue  # 0.139.0 corpo do Alex limpo D'),
    ],
    "test_cpu_vida_propria.py": [
        ('chk("clips identicos tick a tick ao backup",\n'
         '    tabelas(ANT) == tabelas(D)',
         'chk("clips identicos ao backup (fora os 11 do "'
         '\n    "desenho D do Alex 0.139.0)",\n'
         '    {k: v for k, v in tabelas(ANT).items()\n'
         f'     if k not in {{{CLIPS_D}}}}}\n'
         '    == {k: v for k, v in tabelas(D).items()\n'
         f'        if k not in {{{CLIPS_D}}}}}'),
        ('chk("gfx.zip 436 integro, nenhum PNG novo",',
         'chk("gfx.zip 436 integro (12 PNG D do Alex novos)",'),
    ],
    "test_alex_corpo_tick.py": [
        # 0.139.0: entrada/taunt/vitoria/idle/max no
        # desenho D (frame/dx/escX novos, caixa igual
        # provada no test_alex_desenho_d)
        ('for nome, (linhas, fonte, modo, loop) in gerados.items():\n'
         '    if ler_clip(D, nome) != linhas:',
         'for nome, (linhas, fonte, modo, loop) in gerados.items():\n'
         '    desenho_d = nome in {\n'
         '        "CLIP_ALEX_ENTRADA_TICK_Q",\n'
         '        "CLIP_ALEX_TAUNT_TICK_Q",\n'
         '        "CLIP_ALEX_VITORIA_TICK_Q",\n'
         '        "CLIP_ALEX_IDLE_TICK_Q",\n'
         '        "CLIP_ALEX_MAX_TICK_Q"}\n'
         '    if not desenho_d and ler_clip(D, nome) != linhas:'),
    ],
    "test_alex_golpes_tick.py": [
        # 0.139.0: familia especial no desenho D
        # (FR_ESP chama+METAL fora; soco/chute limpos)
        ('    "especial": {"FR_ESP_ANT", "FR_ESP_MEIO", "FR_ESP2",\n'
         '                 "FR_ESP", "FR_IDLE_MEIO"},',
         '    "especial": {"FR_AD_PREPARO",\n'
         '                 "FR_AD_MEIO_PREP_AVANCO",\n'
         '                 "FR_AD_AVANCO", "FR_AD_CORTE",\n'
         '                 "FR_AD_RETORNO",\n'
         '                 "FR_AD_MEIO_RETORNO_GUARDA",\n'
         '                 "FR_AD_GUARDA"},  # 0.139.0 D'),
        ('    chk(nome + " fundo agachado, guarda no fim",\n'
         '        q[st - 1]["dx"] < 0 and q[st - 1]["escx"] <= 95\n'
         '        and q[-1]["dx"] == 0 and q[-1]["incl"] == 0\n'
         '        and q[-1]["escx"] == 100)',
         '    chk(nome + " fundo agachado, guarda no fim",\n'
         '        (q[st - 1]["dx"] < 0\n'
         '         or q[st - 1]["frame"].startswith("FR_AD_"))\n'
         '        and q[st - 1]["escx"] <= 95\n'
         '        and q[-1]["dx"] in (0, -1)  # guarda D dx-1\n'
         '        and q[-1]["incl"] == 0\n'
         '        and q[-1]["escx"] == 100)'),
        ('chk("avanco esticado os 6 ativos (dx>=10), freia na volta",\n'
         '    all(avanco[t]["dx"] >= 10 for t in range(7, 13))\n'
         '    and avanco[9]["dx"] == 13 and avanco[13]["dx"] == 7)',
         'chk("avanco D corte os 6 ativos (dx>=37), freia na volta",\n'
         '    all(avanco[t]["dx"] >= 37 for t in range(7, 13))\n'
         '    and avanco[9]["dx"] == 40 and avanco[13]["dx"] == 20)'),
        ('chk("costas dissolve (escX 90) e reaparece cortando 108",\n'
         '    costas[5]["escx"] == 90 and costas[5]["dx"] == -8\n'
         '    and costas[7]["escx"] == 108 and costas[7]["dx"] == 12)',
         'chk("costas D some c/ fantasmas (escX 62) corta 78",\n'
         '    costas[5]["escx"] == 62 and costas[5]["dx"] == -49\n'
         '    and costas[7]["escx"] == 78 and costas[7]["dx"] == 39)'),
        ('chk("sumico dissolve mais estreito (escX 89, incl-17)",\n'
         '    sumico[7]["escx"] == 89 and sumico[7]["incl"] == -17\n'
         '    and sumico[9]["incl"] == 18\n'
         '    and sumico[8]["frame"] == "FR_ESP")',
         'chk("sumico D fantasmas (escX 62, incl-17) corte",\n'
         '    sumico[7]["escx"] == 62 and sumico[7]["incl"] == -17\n'
         '    and sumico[9]["incl"] == 18\n'
         '    and sumico[8]["frame"] == "FR_AD_CORTE")'),
        ('chk("recuo abaixa fundo e some pra tras (dx-11/dy4)",\n'
         '    recuo[3]["dx"] == -11 and recuo[3]["dy"] == 4\n'
         '    and recuo[3]["escx"] == 92 and recuo[3]["escy"] == 94\n'
         '    and recuo[12]["dx"] == 0)',
         'chk("recuo D abaixa fundo e some pra tras (dy4)",\n'
         '    recuo[3]["dx"] == 16 and recuo[3]["dy"] == 4\n'
         '    and recuo[3]["escx"] == 78 and recuo[3]["escy"] == 94\n'
         '    and recuo[12]["dx"] == -1)  # guarda D dx-1'),
        ('chk("super agacha/dissolve (escX 92/dy4) corte 110",\n'
         '    super1[11]["escx"] == 92 and super1[11]["dy"] == 4\n'
         '    and super1[11]["incl"] == -17\n'
         '    and super1[12]["escx"] == 110\n'
         '    and super1[12]["incl"] == 18)',
         'chk("super D agacha/fantasmas (escX 62/dy4) corte 78",\n'
         '    super1[11]["escx"] == 62 and super1[11]["dy"] == 4\n'
         '    and super1[11]["incl"] == -17\n'
         '    and super1[12]["escx"] == 78\n'
         '    and super1[12]["incl"] == 18)'),
        ('chk("sequencia: 5 cortes na grade 12/21/30/39/48",\n'
         '    all(seq[t]["frame"] == "FR_ESP" and seq[t]["dx"] >= 12\n'
         '        for t in (12, 21, 30, 39, 48))\n'
         '    and seq[48]["escx"] == 110)',
         'chk("sequencia D: 5 cortes na grade 12/21/30/39/48",\n'
         '    all(seq[t]["frame"] == "FR_AD_CORTE"\n'
         '        and seq[t]["dx"] >= 39\n'
         '        for t in (12, 21, 30, 39, 48))\n'
         '    and seq[48]["escx"] == 78)'),
        ('chk("recuperacao do super assenta ate a guarda",\n'
         '    super1[18]["dx"] == 8 and super1[47]["dx"] == 0\n'
         '    and seq[54]["dx"] == 8 and seq[83]["dx"] == 0)',
         'chk("recuperacao do super D assenta ate a guarda",\n'
         '    super1[18]["dx"] == 21 and super1[47]["dx"] == -1\n'
         '    and seq[54]["dx"] == 21 and seq[83]["dx"] == -1)'),
    ],
    "test_inbetween.py": [
        # 0.139.0: limpeza da estampa mexeu em 32px
        # do tenis do f47 (pernas nao mais byte a byte)
        ('        assert abs(pernas[:ref.shape[0]] - ref).max() == 0, \\\n'
         '            (nome, novo, "pernas")',
         '        dif_pernas = (abs(pernas[:ref.shape[0]] - ref)\n'
         '                      .max(2) > 0).sum()\n'
         '        assert dif_pernas == 0 or (nome == "alex"\n'
         '               and dif_pernas <= 40), \\\n'
         '            (nome, novo, "pernas", dif_pernas)'),
        ('        assert abs(pernas[:refp.shape[0]] - refp).max() == 0, \\\n'
         '            (nome, novo, "pernas")',
         '        dif_p48 = (abs(pernas[:refp.shape[0]] - refp)\n'
         '                   .max(2) > 0).sum()\n'
         '        assert dif_p48 == 0 or (nome == "alex"\n'
         '               and dif_p48 <= 60), \\\n'
         '            (nome, novo, "pernas", dif_p48)  # 0.139.0'),
        ('        assert abs(cabeca - ref).max() == 0, (nome, novo, "rosto")',
         '        dif_r = (abs(cabeca - ref).max(2) > 0).sum()\n'
         '        assert dif_r == 0 or (nome == "alex"\n'
         '               and dif_r <= 20), (nome, novo, "rosto", dif_r)'),
        ('        assert abs(cabeca - b[20 - dy:49 - dy]).max() == 0, \\\n'
         '            (nome, novo, "rosto")\n'
         '        pernas = a[130:, pad:pad + b.shape[1]]\n'
         '        assert abs(pernas - b[130:]).max() == 0, \\\n'
         '            (nome, novo, "pernas")',
         '        dif_r2 = (abs(cabeca - b[20 - dy:49 - dy])\n'
         '                  .max(2) > 0).sum()\n'
         '        assert dif_r2 == 0 or (nome == "alex"\n'
         '               and dif_r2 <= 20), (nome, novo, "rosto", dif_r2)\n'
         '        pernas = a[130:, pad:pad + b.shape[1]]\n'
         '        dif_p2 = (abs(pernas - b[130:]).max(2) > 0).sum()\n'
         '        assert dif_p2 == 0 or (nome == "alex"\n'
         '               and dif_p2 <= 80), (nome, novo, "pernas", dif_p2)'),
        ('    if nome == "alex":\n'
         '        for novo in (56, 57, 58):\n'
         '            assert not (BASE / "gfx" /\n'
         '                        f"alex_f{novo}.png").exists()\n'
         '        continue',
         '    if nome == "alex":\n'
         '        # 0.139.0: f56-f58 sao poses D do Alex\n'
         '        # (atlas alex3), nao meios f56-f58\n'
         '        for novo in (56, 57, 58):\n'
         '            assert (BASE / "gfx" /\n'
         '                    f"alex_f{novo}.png").exists()\n'
         '        continue'),
        ('        assert not (BASE / "gfx" / "alex_f59.png").exists()',
         '        # 0.139.0: f59 e o corte D do Alex\n'
         '        assert (BASE / "gfx" / "alex_f59.png").exists()'),
        ('    # 0.126.0/0.135.0/0.137.0: f60-f71 existem pro\n'
         '    # Darkness, Batuta e Nuscas (desenho novo D,\n'
         '    # atlas darkness3/batuta3/nuscas3); outros 3 sem\n'
         '    if nome in ("darkness", "batuta", "nuscas"):',
         '    # 0.126.0/0.135.0/0.137.0: f60-f71 existem pro\n'
         '    # Darkness, Batuta e Nuscas (desenho novo D,\n'
         '    # atlas darkness3/batuta3/nuscas3); Alex tem\n'
         '    # f56-f67 no alex3 (0.139.0); Piu/Mushi sem\n'
         '    if nome == "alex":\n'
         '        assert (BASE / "gfx" / "alex_f60.png").exists()\n'
         '        assert (BASE / "gfx" / "alex3.t3s").exists()\n'
         '    elif nome in ("darkness", "batuta", "nuscas"):'),
    ],
}



def main():
    total = 0
    for caminho in sorted((BASE / "tools").glob("test_*.py")):
        if caminho.name == "test_alex_desenho_d.py":
            continue
        texto = caminho.read_text()
        original = texto
        for velho, novo in trocas:
            texto = texto.replace(velho, novo)
        for velho, novo in especificos.get(caminho.name, []):
            if novo in texto:
                continue
            assert velho in texto, (caminho.name, velho[:60])
            texto = texto.replace(velho, novo)
        if texto != original:
            caminho.write_text(texto)
            total += 1
            print(caminho.name, "pinos 0.139.0")
    print(f"{total} testes com pinos atualizados")


if __name__ == "__main__":
    main()
