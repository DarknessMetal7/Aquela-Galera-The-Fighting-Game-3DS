#!/usr/bin/env python3
"""EFEITOS PROFISSIONAIS 2026-12-21 (3DS, passe local).

Hierarquia de impacto por forca do golpe com teto baixo
de primitivas pro Old 3DS: defesa < soco < chute <
especial < pesado/K.O. em lascas/speedlines/segmentos e
vida do anel; nucleo e raio do anel com teto de tamanho
(nao cobrem rosto); shake/flash so sobem e o flash do
jab nao clareia a tela quase igual golpe forte; K.O. no
topo; convidado PvP deriva a mesma hierarquia do dano
do snapshot, sem campo novo. Sem textura/atlas/malloc
novo, sem bump, frame data/dano/caixas/save/PvP/replay
intocados (ancoras contra o backup do passe).
"""
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / 'source/main.c').read_text()
bak = (BASE / 'tools/backup-efeitos-profissionais-2026-12-21'
       / 'main.c.bak').read_text()
falhas, total = [], 0


def chk(nome, cond):
    global total
    total += 1
    if not cond:
        falhas.append(nome)
        print('FALHA', nome)


def tabela(nome):
    m = re.search(nome + r'\[5\]=\{([\d,]+)\}', main)
    return [int(v) for v in m.group(1).split(',')] if m else None


# ordem da tabela: 0 soco, 1 chute, 2 especial, 3 defesa, 4 pesado
lascas = tabela('IMP_LASCAS')
linhas = tabela('IMP_LINHAS')
seg = tabela('IMP_ANEL_SEG')
vida = tabela('IMP_ANEL_VIDA')
chk('tabelas de hierarquia presentes',
    None not in (lascas, linhas, seg, vida))
if None not in (lascas, linhas, seg, vida):
    # hierarquia defesa(3) < soco(0) < chute(1) < especial(2) < pesado(4)
    ordem = [3, 0, 1, 2, 4]
    for nome, tab in [('lascas', lascas), ('segmentos', seg),
                      ('vida do anel', vida)]:
        vals = [tab[i] for i in ordem]
        chk(f'hierarquia {nome} defesa<soco<chute<especial<pesado',
            vals == sorted(vals) and len(set(vals)) == 5)
    vals = [linhas[i] for i in ordem]
    chk('hierarquia speedlines nao decresce', vals == sorted(vals))
    # teto de primitivas por impacto: nucleo 4 triangulos +
    # lascas + segmentos do anel + speedlines + faisca de
    # assinatura do personagem (10, identidade mantida)
    prim = {i: 4 + lascas[i] + seg[i] + linhas[i] + 10
            for i in range(5)}
    chk('jab contido (<=40 primitivas)', prim[0] <= 40)
    chk('defesa e o menor impacto', prim[3] == min(prim.values()))
    chk('pesado/K.O. e o maior, com teto (<=65)',
        prim[4] == max(prim.values()) and prim[4] <= 65)
    # particulas do pool de 90 por impacto (nucleo+anel+lascas
    # +linhas+assinatura): jab nao satura o pool sozinho
    pool = {i: 2 + lascas[i] + linhas[i] + 10 for i in range(5)}
    chk('jab usa <=26 do pool de 90', pool[0] <= 26)
    chk('pesado usa <=40 do pool de 90', pool[4] <= 40)

chk('tipo clampado 0..4', 'if(tipo<0)tipo=0;if(tipo>4)tipo=4;' in main)
chk('segmentos viajam no vy do anel (sem campo novo)',
    'anel->vy=(float)IMP_ANEL_SEG[tipo];' in main)
chk('anel nao anda pelo vy nos 3 atualizadores',
    main.count('pt->y+=pt->tipo==1?0:pt->vy;') == 3)
chk('desenho do anel le segmentos com clamp 8..24',
    'int seg=(int)pt->vy;if(seg<8)seg=8;if(seg>24)seg=24;' in main
    and 'for(int k=0;k<seg;k++)' in main)
chk('raio do anel com teto de tamanho',
    'float tamAnel=pt->tam>1.3f?1.3f:pt->tam;' in main
    and 'float raio=(7+prog*34)*tamAnel*camZoom;' in main)
chk('nucleo com teto de tamanho (nao cobre o rosto)',
    'float tamNuc=pt->tam>1.35f?1.35f:pt->tam;' in main)
chk('sem anel fixo de 24 linhas pra todo golpe',
    'for(int k=0;k<24;k++)' not in main)

# shake/flash: hierarquia + so sobem
chk('flash do acerto limpo 16+dano*2 teto 64',
    'int flashNovo=16+dano*2;if(flashNovo>64)flashNovo=64;' in main)
chk('flash so sobe no acerto limpo',
    'if(flashNovo>impactoFlash)impactoFlash=flashNovo;' in main)
chk('shake so sobe no acerto limpo',
    'if(shakeNovo>shake)shake=shakeNovo;' in main)
chk('flash da defesa so sobe',
    'if((quebrou?34:16)>impactoFlash)' in main)
chk('formula antiga do flash sumiu', 'impactoFlash=26+' not in main)
# jab (dano 5) bem abaixo de golpe forte (dano 15) e do K.O. (90)
chk('hierarquia do flash jab<forte<K.O.',
    16 + 5 * 2 < 16 + 15 * 2 < 90)

chk('K.O. no topo da hierarquia (tipo pesado)',
    re.search(r'K\.O\. e o topo da hierarquia.*?4,COL_GOLD,1\.75f\);',
              main, re.S) is not None)
chk('K.O. mantem shake/flash/hitstop de sempre',
    'shake=6.5f;impactoFlash=90;' in main
    and 'if(hitstop<10)hitstop=10;' in main)

# convidado PvP: mesma formula/tipo derivados do snapshot
chk('convidado deriva flash igual ao host',
    'int flashNovo=16+(hpAntes[i]-l->hp)*2;' in main)
chk('convidado deriva tipo pela forca do dano',
    'danoSnap>=15?4:danoSnap>=10?2:danoSnap>=7?1:0' in main)

# intocados: hitstop (timing), protocolo, versao, heap
chk('hitstop intocado',
    '{int hs=(tipo==0?3:tipo==1?4:tipo==2?5:7)+dano/(tipo>=2?4:6)+' in main)
chk('SNAP_TAM intocado', '#define SNAP_TAM 201' in main)
chk('sem bump de versao',
    re.search(r'#define VERSAO_JOGO "([^"]+)"', main).group(1)
    == re.search(r'#define VERSAO_JOGO "([^"]+)"', bak).group(1))
for ancora in ['malloc(', 'C2D_SpriteSheetLoad', 'linearAlloc(']:
    chk(f'sem {ancora} novo', main.count(ancora) == bak.count(ancora))
chk('pool de particulas segue 90',
    main.count('i<90') >= bak.count('i<90'))

print(f'{total - len(falhas)}/{total} ok')
sys.exit(1 if falhas else 0)
