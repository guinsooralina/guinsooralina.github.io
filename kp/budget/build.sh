#!/bin/sh
set -eu
emcc main.c -O2 -o index.js -sALLOW_MEMORY_GROWTH=1 \
  -sEXPORTED_RUNTIME_METHODS=ccall,UTF8ToString
