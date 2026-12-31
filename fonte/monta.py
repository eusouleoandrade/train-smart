# junta src/base.html, src/app.css, src/app.js, src/conta.js e src/medalhas/ em index.html
#   python3 monta.py                 versão normal. Com src/firebase.json, o login aparece; sem ele, o app fica como antes
#   python3 monta.py --previa ARQ    prévia com servidor simulado (src/simulado.html), gravada em ARQ. Nunca publicar no site
#   python3 monta.py --sem-login ARQ versão sem a conta, gravada em ARQ. É a que os testes do navegador usam
import subprocess,sys,os,json
def junta(s,m,t):
    assert s.count(m)==1,m;return s.replace(m,t)
PREVIA='--previa' in sys.argv;SEM='--sem-login' in sys.argv;saida=os.path.abspath(sys.argv[-1]) if PREVIA or SEM else 'index.html'
os.chdir(os.path.dirname(os.path.abspath(__file__)))
js=junta(open('src/app.js').read(),'/*CONTA*/',open('src/conta.js').read());js=junta(js,'/*MEDALHAS*/',''.join(open(f'src/medalhas/{x}.js').read() for x in('regras','desenho','tres-d','tela')))
# as duas línguas entram aqui: ver traduz.js e src/en.json
js=subprocess.run(['node','traduz.js','src/en.json'],input=js,text=True,check=True,stdout=subprocess.PIPE).stdout
if not PREVIA and not SEM and os.path.exists('src/firebase.json'):js=junta(js,'/*FIREBASE*/null/*FIM*/',json.dumps(json.load(open('src/firebase.json'))))
s=open('src/base.html').read()
if PREVIA:
    js=junta(js,"localStorage.getItem(k))}catch{return null}},put=","PREVIA.getItem(k))}catch{return null}},put=")
    js=junta(js,"{localStorage.setItem(k,JSON.stringify(v));return true}","{PREVIA.setItem(k,JSON.stringify(v));return true}");js=junta(js,'delK=k=>{try{localStorage.','delK=k=>{try{PREVIA.')
    js=js.rstrip();assert js.endswith('}');js=js[:-1]+open('src/simulado-troca.js').read()+'}'
    s=junta(s,'<header id="bar">',open('src/simulado.html').read()+'<header id="bar">')
for m,t in(('/*CSS*/',open('src/app.css').read()+open('src/medalhas/medalhas.css').read()),('/*JS*/',js)):s=junta(s,m,t)
subprocess.run(['node','--check','-'],input=js,text=True,check=True)
open(saida,'w').write(s);print('montado',saida,len(s))
