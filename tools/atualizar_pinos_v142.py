#!/usr/bin/env python3
"""Pinos da suite 0.141.0 -> 0.142.0 (CPU le o
relogio do MAX do oponente + fundos dividido
logo8888/cenarios5551) + titulo do topo do
README. Referencias historicas a 0.141.0 (Piu C)
ficam; gfx.zip 449 -> 450 (cenarios.t3s novo,
nenhum PNG novo)."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

trocas = [
    ('#define VERSAO_JOGO \\"0.141.0\\"', '#define VERSAO_JOGO \\"0.142.0\\"'),
    ('#define VERSAO_JOGO "0.141.0"', '#define VERSAO_JOGO "0.142.0"'),
    ('> **0.141.0 ', '> **0.142.0 '),
    ('chk("README topo 0.141.0"', 'chk("README topo 0.142.0"'),
    ('chk("versao 0.141.0"', 'chk("versao 0.142.0"'),
    ('chk("README 0.141.0 no topo"', 'chk("README 0.142.0 no topo"'),
    ('chk("README cpu vida oponente no topo"',
     'chk("README cpu vida oponente no topo"'),
    ('"(PIU 5/6: DESENHO NOVO OPÇÃO C"',
     '"(CPU LÊ O RELÓGIO DO MAX DO OPONENTE"'),
    ("'(PIU 5/6: DESENHO NOVO OPÇÃO C'",
     "'(CPU LÊ O RELÓGIO DO MAX DO OPONENTE'"),
    # gfx.zip: +cenarios.t3s
    ("== 449", "== 450"),
    ("gfx.zip 449", "gfx.zip 450"),
    ("gfx.zip continua 449", "gfx.zip continua 450"),
    # fundos dividido (0.142.0)
    ('assert conta_t3s("fundos.t3s") == 4',
     'assert conta_t3s("fundos.t3s") == 1\n'
     'assert conta_t3s("cenarios.t3s") == 3'),
    ('assert "#define ATLAS_FUNDOS_N 4" in main',
     'assert "#define ATLAS_FUNDOS_N 1" in main\n'
     'assert "#define ATLAS_CENARIOS_N 3" in main'),
    ('total += atlas_mb("fundos.t3s") + atlas_mb("retratos.t3s")',
     'total += atlas_mb("fundos.t3s") + atlas_mb("cenarios.t3s")'
     ' + atlas_mb("retratos.t3s")  # 0.142.0'),
    # ameaca: MAX por nivel do relogio (0.142.0)
    ('and "if(o->maxTimer>0)a+=8;" in D',
     'and "a+=4*cpuMaxOponenteNivel(idx);" in D'),
    ('"if(o->maxTimer>0)\\n    chMaxCpu=cpuAmeacaAjusta"',
     '"if(maxOpNivel==2)\\n    chMaxCpu=cpuAmeacaAjusta"'),
    ("==449", "==450"),
    # hash do gfx.zip regenerado (cenarios.t3s novo)
    ('"bc70537975087ceb999d4f6a7681bffa5c72e50e10afbdb0"',
     '"7c287ee71c8437a3318578912bf8ddae15f882524fd564c"'),
    ('"0957c199ea1e695a"', '"884501876d5bf5480"'),
    # fundos.t3s mudou de proposito (dividido)
    ('if (BASE / "gfx" / nome).exists())',
     'if (BASE / "gfx" / nome).exists()\n    and nome != "fundos.t3s")  # 0.142.0 dividido'),
    ('and nome != "retrato_piu.png")  # 0.141.0 C',
     'and nome != "retrato_piu.png"\n    and nome != "fundos.t3s")  # 0.142.0 dividido'),
    # roteamento logo/cenarios (0.142.0)
    ('"imgAtlasOk(fundos,idx,ATLAS_FUNDOS_N)"',
     '"imgAtlasOk(cenarios,idx-1,ATLAS_CENARIOS_N)"'),
    ('"if(idx<0)idx=0;if(idx>=ATLAS_FUNDOS_N)idx=ATLAS_FUNDOS_N-1"',
     '"C2D_SpriteSheet sheet=idx<=0?fundos:cenarios;"'),
    # harness da ameaca: nivel do MAX + cheio=480
    ('trecho("static int cpuAmeaca(int idx){",',
     'trecho("static int cpuMaxOponenteNivel(int idx){",'),
    ('"lut[0].energia=0;lut[0].maxTimer=100;"',
     '"lut[0].energia=0;lut[0].maxTimer=480;"'),
    ('    if nome.startswith("piu_f") or \\\n            nome == "retrato_piu.png":\n        continue  # 0.141.0 corpo do Piu harmonizado C',
     '    if nome.startswith("piu_f") or \\\n            nome == "retrato_piu.png":\n        continue  # 0.141.0 corpo do Piu harmonizado C\n    if nome == "fundos.t3s":\n        continue  # 0.142.0 fundos dividido logo/cenarios'),
    ('"lut[0].maxTimer=100;ok&=cpuAmeaca(1)==14;\\n"',
     '"lut[0].maxTimer=480;ok&=cpuAmeaca(1)==14;\\n"'),
]

mudados = 0
for teste in sorted((BASE / "tools").glob("test_*.py")):
    if teste.name in ("test_cpu_max_oponente.py",
                      "test_orcamento_textura.py",
                      "test_piu_desenho_c.py"):
        # piu_desenho_c: pinos de versao/topo/gfx
        # tambem atualizam, mas o total de textura
        # dele e tratado abaixo igual aos outros
        if teste.name != "test_piu_desenho_c.py":
            continue
    texto = teste.read_text()
    novo = texto
    for velho, substituto in trocas:
        novo = novo.replace(velho, substituto)
    if novo != texto:
        teste.write_text(novo)
        mudados += 1
print(f"pinos 0.142.0 em {mudados} testes")
