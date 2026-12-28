import test from 'node:test';
import assert from 'node:assert/strict';
import {A,poe,igual,local,AGORA,DIA} from './apoio/carrega.mjs';
const H=36e5,tr=(at,t=0,x={})=>({t,at,...x}),co=(w,r,x={})=>({p:'10',w,r,km:6,at:AGORA-w*DIA-r*H,...x});
const dados=x=>({log:[],kg:{},ela:{log:[]},hc:{},ds:{ele:[],ela:[]},...x}),copia=x=>JSON.parse(JSON.stringify(x));

test('dois aparelhos sem internet: o que cada um marcou fica, sem repetir',()=>{
  const b=dados({log:[tr(1e12)]}),l=dados({log:[tr(1e12),tr(1e12+3*DIA,2)]}),r=dados({log:[tr(1e12),tr(1e12+2*DIA,1)]});
  igual(A.junta(b,l,r).log,[tr(1e12),tr(1e12+2*DIA,1),tr(1e12+3*DIA,2)]);igual(A.junta(b,l,r),A.junta(b,r,l));igual(A.junta(b,l,copia(l)),l)});
test('apagar em um aparelho apaga no outro',()=>{
  const b=dados({log:[tr(1e12),tr(1e12+DIA,1)],kg:{_peso:'80',_meta:'75'}}),l=dados({log:[tr(1e12+DIA,1)],kg:{_peso:'80'}});
  igual(A.junta(b,l,copia(b)).log,[tr(1e12+DIA,1)]);igual(A.junta(b,copia(b),l).log,[tr(1e12+DIA,1)]);igual(A.junta(b,l,copia(b)).kg,{_peso:'80'})});
test('apagado de um lado e corrigido do outro: a correção fica',()=>{
  const b=dados({log:[tr(1e12)]}),l=dados(),r=dados({log:[tr(1e12,0,{d:50})]});igual(A.junta(b,l,r).log,[tr(1e12,0,{d:50})]);igual(A.junta(b,r,l).log,[tr(1e12,0,{d:50})])});
test('corrida é a mesma pelo lugar na planilha, não pela hora',()=>{
  const b=dados(),l=dados({ela:{log:[co(0,0,{min:40})]}}),r=dados({ela:{log:[co(0,0,{min:42,at:AGORA-9}),co(0,1)]}}),j=A.junta(b,l,r).ela.log;
  assert.equal(j.length,2);assert.equal(j.filter(x=>x.r===0).length,1);assert.equal(j.find(x=>x.r===0).min,40)});
test('campo mudado: quem mudou vale; se os dois mudaram, vale o aparelho',()=>{
  const b=dados({kg:{_peso:'80',_alt:'170'}}),l=dados({kg:{_peso:'62',_alt:'170'}}),r=dados({kg:{_peso:'80',_alt:'178'}});
  igual(A.junta(b,l,r).kg,{_peso:'62',_alt:'178'});igual(A.junta(b,l,dados({kg:{_peso:'88',_alt:'170'}})).kg,{_peso:'62',_alt:'170'});
  igual(A.junta(b,dados({kg:{_peso:'',_alt:'170'}}),dados({kg:{_peso:'88',_alt:'170'}})).kg,{_peso:'88',_alt:'170'});igual(A.junta(b,dados({kg:{_peso:'88',_alt:'170'}}),dados({kg:{_peso:'',_alt:'170'}})).kg,{_peso:'88',_alt:'170'})});
test('primeiro encontro com a conta: nada se perde, e na dúvida vale a conta',()=>{
  const l=dados({log:[tr(1e12)],kg:{_peso:'62',_nome:'Alex'}}),r=dados({log:[tr(1e12+DIA,1)],kg:{_peso:'80',_alt:'170'}}),j=A.junta(undefined,l,r,true);
  assert.equal(j.log.length,2);igual(j.kg,{_peso:'80',_nome:'Alex',_alt:'170'});
  igual(A.junta({kg:{_peso:'80'}},{kg:{_peso:'80'}},{kg:{}},true).kg,{_peso:'80'}); // a conta sem o campo não apaga o do aparelho
  igual(A.junta(undefined,l,l,true),l)});
test('descanso e carga valem um por dia: fica o último',()=>{
  const d=AGORA;igual(A.junta(undefined,dados({ds:{ele:[d,d-3*DIA],ela:[]}}),dados({ds:{ele:[d+H],ela:[]}})).ds.ele,[d-3*DIA,d+H]);
  igual(A.junta(undefined,dados({hc:{su:[{at:d,kg:10}]}}),dados({hc:{su:[{at:d+H,kg:12},{at:d-2*DIA,kg:8}]}})).hc.su,[{at:d-2*DIA,kg:8},{at:d+H,kg:12}])});
test('pesagens juntam uma a uma, e uma lista quebrada não derruba a junção',()=>{
  igual(A.junta(undefined,dados({kg:{_w:[{at:2,kg:80}]}}),dados({kg:{_w:[{at:1,kg:81}]}})).kg._w,[{at:1,kg:81},{at:2,kg:80}]);
  igual(A.junta(null,dados({log:'x'}),dados({log:[tr(1e12)]})).log,[tr(1e12)]);igual(A.junta(undefined,{m:[0,0,0,0]},{m:[1,0,0,0]},true).m,[1,0,0,0])});
test('juntar é estável: repetir não muda nada, e a ordem das chaves não importa',()=>{
  const b=dados({log:[tr(1e12)]}),l=dados({log:[tr(1e12),tr(1e12+DIA,1)],kg:{a:1,b:2}}),r=dados({log:[],kg:{b:3,a:1}}),j=A.junta(b,l,r);igual(A.junta(j,j,copia(j)),j);igual(A.junta(r,j,r),j);
  assert.ok(A.igual({a:1,b:[{c:2,d:3}]},{b:[{d:3,c:2}],a:1}));assert.ok(!A.igual({a:1},{a:2}));assert.ok(A.igual(undefined,undefined));assert.equal(A.copia(undefined),undefined)});
test('mil registros dos dois lados, em qualquer ordem',()=>{
  const L=Array.from({length:1000},(_,i)=>tr(1e12+i*H,i%5)),l=dados({log:L.filter((_,i)=>i%2)}),r=dados({log:L.filter((_,i)=>i%3).reverse()});igual(A.junta(undefined,l,r).log,L.filter((_,i)=>i%2||i%3))});
test('o que está pendente, guardar e esquecer a conta',()=>{
  poe();assert.equal(A.pendente(),false);A.C={uid:'u'};assert.equal(A.pendente(),true);A.guardaC();assert.equal(JSON.parse(local.getItem('trainsmart1c')).uid,'u');A.put('trainsmart1cb',A.S);assert.equal(A.pendente(),false);
  A.esquece();assert.equal(A.C,null);for(const k of['c','cb','cd'])assert.equal(local.getItem('trainsmart1'+k),null)});
test('dados da nuvem: versão mais nova do app é recusada, vazio é vazio',()=>{
  poe();assert.equal(A.lerN(null),null);assert.equal(A.lerN({v:1,dados:JSON.stringify({log:[tr(1e12)]})}).log.length,1);assert.throws(()=>A.lerN({v:2,dados:'{}'}),e=>e.code==='versao');assert.equal(A.falha('x').code,'x')});
test('conta em dia vale por 7 dias',()=>{
  poe();assert.equal(A.contaOk(),false);A.C={em:AGORA-DIA};assert.equal(A.contaOk(),true);A.C={em:AGORA-8*DIA};assert.equal(A.contaOk(),false);A.C={};assert.equal(A.contaOk(),false);A.C={em:AGORA,erro:'entrar'};assert.equal(A.contaOk(),false)});
test('nome sugerido na conta nova',()=>{
  poe({kg:{_nome:'Alex'}});assert.equal(A.nomeQ({uid:'u',nome:'Ana'}),'Ana');assert.equal(A.nomeQ({uid:'u',nome:'Maria Fernanda de Souza Lima'}),'Maria');assert.equal(A.nomeQ({uid:'u'}),'Alex');A.put('trainsmart1cd','outra');assert.equal(A.nomeQ({uid:'u',nome:''}),'');A.put('trainsmart1cd','u');assert.equal(A.nomeQ({uid:'u'}),'Alex');
  assert.equal(A.okNome(''),true);A.C={uid:'u'};assert.equal(A.okNome(''),false);assert.equal(A.okNome('Ana'),true)});
test('e-mail e contagem do que há no aparelho',()=>{
  for(const e of['ana@example.com','a.b+c@example.com'])assert.ok(A.okE(e));for(const e of['ana','ana@x','a b@example.com',''])assert.ok(!A.okE(e));
  poe();assert.equal(A.marcas(),false);poe({kg:{_w:[{at:1,kg:80}]}});assert.equal(A.marcas(),true);poe({log:[tr(AGORA)]});assert.equal(A.marcas(),true);assert.equal(A.contas(),'1 treino e 0 corridas')});
test('estatística só sai com autorização, e uma falha nela não atrapalha',()=>{
  const v=[];poe();A.med={evento:(...a)=>v.push(a)};A.mede('x',{});assert.equal(v.length,0);A.put('trainsmart1an',true);A.mede('x',{a:1});igual(v,[['x',{a:1}]]);A.med={evento:()=>{throw new Error}};A.mede('y');A.med=null;A.mede('z');assert.equal(v.length,1)});
