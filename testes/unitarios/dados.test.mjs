import test from 'node:test';
import assert from 'node:assert/strict';
import {A,poe,igual,local,js1,AGORA,DIA} from './apoio/carrega.mjs';

test('dados vazios ou estragados viram dados válidos',()=>{
  poe();for(const x of[null,undefined,5,'x',[],{log:'x',kg:5,ela:7,m:[99,0,0,0],sw:[],ds:3}]){const s=A.clean(x);igual([s.log,s.ela.log,s.m,s.ds.ele],[[],[],[0,0,0,0],[]]);assert.equal(s.um,true)}});
test('registros impossíveis saem, e ficam os 1000 últimos treinos',()=>{
  const L=Array.from({length:1200},(_,i)=>({t:i%5,at:i+1}));igual(A.clean({log:[null,{t:9,at:1},{t:0},...L]}).log,L.slice(-1000));
  igual(A.clean({ela:{log:[null,{w:12,r:0,at:1},{w:0,r:4,at:1},{w:-1,r:0,at:1},{w:0,r:0},{w:11,r:3,at:1}]}}).ela.log,[{w:11,r:3,at:1}]);igual(A.dias([1,0,-1,'x',5]),[1,5]);igual(A.dias('x'),[]);assert.equal(A.dias(Array(500).fill(1)).length,400)});
test('limpar não muda o que já está limpo, nem o original',()=>{
  const o={log:[{t:1,at:5}],kg:{_peso:'80'},es:true,ela:{log:[],lv:'7:00'}},t=JSON.stringify(o),s=A.clean(o);assert.equal(JSON.stringify(o),t);igual(A.clean(s),s);assert.equal(s.es,true);assert.equal('es'in A.clean({es:1}),false)});
test('uma pessoa por aparelho: o cadastro antigo, separado por plano, se junta',()=>{
  igual((s=>[s.kg._peso,s.ela.kg,s.kg._sx,s.ela.nome])(A.clean({kg:{_peso:'80',_nome:'Alex'}})),['80','80','m','Alex']);
  const dois={kg:{_peso:'80'},ela:{kg:'60'}};assert.equal(A.clean(dois).kg._peso,'80');assert.equal(A.clean({...dois,ela:{kg:'60',log:[{w:0,r:0,at:1}]}}).kg._peso,'60'); // vale o plano mais usado
  assert.equal(A.clean({kg:{_peso:'80',_alt:'170'},ela:{log:[{w:0,r:0,at:1}]}}).ela.alt,'170');igual(A.clean({um:true,kg:{_peso:'80'},ela:{kg:'60'}}).ela.kg,'60')});
test('cadastro antigo sem o sexo: vale o plano que tinha peso, e o mais usado quando os dois tinham',()=>{
  const sx=o=>{const s=A.clean(o);return[s.kg._peso,s.kg._sx,s.ela.sx]},cor={w:0,r:0,at:1};
  igual(sx({ela:{kg:'60'}}),['60','f','f']);igual(sx({ela:{kg:'60',log:[cor]}}),['60','f','f']);igual(sx({kg:{_peso:'80'}}),['80','m','m']);
  igual(sx({kg:{_peso:'80'},ela:{kg:'60'}}),['80','m','m']);igual(sx({kg:{_peso:'80'},ela:{kg:'60',log:[cor]}}),['60','f','f']);igual(sx({ela:{kg:'60',sx:'m'}}),['60','m','m']);igual(sx({}),[undefined,undefined,undefined])});
test('descansos dos dois planos se juntam, um por dia',()=>{igual(A.clean({ds:{ele:[AGORA],ela:[AGORA+36e5,AGORA-DIA]}}).ds,{ele:[AGORA-DIA,AGORA],ela:[],no:{}})});
test('cardápio de versões antigas',()=>{
  poe();igual(A.oldM(),[0,0,0,0]);A.put('trainsmart1d',[1,1,2]);igual(A.oldM(),[4,2,0,3]);A.put('trainsmart1d',[1,1,3,2]);igual(A.oldM(),[4,2,3,3]);A.put('trainsmart1d','x');igual(A.oldM(),[0,0,0,0]);A.put('trainsmart1d2',[1,2,3,4]);igual(A.oldM(),[1,2,3,4]);A.put('trainsmart1d2',[99,0,0,0]);igual(A.oldM(),[0,0,0,0]);
  assert.ok(A.okM([0,0,0,0]));assert.ok(!A.okM([0,0,0]));assert.ok(!A.okM('x'))});
test('treino em andamento de versão antiga: a escada mudou de lugar',()=>{
  igual((u=>[u.ticks,u.ok])(A.cleanU({t:0,ticks:{1:2,3:1,4:3},ok:{0:1,4:1}})),[{1:2,3:3},{0:1,3:1}]);igual(A.cleanU({t:0,ticks:{3:1},ok:{3:1}}).ok,{});igual(A.cleanU({t:1,ticks:{3:1,4:1}}).ticks,{3:1,4:1});
  igual(A.cleanU({v:2,t:0,ok:{3:1}}).ok,{3:1});igual(A.cleanU({v:2,s:2}).ok,{0:1,1:1})}); // sem a marca das etapas, valem as anteriores
test('treino em andamento: limites e descanso',()=>{
  const u=A.cleanU(null);igual(u,{v:2,t:0,s:0,rp:{},pl:{},ticks:{},st:0,ok:{}});assert.equal(A.cleanU({s:99,v:2}).s,5);assert.equal(A.cleanU({t:9}).t,0);igual(A.cleanU({v:2,de:{a:1.5,s:2,m:'x',e:7}}).de,{a:1,s:2,m:0,e:7});igual(A.cleanU({v:2,de:{a:0}}).de,{a:0,s:0,m:0,e:0});assert.equal('de'in A.cleanU({v:2,de:{a:-1}}),false);igual(A.cleanU({v:2,cd:{km:4}}).cd,{km:4});assert.equal(A.cleanU({st:5}).st,5)});
test('cadastro igual nos dois planos: mudou em um, muda no outro',()=>{
  poe();A.espelha(s=>{s.kg._peso='81'})(A.S);assert.equal(A.S.ela.kg,'81');A.espelha(s=>{s.ela.alt='171'})(A.S);assert.equal(A.S.kg._alt,'171');A.espelha(()=>{})(A.S);
  poe({um:false,kg:{_peso:'80'},ela:{kg:'60'}});A.S.um=false;A.espelha(s=>{s.kg._peso='82'})(A.S);assert.notEqual(A.S.ela.kg,'82')});
test('sexo do cadastro, ou o do plano',()=>{poe({kg:{_sx:'f'}});assert.equal(A.SX(),'f');poe({um:true,ela:{sx:'m'}});assert.equal(A.SX(),'m');poe();assert.equal(A.SX('ela'),'f');assert.equal(A.SX('ele'),'m')});
test('gravação no aparelho: ida e volta, e sem travar quando não dá',()=>{
  poe();assert.equal(A.put('k',{a:1}),true);igual(A.get('k'),{a:1});A.delK('k');assert.equal(A.get('k'),null);local.setItem('k','{quebrado');assert.equal(A.get('k'),null);
  const{setItem,removeItem}=local;local.setItem=local.removeItem=()=>{throw new Error('cheio')};assert.equal(A.put('k',1),false);A.delK('k');Object.assign(local,{setItem,removeItem})});
test('trocar de treino guarda o que estava em andamento',()=>{
  poe({},{U:{v:2,t:0,ok:{0:1}}});A.useT(0);assert.equal(A.U.t,0);A.useT(2);assert.equal(A.U.t,2);igual(A.UA[0].ok,{0:1});igual(A.get('trainsmart1ua')[0].ok,{0:1});A.useT(0);igual(A.U.ok,{0:1});assert.equal(A.prog(0),true);assert.equal(A.prog(2),false);assert.equal(A.prog(4),false)});
test('conta do Claude: grava em fila e avisa quando falha',async()=>{
  poe({kg:{_peso:'80'}});const g=[];A.ref={set:async v=>{g.push(v)}};A.push();await A.chain;assert.equal(g[0].kg._peso,'80');assert.equal(A.cloud,'');A.ref={set:async()=>{throw new Error}};A.push();await A.chain;assert.match(A.cloud,/Não consegui salvar/);A.cloud=''});
test('backup restaurado: textos sem marcas de HTML, menos as anotações',()=>{
  igual(A.limpa({a:'<b>"x"</b>',nt:'5 < 6 & "ok"',l:['<i>',1,null],'a b':1,o:{z:true,nt:{q:'<b>'}}}),{a:'bx/b',nt:'5 < 6 & "ok"',l:['i',1,null],o:{z:true,nt:{q:'<b>'}}});
  assert.equal(js1('Object.keys(limpa(JSON.parse(\'{"__proto__":{"x":1},"b":2}\'))).join()'),'b')});
test('textos trocáveis de língua: acha cada um uma vez, mesmo com voltas',()=>{
  const k=Object.keys(A.DICT)[0],n=A.TXT.length,o={x:k,y:'não está no dicionário !',n:3,f:null,s:{z:k},m:'nome'};o.volta=o;A.anota(o);assert.equal(A.TXT.length-n,2);A.anota(null);A.anota('x');assert.equal(A.TXT.length-n,2)});
