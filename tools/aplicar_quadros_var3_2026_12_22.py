#!/usr/bin/env python3
"""Aquela Galera - The Fighting Game / 3DS 0.158.0 rodada 3
do atlas variante (2026-12-22, mesma leva local ainda nao
subida): fecha os 40 repeats restantes dos clips (Batuta 2,
Nuscas 13, Alex 8, Piu 2, Mushi 2, Darkness 2 + 11 genericos)
com variante de movimento secundario das 10 poses que nao
tinham variante (soco_ant/soco/soco2/chute2/block2/vitoria2/
soco_meio/esp_meio/levantar_meio/esp_ant) + garras_baixando
so do Darkness. Pra nao crescer heap/atlas, TODAS as
variantes (existentes e novas) sao redimensionadas a 80%:
area total por atlas fica MENOR que a de hoje (display escala
pela altura; textura 208->166px segue acima da altura desenhada
na tela de cima). Gate solo/selecao igual; turma/menu/ending/
time caem no equivalente. So o token do frame muda nos
subquadros repetidos: ticks/dx/dy/escala/hurt/hit/dano/save/
PvP/replay intactos. Intermediario derivado da direcao
aprovada, nao desenho a mao padrao do video. Sombra nao tem
atlas var proprio: nos golpes usa o estilo copiado (variante
do estilo); forma padrao nao tem repeat proprio.
Ordem de geracao/conferencia: Batuta, Nuscas, Alex, Piu,
Mushi, Darkness (genericos), Sombra conferido sem repeat."""
import os, re, sys, zipfile
sys.path.insert(0, os.path.expanduser('~/workspace/jogo-luta-3ds/tools'))
from editar_variante_movimento import variante
from PIL import Image

DS = os.path.expanduser('~/workspace/jogo-luta-3ds/3ds')
SRC, GFX = f'{DS}/source/main.c', f'{DS}/gfx'
# ordem da fila do Guigo (quem: batuta1 nuscas2 alex5 piu3 mushi4 darkness0)
ORDEM = [('batuta', 1), ('nuscas', 2), ('alex', 5),
         ('piu', 3), ('mushi', 4), ('darkness', 0)]
BASES = [14, 15, 37, 38, 41, 45, 48, 50, 55, 18]
NOMES = ['SOCO_ANT', 'SOCO', 'SOCO2', 'CHUTE2', 'BLOCK2',
         'VITORIA2', 'SOCO_MEIO', 'ESP_MEIO', 'LEVANTAR_MEIO',
         'ESP_ANT']
ESCALA = 0.80


def redimensionar(im):
    w = max(1, round(im.width * ESCALA))
    h = max(1, round(im.height * ESCALA))
    return im.resize((w, h), Image.LANCZOS)


def area(char):
    tot = 0
    for f in sorted(os.listdir(GFX)):
        if f.startswith(char + '_var') and f.endswith('.png'):
            with Image.open(f'{GFX}/{f}') as im:
                tot += im.width * im.height
    return tot


def skyline(char):
    """prateleiras de 1024 ordenando por altura (estimativa;
    tex3ds real so o CI confirma)"""
    dims = []
    for f in sorted(os.listdir(GFX)):
        if f.startswith(char + '_var') and f.endswith('.png'):
            with Image.open(f'{GFX}/{f}') as im:
                dims.append((im.width, im.height))
    dims.sort(key=lambda d: -d[1])
    altura = x = shelf_h = 0
    for w, h in dims:
        if x + w > 1024:
            altura += shelf_h
            x = shelf_h = 0
        x += w
        shelf_h = max(shelf_h, h)
    return altura + shelf_h, len(dims)


def main():
    src = open(SRC, encoding='utf-8').read()
    assert 'FR_VAR_SOCO_ANT' not in src, 'rodada 3 ja aplicada'
    areas_antes = {c: area(c) for c, _ in ORDEM}

    # enum 245-255
    ancora = 'FR_VAR_D_TOMBANDO_MEIO=244 };'
    assert src.count(ancora) == 1
    novo_enum = ',\n '.join(
        [f'FR_VAR_{n}={245 + i}' for i, n in enumerate(NOMES)] +
        ['FR_VAR_D_GARRAS_BAIXANDO=255'])
    src = src.replace(ancora,
                      'FR_VAR_D_TOMBANDO_MEIO=244,\n'
                      ' /* 2026-12-22 var rodada 3: fecha repeats */\n '
                      + novo_enum + ' };', 1)

    # tabela de equivalentes da rodada 3
    ancora = 'static const signed char VAR_EQ2[16]={'
    assert src.count(ancora) == 1
    src = src.replace(
        ancora,
        'static const signed char VAR_EQ3[10]={'
        + ','.join(str(x) for x in BASES) + '};\n' + ancora, 1)

    # imgLut: clamp + ramo k>=50 (slots 50-59 genericos;
    # indice no atlas: darkness direto, demais k-6 porque os
    # slots 44-49 sao so do Darkness; k=60 garras do Darkness)
    velho = """ if(frame<0)frame=0;if(frame>244)frame=244; /* 2026-12-22 var f216 */
 if(frame>=195){ /* variantes var_<lutador> */
  int k=frame-195;
  if(k>=44){ /* 2026-12-22 variantes dos frames D do Darkness */"""
    novo = """ if(frame<0)frame=0;if(frame>255)frame=255; /* 2026-12-22 var3 f255 */
 if(frame>=195){ /* variantes var_<lutador> */
  int k=frame-195;
  if(k>=60){ /* rodada 3: garras baixando, so Darkness */
   if(quem==0&&imgAtlasOk(varSheets[0],60,61))
    return C2D_SpriteSheetGetImage(varSheets[0],60);
   return imgLut(quem,181);}
  if(k>=50){ /* rodada 3: genericos que faltavam */
   int idx=quem==0?k:k-6;
   if(quem<6&&imgAtlasOk(varSheets[quem],idx,quem==0?61:54))
    return C2D_SpriteSheetGetImage(varSheets[quem],idx);
   return imgLut(quem,VAR_EQ3[k-50]);}
  if(k>=44){ /* 2026-12-22 variantes dos frames D do Darkness */"""
    assert src.count(velho) == 1
    src = src.replace(velho, novo, 1)

    # spriteT: teto de pose + fracao/deslocamento da rodada 3
    velho = 'if(quem<0||quem>=N_LUTADORES||pose<0||pose>244)return;'
    assert src.count(velho) == 1
    src = src.replace(velho,
                      'if(quem<0||quem>=N_LUTADORES||pose<0||pose>255)return;', 1)
    velho = """ if(!desenhandoContorno&&quem>=0&&quem<6&&pose>=195&&pose<=244){
  int k=pose-195,eq=-1; /* 2026-12-22 variante: mesma
   fracao/deslocamento do quadro-base, sem salto */
  if(k<16)eq=VAR_EQ[k]; else if(k>=22&&k<38)eq=VAR_EQ2[k-22];"""
    novo = """ if(!desenhandoContorno&&quem>=0&&quem<6&&pose>=195&&pose<=255){
  int k=pose-195,eq=-1; /* 2026-12-22 variante: mesma
   fracao/deslocamento do quadro-base, sem salto */
  if(k<16)eq=VAR_EQ[k]; else if(k>=22&&k<38)eq=VAR_EQ2[k-22];
  else if(k>=50&&k<60)eq=VAR_EQ3[k-50];"""
    assert src.count(velho) == 1
    src = src.replace(velho, novo, 1)

    # religar repeats restantes
    mapa = {f'FR_{n}': f'FR_VAR_{n}' for n in NOMES}
    mapa['FR_D_GARRAS_BAIXANDO'] = 'FR_VAR_D_GARRAS_BAIXANDO'
    clips = list(re.finditer(
        r'static const ClipQuadro (CLIP_[A-Z0-9_]+_Q)\[\d+\]=\{(.*?)\};',
        src, re.S))
    antes = depois = trocas = 0
    por_clip = {}
    for m in reversed(clips):
        corpo = m.group(2)
        quadros = list(re.finditer(r'CQ\((FR_[A-Z0-9_]+),', corpo))
        frames = [q.group(1) for q in quadros]
        rep = sum(1 for a, b in zip(frames, frames[1:]) if a == b)
        antes += rep
        novos = list(frames)
        for i in range(1, len(novos)):
            if novos[i] == novos[i - 1] and frames[i] in mapa:
                cand = mapa[frames[i]]
                if cand != novos[i - 1] and \
                        (i + 1 >= len(novos) or cand != novos[i + 1]):
                    novos[i] = cand
                    trocas += 1
        rep2 = sum(1 for a, b in zip(novos, novos[1:]) if a == b)
        depois += rep2
        if rep:
            por_clip[m.group(1)] = (rep, rep2)
        for q, novo_tok in zip(reversed(quadros), reversed(novos)):
            if q.group(1) != novo_tok:
                corpo = (corpo[:q.start()] + f'CQ({novo_tok},'
                         + corpo[q.end():])
        src = src[:m.start(2)] + corpo + src[m.end(2):]
    print('repeats', antes, '->', depois, 'trocas', trocas)
    for nome in sorted(por_clip):
        print(' ', nome, por_clip[nome])
    assert depois == 0
    open(SRC, 'w', encoding='utf-8').write(src)

    # imagens: existentes a 80% + novas variantes a 80%
    for char, quem in ORDEM:
        existentes = sorted(f for f in os.listdir(GFX)
                            if f.startswith(char + '_var')
                            and f.endswith('.png'))
        for f in existentes:
            caminho = f'{GFX}/{f}'
            with Image.open(caminho) as im:
                redimensionar(im.convert('RGBA')).save(
                    caminho, optimize=True)
        inicio = 50 if char == 'darkness' else 44
        linhas = []
        for i, base in enumerate(BASES):
            nome = f'{char}_var{inicio + i:02d}.png'
            destino = f'{GFX}/{nome}'
            assert not os.path.exists(destino), destino
            im = variante(f'{GFX}/{char}_f{base:02d}.png',
                          seed=1500 + quem * 31 + i, fase=i % 2)
            redimensionar(im).save(destino, optimize=True)
            linhas.append(nome)
        if char == 'darkness':
            nome = 'darkness_var60.png'
            destino = f'{GFX}/{nome}'
            assert not os.path.exists(destino), destino
            im = variante(f'{GFX}/darkness_f181.png',
                          seed=1500 + 10, fase=0)
            redimensionar(im).save(destino, optimize=True)
            linhas.append(nome)
        with open(f'{GFX}/var_{char}.t3s', 'a') as f:
            f.write('\n'.join(linhas) + '\n')
        alt, n = skyline(char)
        print(char, 'variantes', n, 'area', areas_antes[char],
              '->', area(char), 'skyline<=', alt)

    # gfx.zip: troca as entradas var pelas atuais
    zpath = f'{DS}/gfx.zip'
    with zipfile.ZipFile(zpath) as z:
        antigos = [(n, z.read(n)) for n in z.namelist()
                   if '/var_' not in n and '_var' not in n]
    novos = []
    for char, _ in ORDEM:
        novos.append(f'gfx/var_{char}.t3s')
        novos += [f'gfx/{f}' for f in sorted(os.listdir(GFX))
                  if f.startswith(char + '_var')
                  and f.endswith('.png')]
    with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
        for n, dados in antigos:
            z.writestr(n, dados)
        for n in novos:
            z.write(f'{DS}/{n}', n)
    print('gfx.zip', len(antigos) + len(novos),
          'entradas var', len(novos))


if __name__ == '__main__':
    main()
