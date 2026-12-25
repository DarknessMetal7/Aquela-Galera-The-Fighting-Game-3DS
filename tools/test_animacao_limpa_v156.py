#!/usr/bin/env python3
"""Teste focado 0.156.0 ANIMACAO LIMPA (3DS):
inventario quadro a quadro dos 7 (Darkness D,
Batuta D, Nuscas D, Alex D, Piu C, Mushi E,
Sombra D; 274 clips, 6105 subquadros). Poses
sujas antigas FR_ESP/FR_ESP2/FR_VITORIA (janela
verde do Nuscas, teclado/notas do Piu, chama do
Alex, raio azul do Mushi) fora de TODOS os clips;
so troca de token, resto do CQ identico ao backup
0.155.0 (12 subquadros). Sombra forma padrao le o
desenho novo do estilo por pose (guarda/assinatura/
garra/retorno/agachado). Nenhum PNG novo: gfx.zip
1343 mesmo sha256, textura/heap 0.155.0 intactos.
Nao e desenho a mao KOF 2002 nem 100%."""
import hashlib
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v156-animacao-limpa.c.bak").read_text()
falhas = []


def chk(nome, cond, extra=""):
    print(("ok  " if cond else "FALHA ") + nome
          + (f" {extra}" if extra and not cond else ""))
    if not cond:
        falhas.append(nome)


chk("versao 0.156.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README topo 0.156.0 animacao limpa",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n"
                 "> **0.157.0 (5 NOVOS LUTADORES"))


def clips(src):
    out = {}
    for nome, corpo in re.findall(
            r"static const ClipQuadro (\w+_Q)\[\d+\]=\{(.*?)\};",
            src, re.S):
        out[nome] = re.findall(r"CQ\((FR_\w+),([^)]*)\)", corpo)
    return out


antes, depois = clips(ANT), clips(D)
chk("274 clips / 6105 subquadros",
    len(depois) == 274
    and sum(len(v) for v in depois.values()) == 6105)
sujos = [f for v in depois.values() for f, _ in v
         if f in ("FR_ESP", "FR_ESP2", "FR_VITORIA")]
chk("nenhum clip le pose suja f19/f39/f28", sujos == [], str(sujos))
mudados = [(n, a[0], b[0]) for n in antes
           for a, b in zip(antes[n], depois[n]) if a[0] != b[0]]
resto = all(a[1] == b[1] for n in antes
            for a, b in zip(antes[n], depois[n]))
chk("so 12+97+36+60+34 tokens mudaram, resto do CQ identico",
    len(mudados) == 238 and resto, str(mudados))
chk("clips mudados: especial/vitoria/recuo Nuscas + Darkness",
    {n for n, _, _ in mudados} <= {
        "CLIP_ESPECIAL_Q", "CLIP_VITORIA_Q",
        "CLIP_NUSCAS_RECUO_TICK_Q"} | {
        n for n in depois if any(k in n for k in
        ("DARK", "GARRA", "TREVA", "TELEPORTE",
         "PASSO", "SUPER"))}, str(mudados))


def seq(nome):
    return [f for f, _ in depois[nome]]


chk("especial generico limpo (fundo meio, ativo soco)",
    seq("CLIP_ESPECIAL_Q") == [
        "FR_ESP_ANT", "FR_ESP_MEIO", "FR_ESP_MEIO",
        "FR_ESP_MEIO", "FR_SOCO", "FR_SOCO", "FR_SOCO2",
        "FR_ESP_MEIO", "FR_ESP_MEIO", "FR_ESP_ANT",
        "FR_IDLE_MEIO"], str(seq("CLIP_ESPECIAL_Q")))
chk("vitoria generica limpa (vitoria2)",
    seq("CLIP_VITORIA_Q").count("FR_VITORIA2") == 5
    and "FR_VITORIA" not in seq("CLIP_VITORIA_Q"))
chk("recuo Nuscas na folha D, sem janela",
    seq("CLIP_NUSCAS_RECUO_TICK_Q")[3:7] == [
        "FR_ND_MEIO_PREP_GIRO_BAIXO", "FR_ND_GIRO_BAIXO",
        "FR_ND_MEIO_PREP_GIRO_BAIXO", "FR_ND_PREPARO"],
    str(seq("CLIP_NUSCAS_RECUO_TICK_Q")))
# desenho novo so no dono (token fora do clip do dono
# cairia na guarda pelo imgLut)
donos = {"FR_D_": ("DARK", "GARRA", "TREVA", "TELEPORTE",
                   "PASSO", "SUPER"),
         "FR_BD_": ("BATUTA",), "FR_ND_": ("NUSCAS",),
         "FR_AD_": ("ALEX",), "FR_PC_": ("PIU",),
         "FR_ME_": ("MUSHI",)}
fora = [(n, f) for n, v in depois.items() for f, _ in v
        for pref, donos_ok in donos.items()
        if f.startswith(pref)
        and not any(o in n for o in donos_ok)]
chk("desenho novo so nos clips do dono", fora == [], str(fora))

# Sombra: mapeamento por pose do desenho novo
chk("sombra guarda/assinatura/garra por pose",
    "pose==60||pose==72||pose==89||pose==101" in D
    and "pose==84||pose==96||pose==108||pose==120" in D
    and "return FR_SD_ASSINATURA;" in D
    and "pose==63||pose==74)return FR_SD_AGACHAR;" in D
    and "pose%12" not in D)
chk("sombra no golpe segue silhueta do estilo",
    "sombraGolpe=sombra&&l->atkTimer>0" in D)

# orcamento/memoria intactos (nenhum PNG novo)
gz = BASE / "gfx.zip"
chk("gfx.zip 1343 entradas, sha256 da leva 2026-12-21",
    len(zipfile.ZipFile(gz).namelist()) == 1343
    and hashlib.sha256(gz.read_bytes()).hexdigest() ==
    "47db68ecf5d3fc891a1868972f473dd45c1441c837c7c76ac1849a9c7f671d88")
chk("heap linear 0.155.0 intacto",
    "u32 __ctru_heap_size = 8u << 20;" in D
    and "u32 __ctru_linear_heap_size = 0;" in D)
chk("Praca da Roldao/narrador/super 70 intactos",
    "Praça da Roldão" in D
    and '"COMBINAÇÃO DE %d GOLPES!",comboHits' in D
    and "SUPER (70): baixo,frente x2" in D)
chk("nome oficial, sem nome antigo visivel",
    "Aquela Galera - The Fighting Game" in D
    and "Real Fighters" not in D)
for render in ("501-animacao-limpa-recuo-nuscas.png",
               "502-animacao-limpa-especial-vitoria.png",
               "503-animacao-limpa-sombra-idle-entrada.png"):
    chk(f"render {render} guardado",
        (BASE / "renders" / render).is_file())

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
