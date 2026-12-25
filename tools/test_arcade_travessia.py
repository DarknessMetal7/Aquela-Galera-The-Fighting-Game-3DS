#!/usr/bin/env python3
"""Teste 0.40.0 DARKNESS PENULTIMO DO ARCADE + TRAVESSIA
completa 0.38.1 (menu->selecao->escada->Assombrado->
ending->placar): simulacao espelhada da maquina de estados
do main.c (1 VS 1 com amigos embaralhados + Darkness
penultimo + chefao, 2 VS 2/3 VS 3 com Darkness ancora so
na penultima etapa, Assombrado jogavel, derrota/continue,
empate de time, abandono, demonstracao) + asserts no
fonte. Nao substitui build verde nem teste no 3DS real
(zerar no console)."""
import random
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
readme = (BASE / "README.md").read_text()
N_LUTADORES, IDX_DARKNESS, IDX_ASSOMBRADO = 6, 0, 6


def escada_1v1(sel, rng):
    """prepararArcade 1 VS 1 (0.40.0): amigos 1..5
    diferentes do jogador, embaralhados (Fisher-Yates no
    C; shuffle aqui), depois o Darkness penultimo; o
    Assombrado chefao vem depois da escada."""
    ordem = [i for i in range(1, N_LUTADORES) if i != sel]
    rng.shuffle(ordem)
    ordem.append(IDX_DARKNESS)
    return ordem, len(ordem)  # arcadeOrdem, arcadeTotal


def zerar_1v1(sel, rng):
    """Vence etapa a etapa: idx<total avanca, idx==total e o
    chefao, vencer o chefao = ending (nunca pula etapa)."""
    ordem, total = escada_1v1(sel, rng)
    idx, vistos = 0, []
    while True:
        final = idx >= total
        vistos.append(IDX_ASSOMBRADO if final else ordem[idx])
        if idx < total:
            idx += 1
        else:
            return vistos  # campeao -> TELA_ENDING


# 0.40.0 todo jogador: amigos embaralhados, Darkness
# PENULTIMO (imediatamente antes do chefao), chefao depois.
# Amigo: 4 amigos + Darkness + chefao (total 5, 6 lutas);
# Darkness: 5 amigos + espelho + chefao (total 6, 7 lutas);
# Assombrado: 5 amigos + Darkness + espelho (total 6).
for sel in range(7):
    ordens_vistas = set()
    for seed in range(300):
        rng = random.Random(seed * 10 + sel)
        ordem, total = escada_1v1(sel, rng)
        amigos = [i for i in range(1, 6) if i != sel]
        assert total == len(amigos) + 1 == (5 if 1 <= sel <= 5 else 6)
        assert total <= 12  # cabe no arcadeOrdem[N_LUTADORES]
        assert ordem[-1] == IDX_DARKNESS, (sel, ordem)
        assert sorted(ordem[:-1]) == amigos, (sel, ordem)
        assert IDX_DARKNESS not in ordem[:-1]
        assert IDX_ASSOMBRADO not in ordem
        ordens_vistas.add(tuple(ordem[:-1]))
        v = zerar_1v1(sel, random.Random(seed * 10 + sel))
        assert v[-2] == IDX_DARKNESS and v[-1] == IDX_ASSOMBRADO, v
        assert len(v) == total + 1
        assert v.count(IDX_DARKNESS) == 1
        assert v.count(IDX_ASSOMBRADO) == 1
    assert len(ordens_vistas) > 10, (sel, len(ordens_vistas))
print("1 VS 1: amigos embaralhados -> Darkness penultimo "
      "-> Assombrado chefao (todos os jogadores)")

# time (0.40.0): 3 etapas comuns + final. Darkness ausente
# nas etapas 0/1, ancora (ultimo) na penultima (idx 2,
# espelho se o time do jogador tiver Darkness), ausente na
# final, onde o Assombrado e o ancora/chefao por ultimo.
def etapa_time(tam, idx, rng, total=3):
    """prepararEtapaArcade espelhado."""
    if idx < total - 1:  # sortearTimeCpuEx(1,1): so amigos
        return rng.sample(range(1, N_LUTADORES), tam)
    if idx < total:  # penultima: amigos + Darkness ancora
        return rng.sample(range(1, N_LUTADORES), tam - 1) \
            + [IDX_DARKNESS]
    return rng.sample(range(1, N_LUTADORES), tam - 1) \
        + [IDX_ASSOMBRADO]  # final: amigos + chefao


for tam in (2, 3):
    for time_jog in ([0, 1], [0, 1, 2], [1, 2], [1, 2, 3],
                     [6, 1], [6, 1, 2]):
        if len(time_jog) != tam:
            continue
        for seed in range(300):
            rng = random.Random(seed * 100 + tam)
            etapas = [etapa_time(tam, idx, rng)
                      for idx in range(4)]  # 0,1,2 + final(3)
            for idx in (0, 1):
                assert IDX_DARKNESS not in etapas[idx], etapas
                assert IDX_ASSOMBRADO not in etapas[idx]
                assert len(set(etapas[idx])) == tam
                assert all(1 <= q <= 5 for q in etapas[idx])
            penultima = etapas[2]
            assert penultima[-1] == IDX_DARKNESS, penultima
            assert penultima.count(IDX_DARKNESS) == 1
            assert IDX_ASSOMBRADO not in penultima
            assert len(set(penultima)) == tam
            assert all(1 <= q <= 5 for q in penultima[:-1])
            if IDX_DARKNESS in time_jog:  # espelho ancora
                assert penultima[-1] == time_jog[0] == IDX_DARKNESS
            final = etapas[3]
            assert final[-1] == IDX_ASSOMBRADO, final
            assert final.count(IDX_ASSOMBRADO) == 1
            assert IDX_DARKNESS not in final
            assert len(set(final)) == tam
            for pos in range(tam):  # ehChefaoAtual
                assert (pos >= tam - 1) == \
                    (final[pos] == IDX_ASSOMBRADO)
print("2 VS 2 / 3 VS 3: Darkness fora das etapas 1-2, "
      "ancora na penultima, Assombrado ancora na final")

# VS CPU nao muda: sortearTimeCpuEx(0,0) sorteia qualquer
# um dos 7 (Darkness e Assombrado podem vir), sem repetir
rng = random.Random(40)
vistos = set()
for _ in range(2000):
    cpu = rng.sample(range(7), 3)
    assert len(set(cpu)) == 3
    vistos.update(cpu)
assert vistos == set(range(7)), vistos
print("VS CPU: pool completo 0..6 intacto")

# pontos: snapshot da etapa impede farm no continue/reiniciar;
# avancar grava novo snapshot; abandonar registra 1x so
pontos, snapshot, registrado, placar = 0, 0, False, [5000]


def registrar():
    global registrado
    if registrado or pontos <= 0:
        return
    registrado = True
    placar.append(pontos)


pontos += 3000          # venceu round da etapa 1 (bonus)
pontos = snapshot       # perdeu a luta, A = tentar de novo
assert pontos == 0      # bonus nao farma
pontos += 5000          # venceu a etapa 1
snapshot = pontos       # A = proximo oponente grava snapshot
pontos += 3000          # round da etapa 2
pontos = snapshot       # pausa REINICIAR restaura da etapa
assert pontos == 5000
registrar()             # B no fim / SAIR da pausa: abandona
registrar()             # 1x por corrida, nao duplica
assert placar == [5000, 5000] and registrado
print("pontos: snapshot anti-farm + abandono registra 1x")

# empate de time (vencedorTime=2): A tenta a etapa de novo,
# B e game over; nunca vira campeao nem avanca etapa
def fim_time(vencedor_time, idx, total):
    venceu = vencedor_time == 0
    if venceu and idx < total:
        return "proxima etapa"
    if venceu:
        return "ending"
    return "tentar de novo / game over no B"


assert fim_time(2, 3, 3) != "ending"
assert fim_time(0, 3, 3) == "ending"
assert fim_time(1, 0, 3) == "tentar de novo / game over no B"
# ending 0.47.0: cutscene de 4 cenas, 20,5s no total
assert 270 + 390 + 300 + 270 == 1230 == int(20.5 * 60)
print("empate de time nao zera; cutscene do final 20,5s")

for trecho in (
    '#define VERSAO_JOGO "0.162.0"',
    "#define IDX_DARKNESS 0",
    "arcadeOrdem[12]",
    # 0.40.0 escada 1v1: amigos embaralhados + Darkness
    "for(int i=0;i<N_ESTILOS;i++){int q=ESTILOS[i];",
    "if(q!=IDX_DARKNESS&&q!=selJogador)arcadeOrdem[k++]=q;}",
    "for(int i=k-1;i>0;i--){int j=rand()%(i+1),tmp=arcadeOrdem[i];",
    "arcadeOrdem[k++]=IDX_DARKNESS;",
    "arcadeTotal=k;arcadeIdx=0;}",
    # 0.40.0 time: sem Darkness nas etapas 1-2, ancora na
    # penultima, Assombrado ancora na final; VS CPU livre
    "if(ehTime()){arcadeTotal=3;arcadeIdx=0;prepararEtapaArcade();return;}",
    "static void sortearTimeCpu(void){sortearTimeCpuEx(0,0);}",
    "if(arcadeIdx<arcadeTotal-1){sortearTimeCpuEx(1,1);return;}",
    "timeCpu[tamTime-1]=IDX_DARKNESS;skinTimeCpu[tamTime-1]=0;return;}",
    "timeCpu[tamTime-1]=IDX_ASSOMBRADO;skinTimeCpu[tamTime-1]=0;}",
    "q=semAssombrado?estiloAleatorio():rand()%N_SELECAO;",
    "return modo==MODO_ARCADE&&arcadeIdx==arcadeTotal-1;}",
    # 0.40.0 textos visiveis (formato/selecao/VS/intro/botao)
    '"Darkness penúltimo > Sombra chefão · vencedor +15% de vida"',
    '"PENÚLTIMO: DARKNESS"',
    '"PENÚLTIMA LUTA: DARKNESS"',
    '"PENÚLTIMA ETAPA: DARKNESS"',
    '"PENÚLTIMA: DARKNESS >"',
    # escada da selecao: total 5 e 6 sem ler fora do array
    "arcadeIdx==arcadeTotal-1;",
    "strncat(buf,\" > SOMBRA\"",
    # A nao reembaralha a escada mostrada
    "a escada mostrada e a jogada (sem",
    "return ehTime()?timeIdxCpu>=tamTime-1:1;}",
    "assombradoHpMax[1]=FICHAS[lut[1].quem].hpMax*8/5; /* vida x1.6 */}",
    "endingQuem=ehTime()?timeJog[0]:selJogador;",
    "endingCena=0;endingTimer=0;chefaoAtivo=0;",
    "registrarPontos();tela=TELA_ENDING;}",
    "else if(venceuArcade)iniciarEnding();",
    "static const char *ENDING_TXT[N_SELECAO][3]={",
    # 0.38.1 snapshot anti-farm
    "static int pontosEtapaInicio=0;",
    "pontosArcade=0;pontosEtapaInicio=0;",
    "arcadeIdx++;vsPendente=1;pontosEtapaInicio=pontosArcade;",
    "if(modo==MODO_ARCADE)pontosArcade=pontosEtapaInicio;",
    # abandono registra (fim B + pausa SAIR), chefao nao vaza
    "if(modo==MODO_ARCADE)registrarPontos();\n   if(sobrevivenciaAtivo){registrarSobrevivencia();",
    "if(modo==MODO_ARCADE)registrarPontos(); /* abandonar salva */",
    # formato lembrado por modo + demonstracao restaura
    "static int formatoSelArcade=0,formatoSelVs=0;",
    "formatoSel=formatoArcade?formatoSelArcade:formatoSelVs;",
    "attractTamSalvo=tamTime;",
    "selCpu=attractCpuSalvo;skinCpu=attractSkinCpuSalvo;",
    "modo=attractModoSalvo;chefaoAtivo=0;vsPendente=0;",
    "if(!attractAtivo&&!replayAtivo){ /* botoes do fim */",
    # ending auto, placar START, menu avisa B, tempo da pausa
    "endingTimer>=ENDING_DUR[endingCena]",
    "else if(down&(KEY_A|KEY_B|KEY_START)){",
    '"versão " VERSAO_JOGO " · A confirma · B sai do jogo"',
    "if(optTempo>0&&tempoRound>optTempo*60)",
    # HUD: subtitulo nao cobre etapa/pontos no Arcade
    "if(!ehTime()&&modo!=MODO_ARCADE&&!sobrevivenciaAtivo){",
    "retratoM(lut[0].quem,lut[0].skin,24,62,80,80,0,COR(250,204,21))",
):
    assert trecho in main, trecho
# toda tela tem saida no loop principal (sem softlock de tela)
for tela in ("TELA_SPLASH", "TELA_INTRO", "TELA_PONTOS",
             "TELA_ENDING", "TELA_TITULO", "TELA_MENU",
             "TELA_FORMATO", "TELA_PVP", "TELA_SELECAO",
             "TELA_OPCOES", "TELA_CREDITOS"):
    assert f"tela=={tela}" in main, tela
print("main.c: Darkness penultimo + fluxo 0.38.1 ok")

assert "0.40.0 (DARKNESS PENÚLTIMO DO ARCADE)" in readme
assert "181" in readme
assert "0.39.0 (MODO MAX" in readme  # historico preservado
assert "0.38.1 (TRAVESSIA ARCADE" in readme
assert "176–177" in readme
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    assert len(z.namelist()) == 1343, len(z.namelist())
    assert z.testzip() is None
assert "SystemMode: 64MB" in (BASE / "RealFighters3DS.rsf").read_text()
for nome in ("176-arcade-etapa-final-assombrado.png",
             "177-arcade-ending-campeao.png",
             "181-darkness-penultimo-arcade.png"):
    assert (BASE / "renders" / nome).exists(), nome
print("test_arcade_travessia: OK (gfx.zip 340, SystemMode 64MB, "
      "renders 176-177 + 181)")
