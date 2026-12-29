#!/bin/bash
# Gera nuvem.js (login) e medida.js (Analytics) a partir de src/*.mjs. Precisa de internet só na primeira vez.
cd "$(dirname "$0")" || exit 1
T="${NUVEM_TMP:-/tmp/nuvem-trainsmart}"; mkdir -p "$T"
[ -d "$T/node_modules/firebase" ] || npm i --prefix "$T" firebase@13.5.1 esbuild >/dev/null || exit 1
for n in nuvem medida; do
cp src/$n.mjs "$T/$n.mjs"
"$T/node_modules/.bin/esbuild" "$T/$n.mjs" --bundle --minify --format=esm --target=es2020 --outfile="$PWD/$n.js"
done
