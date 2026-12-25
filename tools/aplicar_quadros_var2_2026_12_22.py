#!/usr/bin/env python3
"""3DS 0.158.0 rodada 2 do atlas variante (2026-12-22): slots
22-43 (16 genericos + 6 meios da folha de assinatura), frames
FR_VAR2_* 217-238. Mesmo gate solo; atlas 44 quadros RGBA5551
(pior caso 1024x1024 = 2,00 MB/lutador, so par solo/selecao;
turma/menu/ending/time nao carregam)."""
import os, re, sys, zipfile
sys.path.insert(0, os.path.expanduser('~/workspace/jogo-luta-3ds/tools'))
from editar_variante_movimento import variante

DS = os.path.expanduser('~/workspace/jogo-luta-3ds/3ds')
SRC, GFX = f'{DS}/source/main.c', f'{DS}/gfx'
CHARS = ['darkness', 'batuta', 'nuscas', 'piu', 'mushi', 'alex']
GENERICO = [11, 16, 31, 32, 59, 3, 21, 17,
            20, 22, 4, 33, 5, 7, 13, 1]
NOMES = ['PULAR', 'CHUTE_ANT', 'IDLE3', 'ANDAR2', 'TONTO_MEIO',
         'ANDAR', 'HIT2', 'CHUTE', 'HIT', 'BLOCK', 'PASSO1',
         'ANDAR3', 'PASSO2', 'CORRER', 'PULAR_C', 'GUARDA1']
ASSIN_IDX = [6, 7, 8, 9, 10, 11]
ASSIN_BASE_ARQ = [60, 60, 60, 60, 60, 56]
ARQ_POR_QUEM = CHARS


def main():
    src = open(SRC, encoding='utf-8').read()
    ancora = 'FR_VAR_ASSIN5=216 };'
    assert src.count(ancora) == 1
    var_enum = ',\n '.join(
        [f'FR_VAR_{n}={217 + i}' for i, n in enumerate(NOMES)] +
        [f'FR_VAR_ASSIN{6 + i}={233 + i}' for i in range(6)])
    src = src.replace(ancora,
                      'FR_VAR_ASSIN5=216,\n'
                      ' /* 2026-12-22 var rodada 2 */\n '
                      + var_enum + ' };', 1)
    src = src.replace('if(frame>216)frame=216;',
                      'if(frame>238)frame=238;', 1)
    src = src.replace('imgAtlasOk(varSheets[quem],k,22)',
                      'imgAtlasOk(varSheets[quem],k,44)', 1)
    velho = """  if(k<16)return imgLut(quem,VAR_EQ[k]);
  if(quem<6)return imgLut(quem,VAR_ASSIN_BASE[quem]+VAR_ASSIN_IDX[k-16]);
  return imgLut(quem,0);}"""
    novo = """  if(k<16)return imgLut(quem,VAR_EQ[k]);
  if(k>=22&&k<38)return imgLut(quem,VAR_EQ2[k-22]);
  if(quem<6)return imgLut(quem,VAR_ASSIN_BASE[quem]+
   (k<22?VAR_ASSIN_IDX[k-16]:6+(k-38)));
  return imgLut(quem,0);}"""
    assert src.count(velho) == 1
    src = src.replace(velho, novo, 1)
    ancora = 'static const signed char VAR_ASSIN_IDX[6]={'
    assert src.count(ancora) == 1
    src = src.replace(ancora,
                      'static const signed char VAR_EQ2[16]={'
                      + ','.join(str(x) for x in GENERICO) + '};\n'
                      + ancora, 1)
    # religar
    mapa = {f'FR_{n}': f'FR_VAR_{n}' for n in NOMES}
    assin_nomes = {
        0: ['D_MEIO_CRUZ_ABRE', 'D_MEIO_ABRE_GARRAS',
            'D_MEIO_GARRAS_AGACH', 'D_MEIO_AGACH_AVANCO',
            'D_MEIO_AVANCO_CRUZ', 'D_MEIO_CRUZADOS'],
        1: ['BD_MEIO_GUARDA_PREP', 'BD_MEIO_PREP_CARGA',
            'BD_MEIO_CARGA_PUNHO', 'BD_MEIO_PUNHO_RETORNO',
            'BD_MEIO_RETORNO_GUARDA', 'BD_MEIO_GUARDAS'],
        2: ['ND_MEIO_ASSIN_PREP', 'ND_MEIO_PREP_GIRO_BAIXO',
            'ND_MEIO_GIRO_BAIXO_ALTO', 'ND_MEIO_GIRO_ALTO_RETORNO',
            'ND_MEIO_RETORNO_GUARDA', 'ND_MEIO_GUARDA_ASSIN'],
        3: ['PC_MEIO_ASSIN_PREP', 'PC_MEIO_PREP_GOLPE',
            'PC_MEIO_GOLPE_ATIVO', 'PC_MEIO_ATIVO_RETORNO',
            'PC_MEIO_RETORNO_GUARDA', 'PC_MEIO_GUARDA_ASSIN'],
        4: ['ME_MEIO_ASSIN_PREP', 'ME_MEIO_PREP_PEGADA',
            'ME_MEIO_PEGADA_SOLTA', 'ME_MEIO_SOLTA_RETORNO',
            'ME_MEIO_RETORNO_GUARDA', 'ME_MEIO_GUARDA_ASSIN'],
        5: ['AD_MEIO_ASSIN_PREP', 'AD_MEIO_PREP_AVANCO',
            'AD_MEIO_AVANCO_CORTE', 'AD_MEIO_CORTE_RETORNO',
            'AD_MEIO_RETORNO_GUARDA', 'AD_MEIO_GUARDA_ASSIN'],
    }
    for nomes in assin_nomes.values():
        for i, nome in enumerate(nomes):
            mapa[f'FR_{nome}'] = f'FR_VAR_ASSIN{6 + i}'
    clips = list(re.finditer(
        r'static const ClipQuadro (CLIP_[A-Z0-9_]+_Q)\[\d+\]=\{(.*?)\};',
        src, re.S))
    antes = depois = trocas = 0
    for m in reversed(clips):
        corpo = m.group(2)
        quadros = list(re.finditer(r'CQ\((FR_[A-Z0-9_]+),', corpo))
        frames = [q.group(1) for q in quadros]
        antes += sum(1 for a, b in zip(frames, frames[1:]) if a == b)
        novos = list(frames)
        for i in range(1, len(novos)):
            if novos[i] == novos[i - 1] and frames[i] in mapa:
                cand = mapa[frames[i]]
                if cand != novos[i - 1] and \
                        (i + 1 >= len(novos) or cand != novos[i + 1]):
                    novos[i] = cand
                    trocas += 1
        depois += sum(1 for a, b in zip(novos, novos[1:]) if a == b)
        for q, novo in zip(reversed(quadros), reversed(novos)):
            if q.group(1) != novo:
                corpo = corpo[:q.start()] + f'CQ({novo},' + corpo[q.end():]
        src = src[:m.start(2)] + corpo + src[m.end(2):]
    print('repeats', antes, '->', depois, 'trocas', trocas)
    open(SRC, 'w', encoding='utf-8').write(src)
    for quem, char in enumerate(ARQ_POR_QUEM):
        linhas = []
        for slot in range(22, 44):
            if slot < 38:
                base_arq = f'{char}_f{GENERICO[slot - 22]:02d}.png'
            else:
                idx = ASSIN_IDX[slot - 38]
                base_arq = f'{char}_f{ASSIN_BASE_ARQ[quem] + idx:02d}.png'
            nome = f'{char}_var{slot:02d}.png'
            destino = f'{GFX}/{nome}'
            if not os.path.exists(destino):
                variante(f'{GFX}/{base_arq}',
                         seed=1300 + quem * 31 + slot,
                         fase=slot % 2).save(destino, optimize=True)
            linhas.append(nome)
        with open(f'{GFX}/var_{char}.t3s', 'a') as f:
            f.write('\n'.join(linhas) + '\n')
        print(char, '44 variantes')
    zpath = f'{DS}/gfx.zip'
    with zipfile.ZipFile(zpath) as z:
        antigos = [(n, z.read(n)) for n in z.namelist()
                   if '/var_' not in n and '_var' not in n]
    novos = []
    for char in CHARS:
        novos.append(f'gfx/var_{char}.t3s')
        novos += [f'gfx/{char}_var{s:02d}.png' for s in range(44)]
    with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
        for n, dados in antigos:
            z.writestr(n, dados)
        for n in novos:
            z.write(f'{DS}/{n}', n)
    print('gfx.zip', len(antigos) + len(novos))


if __name__ == '__main__':
    main()
