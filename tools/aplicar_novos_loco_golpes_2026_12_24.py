#!/usr/bin/env python3
# 0.190.0 (2026-12-24, local, sem subir, nao declara pronto):
# locomoção + golpes dedicados dos 5 novos no 3DS, mesma
# tabela de estilo do R36S v2.88.0 (12 fases interpoladas =
# triplo de quadros sobre as poses existentes). So desenho:
# dx/dy/incl por cima do clip generico; frame/pose, ticks,
# hurtbox/hitbox (quadroBaseAtual), dano e save intactos,
# nenhum PNG/atlas novo, Jhonatan sem foto/rosto inventado.
# Tambem faz o gesto de assinatura da 0.188.0 aparecer de
# verdade: o dx/dy/incl morava numa copia que o desenho nao
# lia (transformInbetween le a tabela CLIPS); agora o overlay
# entra no transformInbetween e no fantasma (poseInbetween).
# Derivado declarado: nao e desenho a mao nem igual ao video.
import pathlib, shutil, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MAIN = ROOT / 'source/main.c'
README = ROOT / 'README.md'
MARCA = 'NOVOS_LOCO_GOLPES_2026_12_24'

TABELA = """static const float ESTILO_LOCO_GOLPE_NOVOS[5][12][3]={
 /* Jao seco: paradas secas, quase sem balanco */
 {{0,0,1},{0,0,1},{0,-1,0},{0,0,-1},{0,0,-1},{0,0,0},
  {0,0,1},{0,0,1},{0,-1,0},{0,0,-1},{0,0,0},{0,0,0}},
 /* Jhonatan beat: pulso no tempo, dy marca o beat */
 {{0,-2,2},{1,0,0},{0,-1,-2},{-1,0,0},{0,-2,2},{1,0,0},
  {0,-1,-2},{-1,0,0},{0,-2,2},{1,0,0},{0,-1,-1},{0,0,0}},
 /* Rafael bebado (Chin): cambaleia largo, corpo baixo */
 {{0,1,0},{1.5f,2,2},{2.6f,2,3.5f},{3,1,4},{2.6f,2,3.5f},
  {1.5f,2,2},{0,1,0},{-1.5f,2,-2},{-2.6f,2,-3.5f},
  {-3,1,-4},{-2.6f,2,-3.5f},{-1.5f,1,-2}},
 /* Gil ritmo: groove com inclinacao em contra-tempo */
 {{0,0,0},{1,-1,-1.5f},{1.7f,-2,-2.6f},{2,-1,-3},
  {1.7f,0,-2.6f},{1,-1,-1.5f},{0,-2,0},{-1,-1,1.5f},
  {-1.7f,0,2.6f},{-2,-1,3},{-1.7f,-2,2.6f},{-1,-1,1.5f}},
 /* PV Joe: quique rapido, tronco pra frente */
 {{2,-3,3},{2,-1,1},{1,0,-2},{0,-2,-3},{1,-3,-1},{2,-1,2},
  {2,-3,3},{1,-1,1},{0,0,-2},{1,-2,-3},{2,-3,-1},{1,-1,1}}};"""

HELPER = """/* NOVOS_LOCO_GOLPES_2026_12_24 (0.190.0, local, sem subir):
 * locomoção (andar/correr/pular/pouso/dash/skid/virar/
 * agachar/levantar/rolamento/rec-aerea) e golpes (soco/
 * chute/especial, incl. direcional/super pela base) dos 5
 * novos ganham a coreografia do estilo sobre as poses
 * existentes do clip generico: Jao seco, Jhonatan pulso de
 * beat, Rafael bebado cambaleando (Chin), Gil groove em
 * contra-tempo, PV quique estilo Joe. Mesma tabela do R36S
 * v2.88.0, 12 fases interpoladas entre quadros (triplo de
 * quadros sem repetir pose). So dx/dy/incl do desenho:
 * frame/pose, ticks, hurtbox/hitbox (quadroBaseAtual),
 * dano/save/log intactos, nenhum PNG/atlas novo, Jhonatan
 * sem foto/rosto inventado. Pe de apoio nao desliza (dx=0
 * em andar/correr/dash-frente), quadro ativo do golpe seco
 * (dx=dy=0, incl pela metade: membro alinhado a hitbox),
 * virar so dy, pouso so assenta pra baixo. Assinatura
 * (entrada/taunt/vitoria/idle/MAX/tonto) entra no mesmo
 * overlay: na 0.188.0 o dx/dy/incl morava numa copia que o
 * desenho nao lia. Derivado declarado, nao desenho a mao. */
""" + TABELA + """
static void estiloNovosTransform(int idx,int clipId,int qi,
 float*dx,float*dy,float*incl){
 Lutador*l=&lut[idx];int loco,golpe,assina,ciclo=0,n,k,k2;
 float fase,t,ox,oy,oi;
 if(l->quem<7||l->quem>11)return;
 loco=clipId==CLIP_ANDAR||clipId==CLIP_CORRER||
  clipId==CLIP_PULAR||clipId==CLIP_POUSO||
  clipId==CLIP_DASH_FRENTE||clipId==CLIP_DASH_TRAS||
  clipId==CLIP_SKID||clipId==CLIP_VIRAR||
  clipId==CLIP_VIRAR_ANDAR||clipId==CLIP_VIRAR_CORRER||
  clipId==CLIP_VIRAR_AGACHADO||clipId==CLIP_AGACHAR||
  clipId==CLIP_LEVANTAR||clipId==CLIP_ROLAMENTO||
  clipId==CLIP_REC_AEREA;
 golpe=clipId==CLIP_SOCO||clipId==CLIP_CHUTE||
  clipId==CLIP_ESPECIAL;
 assina=clipId==CLIP_ENTRADA||clipId==CLIP_TAUNT||
  clipId==CLIP_VITORIA||clipId==CLIP_IDLE||
  clipId==CLIP_MAX||clipId==CLIP_TONTO;
 if(!loco&&!golpe&&!assina)return;
 n=CLIPS[clipId].n;if(qi<0)qi=0;if(qi>=n)qi=n-1;
 if(clipId==CLIP_ANDAR||clipId==CLIP_CORRER){
  ciclo=1;fase=qi*12.0f/n;}
 else fase=n>1?qi*11.0f/(n-1):0;
 k=(int)fase;if(k>11)k=11;t=fase-k;
 if(t<0)t=0;if(t>1)t=1;
 k2=ciclo?(k+1)%12:(k<11?k+1:11);
 ox=ESTILO_LOCO_GOLPE_NOVOS[l->quem-7][k][0]+
  (ESTILO_LOCO_GOLPE_NOVOS[l->quem-7][k2][0]-
   ESTILO_LOCO_GOLPE_NOVOS[l->quem-7][k][0])*t;
 oy=ESTILO_LOCO_GOLPE_NOVOS[l->quem-7][k][1]+
  (ESTILO_LOCO_GOLPE_NOVOS[l->quem-7][k2][1]-
   ESTILO_LOCO_GOLPE_NOVOS[l->quem-7][k][1])*t;
 oi=ESTILO_LOCO_GOLPE_NOVOS[l->quem-7][k][2]+
  (ESTILO_LOCO_GOLPE_NOVOS[l->quem-7][k2][2]-
   ESTILO_LOCO_GOLPE_NOVOS[l->quem-7][k][2])*t;
 if(golpe){int dec=l->atkTotal-l->atkTimer;
  if(l->atkTimer>0&&dec>=l->atkStartup&&
     dec<l->atkStartup+l->atkActive){
   ox=0;oy=0;oi*=0.5f;}} /* ativo seco, caixa intacta */
 if(clipId==CLIP_ANDAR||clipId==CLIP_CORRER||
    clipId==CLIP_DASH_FRENTE)ox=0; /* pe de apoio pregado */
 if(clipId==CLIP_VIRAR||clipId==CLIP_VIRAR_ANDAR||
    clipId==CLIP_VIRAR_CORRER||
    clipId==CLIP_VIRAR_AGACHADO){ox=0;oi=0;oy*=0.5f;}
 if(clipId==CLIP_POUSO){ox*=0.5f;oi*=0.5f;
  oy=oy>0?oy*0.5f:0;}
 if(clipId==CLIP_AGACHAR||clipId==CLIP_LEVANTAR||
    clipId==CLIP_ROLAMENTO||clipId==CLIP_REC_AEREA){
  ox*=0.5f;oy*=0.5f;oi*=0.5f;}
 *dx+=ox;*dy+=oy;*incl+=oi;}
"""

def backup(path, nome):
    destino = ROOT / 'tools' / nome
    if not destino.exists():
        shutil.copyfile(path, destino)
        print('backup', destino.name)

def troca(s, velho, novo, nome):
    if novo in s:
        return s
    if s.count(velho) != 1:
        sys.exit(f'FALHA {nome}: ocorrencias={s.count(velho)} de {velho[:70]!r}')
    return s.replace(velho, novo)

def span(s, inicio, fim, nome):
    a = s.find(inicio)
    b = s.find(fim, a + 1) if a >= 0 else -1
    if a < 0 or b < 0:
        sys.exit(f'FALHA span {nome}')
    return a, b

backup(MAIN, 'main-antes-0.190.0-novos-loco-golpes-2026-12-24.c.bak')
backup(README, 'README-antes-0.190.0-novos-loco-golpes-2026-12-24.md')
s = MAIN.read_text(encoding='utf-8')
orig = s
# versao
if MARCA not in s and '#define VERSAO_JOGO "0.190.0"' not in s:
    s = troca(s, '#define VERSAO_JOGO "0.189.0"',
              '#define VERSAO_JOGO "0.190.0"', 'versao')
# cabecalho
cab = """/* 0.190.0 NOVOS_LOCO_GOLPES_2026_12_24 (local, sem
 * subir, nao declara pronto): locomoção e golpes dos 5
 * novos com coreografia de estilo (mesma tabela do R36S
 * v2.88.0, 12 fases interpoladas sobre poses existentes,
 * triplo de quadros); assinatura da 0.188.0 agora aparece
 * (overlay no transformInbetween/fantasma). So desenho:
 * frame/ticks/hurtbox/hitbox/dano/save intactos, nenhum
 * PNG/atlas novo, Jhonatan sem rosto inventado. Derivado
 * declarado, nao desenho a mao nem igual ao video. */
"""
if MARCA not in s.split('VERSAO_JOGO')[0]:
    s = cab + s
# helper antes do transformInbetween
s = troca(s, 'static void transformInbetween(int idx,int clipId,int qi,',
          HELPER + 'static void transformInbetween(int idx,int clipId,int qi,',
          'helper')
# overlay nos tres caminhos do transformInbetween
a, b = span(s, 'static void transformInbetween',
            '\nstatic int poseInbetween', 'transformInbetween')
trecho = s[a:b]
trecho = trecho.replace(
    '    &proxQi,&proxFrame,&snap,&curva))return;',
    '    &proxQi,&proxFrame,&snap,&curva)){\n'
    '  estiloNovosTransform(idx,clipId,qi,dx,dy,incl);return;}')
trecho = trecho.replace(
    ' if(e<=0)return;',
    ' if(e<=0){estiloNovosTransform(idx,clipId,qi,dx,dy,incl);\n  return;}')
if 'estiloNovosTransform(idx,clipId,qi,dx,dy,incl);\n}' not in trecho:
    trecho = trecho.replace(
        '  * clip proprio (sem remendo aqui); esquiva incl=0 */}',
        '  * clip proprio (sem remendo aqui); esquiva incl=0 */\n'
        ' estiloNovosTransform(idx,clipId,qi,dx,dy,incl);}')
s = s[:a] + trecho + s[b:]
# overlay no fantasma (poseInbetween, quadro seguinte)
a, b = span(s, 'static int poseInbetween',
            '\nstatic void caixaMundo', 'poseInbetween')
trecho = s[a:b]
if 'estiloNovosTransform(idx,clipId,proxQi' not in trecho:
    trecho = trecho.replace(
        '  * clip proprio (sem remendo aqui); esquiva incl=0 */\n return 1;}',
        '  * clip proprio (sem remendo aqui); esquiva incl=0 */\n'
        ' estiloNovosTransform(idx,clipId,\n'
        '  proxQi>=0?proxQi:qi,dx,dy,incl);\n return 1;}')
s = s[:a] + trecho + s[b:]
if s.count('estiloNovosTransform(idx,clipId') != 4:
    sys.exit('FALHA: chamadas do overlay != 4')
if s != orig:
    MAIN.write_text(s, encoding='utf-8')
    print('editado', MAIN.name)
else:
    print('sem mudanca', MAIN.name)

r = README.read_text(encoding='utf-8')
if '0.190.0 LOCAL (5 NOVOS: LOCOMOÇÃO E GOLPES DEDICADOS' not in r:
    entrada = (
        '> **0.190.0 LOCAL (5 NOVOS: LOCOMOÇÃO E GOLPES DEDICADOS, '
        '2026-12-24, sem subir, não declara pronto):** andar/correr/pular/'
        'pouso/dash/skid/virar/agachar/levantar/rolamento/rec-aérea e '
        'soco/chute/especial (direcional/super pela base) dos 5 novos '
        'ganham a coreografia do estilo sobre as poses existentes do clip '
        'genérico — Jão seco, Jhonatan pulso de beat, Rafael bêbado '
        'cambaleando (Chin), Gil groove em contra-tempo, PV quique estilo '
        'Joe — mesma tabela de 12 fases interpoladas do R36S v2.88.0 '
        '(triplo de quadros sem repetir pose). Só dx/dy/inclinação do '
        'desenho: pé de apoio pregado (dx=0 em andar/correr/dash-frente), '
        'quadro ativo seco alinhado à hitbox, frame/ticks/hurtbox/hitbox/'
        'dano/save intactos, nenhum PNG/atlas novo, Jhonatan sem foto/'
        'rosto inventado. De quebra, o gesto de assinatura da 0.188.0 '
        'agora aparece de verdade (o dx/dy/incl morava numa cópia que o '
        'desenho não lia; overlay entrou no transformInbetween e no '
        'fantasma). Derivado declarado, não é desenho à mão nem igual ao '
        'vídeo. Aplicar `tools/aplicar_novos_loco_golpes_2026_12_24.py`, '
        'teste `tools/testar_novos_loco_golpes_2026_12_24.py`, detalhe '
        '`docs/novos-loco-golpes-dedicados-2026-12-24.md`. Sem CI/aparelho '
        '— ainda não é a vez do Guigo testar.\n\n')
    linhas = r.split('\n', 2)
    r = linhas[0] + '\n\n' + entrada + linhas[2].lstrip('\n')
    README.write_text(r, encoding='utf-8')
    print('editado', README.name)
else:
    print('sem mudanca', README.name)
