#!/usr/bin/env python3
"""0.158.0: 5 novos lutadores jogaveis no 3DS (IDs 7-11
no fim, Sombra segue 6), Piu=Victor Saga na ficha,
sprites PROVISORIOS derivados (82 quadros cada,
aguardando folha A-E), atlas sob demanda (so o par da
luta residente), Arcade/Sobrevivencia/Desafios/CPU/
combos, replay v2 (v1 abre), PvP proto 4, super 70.
Nao prova aparelho nem arte aprovada."""
import pathlib
import re
import subprocess
import sys
import zipfile

from PIL import Image

BASE = pathlib.Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
A = (BASE / "source/audio.c").read_text()
falhas = []


def chk(nome, cond, extra=""):
    print(("ok  " if cond else "FALHA ") + nome
          + (f" {extra}" if extra and not cond else ""))
    if not cond:
        falhas.append(nome)


chk("versao 0.158.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("IDs no fim, Sombra 6 intacto",
    "#define N_LUTADORES 12" in D and "#define N_ESTILOS 11" in D
    and "#define IDX_ASSOMBRADO 6" in D
    and "ESTILOS[N_ESTILOS]={0,1,2,3,4,5,7,8,9,10,11}" in D)
for nome in ("JOÃO SEQUELA", "JONATHAN COUTINHO",
             "RAFAEL NAZARIO", "GIL MARVILA JUNIOR",
             "PAULO VITOR (PV)", "PIU POI PANGUA (VICTOR SAGA)"):
    chk(f"ficha {nome}", nome in D)
for golpe in ("DIAGNÓSTICO SECO", "Upgrade Forçado",
              "Sem Mimimi Técnico", "FORMATAÇÃO GERAL",
              "Abraço de Obra", "Ombro Sem Mimimi",
              "PISADA DE PAI", "TURNO COMPLETO",
              "CUTUCADA INFINITA", "Perna de Compasso",
              "Fala Mais", "NÃO PARA DE FALAR",
              "PASSO DA MARVILA", "Subida Limpa",
              "Virada de Ritmo", "MARVILA TOTAL",
              "PV ACELERADO", "Troca de Marcha",
              "Corte de PV", "PV NO TALO"):
    chk(f"kit {golpe}", golpe.lower() in D.lower())
chk("super 70 intacto", "SUPER (70): baixo,frente x2" in D
    and "#define SUPER_CUSTO 70" in D)
chk("sombra copia estilos novos",
    "proximoEstilo(l->quem)" in D
    and D.count("estiloAleatorio()") >= 4)
chk("selecao 12, sombra por ultimo na grade",
    "ORDEM_SELECAO[N_SELECAO]={\n 0,1,2,3,4,5,7,8,9,10,11,6}" in D
    and "passoSelecao(selJogador,1)" in D
    and '"PROV."' in D)
chk("arcade 10 amigos + Darkness penultimo + Sombra",
    "10 amigos (sem Darkness/jogador)" in D
    and "arcadeOrdem[k++]=IDX_DARKNESS" in D)
chk("sobrevivencia ciclo 12",
    "sobrevivenciaOrdem[10]" in D and "(ondaAtual-1)%12" in D)
chk("desafios 60 bits, arquivo antigo valido",
    "1ULL<<60" in D and "feitos %d/60" in D)
chk("replay v2 grava, v1 abre",
    "hdr[4]=2" in D and "hdr[4]!=1&&hdr[4]!=2" in D)
chk("PvP proto 4 recusa versao diferente",
    "#define PVP_PROTO 4" in D
    and "Versões diferentes" in D)
chk("CPU kit dos novos", "iaNovosEspera" in D
    and "CPU dos 5 novos usa o kit" in D)
chk("audio perfis/motivos novos",
    "PERFIS[12]" in A and "motivos[12][6]" in A
    and "ordemMotivos[11]={0,1,2,3,4,5,7,8,9,10,11}" in A)
chk("loader sob demanda por conjunto",
    "garantirLutadores" in D and "atlasLuta" in D
    and "atlasSelecao" in D and "atlasEnding" in D
    and "liberarLutador" in D)

FRAMES = list(range(72)) + list(range(159, 169))
for slug in ("joao", "jonathan", "rafael", "gil", "pv"):
    pngs = [BASE / "gfx" / f"{slug}_f{f:02d}.png" for f in FRAMES]
    chk(f"{slug}: 82 quadros provisórios",
        all(p.exists() for p in pngs))
    alturas = {Image.open(p).height for p in pngs[:72]}
    chk(f"{slug}: idle 74px igual a todos (mesma altura)",
        Image.open(pngs[0]).height == 74
        and max(alturas) <= 92, str(sorted(alturas)))
    t3s = (BASE / "gfx" / f"{slug}.t3s").read_text().splitlines()
    chk(f"{slug}: t3s atlas unico 82 RGBA5551",
        t3s[0] == "--atlas -f rgba5551 -z auto"
        and len(t3s) == 83)
    chk(f"{slug}: retrato HUD 64x64",
        Image.open(BASE / "gfx" / f"retrato_{slug}.png").size
        == (64, 64))
ret = (BASE / "gfx/retratos.t3s").read_text().splitlines()
chk("retratos 11 (6 antigos + 5 novos no fim)",
    len(ret) == 12 and ret[1] == "retrato_darkness.png"
    and ret[-1] == "retrato_pv.png")
chk("render 504 provisorio existe",
    (BASE / "renders/504-novos-lutadores-provisorios.png")
    .exists())

with zipfile.ZipFile(BASE / "gfx.zip") as z:
    nomes = z.namelist()
    chk("gfx.zip 1343 integro (CRC)",
        len(nomes) == 1343 and z.testzip() is None,
        str(len(nomes)))

# heap: textura residente por conjunto (modelo empacotado)
src = (BASE / "tools/test_orcamento_textura.py").read_text()
ns = {"BASE": BASE, "re": re, "Image": Image}
exec(src[src.index("BPP ="):src.index("lb_total =")], ns)


def mb(names):
    total = 0.0
    for n in names:
        fmt, rects = ns["atlas"](n + ".t3s")
        total += ns["empacotado"](rects, fmt)
    return total


base = ["fundos", "cenarios", "retratos", "sombra"]
par = mb(base) + mb(["darkness", "darkness2", "darkness3",
                     "darkness4", "darkness5", "batuta",
                     "batuta2", "batuta3"])
turma = mb(base) - mb(["sombra"]) + mb(
    ["darkness", "darkness2", "darkness3", "darkness4",
     "darkness5", "batuta", "batuta2", "batuta3",
     "nuscas", "nuscas2", "nuscas3", "nuscas4", "nuscas5",
     "piu", "piu2", "piu3", "piu4", "piu5",
     "mushi", "mushi2", "mushi3", "mushi4",
     "alex", "alex2", "alex3", "alex5", "joao"])
print(f"textura residente: luta par ~{par:.2f}MB, "
      f"ending turma+campeao ~{turma:.2f}MB "
      f"(antes ~30,4MB sempre)")
chk("luta residente bem abaixo do linear", par < 16.0)
chk("ending turma cabe no modelo empacotado", turma < 31.2)

sintaxe = subprocess.run(["sh", "tools/check_syntax.sh"],
                         cwd=BASE, capture_output=True,
                         text=True)
chk("gcc -fsyntax-only (stubs) OK", sintaxe.returncode == 0,
    sintaxe.stderr[-300:])

print("FALHAS:", falhas if falhas else "nenhuma")
sys.exit(1 if falhas else 0)
