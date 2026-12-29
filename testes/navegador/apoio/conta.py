"""Liga a conta no app com uma nuvem de mentira, para conferir telas e respostas de erro que o emulador do Firebase não provoca.
O login e a sincronização de verdade ficam em testes/conta.

    g=pg(antes=nuvem())                     com estatísticas e reCAPTCHA na configuração, como no site
    falha(g,troca='unavailable')            as próximas chamadas a troca() falham com esse código
    window.DEMORA={troca:1500}              troca() demora 1500 ms. Com uma promessa, espera por ela
A nuvem fica em localStorage.nv: {contas, docs, eu}."""
import json
CFG={'apiKey':'demo','authDomain':'demo.example.com','projectId':'demo','appId':'x','measurementId':'G-TESTE','recaptcha':'chave-de-teste'}
NUVEM="""const le=()=>JSON.parse(localStorage.nv||'{"contas":{},"docs":{},"eu":null}'),muda=f=>{const n=le(),r=f(n);localStorage.nv=JSON.stringify(n);return r};
const vai=async n=>{const d=window.DEMORA?.[n]??10;await(d.then?d:new Promise(r=>setTimeout(r,d)));const c=(window.FALHA||{})[n];if(c)throw Object.assign(new Error(c),{code:c})};
const pub=u=>u&&{uid:u.uid,email:u.email,nome:u.nome||'',google:!!u.google,ok:!!u.ok},entra=(n,m)=>{n.eu=m;return pub(n.contas[m])};
const nova=(n,m,x)=>n.contas[m]??={uid:'u'+(Object.keys(n.contas).length+1),email:m,...x};
export const abre=async()=>{await vai('abre');return{
  quem:async()=>{await vai('quem');const n=le();return pub(n.contas[n.eu])||null},
  entrar:async m=>{await vai('entrar');return muda(n=>entra(n,m))},
  criar:async m=>{await vai('criar');return muda(n=>{nova(n,m);return entra(n,m)})},
  google:async()=>{await vai('google');return muda(n=>{const g=window.GOOGLE||{email:'exemplo.google@email.com',nome:'Alex'};nova(n,g.email,{...g,google:true,ok:true});return entra(n,g.email)})},
  recuperar:()=>vai('recuperar'),confirma:()=>vai('confirma'),sair:async()=>{await vai('sair');muda(n=>{n.eu=null})},
  excluir:async uid=>{await vai('excluir');muda(n=>{delete n.docs[uid];for(const m in n.contas)if(n.contas[m].uid===uid)delete n.contas[m];n.eu=null})},
  ler:async uid=>{await vai('ler');return le().docs[uid]||null},
  troca:async(uid,f)=>{await vai('troca');return muda(n=>{const a=n.docs[uid]||null,d=f(a);return d?n.docs[uid]={...d,rev:(a?.rev||0)+1}:a})}}}"""
MEDIDA="export const abre=async()=>({liga:v=>(window.MED??=[]).push(['liga',v]),evento:(n,p)=>(window.MED??=[]).push([n,p])})"
def nuvem(**cfg):
    c={k:v for k,v in {**CFG,**cfg}.items() if v}
    def antes(g):
        g.route('**/index.html',lambda r:r.fulfill(body=open('index.html').read().replace('/*FIREBASE*/null/*FIM*/',json.dumps(c)),content_type='text/html; charset=utf-8'))
        modulo=lambda t:lambda r:r.fulfill(body=t,content_type='text/javascript')
        g.route('**/nuvem.js',modulo(NUVEM));g.route('**/medida.js',modulo(MEDIDA))
    return antes
def falha(g,**k):g.evaluate('f=>{window.FALHA=f}',k)
