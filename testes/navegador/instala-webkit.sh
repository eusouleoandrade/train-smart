#!/bin/bash
# Instala o WebKit (motor do Safari) do Playwright, para os testes safari-iphone e computador.
# Tenta o caminho normal; se a rede bloquear cdn.playwright.dev, tira o mesmo WebKit da imagem oficial da Microsoft (mcr.microsoft.com).
set -eo pipefail
tem(){ python3 - <<'P' 2>/dev/null
from playwright.sync_api import sync_playwright as P
with P() as p:p.webkit.launch().close()
P
}
tem && { echo "WebKit já está pronto."; exit 0; }
if ! timeout 180 python3 -m playwright install webkit >/dev/null 2>&1; then
  T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
  python3 - "$T/w.tgz" <<'P'
import hashlib,json,os,platform,sys,urllib.request
from importlib.metadata import version
R='https://mcr.microsoft.com/v2/playwright/';A='application/vnd.oci.image.index.v1+json, application/vnd.oci.image.manifest.v1+json'
def pega(c):return urllib.request.urlopen(urllib.request.Request(R+c,headers={'Accept':A}),timeout=120)
v='.'.join(version('playwright').split('.')[:3]);arq={'x86_64':'amd64','aarch64':'arm64'}[platform.machine()]
i=json.load(pega(f'manifests/v{v}-noble'));m=json.load(pega('manifests/'+next(x['digest'] for x in i['manifests'] if x['platform']['architecture']==arq)))
hist=[x for x in json.load(pega('blobs/'+m['config']['digest']))['history'] if not x.get('empty_layer')]
n=next(k for k,x in enumerate(hist) if 'install webkit' in x['created_by']);d=m['layers'][n]['digest'];h=hashlib.sha256()
with pega('blobs/'+d) as r,open(sys.argv[1],'wb') as f:
    while b:=r.read(1<<20):h.update(b);f.write(b)
if 'sha256:'+h.hexdigest()!=d:sys.exit('O arquivo baixado veio diferente do esperado.')
P
  D="${PLAYWRIGHT_BROWSERS_PATH:-$HOME/.cache/ms-playwright}"; mkdir -p "$D"; tar xzf "$T/w.tgz" -C "$D" --strip-components=1 --wildcards 'ms-playwright/webkit-*'
fi
S=; [ "$(id -u)" = 0 ] || S=sudo
$S apt-get update -qq; $S "$(command -v python3)" -m playwright install-deps webkit >/dev/null
tem && echo "WebKit pronto." || { echo "O WebKit não abriu."; exit 1; }
