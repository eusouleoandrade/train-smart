// Carrega os cálculos do app, sem tela e sem navegador. Uso:
//   import {A,poe,igual} from './apoio/carrega.mjs';
//   poe({kg:{_peso:'80'}});  A.peso()  // 80
process.env.TZ='America/Sao_Paulo';
import {Session} from 'node:inspector';
import {writeFileSync,mkdirSync} from 'node:fs';
import {join} from 'node:path';
import vm from 'node:vm';
import assert from 'node:assert/strict';
import {montaApp,soCalculos} from './programa.mjs';

const js=montaApp(),r=soCalculos(js),PASTA=process.env.COBERTURA,s=new Session;
if(PASTA){s.connect();s.post('Profiler.enable');s.post('Profiler.startPreciseCoverage',{callCount:true,detailed:true})}
const guarda=new Map;
export const local={getItem:k=>guarda.has(k)?guarda.get(k):null,setItem:(k,v)=>{guarda.set(k,String(v))},removeItem:k=>{guarda.delete(k)}};
export const caixa=vm.createContext({localStorage:local,navigator:{onLine:true},btoa});
export const js1=t=>vm.runInContext(t,caixa);
new vm.Script(r.js,{filename:'app.js'}).runInContext(caixa);
export const nomes=r.nomes;
// A.nome lê o valor atual de qualquer nome do app; as funções rodam com os dados que poe() deixou
export const A=new Proxy({},{get:(_,k)=>js1(String(k)),set:(_,k,v)=>{caixa.__v=v;js1(`${String(k)}=__v`);return true}});
const cru=v=>v===undefined?undefined:JSON.parse(JSON.stringify(v));
// dados do app: começa sempre do zero, e o que vier em s completa
export const AGORA=new Date(2026,2,18,10,0,0).getTime(),DIA=864e5; // quarta-feira, 18 de março de 2026
let relogio=AGORA;caixa.__agora=()=>relogio;js1('Date.now=()=>__agora()');
export const hora=t=>{relogio=t};
export const poe=(dados={},{LG='pt',UP='kg',UD='km',U={},UA={}}={})=>{
  relogio=AGORA;guarda.clear();Object.assign(A,{LG,UP,UD});
  caixa.__d=JSON.stringify(dados);js1('S=clean(JSON.parse(__d));UA={}');caixa.__u=JSON.stringify(U);js1('U=cleanU(JSON.parse(__u))');
  caixa.__a=JSON.stringify(UA);js1('for(const[t,u]of Object.entries(JSON.parse(__a)))UA[t]=cleanU({...u,t:+t})');js1("W0='ele';C=null;med=null;nuv=null");return A.S};
export const igual=(a,b,m)=>assert.deepEqual(cru(a),cru(b),m);
export const perto=(a,b,e=.01,m)=>assert.ok(Math.abs(a-b)<=e,m||`${a} deveria ser ${b} (tolerância ${e})`);
if(PASTA)process.on('exit',()=>s.post('Profiler.takePreciseCoverage',(e,x)=>{const f=x.result.filter(q=>q.url==='app.js').flatMap(q=>q.functions);mkdirSync(PASTA,{recursive:true});writeFileSync(join(PASTA,`unitario-${process.pid}.json`),JSON.stringify({len:js.length,funcoes:f}))}));
