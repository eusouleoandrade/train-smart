#!/usr/bin/env python3
"""Roda os testes do navegador, vários ao mesmo tempo, cada um em uma pasta temporária com o app recém-montado.

  python3 testes/navegador/roda.py                    todos
  python3 testes/navegador/roda.py esteira lembretes  só esses (bom para repetir os que falharam)
  python3 testes/navegador/roda.py --parte 2/4        a segunda de quatro partes, para dividir entre máquinas. Só os testes do Chromium
  python3 testes/navegador/roda.py --parte safari     os testes que abrem o motor do Safari
  python3 testes/navegador/roda.py --cobertura PASTA  grava ali o que cada teste executou do app
  python3 testes/navegador/roda.py --webkit           no motor do Safari, no lugar do Chromium

JUNTOS=3 muda quantos rodam ao mesmo tempo. Termina com código 1 se algum falhar.
O texto e as fotos de cada teste ficam em testes/navegador/saida/<teste>/."""
import argparse,concurrent.futures as F,os,pathlib,re,shutil,subprocess,sys,tempfile,time
AQUI=pathlib.Path(__file__).resolve().parent;RAIZ=AQUI.parents[1];SAIDA=AQUI/'saida'
# segundos de cada um, medidos com 6 ao mesmo tempo: os demorados saem na frente, e as partes ficam com tempos parecidos
TESTES={'treino-etapas':115,'cardio-e-volume':110,'fluxo-treinos-rua':106,'fluxo-treinos-esteira':106,'treino-abas':86,'cardio-campos-ingles':78,'cardio-campos':74,'som-do-descanso':73,'esteira':70,'computador':58,'configuracao-guiada':56,'descanso-da-serie':53,'abdomen-repeticoes-e-carga':51,'backup-e-zerar':51,'confirmacoes':46,'configuracao-convite':36,'texto-neutro':35,'ingles-e-unidades':35,'corrida-registro':33,'lembretes':30,'descanso-do-dia':28,'progresso':28,'safari-iphone':27,'fluxo-corrida-rua':26,'fluxo-corrida-esteira':25,'sem-internet':25,'ajustes-e-pesagem':24,'conta-telas':25,'conta-historicos':30,'historico':25,'progresso-situacoes':35,'ajustes-campos':25,'backup-e-lembretes':20,'artefato':15,'treino-detalhes':45,'sem-boneco':30,'animacoes':50,'som-situacoes':35,'ingles-corridas':20,'conta-avisos':25,'esteira-no-meio':20,'casos-raros':30,'treino-navegacao':22,'nome':21,'configuracao-teclado':6,'sobre':6,'dieta-agua':5,'campos-de-tempo':5,'dieta-jantar':4}
SAFARI={'safari-iphone','computador'}
def reparte(nomes,n):
    partes=[[] for _ in range(n)]
    for t in sorted(nomes,key=lambda t:-TESTES[t]):min(partes,key=lambda p:sum(map(TESTES.get,p))).append(t)
    return partes
def um(t,base,env):
    i=time.time();d=SAIDA/t;shutil.rmtree(d,ignore_errors=True);d.mkdir(parents=True)
    w=pathlib.Path(tempfile.mkdtemp(prefix=t+'-',dir=base));shutil.copy(base/'index.html',w);shutil.copy(RAIZ/'assets/js/three.min.js',w)
    try:
        r=subprocess.run([sys.executable,'-m','apoio.executa',str(AQUI/f'{t}.py')],cwd=w,env={**env,'TESTE':t},stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=300);o,c=r.stdout,r.returncode
    except subprocess.TimeoutExpired as e:o,c=(e.stdout or b'').decode(errors='replace') if isinstance(e.stdout,bytes) else e.stdout or '','passou de 300 s'
    (d/'saida.txt').write_text(o)
    for f in w.glob('*.png'):shutil.copy(f,d)
    shutil.rmtree(w,ignore_errors=True);bom=c==0 and 'FALHOU' not in o and re.search(r'^ERROS \[\]$',o,re.M);s=round(time.time()-i)
    if bom:print(f'ok     {t} ({s} s)',flush=True)
    else:print(f'FALHOU {t} ({s} s, código {c})\n       '+'\n       '.join([l[:300] for l in o.split('\n') if re.search('FALHOU|Error|ERROS',l)][-6:]),flush=True)
    return bool(bom)
def main():
    a=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);a.add_argument('testes',nargs='*');a.add_argument('--parte');a.add_argument('--cobertura');a.add_argument('--webkit',action='store_true');a=a.parse_args()
    tem={f.stem for f in AQUI.glob('*.py')}-{'roda'}
    if tem!=set(TESTES):sys.exit(f'A lista TESTES, em roda.py, não bate com os arquivos da pasta: {sorted(tem^set(TESTES))}')
    if set(a.testes)-tem:sys.exit(f'Não existe: {sorted(set(a.testes)-tem)}')
    L=sorted(a.testes or TESTES,key=lambda t:-TESTES[t])
    if a.parte=='safari':L=[t for t in L if t in SAFARI]
    elif a.parte:i,n=map(int,a.parte.split('/'));L=reparte([t for t in L if t not in SAFARI],n)[i-1]
    from playwright.sync_api import sync_playwright as P
    if a.webkit or SAFARI&set(L):
        with P() as p:
            if not os.path.exists(p.webkit.executable_path):sys.exit('Falta o motor do Safari. Rode antes: bash testes/navegador/instala-webkit.sh')
    base=pathlib.Path(tempfile.mkdtemp(prefix='trainsmart-'));i=time.time()
    try:
        subprocess.run([sys.executable,str(RAIZ/'fonte/monta.py'),'--sem-login',str(base/'index.html')],check=True)
        (base/'fontes').mkdir();env={**os.environ,'PYTHONPATH':str(AQUI),'RAIZ':str(RAIZ),'FONTES':str(base/'fontes'),'PYTHONDONTWRITEBYTECODE':'1'}
        if a.webkit:env['MOTOR']='webkit'
        if a.cobertura:c=pathlib.Path(a.cobertura).resolve();c.mkdir(parents=True,exist_ok=True);env['COBERTURA']=str(c)
        with F.ThreadPoolExecutor(int(os.environ.get('JUNTOS',6))) as x:R=list(x.map(lambda t:um(t,base,env),L))
    finally:shutil.rmtree(base,ignore_errors=True)
    print(f'{sum(R)} de {len(R)} passaram em {round(time.time()-i)} s');sys.exit(0 if all(R) else 1)
if __name__=='__main__':main()
