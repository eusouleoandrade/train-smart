#!/usr/bin/env python3
"""Espera o endereço do site entregar esta versão. Depois de publicar, o GitHub Pages ainda pode responder com a anterior por até 10 minutos."""
import pathlib,sys,time,urllib.error,urllib.request
RAIZ=pathlib.Path(__file__).resolve().parents[2];SITE='https://eusouleoandrade.github.io/train-smart/'
LIMITE=12*60;INTERVALO=15;ARQUIVOS=('index.html','sw.js','assets/js/nuvem.js')
def igual(n):
    try:
        with urllib.request.urlopen(SITE+n,timeout=30) as r:return r.read()==(RAIZ/n).read_bytes()
    except (urllib.error.URLError,TimeoutError):return False
def main():
    fim=time.monotonic()+LIMITE
    while faltam:=[n for n in ARQUIVOS if not igual(n)]:
        if time.monotonic()>fim:print('::error::O site ainda não entrega esta versão de: '+', '.join(faltam));return 1
        time.sleep(INTERVALO)
    print('O site já entrega esta versão.');return 0
if __name__=='__main__':sys.exit(main())
