#!/usr/bin/env python3
"""0.152.0 PARIDADE FINA Mobile 0.157/R36S v2.33:
- Nuscas/Mushi: telas de vitoria/ending nao mostram
  mais o f28 com janela de computador/raio (regra:
  Nuscas sem computador, Mushi sem raio/avental);
  frameVitoriaTela/Ending usam FR_VITORIA2/TAUNT2
  limpos, alternancia do ending preservada.
- Sombra: clip de transicao da troca de estilo de
  18f (R36S v2.32) derivado do assombradoAviso que
  ja viaja no snapshot PvP v3 (sem campo novo):
  escX aperta ate 0,72 no meio e assenta, ghost
  roxo dos dois lados; so desenho, comando passa.
Frame data/dano/caixas/super 70/HUD/logo/save
slots+global/autosave/PvP/sons intactos."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"

CABECALHO = """/* 3DS 0.152.0 (PARIDADE FINA Mobile 0.157.0/
 * R36S v2.33.0, partes dificeis primeiro):
 * (1) VITORIA LIMPA nas telas: o clip da luta ja
 * evitava o f28, mas vitoria/time/sobrevivencia/
 * ending desenhavam FR_VITORIA direto -- Nuscas
 * com a janela verde de computador e Mushi com o
 * raio azul, contra a regra (Nuscas sem negocio
 * de computador/erro; Mushi camiseta vermelha sem
 * avental/raio) e contra o Mobile 0.157.0, que
 * matou a janela. frameVitoriaTela(quem) troca
 * Nuscas(2)/Mushi(4) pro FR_VITORIA2 limpo e
 * frameVitoriaEnding(quem,alt) alterna
 * VITORIA2/TAUNT2 pra eles (os outros 4 seguem
 * VITORIA/VITORIA2), alternancia preservada.
 * (2) SOMBRA TROCA DE ESTILO com clip de transicao
 * de 18f (R36S v2.32.0): derivado dos primeiros
 * 18f do assombradoAviso (170->153), que ja viaja
 * no snapshot PvP v3 -- sem campo novo, convidado
 * e replay derivam igual. Corpo aperta de perfil
 * escX x(1-0,28*sen(pi*t/17)), minimo 0,72 no
 * meio, ghost roxo dos dois lados, assenta no
 * estilo novo; so desenho, nenhuma trava nova,
 * comando passa no meio. (3) BATUTA chute/agachar
 * na paleta aprovada (R36S v2.33.0): f23/f38/f49
 * mediam sat 0,50-0,52/lum 75-78 contra guarda
 * 0,35/48; harmonizados por codigo pra ~0,38/55
 * (tools/harmonizar_batuta_v152.py), mesmo canvas/
 * alfa/silhueta, nenhum PNG novo, gfx.zip 569,
 * textura empacotada ~30,4/32MB igual. Frame
 * data/dano/caixas/super 70/HUD retrato A/logo/
 * save 3 slots+desbloqueio global/autosave/PvP v3
 * SNAP_TAM 201/sons intactos; todos os modelos
 * 3DS, sem New-only/3D, pt-BR, Sombra D, uma skin,
 * magrinho, sem raposa, Darkness so garra
 * penultimo + Sombra chefao. Honestidade: nao e
 * desenho a mao quadro a quadro KOF 2002 nem
 * 100%. Teste novo tools/test_paridade_v152.py.
 * Sem devkitARM local o .cia so sai no CI + 3DS
 * real -- ainda nao e a vez do Guigo testar,
 * sem upload.
 */
"""


def troca(s, velho, novo, n=1):
    assert s.count(velho) == n, (velho[:70], s.count(velho))
    return s.replace(velho, novo)


def main():
    s = MAIN.read_text()
    assert 'VERSAO_JOGO "0.151.0"' in s
    # cabecalho novo no topo do changelog
    s = CABECALHO + s
    s = troca(s, 'VERSAO_JOGO "0.151.0"', 'VERSAO_JOGO "0.152.0"')

    # helpers antes de vencedorEndingM
    s = troca(
        s,
        "static void desenharLutaTopo(void){",
        "/* 0.152.0 vitoria limpa nas telas: Nuscas(2) sem\n"
        " * janela de computador e Mushi(4) sem raio -- o\n"
        " * f28 deles nao aparece em vitoria/ending. */\n"
        "static int frameVitoriaTela(int quem){\n"
        " return (quem==2||quem==4)?FR_VITORIA2:FR_VITORIA;}\n"
        "static int frameVitoriaEnding(int quem,int alt){\n"
        " if(quem==2||quem==4)return alt?FR_VITORIA2:FR_TAUNT2;\n"
        " return alt?FR_VITORIA:FR_VITORIA2;}\n"
        "static void desenharLutaTopo(void){")

    # telas de vitoria: time, sobrevivencia, comum
    s = troca(s, "else spriteM(time[k],skins[k],FR_VITORIA,cx,py,218,",
              "else spriteM(time[k],skins[k],\n"
              "       frameVitoriaTela(time[k]),cx,py,218,")
    s = troca(s, "else spriteM(lut[quemFim].quem,lut[quemFim].skin,\n"
                 "    FR_VITORIA,250,488,323.0f,quemFim==0?1:-1,0);",
              "else spriteM(lut[quemFim].quem,lut[quemFim].skin,\n"
              "    frameVitoriaTela(lut[quemFim].quem),250,488,\n"
              "    323.0f,quemFim==0?1:-1,0);")
    s = troca(s, "else spriteM(lut[v].quem,lut[v].skin,FR_VITORIA,250,488,",
              "else spriteM(lut[v].quem,lut[v].skin,\n"
              "     frameVitoriaTela(lut[v].quem),250,488,")

    # ending: 4 alternancias VITORIA/VITORIA2
    for velho, novo in [
        ("(endingTimer/24)%2?FR_VITORIA:FR_VITORIA2);}",
         "frameVitoriaEnding(endingQuem,(endingTimer/24)%2));}"),
        ("(endingTimer/20)%2?FR_VITORIA:FR_VITORIA2);}}",
         "frameVitoriaEnding(endingQuem,(endingTimer/20)%2));}}"),
        ("(t/24)%2?FR_VITORIA:FR_VITORIA2); /* comemorando */",
         "frameVitoriaEnding(endingQuem,(t/24)%2)); /* comemorando */"),
        ("(t/24)%2?FR_VITORIA:FR_VITORIA2);",
         "frameVitoriaEnding(endingQuem,(t/24)%2));"),
    ]:
        s = troca(s, velho, novo)

    # Sombra: transicao 18f derivada do aviso (170->153)
    s = troca(
        s,
        "  int sombra=l->assombrado;",
        "  /* 0.152.0 Sombra troca de estilo: clip de\n"
        "   * transicao de 18f (R36S v2.32.0) derivado do\n"
        "   * assombradoAviso que ja viaja no snapshot PvP\n"
        "   * v3 (sem campo novo): aperta de perfil ate\n"
        "   * escX 0,72 no meio e assenta; so desenho. */\n"
        "  int trocaT=(l->assombrado&&assombradoAviso[i]>152&&\n"
        "   !fimRound)?170-assombradoAviso[i]:-1;\n"
        "  float trocaQ=trocaT>=0?\n"
        "   senoT(3.1416f*trocaT/17.0f):0;\n"
        "  if(trocaT>=0){escX*=1-0.28f*trocaQ;\n"
        "   gEscX*=1-0.28f*trocaQ;}\n"
        "  int sombra=l->assombrado;")

    # ghost roxo dos dois lados, atras do corpo
    s = troca(
        s,
        "  if(invisivel){/* sumiu: so a fumaca do overlay */}",
        "  if(trocaT>=0&&!invisivel){ /* ghost roxo da troca */\n"
        "   int ga=(int)(90*trocaQ);\n"
        "   for(int g=-1;g<=1;g+=2)\n"
        "    if(sombra&&!sombraGolpe)\n"
        "     sombraChefaoPoseM(sombraFrameDraw,\n"
        "      cx+deslX+g*(8+14*trocaQ),pes-bob,altura,\n"
        "      viradoDraw,escX,escYSombra,inclinacao,0,\n"
        "      l->skinSombra,ga);\n"
        "    else spriteT(l->quem,l->skin,poseDraw,\n"
        "     cx+deslX+g*(8+14*trocaQ),pes-bob,altura,\n"
        "     viradoDraw,0,escX,escY,\n"
        "     corAlpha(SOMBRA_FIXA.borda,ga),0.85f,\n"
        "     inclinacao);}\n"
        "  if(invisivel){/* sumiu: so a fumaca do overlay */}")

    MAIN.write_text(s)
    print("aplicar_v152_paridade: OK")


if __name__ == "__main__":
    main()
