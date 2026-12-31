// Lê o JavaScript do app como ele é publicado e separa os cálculos (funções que não dependem da tela).
import {execFileSync} from 'node:child_process';
import {createRequire} from 'node:module';
import {mkdtempSync,readFileSync,rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join,resolve,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
export const RAIZ=resolve(dirname(fileURLToPath(import.meta.url)),'../../..');
export const acorn=createRequire(import.meta.url)(join(RAIZ,'fonte/terceiros/acorn.js'));

// o texto do maior <script> da página: é o app; os outros só preparam o tema e a abertura
export const scriptDe=html=>[...html.matchAll(/<script>([^]*?)<\/script>/g)].map(m=>m[1]).sort((a,b)=>b.length-a.length)[0];
export const montaApp=()=>{
  const d=mkdtempSync(join(tmpdir(),'trainsmart-'));
  try{const f=join(d,'index.html');execFileSync('python3',[join(RAIZ,'fonte/monta.py'),'--sem-login',f],{stdio:['ignore','ignore','inherit']});return scriptDe(readFileSync(f,'utf8'))}
  finally{rmSync(d,{recursive:true,force:true})}
};
export const filhos=function*(n){for(const c in n){const v=n[c];if(Array.isArray(v)){for(const x of v)if(x&&typeof x.type==='string')yield x}else if(v&&typeof v.type==='string')yield v}};
export const ehFuncao=n=>/^(Arrow)?Function(Expression|Declaration)$/.test(n.type);

// nomes de fora usados em um trecho. Um nome local igual a um global conta como uso: no máximo, traz código a mais
const usa=(n,out=new Set)=>{
  if(n.type==='Identifier')out.add(n.name);
  else if(n.type==='MemberExpression'){usa(n.object,out);if(n.computed)usa(n.property,out)}
  else if(n.type==='Property'){if(n.computed)usa(n.key,out);usa(n.value,out)}
  else for(const f of filhos(n))usa(f,out);
  return out};
// nomes criados dentro do próprio trecho (parâmetros e variáveis): não são os de fora
const locais=(n,out=new Set)=>{if(ehFuncao(n))n.params.forEach(p=>nomesDe(p).forEach(x=>out.add(x)));if(n.type==='VariableDeclarator')nomesDe(n.id).forEach(x=>out.add(x));for(const f of filhos(n))locais(f,out);return out};
const deFora=n=>{const u=usa(n);for(const x of locais(n))u.delete(x);return u};
const nomesDe=(p,out=[])=>{if(p.type==='Identifier')out.push(p.name);else if(p.type==='AssignmentPattern')nomesDe(p.left,out);else if(p.type==='Property')nomesDe(p.value,out);else if(p.type==='RestElement')nomesDe(p.argument,out);else for(const f of filhos(p))nomesDe(f,out);return out};

const TELA=new Set(['$','qa','on','app','document','window','root','navigator','history','location','scrollTo','innerWidth','innerHeight','addEventListener','requestAnimationFrame','matchMedia','THREE','Audio','AudioContext','URL','Blob','MediaMetadata','setTimeout','clearTimeout','fetch','caches','getComputedStyle','MutationObserver','Path2D','ac','au']);
export const analisa=js=>{
  const ast=acorn.parse(js,{ecmaVersion:'latest',sourceType:'script',allowAwaitOutsideFunction:true});
  // cada declaração do nível de cima, com o que ela define e o que ela usa
  const itens=[];
  const corpo=ast.body.length===1&&ast.body[0].type==='BlockStatement'?ast.body[0].body:ast.body; // o app inteiro fica dentro de { }
  for(const n of corpo){
    if(n.type==='VariableDeclaration')for(const d of n.declarations)itens.push({no:d,pai:n,nomes:nomesDe(d.id),usos:d.init?deFora(d.init):new Set,fn:!!d.init&&ehFuncao(d.init)});
    else if(n.type==='FunctionDeclaration')itens.push({no:n,pai:n,nomes:[n.id.name],usos:deFora(n),fn:true});
    else itens.push({no:n,pai:n,nomes:[],usos:deFora(n),solto:true});
  }
  const dono=new Map;for(const i of itens)for(const x of i.nomes)dono.set(x,i);
  const tela=new Map; // item -> depende da tela?
  const naTela=(i,visto=new Set)=>{if(tela.has(i))return tela.get(i);if(visto.has(i))return false;visto.add(i);
    const r=i.nomes.some(x=>TELA.has(x))||[...i.usos].some(u=>TELA.has(u)&&!i.nomes.includes(u)||dono.has(u)&&dono.get(u)!==i&&naTela(dono.get(u),visto));
    if(visto.values().next().value===i||r)tela.set(i,r);return r};
  for(const i of itens)i.tela=naTela(i);
  // desenha: escreve HTML ou SVG, direto ou por meio de outra função
  const html=new Map;const poeHtml=(i,visto=new Set)=>{if(html.has(i))return html.get(i);if(visto.has(i))return false;visto.add(i);
    const r=/<\/?[a-z][\w-]*[\s>$]/i.test(js.slice(i.no.start,i.no.end))||[...i.usos].some(u=>dono.get(u)?.fn&&dono.get(u)!==i&&poeHtml(dono.get(u),visto));if(visto.values().next().value===i||r)html.set(i,r);return r};
  for(const i of itens)i.desenha=i.fn&&poeHtml(i);
  for(const i of itens)i.calculo=i.fn&&!i.tela&&!i.desenha;
  return{ast,itens,dono}};

// só os cálculos e o que eles precisam, com o resto trocado por espaços: cada função continua na posição original,
// e a cobertura medida aqui se soma à dos testes do navegador
export const soCalculos=js=>{
  const{itens,dono}=analisa(js),fica=new Set,puxa=i=>{if(fica.has(i))return;fica.add(i);for(const u of i.usos)if(dono.has(u))puxa(dono.get(u))};
  itens.filter(i=>i.calculo).forEach(puxa);
  // comandos soltos que completam os dados, como Object.assign(MIN,...)
  const completa=i=>{const c=i.no.expression,a=c?.type==='CallExpression'&&c.callee.object?.name==='Object'&&c.callee.property.name==='assign'&&c.arguments[0].name;return!!a&&fica.has(dono.get(a))};
  for(const i of itens)if(i.solto&&!i.tela&&completa(i))puxa(i);
  for(const i of itens)if(i.solto&&!i.tela&&[...i.usos].some(u=>dono.has(u))&&[...i.usos].every(u=>!dono.has(u)||fica.has(dono.get(u))))fica.add(i);
  const s=[...js].length===js.length?js.split(''):Array.from({length:js.length},(_,k)=>js[k]),o=s.map(c=>c==='\n'?c:' ');
  const copia=(a,b)=>{for(let k=a;k<b;k++)o[k]=s[k]};
  for(const i of fica){copia(i.no.start,i.no.end);if(i.pai!==i.no){copia(i.pai.start,i.pai.start+i.pai.kind.length)}}
  // const vira let, do mesmo tamanho, para um teste poder trocar um valor fixo, como a data da versão
  for(const i of fica)if(i.pai.kind==='const')'let  '.split('').forEach((c,k)=>{o[i.pai.start+k]=c});
  // vírgulas entre as declarações que ficaram na mesma linha de const ou let
  const porPai=Map.groupBy([...fica].filter(i=>i.pai!==i.no),i=>i.pai);
  for(const[p,L]of porPai){L.sort((a,b)=>a.no.start-b.no.start);L.slice(1).forEach(i=>{let k=i.no.start-1;while(s[k]!==',')k--;o[k]=','});if(s[p.end-1]===';')o[p.end-1]=';'}
  return{js:o.join(''),nomes:itens.filter(i=>i.calculo).map(i=>i.nomes[0])}};
