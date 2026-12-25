#!/usr/bin/env python3
"""Correcoes seguras 2026-12-22 (video de referencia, so 3DS):
liberar atlas antes de carregar Sombra/extras, roleta sem
carga por sorteio + cursor anterior residente, narrador
marcos 5/10/15 com chamada propria, desafios 60 na
descricao, finais sem computador (Nuscas) e sem nome nao
ensinado (Jonathan), sem corpo fantasma fora do teleporte,
rastro/smear/reflexo translucidos, lutador +5% e Usina com
detalhe/reflexo mais legiveis sem primitiva/atlas novo.
Mecanicas e clips quadro a quadro intactos. Nao prova
aparelho/CI/60fps real."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
ah = (BASE / "source/audio.h").read_text()
ac = (BASE / "source/audio.c").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


def trecho(ini, fim):
    i = main.index(ini)
    return main[i:main.index(fim, i)]


luta = trecho("static void atlasLuta(void){",
              "static void atlasSelecao")
chk("atlasLuta: libera antes de carregar Sombra",
    luta.index("garantirLutadores")
    < luta.index("garantirSombra(1)"))
ending = trecho("static void atlasEnding",
                "static void atlasMenu")
chk("atlasEnding: libera turma antes da Sombra",
    ending.index("garantirLutadores")
    < ending.index("garantirSombra(cena==0)"))
sel = trecho("static void atlasSelecao(void){",
             "static Faisca*novaParticula")
chk("roleta sem carga de atlas por sorteio",
    "roleta>0&&ehEstilo(selJogador)&&" in sel
    and "!atlasResidente[selJogador])return;" in sel)
chk("selecao mantem cursor anterior residente",
    "selecaoExtra" in sel and "int lista[3]" in sel)
chk("narrador 3 entediado/5 video/7+ empolgado, 1x/combo",
    "if(comboHits==3)somTocar(SOM_NARRADOR_COMBO3,-1);" in main
    and "else if(comboHits==5)somTocar(SOM_NARRADOR_COMBO,-1);"
    in main
    and "else if(comboHits==7)somTocar(SOM_NARRADOR_COMBO7,-1);"
    in main
    and "SOM_NARRADOR_COMBO3" in ah
    and "SOM_NARRADOR_COMBO7" in ah
    and "narradorCombo3Som" in ac
    and "narradorCombo7Som" in ac)
chk("texto do combo com intensidade crescente",
    '"combinação de %d golpes..."' in main
    and '"COMBINAÇÃO DE %d GOLPES!!!"' in main
    and "tierCombo" in main)
chk("convidado PvP ouve marco na borda, so o maior",
    "comboAntes<7&&comboHits>=7" in main
    and "comboAntes<3&&comboHits>=3" in main)
chk("desafios 60 na descricao do menu",
    '"60 sequências · %d feitas"' in main
    and '"35 sequências' not in main)
chk("finais sem computador/Christopher/bar",
    "Carregando a comemoração" not in main
    and "Christopher" not in main
    and "ecoa pelo bar inteiro" not in main
    and "Girando a comemoração, sério..." in main
    and "Isso é pela turma toda, gente!" in main
    and "ecoa pela Usina inteira" in main)
chk("sem corpo fantasma fora do teleporte",
    "clipIdDraw==CLIP_TELEPORTE_TICK" in main)
chk("rastro/smear translucidos (sem corpo duplo opaco)",
    "g==1?86:48),0.85f" in main
    and "corProj,44)" in main and "corProj,64)" in main)
chk("lutador 382 e halo de contraste",
    "return 382.0f*" in main and "haloA=74-alt*30" in main)
chk("Usina veu menor + reflexo mais forte, sem atlas novo",
    "idx==1?6:52" in main and "int alfa=150-seg*40;" in main)
chk("constantes de memoria atuais",
    "#define MEM_TEXTURAS_MB_X10 305" in main
    and "#define MEM_LINEAR_TETO_MB 37" in main)
# icone/banner 3DS (Guigo 2026-12-22): arte nossa, titulo
# oficial, empacotados no gfx.zip e no CI (bannertool/makerom)
import wave as _wave
import zipfile as _zip
from PIL import Image as _Image
chk("icon.png 48x48 e banner.png 256x128",
    _Image.open(BASE / "icon.png").size == (48, 48)
    and _Image.open(BASE / "banner.png").size == (256, 128))
_w = _wave.open(str(BASE / "banner.wav"))
chk("banner.wav stereo 44100 16-bit <=3s",
    (_w.getnchannels(), _w.getframerate(),
     _w.getsampwidth()) == (2, 44100, 2)
    and _w.getnframes() / _w.getframerate() <= 3.0)
_rsf = (BASE / "RealFighters3DS.rsf").read_text()
_mk = (BASE / "Makefile").read_text()
_wf = (BASE / ".github/workflows/build.yml").read_text()
chk("titulo oficial RSF/Makefile/SMDH do CI",
    'Title: "Aquela Galera - The Fighting Game"' in _rsf
    and "APP_TITLE := Aquela Galera - The Fighting Game" in _mk
    and '-l "Aquela Galera - The Fighting Game"' in _wf
    and "UniqueId:" in _rsf)
chk("CI empacota banner+icone no CIA",
    "bannertool makebanner" in _wf
    and "bannertool makesmdh" in _wf
    and "-icon build/icon.icn -banner build/banner.bnr" in _wf)
with _zip.ZipFile(BASE / "gfx.zip") as _z:
    chk("icon/banner/wav/rsf no gfx.zip iguais ao disco",
        all(_z.read(f) == (BASE / f).read_bytes() for f in
            ("icon.png", "banner.png", "banner.wav",
             "RealFighters3DS.rsf")))
print("test_video_2026_12_22:",
      "OK" if not falhas else f"FALHAS {falhas}")
raise SystemExit(1 if falhas else 0)
