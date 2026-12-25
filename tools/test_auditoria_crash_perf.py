#!/usr/bin/env python3
"""Teste focado 0.69.0 AUDITORIA CRASH/PERFORMANCE OLD
3DS II: (1) indice de atlas sempre dentro do limite --
simula imgLut pros 6 lutadores x frames 0-59 x 4
combinacoes de atlas carregado/faltando, com as
contagens REAIS dos .t3s e as tabelas lidas da fonte
(o bug: Alex f51 sem sheet2 pedia sheets[5]/30 num
atlas de 30 imagens); (2) fmtAnexar recusa antes de
estourar (espelho da logica + piores casos dos saves);
(3) textoContornoM com 1 parse; (4) senoT por tabela
com erro medido; (5) gfx.zip 1343/SystemMode/RGBA5551.
Nao substitui build verde nem teste no 3DS real."""
import math
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
readme = (BASE / "README.md").read_text()
rsf = (BASE / "RealFighters3DS.rsf").read_text()

LUT = ["darkness", "batuta", "nuscas", "piu", "mushi", "alex"]


def conta_t3s(nome):
    linhas = (BASE / "gfx" / nome).read_text().splitlines()
    return sum(1 for l in linhas if l.strip().endswith(".png"))


def tabela_ints(padrao):
    bruto = re.search(padrao, main, re.S).group(1)
    return [int(x) for x in re.findall(r"-?\d+", bruto)]


# --- (1) contagens da fonte = contagens reais dos .t3s
n1 = tabela_ints(r"ATLAS_N1\[6\]=\{([^}]*)\}")
n2 = tabela_ints(r"ATLAS_N2\[6\]=\{([^}]*)\}")
assert n1 == [conta_t3s(f"{q}.t3s") for q in LUT], n1
assert n2 == [conta_t3s(f"{q}2.t3s") for q in LUT], n2
assert conta_t3s("fundos.t3s") == 1
assert conta_t3s("cenarios.t3s") == 3
assert conta_t3s("retratos.t3s") == 11
assert "#define ATLAS_FUNDOS_N 1" in main
assert "#define ATLAS_CENARIOS_N 3" in main
assert "#define ATLAS_RETRATOS_N 12" in main
# sheet1 do Alex: 34 na 0.151.0 (30 base + f165
# pouso-meio + 3 transicoes do Sombra na folga)
assert n1[5] == 34 and 30 < n1[5]
print(f"atlas N1={n1} N2={n2} (iguais aos .t3s)")

eq1 = tabela_ints(r"FRAME_EQ_SHEET1\[21\]=\{([^}]*)\}")
eq2 = tabela_ints(r"FRAME_EQ_SHEET2\[30\]=\{([^}]*)\}")
reacao_sheet = tabela_ints(r"REACAO_SHEET\[6\]\[4\]=\{(.*?)\};")
reacao_idx = tabela_ints(r"REACAO_IDX\[6\]\[4\]=\{(.*?)\};")
meio_sheet = tabela_ints(r"MEIO58_SHEET\[6\]\[3\]=\{(.*?)\};")
meio_idx = tabela_ints(r"MEIO58_IDX\[6\]\[3\]=\{(.*?)\};")
tonto_sheet = tabela_ints(r"TONTO59_SHEET\[6\]=\{([^}]*)\}")
tonto_idx = tabela_ints(r"TONTO59_IDX\[6\]=\{([^}]*)\}")
pulo51_sheet = tabela_ints(r"PULO51_SHEET\[6\]=\{([^}]*)\}")
pulo51_idx = tabela_ints(r"PULO51_IDX\[6\]=\{([^}]*)\}")
# 0.148.0 atlas divididos: N4/corte lidos da fonte e
# conferidos com os .t3s novos
n4 = tabela_ints(r"ATLAS_N4\[6\]=\{([^}]*)\}")
corte1 = tabela_ints(r"ATLAS_CORTE1\[6\]=\{([^}]*)\}")
assert n4 == [conta_t3s(f"{q}4.t3s") if q in
              ("darkness", "nuscas", "piu", "mushi") else 0
              for q in LUT], n4
assert conta_t3s("darkness5.t3s") == 17  # 0.151.0
assert "#define ATLAS_DARK5_N 17" in main
# 0.150.0 split piu2/nuscas2/alex2 + atlas sombra
n5 = tabela_ints(r"ATLAS_N5\[6\]=\{([^}]*)\}")
corte2 = tabela_ints(r"ATLAS_CORTE2\[6\]=\{([^}]*)\}")
assert n5 == [conta_t3s(f"{q}5.t3s") if q in
              ("nuscas", "piu", "alex") else 0
              for q in LUT], n5
assert conta_t3s("sombra.t3s") == 29  # 0.151.0
assert "#define ATLAS_SOMBRA_N 29" in main
n3 = tabela_ints(r"ATLAS_N3\[6\]=\{([^}]*)\}")
assert n3 == [conta_t3s(f"{q}3.t3s") for q in LUT], n3
CONTAGEM = {1: n1, 2: n2, 3: n3, 4: n4, 5: n5}


def img_lut(quem, frame, tem):
    """Espelho fiel do imgLut 0.148.0 (atlas divididos).
    tem = conjunto de codigos carregados (1/2/3/4/5).
    Devolve (codigo, indice) ou None (nao desenha)."""
    def ok(cod, idx):
        teto = 15 if cod == 5 and quem == 0 \
            else CONTAGEM[cod][quem]
        return (cod, idx) if cod in tem and 0 <= idx < teto \
            else None

    def folha1(fr):
        if fr >= corte1[quem]:
            return ok(4, fr - corte1[quem])
        return ok(1, fr)

    def folha2(pos):
        if quem == 0 and pos >= 15:
            return ok(5, pos - 15)
        if pos >= corte2[quem]:
            return ok(5, pos - corte2[quem])
        return ok(2, pos)

    if frame == 59:
        cod = tonto_sheet[quem]
        return (ok(cod, tonto_idx[quem])
                or (folha2(10) if cod in (1, 4)
                    else folha1(20)))
    if frame >= 56:
        k = frame - 56
        cod = meio_sheet[quem * 3 + k]
        return (ok(cod, meio_idx[quem * 3 + k])
                or (folha2((12, 14, 15)[k]) if cod in (1, 4)
                    else folha1((23, 27, 28)[k])))
    if frame >= 52:
        k = frame - 52
        cod = reacao_sheet[quem * 4 + k]
        return (ok(cod, reacao_idx[quem * 4 + k])
                or (folha2((40, 41, 43, 42)[k] - 30)
                    if cod in (1, 4)
                    else folha1((20, 22, 24, 23)[k])))
    if frame == 51:
        return (ok(pulo51_sheet[quem], pulo51_idx[quem])
                or (folha1(12) if quem in (0, 5)
                    else folha2(6)))
    if frame >= 30:
        return folha2(frame - 30) or folha1(eq1[frame - 30])
    return folha1(frame) or folha2(eq2[frame] - 30)


casos = 0
for quem in range(6):
    for frame in range(60):
        for tem in ({1, 2, 3, 4, 5}, {1, 2, 4, 5}, {1, 2},
                    {4, 5}, {1}, {2}, {3}, {4}, {5}, set()):
            r = img_lut(quem, frame, tem)
            casos += 1
            if not tem:
                assert r is None, (quem, frame, r)
            elif r is not None:
                cod, idx = r
                teto = 15 if cod == 5 and quem == 0 \
                    else CONTAGEM[cod][quem]
                assert cod in tem and 0 <= idx < teto, \
                    (quem, frame, r, teto)
            # com TODOS os atlas, sempre desenha o frame
            if tem == {1, 2, 4, 5}:
                assert r is not None, (quem, frame)
print(f"imgLut simulado: {casos} casos, indice sempre "
      "dentro do atlas (ou vazio sem atlas nenhum)")
# casos nomeados do bug e dos equivalentes
assert img_lut(5, 51, {1}) == (1, 12)    # Alex sem sheet2
assert img_lut(5, 51, {1, 5}) == (5, 16)  # Alex alex5
assert img_lut(0, 51, {1, 2, 4, 5}) == (5, 10)  # f51 darkness5
assert img_lut(0, 51, {1}) == (1, 12)    # Darkness sem sheet2/5
assert img_lut(4, 51, {2}) == (2, 6)     # Mushi sem sheet1/4
assert img_lut(0, 16, {1, 2, 4, 5}) == (4, 0)   # f16 darkness4
assert img_lut(0, 45, {1, 2, 4, 5}) == (5, 0)   # f45 darkness5
for trecho in ("static int imgAtlasOk(C2D_SpriteSheet sheet",
               "imgAtlasOk(cenarios,idx-1,ATLAS_CENARIOS_N)",
               "imgAtlasOk(retratos,retratoIdx(quem),ATLAS_RETRATOS_N)",
               "imgAtlasOk(sheets[quem],idx,ATLAS_NOVO_N)",
               "garantirLutadores"):
    assert trecho in main, trecho
print("guardas de atlas em imgLut/fundo/retrato/cenario/"
      "tela de baixo/carga ok")

# --- (2) fmtAnexar: espelho + piores casos dos saves
def fmt_anexar(tam, n, texto):
    if n < 0 or n >= tam:
        return -1
    if len(texto) >= tam - n:
        return -1
    return n + len(texto)


assert fmt_anexar(10, 0, "12345678") == 8
assert fmt_anexar(10, 8, "x") == 9        # cabe com o \0
assert fmt_anexar(10, 9, "x") == -1       # nao cabe: recusa
assert fmt_anexar(10, -1, "x") == -1      # ja estourou: recusa
assert fmt_anexar(10, 10, "x") == -1
# pior caso RFBG1: 3 espacos cheios de 600 quadros
pior_boneco = len("RFBG1\n") + 3 * (
    len("ESPACO 0 600 ") + 600 * 2 + 1) + len("CHK 00000000\n")
assert pior_boneco < 4096, pior_boneco
# pior caso RFPT3: placar cheio de 7 digitos
pior_pontos = (len("RFPT3\n") + 10 * len("6 9999999\n")
               + len("OPT 99 2 1 1 3 1\n")
               + len("CTL 5 4 3 2 1 0 3\n")
               + len("CHK 00000000\n"))
assert pior_pontos < 640, pior_pontos
assert len("RFDS1\nFEITOS fffffffff\nCHK 00000000\n") < 128
# historico do treino: 8 entradas cheias
assert len("Comandos:") + 8 * len(" 9ABXY") < 96
for proibido in ("n+=snprintf(buf+n,sizeof", "hn+=snprintf(hist+hn,sizeof"):
    assert proibido not in main, proibido
assert main.count("fmtAnexar(") >= 14
print(f"fmtAnexar ok (pior RFBG1 {pior_boneco}B<4096, "
      f"RFPT3 {pior_pontos}B<640, sem snprintf encadeado)")

# --- (3) textoContornoM: 1 parse, mesmos 10 desenhos
ini = main.index("static void textoContornoM")
fim = main.index("/* 0.12.0 FUNDO DOS MENUS")
trecho = main[ini:fim]
assert trecho.count("C2D_TextParse") == 1, trecho
assert trecho.count("C2D_DrawText") == 2  # sombra+cor no laco
assert "{-2,0},{2,0},{0,-2},{0,2},{0,0}" in trecho
print("textoContornoM: 5 parses -> 1 parse, 10 desenhos iguais")

# --- (4) senoT por tabela: erro medido no espelho
tab = [math.sin(i / 1024 * 2 * math.pi) for i in range(1024)]


def seno_t(x):
    t = x * 162.97466
    tf = math.floor(t)
    frac = t - tf
    i = int(tf) % 1024
    j = (i + 1) & 1023
    return tab[i] + (tab[j] - tab[i]) * frac


erro = 0.0
for k in range(-20000, 20001):
    x = k * 0.01
    erro = max(erro, abs(seno_t(x) - math.sin(x)),
               abs(seno_t(x + math.pi / 2) - math.cos(x)))
assert erro < 1e-4, erro
assert main.count("sinf(") == 1  # so a montagem da tabela
assert main.count("cosf(") == 0
assert main.count("senoT(") + main.count("cossenoT(") >= 100
print(f"senoT/cossenoT: erro max {erro:.2e} em [-200,200] rad, "
      "sinf so na montagem da tabela")

# --- (5) orcamento/intocaveis
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    assert len(z.namelist()) == 1343
    assert z.testzip() is None
for q in LUT:
    for suf in ("", "2"):
        cab = (BASE / "gfx" / f"{q}{suf}.t3s") \
            .read_text().splitlines()[0]
        assert "rgba5551" in cab, (q, suf, cab)
assert "SystemMode: 64MB" in rsf
assert '#define VERSAO_JOGO "0.162.0"' in main
assert "0.69.0 (AUDITORIA CRASH/PERFORMANCE OLD 3DS II" in readme
assert "275–277" in readme
for nome in ("275-alex-f51-sem-sheet2.png",
             "276-texto-contorno-1-parse.png",
             "277-auditoria-crash-perf-painel.png"):
    assert (BASE / "renders" / nome).exists(), nome
assert "skinSombraLocal" not in main
print("gfx.zip 1343 integro, RGBA5551, SystemMode 64MB, "
      "renders 275-277")
print("test_auditoria_crash_perf: OK")
