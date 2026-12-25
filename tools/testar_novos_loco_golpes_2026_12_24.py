#!/usr/bin/env python3
# Teste 0.190.0: locomoção/golpes dedicados dos 5 novos (3DS)
# + paridade da tabela de estilo com o R36S v2.88.0.
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MAIN = (ROOT / 'source/main.c').read_text(encoding='utf-8')
README = (ROOT / 'README.md').read_text(encoding='utf-8')
R36S = (ROOT / '../../r36s-ports/aquela-galera/src/main.c').read_text(encoding='utf-8')
falhas = []
def ok(cond, nome):
    print(('ok  ' if cond else 'FALHA ') + nome)
    if not cond:
        falhas.append(nome)

def tabela(s):
    m = re.search(r'ESTILO_LOCO_GOLPE_NOVOS\[5\]\[12\]\[3\]=\{(.*?)\};', s, re.S)
    if not m:
        return None
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', m.group(1))]
    return [nums[i:i+3] for i in range(0, len(nums), 3)] if len(nums) == 180 else None

t3, tr = tabela(MAIN), tabela(R36S)
ok(t3 is not None and len(t3) == 60, 'tabela 5x12x3 no 3DS')
ok(t3 == tr, 'paridade: tabela identica 3DS x R36S')
if t3:
    por = [t3[i*12:(i+1)*12] for i in range(5)]  # Jao,Jhonatan,Rafael,Gil,PV
    amp = [max(abs(v[2]) for v in p) for p in por]
    ok(amp[0] == min(amp) and amp[0] <= 1, 'Jao seco: menor inclinacao')
    ok(amp[2] == max(amp) and amp[2] >= 4, 'Rafael bebado: maior cambaleio')
    ok(all(v[1] >= 1 for v in por[2]), 'Rafael corpo baixo (dy>=1)')
    ok(min(v[1] for v in por[4]) == -3, 'PV Joe: quique dy=-3')
    ok(sum(1 for v in por[1] if v[1] == -2) >= 3, 'Jhonatan: pulso de beat')
    ok(all(por[3][k][0] * por[3][k][2] <= 0 for k in range(12)),
       'Gil: inclinacao em contra-tempo')
    for i in range(5):
        for j in range(i+1, 5):
            dist = sum(abs(a-b) for pa, pb in zip(por[i], por[j])
                       for a, b in zip(pa, pb))
            ok(dist > 10, f'estilos {i} x {j} distintos (dist {dist:.1f})')
    ok(all(abs(v[0]) <= 3 and -3 <= v[1] <= 2 and abs(v[2]) <= 4
           for p in por for v in p), 'amplitudes contidas (caixa legivel)')
mv=re.search(r'#define VERSAO_JOGO "(\d+)\.(\d+)\.(\d+)"',MAIN)
ok(mv and tuple(map(int,mv.groups()))>=(0,190,0), 'versao >= 0.190.0')
ok('0.190.0 LOCAL (5 NOVOS: LOCOMOÇÃO E GOLPES DEDICADOS' in README,
   'README 0.190.0')
ok(MAIN.count('estiloNovosTransform(idx,clipId') == 4,
   'overlay: transform (3 caminhos) + fantasma')
ok('if(l->quem<7||l->quem>11)return;' in MAIN, 'so os 5 novos (quem 7-11)')
for clip in ['CLIP_ANDAR', 'CLIP_CORRER', 'CLIP_PULAR', 'CLIP_POUSO',
             'CLIP_DASH_FRENTE', 'CLIP_DASH_TRAS', 'CLIP_SKID',
             'CLIP_VIRAR', 'CLIP_AGACHAR', 'CLIP_LEVANTAR',
             'CLIP_ROLAMENTO', 'CLIP_REC_AEREA', 'CLIP_SOCO',
             'CLIP_CHUTE', 'CLIP_ESPECIAL', 'CLIP_ENTRADA',
             'CLIP_TAUNT', 'CLIP_VITORIA', 'CLIP_IDLE', 'CLIP_MAX',
             'CLIP_TONTO']:
    ok(f'clipId=={clip}' in MAIN, f'categoria {clip}')
ok('ox=0;oy=0;oi*=0.5f;' in MAIN, 'quadro ativo seco')
ok('CLIP_DASH_FRENTE)ox=0;' in MAIN, 'pe de apoio pregado')
ok('Caixa h=quadroBaseAtual(idx,NULL,NULL)->hurt;' in MAIN,
   'hurtbox segue do quadro base')
ok('Caixa hit=quadroBaseAtual(idx,NULL,NULL)->hit;' in MAIN,
   'hitbox segue do quadro base')
print('FALHAS', len(falhas))
sys.exit(1 if falhas else 0)
