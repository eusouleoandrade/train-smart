// Tradução na montagem. O código em src/ continua em português; aqui cada texto vira uma chamada $t(número, valores...).
//   node traduz.js src/en.json < js > js          usado pelo monta.py
//   node traduz.js src/en.json --falta < js       lista os textos sem tradução
// Um texto é o que fica entre duas tags, ou em aria-label, placeholder, title, alt e data-t. Os valores viram {0}, {1}...
const fs=require('fs'),acorn=require('./terceiros/acorn.js'),dic=JSON.parse(fs.readFileSync(process.argv[2],'utf8')),src=fs.readFileSync(0,'utf8'),LISTA=process.argv.includes('--falta');
const EN=dic.textos,FORA=new Set(dic.fora),PALAVRAS=dic.palavras,ids=new Map,PT=[],IN=[],falta=new Map,usados=new Set;
const id=(k,en)=>{const c=k+'\0'+en;if(!ids.has(c)){ids.set(c,PT.length);PT.push(k);IN.push(en)}return ids.get(c)};
const ATTR=/(?:aria-label|placeholder|title|alt|data-t)="$/;
// decide o que fazer com um texto: devolve o inglês, ou null se não é texto
const acha=(k,linha,palavraOk,tag,html)=>{
  if(!/\p{L}/u.test(k.replace(/\{\d+\}/g,'')))return null;
  // o mesmo texto com outro sentido em um título: "Etapas@h2"
  if(tag&&Object.hasOwn(EN,k+'@'+tag)){usados.add(k+'@'+tag);return EN[k+'@'+tag]}
  if(Object.hasOwn(EN,k)){usados.add(k);return EN[k]}
  // palavra solta em minúsculas pode ser código (data-p, id, classe): só traduz as da lista, e onde faz sentido
  if(/^[a-z][\w-]*$/.test(k)){if(palavraOk&&Object.hasOwn(PALAVRAS,k)){usados.add(k);return PALAVRAS[k]}if(html&&!FORA.has(k)&&!falta.has(k))falta.set(k,linha);return null}
  if(FORA.has(k)||/^[#.[][\w-]|="|^[MmLl]-?\d|^https?:|^&#|^data:|[{};]|^\{\d+\}[a-z]?\d*$/.test(k.replace(/\{\d+\}/g,'')))return null;
  if(!falta.has(k))falta.set(k,linha);return null};
const cod=(k,en,args)=>{const n=id(k,en);return args.length?`$t(${n},${args.join(',')})`:`$t(${n})`};
const lin=p=>src.slice(0,p).split('\n').length;
// parte um trecho com marcas (caracteres privados no lugar dos valores) em textos e em código HTML
const parte=(s,linha,ok,html)=>{const out=[];let i=0;const N='\uE000',põe=t=>{if(!t)return;const m=/^([\s]*)([^]*?)([\s]*)$/.exec(t);let c=m[2];const L=[];const k=c.replace(/[\uE000-\uF8FF]/g,q=>{L.push(q.charCodeAt(0)-0xE000);return`{${L.length-1}}`});
    const en=acha(k,linha,ok,/<(h\d)>$/.exec(out.at(-1)?.h||'')?.[1],html);if(en===null)return out.push({h:t});out.push({h:m[1]},{k,en,L},{h:m[3]})};
  if(!html){põe(s);return out}
  while(i<s.length){const a=s.indexOf('<',i),dentro=out.dentro;const b=a<0?s.length:a;põe(s.slice(i,b));if(a<0)break;
    // a tag inteira, olhando os atributos
    let j=a+1,q='',ini=a;for(;j<s.length;j++){const c=s[j];if(q){if(c===q){if(ATTR.test(s.slice(ini,qi+1))){out.push({h:s.slice(ini,qi+1)});põe(s.slice(qi+1,j));ini=j}q=''}}else if(c==='"'){q=c;var qi=j}else if(c==='>'){j++;break}}
    out.push({h:s.slice(ini,j)});i=j}
  return out};
// palavra solta em minúsculas (treino, etapas, peso...) também serve de código. É código em { chave: valor }, menos n e u; em a||'treino'; e no começo de ['etapas','Etapas']
// 'e' sozinho é código (cotovelo, esteira); como palavra, só aparece dentro de HTML
const SO_N=/^(nome|altura|peso|idade|sexo|e)$/,solta=(x,p)=>{if(p.type==='Property')return/^[nu]$/.test(p.key.name);if(SO_N.test(x.value)||p.type==='LogicalExpression')return false;
  return!(p.type==='ArrayExpression'&&p.elements[0]===x&&p.elements.length>1&&p.elements[1].type!=='MemberExpression')};
const esc=s=>s.replace(/\\/g,'\\\\').replace(/`/g,'\\`').replace(/\$\{/g,'\\${');
const gera=(n,pai)=>{ // devolve o código do nó já traduzido
  const troc=[];const anda=(x,p,ch)=>{if(!x||typeof x.type!=='string')return;
    if(x.type==='Literal'&&typeof x.value==='string'){
      if(p.type==='Property'&&p.key===x&&!p.computed||p.type==='MemberExpression'||p.type==='SwitchCase'||p.type==='ImportExpression'||p.type==='BinaryExpression'&&/^[!=]==?$|^in$/.test(p.operator))return;
      const ok=!(p.type==='CallExpression'&&/^(\$|get|put|delK|qa|on|icoB|poeAba|poeH|go|marcaSeg|modo|m|conta)$/.test(p.callee.name||'')||p.type==='CallExpression'&&p.callee.type==='MemberExpression'&&/^(querySelector|setAttribute|toggleAttribute|removeAttribute|hasAttribute|addEventListener|add|remove|toggle|includes|endsWith|startsWith|createElement|split|replace|getContext|colorStop|use|setProperty|contains|insertAdjacentHTML|closest|request)$/.test(p.callee.property.name)&&p.arguments[0]===x);
      if(!ok&&p.callee.name!=='go'&&/\s/.test(x.value)===false&&!Object.hasOwn(EN,x.value))return;
      if(p.type==='CallExpression'&&!ok&&!(p.arguments.indexOf(x)>0))return;
      const html=/<\/?[a-z]/i.test(x.value),P=parte(x.value,lin(x.start),ok&&solta(x,p),html);
      if(!P.some(q=>q.k))return;
      troc.push([x.start,x.end,P.length===3&&!P[0].h&&!P[2].h?cod(P[1].k,P[1].en,[]):'`'+P.map(q=>q.k?'${'+cod(q.k,q.en,[])+'}':esc(q.h)).join('')+'`'+'']);return}
    if(x.type==='TemplateLiteral'){let s='';x.quasis.forEach((q,i)=>{s+=q.value.cooked+(i<x.expressions.length?String.fromCharCode(0xE000+i):'')});
      const A=x.expressions.map(e=>gera(e,x)),html=/<\/?[a-z]/i.test(s),P=parte(s,lin(x.start),true,html);
      const r=t=>esc(t).replace(/[\uE000-\uF8FF]/g,q=>'${'+A[q.charCodeAt(0)-0xE000]+'}');
      troc.push([x.start,x.end,'`'+P.map(q=>q.k?'${'+cod(q.k,q.en,q.L.map(v=>A[v]))+'}':r(q.h)).join('')+'`']);return}
    for(const c in x){const v=x[c];if(c==='type')continue;if(Array.isArray(v))v.forEach(y=>anda(y,x,c));else if(v&&typeof v.type==='string')anda(v,x,c)}};
  anda(n,pai||{type:''});troc.sort((a,b)=>a[0]-b[0]);let o='',p=n.start;for(const[a,b,t]of troc){o+=src.slice(p,a);if(/[\w$]$/.test(o))o+=' ';o+=t;p=b}return o+src.slice(p,n.end)};
const ast=acorn.parse(src,{ecmaVersion:'latest',sourceType:'script',allowAwaitOutsideFunction:true});
const sai=gera(ast);
if(LISTA){for(const[k,l]of falta)console.log(JSON.stringify(k));process.exit()}
if(falta.size){console.error('Sem tradução em src/en.json (ou, se não for texto, em "fora"):');for(const[k,l]of falta)console.error(`  linha ${l}: ${k}`);process.exit(1)}
for(const k of[...Object.keys(EN),...Object.keys(PALAVRAS)])if(!usados.has(k))console.error('sobrando em en.json:',k);
const J=x=>JSON.stringify(x).replace(/<\/script/gi,'<\\/script');
process.stdout.write(sai.replace('/*TEXTOS*/',()=>`const PT=${J(PT)},EN=${J(IN)},TELA0=${J(dic.tela)};`));
