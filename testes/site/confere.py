#!/usr/bin/env python3
"""Confere se index.html, sw.js e os outros arquivos gerados na raiz são os que a fonte gera.

Mudança feita à mão em um arquivo gerado seria perdida na publicação seguinte: aqui ela é recusada.
Quando a fonte está à frente do que foi publicado, só avisa: publicar é uma decisão à parte."""
import json,os,pathlib,shutil,subprocess,sys,tempfile
RAIZ=pathlib.Path(__file__).resolve().parents[2];JS='assets/js/'
GERADOS=['index.html','sw.js','manifest.webmanifest','versao.json',JS+'nuvem.js',JS+'medida.js']
def main():
    with tempfile.TemporaryDirectory() as t:
        t=pathlib.Path(t);shutil.copytree(RAIZ/'fonte',t/'fonte')
        for n in('assets','manifest.webmanifest','versao.json'):(shutil.copytree if (RAIZ/n).is_dir() else shutil.copy)(RAIZ/n,t/n)
        antes=json.loads((t/'versao.json').read_text())
        for q in('monta.py','publica.py'):subprocess.run([sys.executable,q],cwd=t/'fonte',env={**os.environ,'SITE':'..'},check=True)
        if json.loads((t/'versao.json').read_text())['h']!=antes['h']:
            print('::notice::A fonte está à frente do site. Para publicar: fonte/LEIA-ME.md, em "Publicar".');return 0
        ruins=[n for n in GERADOS if (t/n).read_bytes()!=(RAIZ/n).read_bytes()]
    for n in ruins:print(f'::error file={n}::{n} não é o que a fonte gera. Mude em fonte/src e gere de novo.')
    if not ruins:print('O site é exatamente o que a fonte gera.')
    return 1 if ruins else 0
if __name__=='__main__':sys.exit(main())
