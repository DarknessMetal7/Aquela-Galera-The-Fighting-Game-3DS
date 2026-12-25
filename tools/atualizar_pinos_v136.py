#!/usr/bin/env python3
"""Pinos da suite 0.135.0 -> 0.136.0 (CPU le a energia
por nivel) + titulo do topo do README + strings da
ameaca em quartos (test_cpu_ameaca/test_cpu_tontura)
+ economia nivel 3 SDM (test_cpu_recurso)."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

trocas = [
    ('#define VERSAO_JOGO \\"0.135.0\\"', '#define VERSAO_JOGO \\"0.136.0\\"'),
    ('#define VERSAO_JOGO "0.135.0"', '#define VERSAO_JOGO "0.136.0"'),
    ('> **0.135.0 ', '> **0.136.0 '),
    ('chk("README topo 0.135.0"', 'chk("README topo 0.136.0"'),
    ('chk("versao 0.135.0"', 'chk("versao 0.136.0"'),
    ('chk("README 0.135.0 no topo"', 'chk("README 0.136.0 no topo"'),
    ('(pino 0.135.0)', '(pino 0.136.0)'),
    ('"(BATUTA 2/6: DESENHO NOVO"', '"(CPU LÊ A ENERGIA POR NÍVEL"'),
    ('"(BATUTA 2/6: DESENHO NOVO OPCAO D"', '"(CPU LE A ENERGIA POR NIVEL"'),
]

especificos = {
    "test_cpu_ameaca.py": [
        # 0.136.0 ameaca em quartos: 2/3 quase, 4 super,
        # +2 SDM, 8 MAX, 12 os dois (numeros de sempre)
        ('chk("ameaca 1 super 70 / 2 MAX / 3 os dois",\n'
         '    "if(o->energia>=SUPER_CUSTO)a+=1;" in D\n'
         '    and "if(o->maxTimer>0)a+=2;" in D',
         'chk("ameaca em quartos 4 super / 8 MAX / 12 dois (0.136.0)",\n'
         '    "if(o->energia>=SUPER_CUSTO){a+=4;" in D\n'
         '    and "if(o->maxTimer>0)a+=8;" in D'),
        ('"(chMaxCpu,2,difCpu,4,80);" in D)',
         '"(chMaxCpu,8,difCpu,4,80)" in D)'),
        ('and "cpuRelogioEscala(2*ameacaCpu,dif)" in D)',
         'and "cpuRelogioEscala(ameacaCpu/2,dif)" in D)'),
        ('"cpuRelogioEscala(4*ameacaRespeito,dif)+" in D',
         '"cpuRelogioEscala(ameacaRespeito,dif)+" in D'),
        ('D.count("cpuRelogioEscala(2*ameacaRespeito,dif)")',
         'D.count("cpuRelogioEscala(ameacaRespeito/2,dif)")'),
        ('"cpuRelogioEscala(4*ameacaRespeito,dif)-" in D\n'
         '    and "cpuRelogioEscala(ameacaRespeito,dif)-" in D\n'
         '    and "8*ameacaRespeito+8*tonturaCuidado-" in D)',
         '"cpuRelogioEscala(ameacaRespeito,dif)-" in D\n'
         '    and "cpuRelogioEscala(ameacaRespeito/4,dif)-" in D\n'
         '    and "2*ameacaRespeito+8*tonturaCuidado-" in D)'),
        # harness: stub hpMaxLut (SDM) + quartos
        ('"static Lutador lut[2];\\n"\n'
         '    + trecho("static int cpuRelogioEscala",',
         '"static Lutador lut[2];\\n"\n'
         '    "static int hpMaxLut(int i)"\n'
         '    "{(void)i;return 100;}\\n"\n'
         '    + trecho("static int cpuRelogioEscala",'),
        ('"lut[0].hp=100;lut[0].energia=69;lut[0].maxTimer=0;"\n'
         '    "ok&=cpuAmeaca(1)==0;\\n"',
         '"lut[0].hp=100;lut[0].energia=69;lut[0].maxTimer=0;"\n'
         '    "ok&=cpuAmeaca(1)==3;/* quase-super 2 (0.136.0) */\\n"'),
        ('"lut[0].energia=70;ok&=cpuAmeaca(1)==1;\\n"',
         '"lut[0].energia=70;ok&=cpuAmeaca(1)==4;\\n"'),
        ('"ok&=cpuAmeaca(1)==2;\\n"',
         '"ok&=cpuAmeaca(1)==8;\\n"'),
        ('"lut[0].energia=100;ok&=cpuAmeaca(1)==3;\\n"',
         '"lut[0].energia=100;ok&=cpuAmeaca(1)==12;\\n"'),
        ('cpuAmeacaAjusta(70,3,2,-3,94)==61;',
         'cpuAmeacaAjusta(70,12,2,-3,94)==61;'),
        ('cpuAmeacaAjusta(70,3,2,-1,94)==67;',
         'cpuAmeacaAjusta(70,12,2,-1,94)==67;'),
        ('cpuAmeacaAjusta(14,3,2,5,26)==26;',
         'cpuAmeacaAjusta(14,12,2,5,26)==26;'),
        ('cpuAmeacaAjusta(78,3,2,-3,96)==69;',
         'cpuAmeacaAjusta(78,12,2,-3,96)==69;'),
        ('cpuAmeacaAjusta(90,3,2,-2,97)==84;',
         'cpuAmeacaAjusta(90,12,2,-2,97)==84;'),
        ('cpuAmeacaAjusta(32,3,2,-4,50)==20;',
         'cpuAmeacaAjusta(32,12,2,-4,50)==20;'),
        ('cpuAmeacaAjusta(55,3,2,-4,70)==43;',
         'cpuAmeacaAjusta(55,12,2,-4,70)==43;'),
        ('cpuAmeacaAjusta(55,3,2,-2,70)==49;',
         'cpuAmeacaAjusta(55,12,2,-2,70)==49;'),
        ('cpuAmeacaAjusta(80,3,2,3,88)==88;',
         'cpuAmeacaAjusta(80,12,2,3,88)==88;'),
        ('cpuAmeacaAjusta(70,2,2,4,80)==78;',
         'cpuAmeacaAjusta(70,8,2,4,80)==78;'),
        ('cpuAmeacaAjusta(70,3,0,-3,94)==66;',
         'cpuAmeacaAjusta(70,12,0,-3,94)==66;'),
        ('cpuAmeacaAjusta(70,3,1,-3,94)==64;',
         'cpuAmeacaAjusta(70,12,1,-3,94)==64;'),
        ('cpuAmeacaAjusta(8,3,2,-4,70)==3;',
         'cpuAmeacaAjusta(8,12,2,-4,70)==3;'),
        ('cpuAmeacaAjusta(96,3,2,5,97)==97;',
         'cpuAmeacaAjusta(96,12,2,5,97)==97;'),
    ],
    "test_cpu_tontura.py": [
        ('and "8*ameacaRespeito+8*tonturaCuidado-" in D)',
         'and "2*ameacaRespeito+8*tonturaCuidado-" in D)'),
    ],
    "test_cpu_placar.py": [
        # harness le cpuRecursoEconomia: stub hpMaxLut
        ('"static int sobrevivenciaAtivo=0;\\n"',
         '"static int sobrevivenciaAtivo=0;\\n"\n'
         '    "static int hpMaxLut(int i)"\n'
         '    "{(void)i;return 100;}\\n"'),
    ],
    "test_marcador_espelho.py": [
        # levas paralelas: Mobile 0.142.0 code 201,
        # R36S 2.18.0 (so pino, sem atropelar)
        ('Mobile versao 0.141.0', 'Mobile versao 0.142.0'),
        ('VERSAO_JOGO = "0.141.0"', 'VERSAO_JOGO = "0.142.0"'),
        ('Mobile gradle 0.141.0 code 200',
         'Mobile gradle 0.142.0 code 201'),
        ('"versionCode = 200"', '"versionCode = 201"'),
        ('versionName = "0.141.0"', 'versionName = "0.142.0"'),
        ('R36S versao 2.17.0', 'R36S versao 2.18.0'),
        ('#define VERSAO "2.17.0"', '#define VERSAO "2.18.0"'),
    ],
    "test_cpu_recurso.py": [
        # 0.136.0 economia nivel 3 = derruba o SDM
        ('"eco=l->energia-custo<SUPER_CUSTO?2:0;" in D',
         '"(l->hp*4<=hpMaxLut(idx)?3:2):0;" in D'),
        ('"static Lutador lut[2];\\n"\n'
         '    + trecho("static int cpuRelogioEscala",',
         '"static Lutador lut[2];\\n"\n'
         '    "static int hpMaxLut(int i)"\n'
         '    "{(void)i;return 100;}\\n"\n'
         '    + trecho("static int cpuRelogioEscala",'),
    ],
}

total = 0
for p in sorted((BASE / "tools").glob("test_*.py")):
    if p.name == "test_cpu_energia_nivel.py":
        continue
    s = p.read_text()
    orig = s
    for velho, novo in trocas:
        s = s.replace(velho, novo)
    for velho, novo in especificos.get(p.name, []):
        if novo in s:
            continue
        assert velho in s, (p.name, velho[:60])
        s = s.replace(velho, novo)
    if s != orig:
        p.write_text(s)
        total += 1
        print("pinos:", p.name)
print("arquivos atualizados:", total)
