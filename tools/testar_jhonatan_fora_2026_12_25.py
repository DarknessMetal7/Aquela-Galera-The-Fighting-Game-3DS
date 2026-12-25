#!/usr/bin/env python3
"""0.216.0 JHONATAN FORA (2026-12-25): folha ativa 11 sem o
Jhonatan (quem 8) ate foto melhor -- grade/cards/intro, CPU/
Arcade/Sobrevivencia/roleta, copia do Sombra e PvP fora;
ID/ficha/atlas/bits de save preservados sem deslocar."""
import pathlib, re
R = pathlib.Path.home()/"workspace/jogo-luta-3ds/3ds"
s = (R/"source/main.c").read_text()
_v = re.search(r'#define VERSAO_JOGO "(\d+)\.(\d+)\.(\d+)"', s)
assert _v and tuple(map(int, _v.groups())) >= (0, 216, 0), _v  # 0.218.0 paridade video
assert "JHONATAN_FORA_2026_12_25" in s
assert "#define N_LUTADORES 12" in s and "#define N_SELECAO 12" in s
assert "#define N_ESTILOS 10" in s and "#define N_GRADE 11" in s
assert "#define IDX_JHONATAN 8" in s
estilos = [int(x) for x in re.search(
    r"ESTILOS\[N_ESTILOS\]=\{([\d,]+)\}", s).group(1).split(",")]
assert estilos == [0,1,2,3,4,5,7,9,10,11], estilos
ordem = [int(x) for x in re.search(
    r"ORDEM_SELECAO\[N_GRADE\]=\{\s*([\d,]+)\}", s).group(1).split(",")]
assert ordem == [0,1,2,3,4,5,7,9,10,11,6], ordem
# ficha/atlas/clips do 8 guardados (volta com foto melhor)
assert '"JHONATAN BEAT BOX"' in s and "jonathan_t3x" in s
assert "CLIP_JHONATAN_ANDAR_TICK" in s
# travas centrais
assert "q!=IDX_ASSOMBRADO&&q!=IDX_JHONATAN" in s          # ehEstilo
assert "return escolha==IDX_JHONATAN||" in s              # escolhaBloqueada
assert "escolha=sanearQuem(escolha)" in s                 # definirLutador
assert "#define PVP_PROTO 5" in s
# sorteios passam pelas listas ativas / trava central
for trecho in ("return ESTILOS[rand()%N_ESTILOS];",        # estiloAleatorio (Sombra)
               "l->quem=proximoEstilo(l->quem)",           # alterna Sombra
               "escolhaBloqueada(q)",                      # time CPU
               "escolhaBloqueada(selJogador)",             # roleta/confirmar
               "escolhaBloqueada(selCpu)"):                # X troca CPU
    assert trecho in s, trecho
# grade/cards/intro na folha ativa
assert s.count("for(int idx=0;idx<N_GRADE;idx++)") == 1   # selecao
assert "for(int i=0;i<N_GRADE;i++){" in s                 # cards
assert "for(int k=0;k<N_GRADE;k++){" in s                 # intro
assert '"%d/11 cards' in s and "/12 cards" not in s
assert "cardsSel=(cardsSel+1)%N_GRADE" in s
assert "timeJog[i]!=IDX_JHONATAN" in s                    # nao libera card
assert "i!=IDX_JHONATAN&&cardLiberado(i)" in s            # total 11
# sobrevivencia ciclo 11; desafios 55 (bits guardados)
assert "int pos=(ondaAtual-1)%11;" in s and "if(pos<9)" in s
assert '"55 sequências · %d feitas"' in s
assert "i/5!=IDX_JHONATAN" in s
# arcade 1v1 simulado com as constantes lidas da fonte
for sel in estilos + [6]:
    escada = [q for q in estilos if q != 0 and q != sel] + [0]
    assert 8 not in escada and escada[-1] == 0
    assert len(escada) == (10 if sel in (0, 6) else 9)
print("3DS %s: folha ativa 11 sem Jhonatan (grade/cards/intro/" % _v.group(0).split('"')[1] +
      "CPU/arcade/sobrevivencia/Sombra/PvP), ID 8 e save preservados")
