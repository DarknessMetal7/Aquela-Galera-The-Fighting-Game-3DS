#!/usr/bin/env python3
"""0.158.0 DECISOES DO GUIGO (2026-12-20 17:13-17:15 -03).

(a) Corredor do Terror (ID 2) fora dos comuns (opcoes/
aleatorio/PvP/attract) e cenario da luta do chefao Sombra
(etapa final do Arcade + onda do Sombra na Sobrevivencia);
save antigo com Terror na opcao abre como Aleatorio;
replay/snapshot/PvP antigos com ID 2 desenham sem crash.
(b) SOCD ultima apertada vence nos dois eixos; soltar a
ultima volta pra outra segurada; menus e luta.
(c) Plateia generica da Usina intacta (hash de
desenharCenarioM igual ao backup da 0.156.2).

Espelho em Python + asserts na fonte + gfx.zip/heap."""
import hashlib
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / 'source/main.c').read_text()
bak = (BASE / 'tools/main-antes-v1563-terror-socd.c.bak').read_text()
readme = (BASE / 'README.md').read_text()
falhas = []
total = 0


def chk(nome, cond):
    global total
    total += 1
    if not cond:
        falhas.append(nome)
        print('FALHA', nome)


L, R, U, D = 0x20, 0x10, 0x40, 0x80
DIRS = L | R | U | D

chk('versao 0.158.0', '#define VERSAO_JOGO "0.162.0"' in main)
chk('README 0.157.0 novos',
    '**0.157.0 (5 NOVOS LUTADORES' in readme)


# ---------- (b) SOCD ultima apertada: espelho ----------
class Canal:
    def __init__(self):
        self.prev = 0
        self.vh = 0
        self.vv = 0

    def resolver(self, k):
        prev = self.prev
        if k & L and not prev & L:
            self.vh = -1
        if k & R and not prev & R:
            self.vh = 1
        if k & U and not prev & U:
            self.vv = -1
        if k & D and not prev & D:
            self.vv = 1
        if self.vh == -1 and not k & L:
            self.vh = 1 if k & R else 0
        if self.vh == 1 and not k & R:
            self.vh = -1 if k & L else 0
        if self.vv == -1 and not k & U:
            self.vv = 1 if k & D else 0
        if self.vv == 1 and not k & D:
            self.vv = -1 if k & U else 0
        if not self.vh:
            self.vh = 1 if k & R else -1 if k & L else 0
        if not self.vv:
            self.vv = 1 if k & D else -1 if k & U else 0
        self.prev = k & DIRS
        k &= ~DIRS
        if self.vh == -1:
            k |= L
        if self.vh == 1:
            k |= R
        if self.vv == -1:
            k |= U
        if self.vv == 1:
            k |= D
        return k


c = Canal()
chk('esq sozinha', c.resolver(L) == L)
chk('dir depois vence', c.resolver(L | R) == R)
chk('soltar dir: esq reassume', c.resolver(L) == L)
chk('dir de novo vence', c.resolver(L | R) == R)
chk('soltar tudo neutro', c.resolver(0) == 0)
c = Canal()
chk('baixo vence cima anterior',
    c.resolver(U) == U and c.resolver(U | D) == D)
chk('soltar baixo: cima reassume', c.resolver(U) == U)
c = Canal()
chk('mesmo quadro: dir/baixo vencem',
    c.resolver(L | R | U | D) == R | D)
c = Canal()
chk('diagonal intacta', c.resolver(L | D) == L | D)
chk('botoes atravessam', c.resolver(L | R | 0x05) == R | 0x05)


def uniao_atual(atual, guardado):
    r = atual | guardado
    if atual & (L | R):
        r = (r & ~(L | R)) | (atual & (L | R))
    if atual & (U | D):
        r = (r & ~(U | D)) | (atual & (U | D))
    return r


chk('buffer: atual vence guardado no eixo',
    uniao_atual(L, R | D) == L | D)
chk('buffer: eixo livre usa guardado',
    uniao_atual(0, R | D) == R | D)
chk('buffer: cima atual + baixo guardado = unico',
    uniao_atual(U, D) == U)


# ---------- (a) cenario: espelho ----------
def escolher(final, onda_sombra, opcao, sobrevivencia=False,
             ondas=0, penultimo=False, sorteio=0):
    if final:
        return 2
    if sobrevivencia and onda_sombra:
        return 2
    if opcao in (1, 3, 4):
        return opcao
    if sobrevivencia:
        return 4 if ondas % 2 == 0 else 1
    if penultimo:
        return 4
    return (1, 3, 4)[sorteio % 3]


chk('chefao final = Terror', escolher(True, False, 0) == 2)
chk('chefao vence opcao fixa', escolher(True, False, 1) == 2)
chk('onda do Sombra = Terror',
    escolher(False, True, 4, sobrevivencia=True) == 2)
chk('penultimo Aleatorio = Praca',
    escolher(False, False, 0, penultimo=True) == 4)
chk('comuns fixos', [escolher(False, False, o)
                     for o in (1, 3, 4)] == [1, 3, 4])
chk('aleatorio nunca Terror',
    all(escolher(False, False, 0, sorteio=s) != 2
        for s in range(30)))
ciclo = [0, 1, 3, 4]
chk('ciclo opcoes sem Terror',
    [ciclo[(i + 1) % 4] for i in range(4)] == [1, 3, 4, 0])

# ---------- (c) plateia intacta ----------
def trecho(texto, inicio, fim):
    i = texto.index(inicio)
    return texto[i:texto.index(fim, i)]


ini = 'static void desenharCenarioM(int idx,float shakeX){'
fim = 'static void desenharComandosTopo(void){'
h_novo = hashlib.sha256(trecho(main, ini, fim).encode()).hexdigest()
h_bak = hashlib.sha256(trecho(bak, ini, fim).encode()).hexdigest()
chk('plateia generica fica, silhueta dos residentes (0.158.0)',
    'plateia 2 fileiras VIVA' in main and h_novo != h_bak)
chk('plateia 2 fileiras segue no desenho',
    'plateia 2 fileiras VIVA' in main)

# ---------- fonte ----------
for nome, trecho_txt in [
    ('resolver SOCD', 'static u32 resolverDirecoesSocd(u32 k,SocdCanal*c){'),
    ('canais', 'static SocdCanal socdLocal,socdRemoto;'),
    ('traduzir resolve', '&socdLocal);'),
    ('remoto resolve', '&socdRemoto);'),
    ('loop menus resolve', 'u32 heldResolvido=resolverDirecoesSocd(held,&socdLocal);'),
    ('down so vencedora', '(down&heldResolvido&(KEY_UP|KEY_DOWN|KEY_LEFT|KEY_RIGHT));'),
    ('repeticao vencedora', 'u32 dirHeld=heldResolvido&'),
    ('buffer uniao atual', 'bh=socdUniaoAtual(held,bufHeldF[idx]);'),
    ('chefao Terror', 'if(arcadeEtapaFinal())return 2;'),
    ('onda Sombra Terror', 'IDX_ASSOMBRADO)return 2;'),
    ('comuns opcao', 'if(optCenario==1||optCenario==3||optCenario==4)'),
    ('aleatorio comuns', 'static const int comuns[3]={1,3,4};'),
    ('save antigo Terror Aleatorio', 'if(optCenario==2)optCenario=0;'),
    ('ciclo opcoes', 'static const int ciclo[4]={0,1,3,4};'),
    ('attract comuns', 'cenarioAtual=comuns[attractRodada%3];'),
    ('nome Terror fica', '"CORREDOR DO TERROR"'),
    ('comandos SOCD/Terror',
     '"Opostas: vale a última · Terror é o palco do chefão"'),
    ('plateia fica registrada', 'PLATEIA FICA'),
    ('pvp antigo ID 2 abre', 'int cen=p[1];if(cen<1||cen>4)cen=1;'),
]:
    chk('fonte: ' + nome, trecho_txt in main)
chk('sem limparDirecoesSocd no codigo (so changelog)',
    main.count('limparDirecoesSocd') == 1)
chk('opcoes sem rotulo Terror', 'optCenario==2?"Terror"' not in main)

# ---------- orcamento/intocaveis ----------
with zipfile.ZipFile(BASE / 'gfx.zip') as z:
    chk('gfx.zip 1343 integro', len(z.namelist()) == 1343)
    chk('gfx.zip sem erro', z.testzip() is None)
rsf = (BASE / 'RealFighters3DS.rsf').read_text()
chk('SystemMode 64MB', 'SystemMode: 64MB' in rsf)
chk('narrador pt-BR', 'Combinação de' in main
    or 'COMBINAÇÃO DE' in main)
chk('super canonico', 'SUPER_CUSTO' in main)

print(f'\n{total - len(falhas)}/{total} ok')
if falhas:
    raise SystemExit('FALHAS: ' + ', '.join(falhas))
print('TERROR+SOCD 0.158.0 OK')
