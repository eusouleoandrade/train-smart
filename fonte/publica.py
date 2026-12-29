# monta a versão do GitHub Pages: tudo local, para abrir sem internet
import re,hashlib,json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# onde cada arquivo fica no repositório. index.html, sw.js, manifest.webmanifest e versao.json ficam na raiz: o endereço do app, o uso sem internet e a atualização de quem já instalou dependem disso
ICONES,FONTES,JS='assets/icones/','assets/fontes/','assets/js/'
D=os.environ.get('SITE','..').rstrip('/')+'/';s=open('index.html').read()
# versão: sobe o último número sempre que o conteúdo muda; --menor e --maior sobem os outros
import sys,datetime
BASE='index.html';VJ=D+'versao.json'
j=json.load(open(VJ)) if os.path.exists(VJ) else {'v':[1,0,-1],'h':'','cru':''}
if '__VERSAO__' in s:
    h=hashlib.sha1((s+ICONES+FONTES+JS).encode()).hexdigest()
    if h!=j['h']:
        a,b,c=j['v'];j['v']=[a+1,0,0] if '--maior' in sys.argv else [a,b+1,0] if '--menor' in sys.argv else [a,b,c+1]
        d=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3)));M='jan. fev. mar. abr. maio jun. jul. ago. set. out. nov. dez.'.split();j['d']=f"{d.day} de {M[d.month-1]} de {d.year}";j['h']=h;json.dump(j,open(VJ,'w'))
    s=s.replace('__VERSAO__','.'.join(map(str,j['v']))).replace('__VDATA__',j['d']);open(BASE,'w').write(s)
VS='.'.join(map(str,j['v']))
def r(a,b):
    global s
    assert s.count(a)==1,(a[:80],s.count(a)); s=s.replace(a,b)
ff=''.join(f"@font-face{{font-family:'{n}';font-weight:{w};font-display:swap;src:url({FONTES}{f}-latin-{w}-normal.woff2) format('woff2')}}" for n,f,W in(('Barlow','barlow',(400,500,600,700)),('Barlow Condensed','barlow-condensed',(600,700))) for w in W)
s,n=re.subn(r'<link rel="stylesheet" href="https://fonts[^>]*>',f'<style>{ff}</style>',s);assert n==1
s,n=re.subn(r'<link rel="icon" type="image/svg\+xml" href="data:[^>]*>','',s);assert n==1
r('https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js',JS+'three.min.js')
s=re.sub(r'<meta name="claude:search"[^>]*>\n?','',s)
head='''<meta name="description" content="Treino com halteres, corrida, dieta e progresso em um app que funciona sem internet.">
<meta property="og:title" content="TrainSmart"><meta property="og:description" content="Treino com halteres, corrida, dieta e progresso."><meta property="og:type" content="website"><meta property="og:url" content="https://eusouleoandrade.github.io/train-smart/"><meta property="og:image" content="https://eusouleoandrade.github.io/train-smart/ICONES/icon-512.png">
<link rel="icon" href="ICONES/favicon-32.png" sizes="32x32"><link rel="icon" href="ICONES/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="ICONES/icon-180.png"><link rel="manifest" href="manifest.webmanifest"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="TrainSmart"><meta name="theme-color" content="#d93f1d">
'''.replace('ICONES/',ICONES)
r('<meta name="viewport"',head+'<meta name="viewport"')
r('</script></body></html>',"</script>\n<script>navigator.storage?.persist?.().catch(()=>{});navigator.serviceWorker?.register('sw.js').catch(()=>{})</script></body></html>")
for n in('nuvem.js','medida.js'):r(f"import('./{n}')",f"import('./{JS}{n}')")
open(D+'index.html','w').write(s)
m=json.load(open(D+'manifest.webmanifest'));m.update(id='./',description='Treino, corrida, dieta e progresso.',categories=['fitness','health'],icons=[{'src':ICONES+'icon-192.png','sizes':'192x192','type':'image/png'},{'src':ICONES+'icon-512.png','sizes':'512x512','type':'image/png'},{'src':ICONES+'icon-maskable-512.png','sizes':'512x512','type':'image/png','purpose':'maskable'}])
json.dump(m,open(D+'manifest.webmanifest','w'),ensure_ascii=False,indent=2)
CONTA=os.path.exists('src/firebase.json')
if CONTA:
    assert 'E-mail do TrainSmart: a definir' not in s,'Falta o e-mail de contato: troque CONTATO em src/conta.js'
    import shutil;assert '"emulador"' not in open('src/firebase.json').read();[shutil.copy(n,D+JS+n) for n in('nuvem.js','medida.js')]
F=['index.html',*(JS+n for n in('three.min.js',*(('nuvem.js','medida.js') if CONTA else ()))),'manifest.webmanifest',*(ICONES+n for n in('favicon.svg','favicon-32.png','icon-180.png','icon-192.png','icon-512.png'))]+[FONTES+f for f in sorted(os.listdir(D+FONTES)) if f.endswith('woff2')]
v=hashlib.sha1(b''.join(open(D+f,'rb').read() for f in F)).hexdigest()[:10]
open(D+'sw.js','w').write(f"""// TrainSmart {VS}
// Guarda o app no aparelho para abrir sem internet. A versão muda sozinha a cada publicação.
const V='trainsmart-{v}',ARQ={json.dumps(['./']+F[1:])};
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(ARQ.map(u=>new Request(u,{{cache:'reload'}})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('trainsmart-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{{
  const q=e.request;if(q.method!=='GET'||new URL(q.url).origin!==location.origin)return;
  // página: tenta a versão nova por 3 segundos e, sem resposta, abre a guardada
  if(q.mode==='navigate'){{e.respondWith((async()=>{{const c=await caches.open(V),g=await c.match('./');
    const rede=fetch(q).then(r=>{{if(r.ok&&new URL(q.url).pathname===new URL('./',location).pathname)c.put('./',r.clone());return r}});
    if(!g)return rede;rede.catch(()=>{{}});return Promise.race([rede.then(r=>r.ok?r:g,()=>g),new Promise(k=>setTimeout(()=>k(g),3000))])}})());return}}
  // página aberta desde antes da 1.4.2 ainda pede estes arquivos na raiz
  const a=new URL(q.url).pathname.match(/\\/train-smart\\/((?:three\\.min|nuvem|medida)\\.js)$/);
  e.respondWith(caches.match(a?'./{JS}'+a[1]:q,{{ignoreSearch:true}}).then(r=>r||fetch(q)))
}});
""");print('TrainSmart',VS,'cache',v,'arquivos',len(F))
