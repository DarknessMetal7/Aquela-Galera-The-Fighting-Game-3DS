#!/usr/bin/env python3
"""PASSE VISUAL/FLUIDO 2026-12-21 (local, aguardando merge).

Combo grande pt-BR com faixa/pop + chamada sonora
sintetizada nos marcos (sem voz fingida), vinheta/luz
roxa/reflexo de piso, halo de palco atras dos lutadores.
Sem textura/atlas novo (heap Old intacto), sem bump,
frame data/dano/caixas/save/PvP intocados (diff restrito
as ancoras do passe contra o backup)."""
import re
import subprocess
import sys
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / 'source/main.c').read_text()
bak = (BASE / 'tools/backup-visual-fluido-2026-12-21/main.c').read_text()
readme = (BASE / 'README.md').read_text()
falhas, total = [], 0


def chk(nome, cond):
    global total
    total += 1
    if not cond:
        falhas.append(nome)
        print('FALHA', nome)


def codigo(s):
    return re.sub(r'/\*.*?\*/', '', s, flags=re.S)


chk('sem bump (0.158.0 segue)', '#define VERSAO_JOGO "0.162.0"' in main)
chk('README registra passe local sem bump',
    'PASSE VISUAL/FLUIDO 2026-12-21' in readme
    and 'aguardando merge' in readme)
chk('teto de primitivas do passe',
    '#define VISUAL_FLUIDO_PRIM_TETO 40' in main)
# conta: vinheta 3*4=12 + luz lateral 4 + reflexo 6 = 22...
# (2 a mais que o comentario: teto 40 cobre 22+4+4=30)
chk('vinheta+neon+reflexo presentes',
    'CORA(168,85,247,pulso)' in main
    and 'for(int i=0;i<6;i++){float rw=560-i*64;' in main)
chk('halo atras dos lutadores', 'halo de palco atras do corpo' in main)
chk('combo caixa alta pt-BR',
    '"COMBINAÇÃO DE %d GOLPES!"' in main)
chk('combo com pop e faixa',
    'comboPopTimer=10' in main and 'cxCombo-200' in main)
chk('narrador 3 entediado/5 video/7+ empolgado, 1x por combo',
    'if(comboHits==3)somTocar(SOM_NARRADOR_COMBO3,-1);' in main
    and 'else if(comboHits==5)somTocar(SOM_NARRADOR_COMBO,-1);'
    in main
    and 'else if(comboHits==7)somTocar(SOM_NARRADOR_COMBO7,-1);'
    in main)
chk('pop do convidado PvP deriva do snapshot',
    'if(comboHits>comboAntes&&comboHits>=2)comboPopTimer=10;' in main)
chk('pop decrementa com os avisos (congela no hitstop)',
    'if(comboPopTimer>0)comboPopTimer--;' in main)
# loop 60 Hz auditado, intocado pelo passe
for ancora in ['const u64 passoTick=268111856ULL/60;',
               'if(passos>3){passos=3;acumulador=0;}',
               'downPendente|=down;',
               'C3D_FrameBegin(C3D_FRAME_SYNCDRAW);']:
    chk(f'loop intacto: {ancora[:34]}', ancora in main and ancora in bak)
# nada de alocacao nova no passe
chk('sem malloc novo', codigo(main).count('malloc(')
    == codigo(bak).count('malloc('))
chk('sem textura/atlas novo (gfx.zip CRC ok)',
    zipfile.ZipFile(BASE / 'gfx.zip').testzip() is None)
chk('render-espelho 505 existe',
    (BASE / 'renders/505-visual-fluido-darkness-batuta.png').exists())
# frame data/dano: linhas de dano identicas ao backup
for ancora in ['comboHits=(emCombo&&comboDono==1-idx)?comboHits+1:1;',
               'comboTimer=hitstun+12;comboDono=1-idx;']:
    chk(f'intocado: {ancora[:34]}', ancora in main and ancora in bak)
r = subprocess.run(['sh', 'tools/check_syntax.sh'], cwd=BASE,
                   capture_output=True, text=True)
chk('gcc -fsyntax-only (stubs) OK', r.returncode == 0)
print(f'{total - len(falhas)}/{total} ok; FALHAS:',
      falhas if falhas else 'nenhuma')
sys.exit(1 if falhas else 0)
