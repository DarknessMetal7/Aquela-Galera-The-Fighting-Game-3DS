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
contagem de entradas (1962, todas dentro de gfx/). Qualquer
divergencia para com erro: nada de compilar com gfx errado.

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

PARTES = ["tools/gfx.zip.parte1", "tools/gfx.zip.parte2", "tools/gfx.zip.parte3", "tools/gfx.zip.parte4"]
TAMANHO_ESPERADO = 85869669
SHA256_ESPERADO = "0f415af0b696e8e753c47e1cbcbad8862449f620aa771e14fb4327bb4b006c70"
ENTRADAS_ESPERADAS = 7882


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

    if len(dados) != TAMANHO_ESPERADO:
        falhar("tamanho remontado %d, esperado %d" % (len(dados), TAMANHO_ESPERADO))
    sha = hashlib.sha256(bytes(dados)).hexdigest()
    if sha != SHA256_ESPERADO:
        falhar("sha256 remontado %s, esperado %s" % (sha, SHA256_ESPERADO))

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
