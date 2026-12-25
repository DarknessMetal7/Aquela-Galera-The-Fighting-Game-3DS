#!/usr/bin/env python3
# Teste host 0.185.0 remodelacao 3DS (sem subir/aparelho).
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
main = (ROOT/'source/main.c').read_text(encoding='utf-8')
audio = (ROOT/'source/audio.c').read_text(encoding='utf-8')
bak = (ROOT/'tools/main-antes-0.185.0-remodelacao-2026-12-23.c').read_text(encoding='utf-8')
falhas = []
def ok(cond, nome):
    print(('OK  ' if cond else 'FALHA ') + nome)
    if not cond: falhas.append(nome)

ok('#define VERSAO_JOGO "0.185.0"' in main, 'versao 0.185.0')
ok('gfxSet3D(false)' in main, '3D desligado explicito (Old 3DS)')
# saida limpa: var/meio liberados, log depois da limpeza
ok('C2D_SpriteSheetFree(varSheets[i])' in main, 'varSheets liberados na saida')
ok('C2D_SpriteSheetFree(meioSheets[i])' in main, 'meioSheets liberados na saida')
ok(main.rfind('logJogoEncerrar(sair') > main.rfind('meioSheets[i]=NULL'),
   'log fecha depois da limpeza')
ok('for(int q=0;q<12;q++)' in audio, 'audio libera motivos dos 12')
for s in ('narradorComboSom','narradorCombo3Som','narradorCombo7Som'):
    ok(f'linearFree({s}.buf)' in audio, f'audio libera {s}')
# tela de baixo centralizada
ok('float rx=touchLuta?8:104,ry=touchLuta?6:26;' in main,
   'retrato baixo centrado (104+112/2=160)')
ok('textoCentro(160,146' in main and 'textoCentro(160,174' in main,
   'nome/estilo centrados na tela de baixo')
# altura direcional
ok(main.count('o->atkAltura?o->atkAltura:') == 1, 'boneco le altura declarada')
ok('l->atkAltura?l->atkAltura:' in main, 'contato le altura declarada')
ok('{14,52,58,124}' in main, 'garra etapa 3 alcance do soco')
# narrador sintetizado honesto
ok(audio.count('static void chamadaNarrador') == 1, 'narrador silabas uma vez')
for m in (3,5,7):
    ok(f'chamadaNarrador(&r,{m})' in audio, f'narrador marco {m}')
ok('NAO e voz gravada' in audio, 'narrador honesto sem voz')
# clips intactos: 275 clips, 6174 slots, 0 repeticao consecutiva
def clips(s):
    return {n: re.findall(r'CQ\((FR_\w+)', b)
            for n, _, b in re.findall(r'ClipQuadro (CLIP_\w+)\[(\d+)\]=\{(.*?)\};', s, re.S)}
c, cb = clips(main), clips(bak)
ok(len(c) == 275 and sum(map(len, c.values())) == 6174, '275 clips / 6174 slots')
ok(c == cb, 'tokens de clip identicos ao backup (sem sprite novo)')
ok(all(t[i] != t[i+1] for t in c.values() for i in range(len(t)-1)),
   'zero repeticao consecutiva de token')
# Sombra sem texto do copiado; Jhonatan provisorio sem rosto inventado
ok('VISUAL PROVISÓRIO' in main or 'VISUAL PROVIS' in main, 'selo provisorio presente')
ok('"Provisório"' in main, 'Jhonatan provisorio declarado')
print('FALHAS:', len(falhas))
sys.exit(1 if falhas else 0)
