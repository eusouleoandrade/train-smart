#!/usr/bin/env node
// Junta o que os testes executaram e mostra a cobertura.
//   node testes/cobertura/relatorio.mjs PASTA            tabela e o que falta
//   node testes/cobertura/relatorio.mjs PASTA --faltas   lista completa do que falta
//   node testes/cobertura/relatorio.mjs PASTA --exige    termina com erro se algum mínimo, em minimos.json, não for atingido
import {readFileSync,readdirSync,existsSync,appendFileSync,writeFileSync,statSync} from 'node:fs';
import {join,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {gunzipSync} from 'node:zlib';
import {montaApp} from '../unitarios/apoio/programa.mjs';
import {pontos,marca,resumo,faltas,TIPOS} from './medida.mjs';
const AQUI=dirname(fileURLToPath(import.meta.url)),[pasta,...op]=process.argv.slice(2);
const js=montaApp(),P=pontos(js),un=new Uint8Array(P.length),nav=new Uint8Array(P.length),FB=js.indexOf('/*FIREBASE*/');
const arqs=d=>readdirSync(d).flatMap(f=>{const p=join(d,f);return statSync(p).isDirectory()?arqs(p):[p]});
for(const f of arqs(pasta)){
  if(!/\.json(\.gz)?$/.test(f))continue;
  const b=readFileSync(f),d=JSON.parse(f.endsWith('.gz')?gunzipSync(b):b);if(!d.funcoes)continue;
  // com o login ligado, a configuração do Firebase entra no lugar de um null e empurra o que vem depois
  const dif=d.len-js.length;const u=f.includes('unitario-');marca(P,d.funcoes,u?un:nav,p=>p>FB?p+dif:p,u?p=>p.calc:undefined)}
const calc=p=>p.calc,junto=nav.map((v,i)=>v||un[i]),L=[['Cálculos, nos testes unitários',un,calc],['App inteiro, nos testes do navegador',nav,()=>true],['App inteiro, somando os dois',junto,()=>true]];
const f=x=>`${String(x.pct).replace('.',',')}% (${x.ok} de ${x.total})`,R=L.map(([n,v,q])=>[n,resumo(P,v,q)]);
let o='## Cobertura\n\n| | Funções | Ramos | Instruções |\n|---|---|---|---|\n'+R.map(([n,r])=>`| ${n} | ${TIPOS.map(t=>f(r[t])).join(' | ')} |`).join('\n')+'\n';
const FL=[['unitários',faltas(js,P,un,calc)],['navegador',faltas(js,P,nav)]];
for(const[n,q]of FL){const por=new Map;for(const x of q)por.set(x.onde,(por.get(x.onde)||0)+1);
  if(q.length)o+=`\n**Fora dos testes: ${n}** (${q.length} pontos): `+[...por].sort((a,b)=>b[1]-a[1]).slice(0,25).map(([k,v])=>`\`${k}\` ${v}`).join(', ')+(por.size>25?` e mais ${por.size-25} funções`:'')+'\n'
  if(q.length&&q.length<=20)o+=q.map(x=>`- \`${x.onde}\`, ${x.tipo}: \`${x.texto.replace(/`/g,"'")}\`\n`).join('')}
console.log(o);if(process.env.GITHUB_STEP_SUMMARY)appendFileSync(process.env.GITHUB_STEP_SUMMARY,o);
writeFileSync(join(pasta,'faltas.txt'),FL.map(([n,q])=>`# ${n}\n`+q.map(x=>`${x.onde} (linha ${x.linha}), ${x.tipo}: ${x.texto}`).join('\n')).join('\n\n')+'\n');
if(op.includes('--faltas'))console.log(readFileSync(join(pasta,'faltas.txt'),'utf8'));
if(op.includes('--exige')&&existsSync(join(AQUI,'minimos.json'))){const m=JSON.parse(readFileSync(join(AQUI,'minimos.json'))),ruim=[];
  for(const[k,i]of[['unitarios',0],['navegador',1]])for(const t of TIPOS)if(R[i][1][t].pct<m[k][t])ruim.push(`${k}, ${t}: ${R[i][1][t].pct}% é menos que ${m[k][t]}%`);
  if(ruim.length){console.error('A cobertura caiu.\n'+ruim.join('\n'));process.exit(1)}}
