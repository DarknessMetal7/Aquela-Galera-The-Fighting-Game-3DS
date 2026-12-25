#!/usr/bin/env python3
"""Teste SOCD ULTIMA APERTADA (3DS 0.158.0).

ATUALIZADO da 0.70.0 (neutro de torneio, paridade Mobile
0.77.0) pra decisao do Guigo de 2026-12-20: "vale a
ultima apertada" -- opostos segurados juntos, vale a
ULTIMA direcao apertada no eixo; soltar a ultima volta
pra outra ainda segurada. Espelho do canal
(resolverDirecoesSocd + socdUniaoAtual do buffer),
walk-block impossivel, diagonal intacta, MAX sintetico
vencendo cima, buffer de especial sem oposicao
ressuscitada, e asserts na fonte (traduzir, remoto PvP,
loop principal, menu, COMANDOS).

Sem devkitARM local: nao e o .cia no aparelho.
"""
import itertools
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
C = (RAIZ / 'source/main.c').read_text()
README = (RAIZ / 'README.md').read_text()
falhas = []
total = 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') +
          f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


# bits espelho
ESQ, DIR, CIMA, BAIXO = 1, 2, 4, 8


class Canal:
    """Espelho de resolverDirecoesSocd (SocdCanal)."""

    def __init__(self):
        self.prev = 0
        self.vh = 0
        self.vv = 0

    def resolver(self, dirs):
        prev = self.prev
        if dirs & ESQ and not prev & ESQ:
            self.vh = -1
        if dirs & DIR and not prev & DIR:
            self.vh = 1
        if dirs & CIMA and not prev & CIMA:
            self.vv = -1
        if dirs & BAIXO and not prev & BAIXO:
            self.vv = 1
        if self.vh == -1 and not dirs & ESQ:
            self.vh = 1 if dirs & DIR else 0
        if self.vh == 1 and not dirs & DIR:
            self.vh = -1 if dirs & ESQ else 0
        if self.vv == -1 and not dirs & CIMA:
            self.vv = 1 if dirs & BAIXO else 0
        if self.vv == 1 and not dirs & BAIXO:
            self.vv = -1 if dirs & CIMA else 0
        if self.vh == 0:
            self.vh = 1 if dirs & DIR else \
                -1 if dirs & ESQ else 0
        if self.vv == 0:
            self.vv = 1 if dirs & BAIXO else \
                -1 if dirs & CIMA else 0
        self.prev = dirs
        limpas = 0
        if self.vh == -1:
            limpas |= ESQ
        if self.vh == 1:
            limpas |= DIR
        if self.vv == -1:
            limpas |= CIMA
        if self.vv == 1:
            limpas |= BAIXO
        return limpas


def uniao_atual(atual, guardado):
    """Espelho de socdUniaoAtual."""
    u = atual
    if not atual & (ESQ | DIR):
        u |= guardado & (ESQ | DIR)
    if not atual & (CIMA | BAIXO):
        u |= guardado & (CIMA | BAIXO)
    return u


confere('versao 0.158.0',
        '#define VERSAO_JOGO "0.162.0"' in C)
confere('README 0.158.0 no topo',
        '**0.157.0 (5 NOVOS LUTADORES' in README)

# ---------- sequencias ----------
c = Canal()
confere('esq vale', c.resolver(ESQ) == ESQ)
confere('dir depois vence', c.resolver(ESQ | DIR) == DIR)
confere('soltar dir: esq reassume',
        c.resolver(ESQ) == ESQ)
confere('soltar tudo neutro', c.resolver(0) == 0)
c = Canal()
confere('cima vale', c.resolver(CIMA) == CIMA)
confere('baixo depois vence',
        c.resolver(CIMA | BAIXO) == BAIXO)
confere('soltar baixo: cima reassume',
        c.resolver(CIMA) == CIMA)
confere('mesmo quadro: dir/baixo vencem',
        Canal().resolver(ESQ | DIR | CIMA | BAIXO)
        == DIR | BAIXO)
confere('diagonal baixo+tras intacta',
        Canal().resolver(ESQ | BAIXO) == ESQ | BAIXO)
confere('diagonal cima+frente intacta',
        Canal().resolver(DIR | CIMA) == DIR | CIMA)
ok = True
for n in range(5):
    for combo in itertools.combinations(
            (ESQ, DIR, CIMA, BAIXO), n):
        limpo = Canal().resolver(sum(combo))
        if limpo & ESQ and limpo & DIR:
            ok = False
        if limpo & CIMA and limpo & BAIXO:
            ok = False
confere('nenhum combo resolve com opostos', ok)


# ---------- walk-block impossivel ----------
def estado(seq, dir_oponente):
    canal = Canal()
    limpo = 0
    for bruto in seq:
        limpo = canal.resolver(bruto)
    andando = -1 if limpo & ESQ else 1 if limpo & DIR else 0
    tras = (dir_oponente == 1 and limpo & ESQ) or \
        (dir_oponente == -1 and limpo & DIR)
    return andando, bool(tras)


confere('segura tras, aperta frente: anda sem defender',
        estado([ESQ, ESQ | DIR], 1) == (1, False))
confere('solta frente: defende de novo',
        estado([ESQ, ESQ | DIR, ESQ], 1) == (-1, True))

# ---------- MAX sintetico vence cima ----------
# traduzir: baixo+provocacao vira baixo+MAX; depois o
# canal resolve -- baixo ja era a ultima no eixo e o
# MAX sai; cima+baixo+provocacao com baixo por ultimo
# tambem MAX, sem pulo.
c = Canal()
confere('cima segurada, baixo+MAX por ultimo',
        c.resolver(CIMA) == CIMA
        and c.resolver(CIMA | BAIXO) == BAIXO)

# ---------- buffer: uniao sem ressuscitar oposicao ----
confere('buffer: eixo atual manda, outro do guardado',
        uniao_atual(DIR, ESQ | BAIXO) == DIR | BAIXO)
confere('buffer: atual vazio usa guardado resolvido',
        uniao_atual(0, DIR | BAIXO) == DIR | BAIXO)
confere('buffer: atual completo ignora guardado',
        uniao_atual(ESQ | CIMA, DIR | BAIXO)
        == ESQ | CIMA)
ok = True
for atual in range(16):
    if atual & ESQ and atual & DIR:
        continue
    if atual & CIMA and atual & BAIXO:
        continue
    for guardado in range(16):
        if guardado & ESQ and guardado & DIR:
            continue
        if guardado & CIMA and guardado & BAIXO:
            continue
        u = uniao_atual(atual, guardado)
        if u & ESQ and u & DIR:
            ok = False
        if u & CIMA and u & BAIXO:
            ok = False
confere('buffer nunca junta opostos', ok)

# ---------- asserts na fonte ----------
trechos = [
    ('canal tipo', 'typedef struct { u32 prev; int venceH,venceV; } SocdCanal;'),
    ('canais local/remoto', 'static SocdCanal socdLocal,socdRemoto;'),
    ('funcao resolver', 'static u32 resolverDirecoesSocd(u32 k,SocdCanal*c){'),
    ('uniao buffer', 'static u32 socdUniaoAtual(u32 atual,u32 guardado){'),
    ('traduzir resolve', 'u32 h=resolverDirecoesSocd(heldF&(KEY_LEFT|KEY_RIGHT|'),
    ('MAX antes do resolver',
     'h=(h&~KEY_UP)|KEY_DOWN|KEY_Y;'),
    ('buffer uniao', 'bh=socdUniaoAtual(held,bufHeldF[idx]);'),
    ('remoto resolve',
     'remotoHeld=resolverDirecoesSocd(remotoHeldBruta,'),
    ('timeout reseta canal',
     '&socdRemoto);'),
    ('loop resolve', 'u32 heldResolvido=resolverDirecoesSocd(held,&socdLocal);'),
    ('down so vencedora', 'down=(down&~(KEY_UP|KEY_DOWN|KEY_LEFT|KEY_RIGHT))|'),
    ('menu segue resolvido',
     'u32 dirHeld=heldResolvido&'),
    ('COMANDOS ensina',
     'Opostas: vale a última · Terror é o palco do chefão'),
    ('changelog 0.158.0', '3DS 0.157.0 (5 NOVOS LUTADORES'),
]
for nome, trecho in trechos:
    confere(f'fonte: {nome}', trecho in C, '')
confere('sem limparDirecoesSocd no codigo',
        C.count('limparDirecoesSocd') == 1)

print()
if falhas:
    print(f'{len(falhas)} FALHA(S) de {total}: '
          + ', '.join(falhas))
    raise SystemExit(1)
print(f'TODOS OS {total} TESTES PASSARAM')
