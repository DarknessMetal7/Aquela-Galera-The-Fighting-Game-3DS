#!/bin/sh
# Check local sem devkitARM: sintaxe/tipos de main.c+audio.c
# com stubs (tools/stubs). Nao substitui o build do CI nem o
# teste no 3DS real.
set -e
cd "$(dirname "$0")/.."
gcc -fsyntax-only -std=gnu11 -Wall -Wno-unused-function \
 -Wno-unused-variable -Wno-unused-but-set-variable -Wno-misleading-indentation \
 -Itools/stubs -Isource source/main.c source/audio.c
echo "gcc -fsyntax-only (stubs): OK"
