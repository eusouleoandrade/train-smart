// Transforma a cobertura do V8 em funções, ramos e instruções do app.
// Por que não por linha: app.js tem linhas com dezenas de instruções, e uma só executada contaria a linha inteira.
//   função     entrou nela ao menos uma vez
//   ramo       cada lado de um if ou de ? :, e o lado direito de &&, || e ??
//   instrução  cada comando, e cada função de uma expressão só
import {analisa,filhos,ehFuncao} from '../unitarios/apoio/programa.mjs';

export const pontos=js=>{
  const{ast,itens}=analisa(js),P=[],dono=new Map(itens.map(i=>[i.no,i]));
  const linhas=[0];for(let k=0;k<js.length;k++)if(js[k]==='\n')linhas.push(k+1);
  const linha=p=>{let a=0,b=linhas.length;while(b-a>1){const m=a+b>>1;linhas[m]<=p?a=m:b=m}return a+1};
  const anda=(n,item,calc,nome)=>{
    if(dono.has(n)){item=dono.get(n);calc=!!item.calculo;nome=item.nomes[0]||'(início)'}
    const p=(tipo,x,extra={})=>P.push({tipo,ini:x.start,fim:x.end,calc,onde:nome,linha:linha(x.start),...extra});
    if(ehFuncao(n)){p('função',n);if(n.body.type!=='BlockStatement')p('instrução',n.body)}
    else if(/(Statement|Declaration)$/.test(n.type)&&!/^(Block|Empty)/.test(n.type))p('instrução',n);
    if(n.type==='IfStatement'){p('ramo',n.consequent);n.alternate?p('ramo',n.alternate):p('ramo',n,{senao:n.consequent.start,texto:'quando a condição é falsa'})}
    else if(n.type==='ConditionalExpression'){p('ramo',n.consequent);p('ramo',n.alternate)}
    else if(n.type==='LogicalExpression')p('ramo',n.right);
    for(const f of filhos(n))anda(f,item,calc,nome)};
  anda(ast,null,false,'(início)');
  return P};

// contagem do V8 em cada posição: vale o menor trecho que a contém
const conta=funcoes=>{
  const R=[];for(const f of funcoes)for(const r of f.ranges)R.push([r.startOffset,r.endOffset,r.count]);
  R.sort((a,b)=>a[0]-b[0]||b[1]-a[1]);
  return ordem=>{const out=new Map,pilha=[];let k=0;for(const p of ordem){while(k<R.length&&R[k][0]<=p){while(pilha.length&&pilha.at(-1)[1]<=R[k][0])pilha.pop();pilha.push(R[k++])}while(pilha.length&&pilha.at(-1)[1]<=p)pilha.pop();out.set(p,pilha.length?pilha.at(-1)[2]:0)}return out}};
// marca em feito[] os pontos executados. muda(p) leva uma posição daqui à do programa medido
// so(p) deixa de fora o que o programa medido não tem
export const marca=(P,funcoes,feito,muda=p=>p,so=()=>true)=>{
  const pos=[...new Set(P.flatMap(p=>[p.ini,...(p.senao?[p.senao]:[])]).map(muda))].sort((a,b)=>a-b),c=conta(funcoes)(pos),v=p=>c.get(muda(p));
  // a contagem da função é a do trecho dela, que começa na própria função
  P.forEach((p,i)=>{if(!feito[i]&&so(p)&&(p.senao?v(p.ini)>v(p.senao):v(p.ini)>0))feito[i]=1});return feito};

export const TIPOS=['função','ramo','instrução'];
export const resumo=(P,feito,filtro=()=>true)=>Object.fromEntries(TIPOS.map(t=>{const L=P.map((p,i)=>[p,i]).filter(([p])=>p.tipo===t&&filtro(p)),ok=L.filter(([,i])=>feito[i]).length;return[t,{ok,total:L.length,pct:L.length?Math.floor(ok/L.length*1e4)/100:100}]}));
export const faltas=(js,P,feito,filtro=()=>true)=>P.map((p,i)=>[p,i]).filter(([p,i])=>!feito[i]&&filtro(p)).map(([p])=>({tipo:p.tipo,onde:p.onde,linha:p.linha,ini:p.ini,texto:(p.texto?p.texto+': ':'')+js.slice(p.ini,Math.min(p.fim,p.ini+90)).replace(/\s+/g,' ')}));
