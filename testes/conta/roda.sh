#!/bin/bash
# Testa login, sincronização e regras contra o emulador oficial do Firebase (precisa de Java e: npm i -g firebase-tools).
cd "$(dirname "$0")/../../fonte/firebase" || exit 1
exec "${FIREBASE:-firebase}" emulators:exec --project demo-trainsmart "python3 ../../testes/conta/conta-e-sincronizacao.py"
