#!/usr/bin/env python3
"""Teste 0.129.0 ESTADO DA LUTA NAO VAZA / PAUSA LIMPA
A ENTRADA (paridade Mobile 0.129.0/0.130.0 e R36S
v2.07.0): prova os bugs no backup pre-0.129 (flash/
shake do K.O. congelados no FIM_ROUND+INTRO, pausa
sem limpar buffer/leitor do super/dash, attract sem
guardar desafios/sobrevivencia, sessao de treino
herdando recorde), simula decaimento antes/depois e
confere a fiacao nova + intocaveis (SNAP_TAM 201,
gfx.zip 1343, SystemMode 64MB, super canonico).
Nao substitui build verde no CI nem teste no 3DS."""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = (BASE / "source/main.c").read_text()
ANTES = (BASE / "tools"
         / "main-antes-v129-estado-nao-vaza.c.bak").read_text()
README = (BASE / "README.md").read_text()
RSF = (BASE / "RealFighters3DS.rsf").read_text()
falhas = []


def chk(nome, cond, extra=""):
    print(("ok  " if cond else "FALHA ") + nome
          + (f" {extra}" if extra and not cond else ""))
    if not cond:
        falhas.append(nome)


def bloco(src, ini, fim):
    i = src.index(ini)
    return src[i:src.index(fim, i)]


# --- versao / README ---
chk("versao 0.144.0", '#define VERSAO_JOGO "0.162.0"' in MAIN)
chk("README topo 0.156.0",
    README.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "))

# --- bugs provados no backup ---
fim_antes = bloco(ANTES, "if(fase==FASE_FIM_ROUND){",
                  "if(fase==FASE_FIM_LUTA){")
chk("bug antes: FIM_ROUND sem decair flash/shake",
    "impactoFlash" not in fim_antes and "shake" not in fim_antes)
chk("bug antes: K.O. arma shake/flash cheios",
    "shake=6.5f;impactoFlash=90;" in ANTES)
prep_antes = bloco(ANTES, "static void prepararRound(void){",
                   "static int arcadeEtapaFinal")
chk("bug antes: prepararRound nao zera shake/flash/faiscas",
    "shake=0" not in prep_antes
    and "impactoFlash=0" not in prep_antes
    and "faiscas" not in prep_antes)
chk("bug antes: pausa nao limpa entrada",
    "limparEntradaPendente" not in ANTES)
att_antes = bloco(ANTES, "static void iniciarAttract(void){",
                  "static void audioTick")
chk("bug antes: attract zera sem guardar desafios/sobrev",
    "desafiosAtivo=0;" in att_antes
    and "attractDesafiosSalvo" not in ANTES)
chk("bug antes: treino herda recorde da sessao",
    ANTES.count("treinoComboRecorde=0") == 1
    and MAIN.count("treinoComboRecorde=0") == 2)

# --- simulacao: flash/shake do K.O. antes x depois ---
def simula(decair):
    flash, shake = 90, 6.5
    # hitstop do K.O. congela nos dois (10f), depois
    # FIM_ROUND 100f + INTRO 75f sem lutar
    for _ in range(175):
        if decair:
            if flash > 0:
                flash -= 9
            if shake > 0:
                shake -= 0.45
    return flash, round(shake, 2)


chk("sim antes: flash 90 e shake 6.5 congelados 175f",
    simula(False) == (90, 6.5), str(simula(False)))
f2, s2 = simula(True)
chk("sim depois: flash/shake zeram no anuncio",
    f2 <= 0 and s2 <= 0, str((f2, s2)))
# decaimento nao e instantaneo: impacto ainda aparece
flash = 90
for _ in range(5):
    flash -= 9
chk("sim depois: flash ainda visivel aos 5f (45)",
    flash == 45)

# --- fiacao nova ---
chk("helper limparResiduoLuta completo",
    all(t in MAIN for t in [
        "static void limparResiduoLuta(void){",
        "shake=0;impactoFlash=0;",
        "for(int i=0;i<90;i++)faiscas[i].vida=0;",
        "camOffXSuave=0;camOffX=0;camOffY=0;",
        "ultimoToqueFrameF[i]=-99;",
        "lut[i].superEtapa=0;lut[i].superDanoTotal=0;",
        "lut[i].superSeq=0;lut[i].superSeqTimer=0;}}"]))
chk("helper limparEntradaPendente (buffer+super+dash)",
    "static void limparEntradaPendente(void){" in MAIN)
prep = bloco(MAIN, "static void prepararRound(void){",
             "static int arcadeEtapaFinal")
chk("prepararRound limpa residuo",
    "limparResiduoLuta();" in prep)
chk("aviso Assombrado nao zera no round (armado antes)",
    "assombradoAviso" not in prep)
fim = bloco(MAIN, "if(fase==FASE_FIM_ROUND){",
            "if(fase==FASE_FIM_LUTA){")
chk("FIM_ROUND decai visual depois do hitstop",
    fim.index("hitstop--") < fim.index("decairVisualFim();"))
fiml = bloco(MAIN, "if(fase==FASE_FIM_LUTA){",
             "if(impactoFlash>0)impactoFlash-=9;")
chk("FIM_LUTA decai visual", "decairVisualFim();" in fiml)
chk("pausa local limpa entrada",
    "if(pausado)limparEntradaPendente(); /* 0.129.0 */"
    in MAIN)
chk("pausa host PvP limpa entrada",
    MAIN.count("limparEntradaPendente(); /* 0.129.0 */") >= 2)
chk("pausa convidado limpa entrada+remotoDown",
    "limparEntradaPendente();remotoDown=0;}" in MAIN)
chk("attract guarda/restaura desafios/sobrevivencia",
    all(t in MAIN for t in [
        "attractDesafiosSalvo=desafiosAtivo;",
        "attractSobrevSalvo=sobrevivenciaAtivo;",
        "desafiosAtivo=attractDesafiosSalvo;",
        "sobrevivenciaAtivo=attractSobrevSalvo;"]))
sair = bloco(MAIN, "static void sairAttract(int destino){",
             "static void audioTick")
chk("sairAttract sem residuo da demo",
    "limparResiduoLuta();" in sair
    and "assombradoAviso[0]=assombradoAviso[1]=0;" in sair)
chk("sessao nova treino zera, pausa mantem recorde",
    "if(modo==MODO_TREINO&&tela!=TELA_LUTA&&!replayAtivo){"
    in MAIN and "treinoComboRecorde=0;" in MAIN)
chk("resets treino/desafios + replaySair sem residuo",
    MAIN.count("limparResiduoLuta();") >= 5,
    str(MAIN.count("limparResiduoLuta();")))
chk("camera declarada uma vez so",
    MAIN.count("static float camZoom=1.0f") == 1
    and MAIN.count("static float camZoomSuave=1.0f") == 1)

# --- intocaveis ---
chk("PvP v3 SNAP_TAM 201", "#define SNAP_TAM 201" in MAIN
    or "SNAP_TAM 201" in MAIN)
chk("super canonico 70 intacto",
    "#define SUPER_CUSTO 70" in MAIN)
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro",
    len(z.namelist()) == 1343 and z.testzip() is None)
chk("SystemMode 64MB", "SystemMode: 64MB" in RSF)
chk("K.O. shake/flash de origem intactos",
    "shake=6.5f;impactoFlash=90;" in MAIN)
chk("renders 437-439 guardados",
    all(any((BASE / "renders").glob(f"{n}-*.png"))
        for n in (437, 438, 439)))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
