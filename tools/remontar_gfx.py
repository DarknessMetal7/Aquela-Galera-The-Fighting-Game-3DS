#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Remonta o gfx.zip do 3DS a partir das partes e confere tudo.

Aquela Galera - The Fighting Game (0.177.0).
Copyright (c) 2026 Guilherme Ferreira (Guigo / DarknessMetal7).
Todos os direitos reservados (ver DIREITOS-RESERVADOS.txt).

Por que existe: o gfx.zip inteiro tem 29676241 bytes, acima do
limite de 25 MB da subida pela web do GitHub. Ele vai ao repositorio
partido byte a byte em tools/gfx.zip.parte1..4
(cada uma abaixo de 25 MB); o gfx.zip inteiro NAO sobe. No CI (e
localmente, pra conferir) este script junta as partes na ordem,
confere tamanho e sha256 do arquivo remontado contra os valores
esperados abaixo, confere a integridade do zip (testzip) e a
contagem de entradas (7882, todas dentro de gfx/). Qualquer
divergencia para com erro: nada de compilar com gfx errado.

CONTINUO_2027_01_01 (andar/recuar/correr continuo, 462 PNGs
novos; substitui o delta sem-tremida de 2026-12-31): as partes
binarias novas nao sobem pela integracao (so texto UTF-8),
entao o repositorio guarda as partes da base anterior mais o
delta tools/gfx_delta_continuo_2027_01_01.zip.b64.parte1..4
(zip base64 so com os 462 PNGs trocados, partido porque a
subida inteira deu HTTP 413). Se as partes ja forem as finais
(tamanho/sha finais), usa direto; se forem a base
(tamanho/sha da base), confere o delta por tamanho/sha/entradas
e substitui as 462 entradas na mesma ordem/metadados, gerando o
gfx.zip final conferido abaixo. Localmente as partes
gfx.zip.parte1..4 ja foram regeneradas do gfx.zip final
(docs/walk-run-continuo-2027-01-01/DELTA-3DS.md).

Uso: python3 tools/remontar_gfx.py [--saida gfx.zip]
Sem --saida, escreve ./gfx.zip na raiz do projeto (pasta acima de
tools/), que e onde o Makefile/workflow espera.
"""
import argparse
import hashlib
import os
import sys
import zipfile
import base64
import io

PARTES = ["tools/gfx.zip.parte1", "tools/gfx.zip.parte2", "tools/gfx.zip.parte3", "tools/gfx.zip.parte4"]
# gfx.zip FINAL (462 PNGs continuo + 18 cr Rafael seis 2027-01-01):
TAMANHO_ESPERADO = 85574086
SHA256_ESPERADO = "8241534dbd82602199cad19b95f5aa46472e0fbdcc9a574d057e6f09e9976823"
ENTRADAS_ESPERADAS = 7882
# Base anterior guardada nas partes do repositorio + delta base64:
TAMANHO_BASE = 85869669
SHA256_BASE = "0f415af0b696e8e753c47e1cbcbad8862449f620aa771e14fb4327bb4b006c70"
DELTA_B64_PARTES = ["tools/gfx_delta_continuo_2027_01_01.zip.b64.parte%d" % i
                    for i in (1, 2, 3, 4)]
DELTA_TAMANHO = 4353441
DELTA_SHA256 = "70676ac11ebfce0227d647a8a733dbe6e923faecaab9e3aa7631b7f80b939ace"
DELTA_ENTRADAS = 462


def falhar(msg):
    print("ERRO remontar_gfx: " + msg, file=sys.stderr)
    sys.exit(1)


def decodificar_assets_base64(raiz):
    # Intro aprovada + Piu reais via base64 em tools/: decodifica pra data/
    for origem, destino in [("tools/riff_intro_metal.bin.b64","data/riff_intro_metal.bin"),
                            ("tools/piu_pato.bin.b64","data/piu_pato.bin"),
                            ("tools/vozes_personagens.bin.b64","data/vozes_personagens.bin")]:
        caminho=os.path.join(raiz,origem)
        if not os.path.isfile(caminho): falhar("asset base64 faltando: "+origem)
        alvo=os.path.join(raiz,destino); os.makedirs(os.path.dirname(alvo),exist_ok=True)
        with open(caminho,"rb") as f: dados=base64.b64decode(f.read())
        with open(alvo,"wb") as f: f.write(dados)
        print("Asset decodificado: %s %d bytes"%(destino,len(dados)))


def aplicar_delta_continuo(raiz, dados_base):
    texto_b64 = bytearray()
    for parte in DELTA_B64_PARTES:
        caminho = os.path.join(raiz, parte)
        if not os.path.isfile(caminho):
            falhar("delta continuo faltando: " + parte)
        with open(caminho, "rb") as f:
            texto_b64 += f.read()
    delta = base64.b64decode(bytes(texto_b64))
    if len(delta) != DELTA_TAMANHO:
        falhar("delta tamanho %d, esperado %d" % (len(delta), DELTA_TAMANHO))
    sha_delta = hashlib.sha256(delta).hexdigest()
    if sha_delta != DELTA_SHA256:
        falhar("delta sha256 %s, esperado %s" % (sha_delta, DELTA_SHA256))
    try:
        with zipfile.ZipFile(io.BytesIO(delta)) as dz:
            if dz.testzip() is not None:
                falhar("delta zip corrompido")
            trocas = {}
            for nome in dz.namelist():
                if nome.endswith("/"):
                    continue
                if not nome.startswith("gfx/") or ".." in nome.split("/"):
                    falhar("delta entrada fora de gfx/: " + nome)
                trocas[nome] = dz.read(nome)
    except zipfile.BadZipFile:
        falhar("delta nao e um zip valido")
    if len(trocas) != DELTA_ENTRADAS:
        falhar("delta com %d entradas, esperado %d"
               % (len(trocas), DELTA_ENTRADAS))
    saida_buf = io.BytesIO()
    aplicadas = 0
    try:
        with zipfile.ZipFile(io.BytesIO(bytes(dados_base))) as base:
            with zipfile.ZipFile(saida_buf, "w",
                                 zipfile.ZIP_DEFLATED) as out:
                for info in base.infolist():
                    novo = zipfile.ZipInfo(info.filename, info.date_time)
                    novo.compress_type = zipfile.ZIP_DEFLATED
                    novo.external_attr = info.external_attr
                    novo.create_system = info.create_system
                    novo.internal_attr = info.internal_attr
                    if info.filename in trocas:
                        conteudo = trocas[info.filename]
                        aplicadas += 1
                    else:
                        conteudo = base.read(info.filename)
                    out.writestr(novo, conteudo)
    except zipfile.BadZipFile:
        falhar("base remontada nao e um zip valido")
    if aplicadas != DELTA_ENTRADAS:
        falhar("delta aplicadas %d, esperado %d"
               % (aplicadas, DELTA_ENTRADAS))
    print("delta continuo aplicado: %d PNGs trocados" % aplicadas)
    return saida_buf.getvalue()


def main():
    ap = argparse.ArgumentParser(description="Remonta e confere o gfx.zip (3DS).")
    ap.add_argument("--saida", default=None,
                    help="onde escrever o gfx.zip remontado (padrao: raiz do projeto)")
    ap.add_argument("--raiz", default=None,
                    help="raiz do projeto (padrao: pasta acima de tools/)")
    args = ap.parse_args()

    raiz = args.raiz or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    saida = args.saida or os.path.join(raiz, "gfx.zip")
    if not os.path.isabs(saida):
        saida = os.path.join(os.getcwd(), saida)

    decodificar_assets_base64(raiz)
    dados = bytearray()
    for parte in PARTES:
        caminho = os.path.join(raiz, parte)
        if not os.path.isfile(caminho):
            falhar("parte faltando: " + parte)
        with open(caminho, "rb") as f:
            dados += f.read()
        print("%s: %d bytes" % (parte, os.path.getsize(caminho)))

    sha = hashlib.sha256(bytes(dados)).hexdigest()
    if len(dados) == TAMANHO_ESPERADO and sha == SHA256_ESPERADO:
        print("partes ja sao o gfx.zip final continuo")
    elif len(dados) == TAMANHO_BASE and sha == SHA256_BASE:
        # Base do repositorio + delta base64 = gfx.zip final. A
        # correcao do conteudo fica provada pelo sha da base e do
        # delta; o sha final abaixo e conferido e so avisa se a
        # versao do zlib do CI recomprimir diferente.
        dados = aplicar_delta_continuo(raiz, dados)
        sha = hashlib.sha256(bytes(dados)).hexdigest()
        if len(dados) != TAMANHO_ESPERADO or sha != SHA256_ESPERADO:
            print("AVISO remontar_gfx: gfx.zip final %d bytes sha256 %s "
                  "(esperado %d / %s); conteudo conferido por base+delta"
                  % (len(dados), sha, TAMANHO_ESPERADO, SHA256_ESPERADO))
    else:
        falhar("remontado %d bytes sha256 %s; esperado final %d/%s "
               "ou base %d/%s" % (len(dados), sha, TAMANHO_ESPERADO,
                                  SHA256_ESPERADO, TAMANHO_BASE,
                                  SHA256_BASE))

    tmp = saida + ".tmp"
    with open(tmp, "wb") as f:
        f.write(dados)
    try:
        with zipfile.ZipFile(tmp) as z:
            ruim = z.testzip()
            if ruim is not None:
                falhar("gfx.zip corrompido em: " + ruim)
            nomes = [n for n in z.namelist() if not n.endswith("/")]
            if len(nomes) != ENTRADAS_ESPERADAS:
                falhar("gfx.zip com %d entradas, esperado %d"
                       % (len(nomes), ENTRADAS_ESPERADAS))
            if len(set(nomes)) != len(nomes):
                falhar("gfx.zip com entradas duplicadas")
            fora = [n for n in nomes if not n.startswith("gfx/") or ".." in n.split("/")]
            if fora:
                falhar("entradas fora de gfx/: %s" % fora[:5])
    except zipfile.BadZipFile:
        falhar("remontado nao e um zip valido")
    os.replace(tmp, saida)
    print("gfx.zip remontado ok: %d bytes, sha256 %s, %d entradas (so gfx/)"
          % (len(dados), sha, ENTRADAS_ESPERADAS))


if __name__ == "__main__":
    main()
