#!/usr/bin/env python3
"""Aquela Galera - The Fighting Game / 3DS 0.158.0 (2026-12-22).

Autorizacao do Guigo: Darkness escolhe o melhor que falta.
Atlas variante var_<lutador> (22 quadros, RGBA5551) pros seis
originais: variante de movimento secundario das poses com mais
transicao na mesma pose (16 genericas + 6 posicoes da folha de
assinatura de cada um, direcao aprovada D/D/D/C/E/D; pele/rosto/
maos identicos). Frames FR_VAR_* 195-216; gate igual ao
darkness6: so luta solo/selecao (par residente), turma/menu/
ending/time nao carregam e caem no frame equivalente -- heap
dos piores conjuntos identico. Novos/Sombra: equivalente.
So o token do frame muda nos subquadros repetidos: ticks/dx/dy/
escala/inclinacao/smear/hurt/hit/dano/save/PvP intactos.
Honestidade: intermediario derivado, nao desenho a mao do video;
empacotamento tex3ds e heap so CI + Old real provam.
"""
import os, re, sys, zipfile, collections
sys.path.insert(0, os.path.expanduser('~/workspace/jogo-luta-3ds/tools'))
from editar_variante_movimento import variante

DS = os.path.expanduser('~/workspace/jogo-luta-3ds/3ds')
SRC = f'{DS}/source/main.c'
GFX = f'{DS}/gfx'
CHARS = ['darkness', 'batuta', 'nuscas', 'piu', 'mushi', 'alex']
# slots 0-15: frame generico base (enum = arquivo fNN)
GENERICO = [25, 42, 43, 54, 51, 36, 40, 24,
            12, 26, 30, 46, 23, 56, 49, 52]
NOMES_GEN = ['CHAO', 'AGACHAR2', 'CAIR2', 'CAIR_MEIO', 'PULO_MEIO',
             'PULAR2', 'HIT3', 'CAIR', 'PULAR_B', 'LEVANTAR',
             'IDLE2', 'IDLE_MEIO', 'AGACHAR', 'AGACHAR_MEIO',
             'CHUTE_MEIO', 'APANHAR_MEIO']
# slots 16-21: posicao na folha de assinatura (0-11)
ASSIN_IDX = [5, 1, 3, 4, 2, 0]
ASSIN_BASE_ENUM = [60, 72, 84, 96, 108, 120]  # por quem 0-5
ASSIN_BASE_ARQ = [60, 60, 60, 60, 60, 56]     # arquivo fNN inicial
# ordem quem: 0 darkness 1 batuta 2 nuscas 3 piu 4 mushi 5 alex
ARQ_POR_QUEM = ['darkness', 'batuta', 'nuscas', 'piu', 'mushi', 'alex']


def main():
    src = open(SRC, encoding='utf-8').read()
    # enum FR_VAR_*
    ancora = 'FR_D_ROLAMENTO_GIRO_MEIO=193,FR_D_LEVANTAR_IMPULSO_MEIO=194 };'
    assert src.count(ancora) == 1
    var_enum = ',\n '.join(
        [f'FR_VAR_{n}={195 + i}' for i, n in enumerate(NOMES_GEN)] +
        [f'FR_VAR_ASSIN{i}={211 + i}' for i in range(6)])
    src = src.replace(ancora,
                      'FR_D_ROLAMENTO_GIRO_MEIO=193,FR_D_LEVANTAR_IMPULSO_MEIO=194,\n'
                      ' /* 2026-12-22 variantes var_<lutador> */\n '
                      + var_enum + ' };', 1)
    # includes
    ancora = '#include "pv_t3x.h"'
    assert src.count(ancora) == 1
    src = src.replace(ancora, ancora + '\n' + '\n'.join(
        f'#include "var_{c}_t3x.h" /* 2026-12-22 variantes */'
        for c in CHARS), 1)
    src = src.replace('#define VERSAO_JOGO "0.157.0"',
                      '#define VERSAO_JOGO "0.158.0"', 1)
    # sheets var
    ancora = 'static C2D_SpriteSheet darkness6;'
    assert src.count(ancora) == 1
    src = src.replace(ancora,
                      'static C2D_SpriteSheet varSheets[6];'
                      ' /* 2026-12-22 variantes, gate solo */\n'
                      + ancora, 1)
    # imgLut: clamp + ramo FR_VAR
    ancora = ' if(frame<0)frame=0;if(frame>194)frame=194; /* corpo f194 */'
    assert src.count(ancora) == 1
    ramo = (' if(frame<0)frame=0;if(frame>216)frame=216;'
            ' /* 2026-12-22 var f216 */\n'
            ' if(frame>=195){ /* variantes var_<lutador> */\n'
            '  int k=frame-195;\n'
            '  if(quem<6&&imgAtlasOk(varSheets[quem],k,22))\n'
            '   return C2D_SpriteSheetGetImage(varSheets[quem],k);\n'
            '  if(k<16)return imgLut(quem,VAR_EQ[k]);\n'
            '  if(quem<6)return imgLut(quem,'
            'VAR_ASSIN_BASE[quem]+VAR_ASSIN_IDX[k-16]);\n'
            '  return imgLut(quem,0);}')
    src = src.replace(ancora, ramo, 1)
    # tabelas VAR_EQ etc junto do DARK6_EQ
    ancora = 'static const signed char DARK6_EQ[16]={'
    assert src.count(ancora) == 1
    tabelas = ('/* 2026-12-22 variantes: equivalente sem atlas */\n'
               'static const signed char VAR_EQ[16]={'
               + ','.join(str(x) for x in GENERICO) + '};\n'
               'static const signed char VAR_ASSIN_IDX[6]={'
               + ','.join(str(x) for x in ASSIN_IDX) + '};\n'
               'static const signed char VAR_ASSIN_BASE[6]={'
               + ','.join(str(x) for x in ASSIN_BASE_ENUM) + '};\n')
    src = src.replace(ancora, tabelas + ancora, 1)
    # liberarLutador: solta var
    ancora = ' atlasResidente[quem]=0;}'
    assert src.count(ancora) == 1
    src = src.replace(ancora,
                      ' if(quem<6&&varSheets[quem]){'
                      'C2D_SpriteSheetFree(varSheets[quem]);'
                      'varSheets[quem]=NULL;}\n' + ancora, 1)
    # garantirVar + ganchos nos conjuntos (mesmo gate do dark6)
    ancora = 'static void atlasTurma(int extra){'
    assert src.count(ancora) == 1
    func = ('/* 2026-12-22 variantes: so par solo/selecao; '
            'turma/menu/\n * ending/time nao carregam (heap '
            'identico) e caem no equivalente */\n'
            'static void garantirVar(int quer){\n'
            ' for(int q=0;q<6;q++){\n'
            '  if(quer&&atlasResidente[q]&&!varSheets[q])\n'
            '   varSheets[q]=carregarAtlas(\n'
            '    q==0?var_darkness_t3x:q==1?var_batuta_t3x:\n'
            '    q==2?var_nuscas_t3x:q==3?var_piu_t3x:\n'
            '    q==4?var_mushi_t3x:var_alex_t3x,\n'
            '    q==0?var_darkness_t3x_size:'
            'q==1?var_batuta_t3x_size:\n'
            '    q==2?var_nuscas_t3x_size:q==3?var_piu_t3x_size:\n'
            '    q==4?var_mushi_t3x_size:var_alex_t3x_size);\n'
            '  else if(!quer&&varSheets[q]){\n'
            '   C2D_SpriteSheetFree(varSheets[q]);'
            'varSheets[q]=NULL;}}}\n')
    src = src.replace(ancora, func + ancora, 1)
    # ganchos: cada garantirDark6(X) ganha garantirVar(X)
    src = src.replace('garantirDark6(0);}',
                      'garantirDark6(0);garantirVar(0);}')
    src = src.replace('garantirDark6(!ehTime());}',
                      'garantirDark6(!ehTime());'
                      'garantirVar(!ehTime());}')
    src = src.replace('garantirDark6(1);}',
                      'garantirDark6(1);garantirVar(1);}')
    n = src.count('garantirVar(') - 1  # menos a definicao
    print('ganchos garantirVar', n)
    assert n >= 5
    # religar repeats dos clips
    mapa = {f'FR_{nome}': f'FR_VAR_{nome}' for nome in NOMES_GEN}
    # assinatura: frame enum -> slot pela posicao
    enum_assin = {}
    # nomes dos frames de assinatura por quem (ordem do enum)
    assin_nomes = {
        0: ['D_CRUZADO', 'D_ABRINDO', 'D_GARRAS', 'D_AGACHADO_GARRA',
            'D_AVANCO', 'D_CRUZADO2'],
        1: ['BD_GUARDA', 'BD_PREPARO', 'BD_CARGA', 'BD_PUNHO',
            'BD_RETORNO', 'BD_GUARDA2'],
        2: ['ND_ASSINATURA', 'ND_PREPARO', 'ND_GIRO_BAIXO',
            'ND_GIRO_ALTO', 'ND_RETORNO', 'ND_GUARDA'],
        3: ['PC_ASSINATURA', 'PC_PREPARO', 'PC_GOLPE', 'PC_ATIVO',
            'PC_RETORNO', 'PC_GUARDA'],
        4: ['ME_ASSINATURA', 'ME_PREPARO', 'ME_PEGADA', 'ME_SOLTA',
            'ME_RETORNO', 'ME_GUARDA'],
        5: ['AD_ASSINATURA', 'AD_PREPARO', 'AD_AVANCO', 'AD_CORTE',
            'AD_RETORNO', 'AD_GUARDA'],
    }
    for quem, nomes in assin_nomes.items():
        for idx, nome in enumerate(nomes):
            if idx in ASSIN_IDX:
                mapa[f'FR_{nome}'] = \
                    f'FR_VAR_ASSIN{ASSIN_IDX.index(idx)}'
    clips = list(re.finditer(
        r'static const ClipQuadro (CLIP_[A-Z0-9_]+_Q)\[\d+\]=\{(.*?)\};',
        src, re.S))
    repet_antes = repet_depois = trocas = 0
    for m in reversed(clips):
        corpo = m.group(2)
        quadros = list(re.finditer(r'CQ\((FR_[A-Z0-9_]+),', corpo))
        frames = [q.group(1) for q in quadros]
        repet_antes += sum(1 for a, b in zip(frames, frames[1:])
                           if a == b)
        novos = list(frames)
        for i in range(1, len(novos)):
            if novos[i] == novos[i - 1] and frames[i] in mapa:
                cand = mapa[frames[i]]
                if cand != novos[i - 1] and \
                        (i + 1 >= len(novos) or cand != novos[i + 1]):
                    novos[i] = cand
                    trocas += 1
        repet_depois += sum(1 for a, b in zip(novos, novos[1:])
                             if a == b)
        for q, novo in zip(reversed(quadros), reversed(novos)):
            if q.group(1) != novo:
                corpo = (corpo[:q.start()] + f'CQ({novo},'
                         + corpo[q.end():])
        src = src[:m.start(2)] + corpo + src[m.end(2):]
    print('clips', len(clips), 'repeats', repet_antes, '->',
          repet_depois, 'trocas', trocas)
    open(SRC, 'w', encoding='utf-8').write(src)
    # PNGs variantes + t3s por lutador
    for quem, char in enumerate(ARQ_POR_QUEM):
        linhas = ['--atlas -f rgba5551 -z auto']
        for slot in range(22):
            if slot < 16:
                base_arq = f'{char}_f{GENERICO[slot]:02d}.png'
            else:
                idx = ASSIN_IDX[slot - 16]
                base_arq = f'{char}_f{ASSIN_BASE_ARQ[quem] + idx:02d}.png'
            nome = f'{char}_var{slot:02d}.png'
            destino = f'{GFX}/{nome}'
            assert not os.path.exists(destino), destino
            im = variante(f'{GFX}/{base_arq}',
                          seed=1100 + quem * 31 + slot, fase=slot % 2)
            im.save(destino, optimize=True)
            linhas.append(nome)
        with open(f'{GFX}/var_{char}.t3s', 'w') as f:
            f.write('\n'.join(linhas) + '\n')
        print(char, '22 variantes')
    # gfx.zip: entradas antigas + novas (t3s/png var)
    zpath = f'{DS}/gfx.zip'
    with zipfile.ZipFile(zpath) as z:
        antigos = [(n, z.read(n)) for n in z.namelist()]
    nomes_antigos = {n for n, _ in antigos}
    novos_arq = []
    for char in CHARS:
        novos_arq.append(f'gfx/var_{char}.t3s')
        novos_arq += [f'gfx/{char}_var{s:02d}.png' for s in range(22)]
    with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
        for n, dados in antigos:
            z.writestr(n, dados)
        for n in novos_arq:
            assert n not in nomes_antigos, n
            z.write(f'{DS}/{n}', n)
    print('gfx.zip', len(antigos), '->', len(antigos) + len(novos_arq))


if __name__ == '__main__':
    main()
