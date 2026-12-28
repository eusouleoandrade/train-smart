# gera teste-login/, na raiz do repositório: o app com login, em endereço próprio do site, para testar o Google no iPhone sem mudar o app no ar.
# Usa chaves próprias no aparelho, não lê o histórico do app e não funciona sem internet. Apagar a pasta depois do teste.
import subprocess,shutil,tempfile,os,re
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..');D=os.path.abspath('..');T=tempfile.mkdtemp()
shutil.copytree(D,T+'/site',ignore=shutil.ignore_patterns('.git','teste-login','testes'))
for c in('monta.py','publica.py'):subprocess.run(['python3',c],cwd=T+'/site/fonte',check=True)
s=open(T+'/site/index.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
r("'trainsmart1'","'tsteste1'",2);r("'trainsmart-abertura'","'tsteste-abertura'")
r('<link rel="manifest" href="manifest.webmanifest">','<meta name="robots" content="noindex">');r('content="TrainSmart"><meta name="theme-color"','content="Teste TrainSmart"><meta name="theme-color"')
r("navigator.serviceWorker?.register('sw.js').catch(()=>{})","")
r('url(assets/','url(../assets/',s.count('url(assets/'));r("'assets/js/three.min.js'","'../assets/js/three.min.js'")
for n in('favicon-32.png','favicon.svg','icon-180.png'):r(f'href="assets/icones/{n}"',f'href="../assets/icones/{n}"')
for n in('nuvem.js','medida.js'):r(f"import('./assets/js/{n}')",f"import('./{n}')")
s=re.sub(r'<title>[^<]*','<title>Teste do login do TrainSmart',s,count=1)
r('<header id="bar">','<div style="position:fixed;z-index:98;top:env(safe-area-inset-top);left:50%;translate:-50%;background:#ffd84d;color:#1b1412;font:600 13px/1.6 Barlow,sans-serif;padding:0 12px;border-radius:0 0 10px 10px;pointer-events:none">Página de teste do login</div><header id="bar">')
o=D+'/teste-login';os.makedirs(o,exist_ok=True);open(o+'/index.html','w').write(s)
for n in('nuvem.js','medida.js'):shutil.copy(n,o)
shutil.rmtree(T);print('teste-login pronto',len(s))
