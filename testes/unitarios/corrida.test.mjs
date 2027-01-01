import test from 'node:test';
import assert from 'node:assert/strict';
import {A,poe,igual,perto,AGORA,DIA} from './apoio/carrega.mjs';
const METAS=['5','10','15','21'],BL=[...Array(12).keys()],reg=(w,r,x={})=>({p:'10',w,r,km:5,at:AGORA-(48-(w*4+r))*36e5,...x});

test('meta: distância, tempo e o que vale quando falta',()=>{
  poe();assert.equal(A.meta(),'10');assert.equal(A.GT(),60);assert.equal(A.metaT(),'10 km em 1 hora');poe({ela:{gd:'7'}});assert.equal(A.meta(),'10');
  poe({ela:{gd:'5',gt:{5:'25:00'}}});assert.equal(A.GT(),25);assert.equal(A.GP(),5);assert.equal(A.metaT(),'5 km em 25 min');
  poe({ela:{gd:'5',gt:{5:'5:00'}}});assert.equal(A.GT(),Math.round(A.riegel(5)*.97)); // tempo impossível: volta à estimativa
  assert.ok(A.okMeta(50,10));assert.ok(!A.okMeta(0,10));assert.ok(!A.okMeta(27,10));assert.ok(!A.okMeta(121,10))});
test('Riegel: dobrar a distância custa um pouco mais que o dobro',()=>{poe();perto(A.riegel(10),A.T10(),1e-9);perto(A.riegel(20)/A.riegel(10),2**1.06,1e-9)});
test('ritmos: caminham do nível de hoje até a meta, no máximo 10% mais rápido',()=>{
  poe({ela:{lv:'7:40',gt:{10:'40:00'}}});perto(A.TW(0),A.T10(),1e-9);perto(A.TW(11),A.T10()*.9,1e-9);for(const w of BL.slice(1))assert.ok(A.TW(w)<A.TW(w-1));
  const p=A.PC(3);assert.ok(p.t<p.l&&p.l<p.e&&p.e<p.o&&p.o<p.g);perto(A.PC(11).m,4);
  poe({ela:{lv:'5:00',gt:{10:'1:10:00'}}});assert.equal(A.TW(11),A.T10())}); // meta mais lenta que hoje: não piora
test('volume parte do que a pessoa corre e sobe no máximo 10% por bloco',()=>{
  poe();assert.equal(A.VS(),null);assert.equal(A.carga(0),1);for(const v of['-1','201','x']){poe({ela:{vs:v}});assert.equal(A.VS(),null)}
  for(const gd of METAS)for(const vs of['0','5','12','20','35','80'])for(const fq of[3,4]){poe({ela:{gd,vs,fq}});
    const teto=Math.max(9,+vs*1.1);for(const w of BL.slice(0,11)){const f=A.carga(w);assert.ok(f>0&&f<=1);assert.ok(A.cheio(A.G(),w)*f<=teto*1.1**w+1e-6,`${gd} km, ${vs} por semana, bloco ${w+1}`)}}
  poe({ela:{vs:'80'}});assert.equal(A.carga(0,'99'),1);assert.equal(A.kz(10,1,2),10);assert.equal(A.kz(10,.44,2),4.5);assert.equal(A.kz(10,.1,2),2)});
test('treino forte encolhe com o volume, sem sumir',()=>{
  poe();igual(A.QZ('10',0),A.GOAL[10].q[0]);igual(A.QZ('99',0),A.GOAL[10].q[0]);poe({ela:{vs:'5'}});
  for(const m of METAS)for(const w of BL){const[k,n,d,,km]=A.QZ(m,w);assert.ok('tlm'.includes(k)&&n>=1&&d>0&&km>=n*d,`${m} km, bloco ${w+1}`)}});
test('todas as corridas da planilha, ao ar livre e na esteira, nas duas línguas e unidades',()=>{
  for(const LG of['pt','en'])for(const UD of['km','mi'])for(const es of[false,true])for(const vs of['','5','40'])for(const gd of METAS){
    poe({es,ela:{gd,vs,lv:'6:30'}},{LG,UD});
    for(const w of BL)for(const r of[0,1,2,3])for(const alt of r===1?['','d','p','c']:['','c']){const x=A.sess(w,r,gd,alt),t=JSON.stringify(x);
      assert.ok(x.km>0&&x.min>0&&x.how.length>=2,t);assert.doesNotMatch(t,/NaN|undefined|null|Infinity/);
      if(es){assert.doesNotMatch(x.how.join(' '),LG==='en'?/ per (km|mi)/:/ por (km|mi)\b/);assert.equal(x.how.length,A.sess(w,r,gd,alt,false).how.length+(x.cam?1:2))}}}});
test('a prova é no bloco 12, com a distância e o tempo da meta',()=>{
  poe({ela:{gd:'10'}});const x=A.sess(11,3);assert.equal(x.km,10);assert.equal(x.min,60);assert.equal(x.t,'10 km em 1 hora');assert.match(x.how.join(' '),/6:00 por km/);assert.equal(A.sess(11,3,'5').t,'Prova de 5 km');assert.equal(A.sess(0,0,'99').km,A.sess(0,0,'10').km)});
test('troca do treino forte só vale onde existe',()=>{
  poe({ela:{tr:{'10-0':'d','10-3':'d','10-4':'p','10-5':'x'}}});assert.equal(A.altC(0),'d');assert.equal(A.altC(3),'');assert.equal(A.altC(4),'p');assert.equal(A.altC(5),'');assert.equal(A.altC(1),'');assert.match(A.sess(0,1).t,/direto/);assert.match(A.sess(4,1).t,/Progressivo/)});
test('fila: o que falta, a próxima e 3 corridas por bloco',()=>{
  poe({ela:{log:[reg(0,0),reg(0,1),reg(0,2,{p:'5'})]}});igual(A.proxima(),{w:0,r:2});assert.equal(A.pend().length,46);assert.ok(A.feita(0,1));assert.ok(!A.feita(0,2));assert.equal(A.reg(0,0).km,5);assert.equal(A.feitoB(0).length,2);
  poe({ela:{fq:3}});igual(A.rs(),[0,1,3]);assert.equal(A.pend().length,36);poe({ela:{log:BL.flatMap(w=>[0,1,2,3].map(r=>reg(w,r)))}});assert.equal(A.proxima(),null);assert.equal(A.somaKm(A.S.ela.log),240);assert.equal(A.qk({}),0);assert.equal(A.kmS(0),[0,1,2,3].reduce((a,r)=>a+A.sess(0,r).km,0))});
test('conselho para quem corre pouco',()=>{
  poe();assert.equal(A.dicaVS(),'');poe({ela:{vs:'5'}});assert.match(A.dicaVS(),/Com menos de 10 km por semana/);poe({ela:{vs:'12',gd:'21'}});assert.match(A.dicaVS(),/a longa chega só a/);poe({ela:{vs:'40'}});assert.equal(A.dicaVS(),'')});
test('conselho sobre a meta',()=>{
  poe({ela:{gt:{10:'1:10:00'},lv:'6:00'}});assert.match(A.estM(),/Já está no nível/);poe({ela:{gt:{10:'40:00'}}});assert.match(A.estM(),/mais de 10%/);poe({ela:{gt:{10:'1:00:00'},lv:'7:40'}});assert.match(A.estM(),/12 blocos/)});
test('nome guardado em português aparece na língua e na unidade da tela',()=>{
  const N=[['Leve de 6 km','3.7 mi easy'],['Regenerativa de 5 km',''],['Longa de 12 km',''],['Caminhada de 4,5 km','2.8 mi walk'],['Progressivo de 4,5 km',''],['3,5 km direto, forte',''],['Tiros: 6 × 400 m','6 × 400 m'],['Ritmo: 2 × 2 km','1.2 mi'],['Ritmo de meta: 2 × 3 km','1.9 mi'],['5 km em ritmo forte','3.1 mi'],['7 km em ritmo de meta',''],['Prova de 10 km','10K'],['10 km em 1 hora','10K in 1 hour'],['21,1 km em 1h50','half marathon in 1h50']];
  poe();for(const[n]of N)assert.equal(A.nmT({nm:n}),n);assert.equal(A.nmT({w:0,r:0,p:'10'}),A.sess(0,0,'10').t);
  poe({},{LG:'en',UD:'mi'});for(const[n,e]of N){const t=A.nmT({nm:n});assert.ok(t.includes(e),`${n} virou ${t}`);assert.doesNotMatch(t,/undefined|NaN/)}assert.equal(A.nmT({nm:'Nome antigo'}),'Nome antigo');
  poe({},{UD:'mi'});assert.equal(A.nmT({nm:'Leve de 10 km'}),'Leve de 6,2 mi')});
test('linha do registro',()=>{
  poe();assert.equal(A.linha({km:6}),'6 km');assert.equal(A.linha({km:6,min:45,ef:1}),'6 km em 45:00, 7:30/km, moderado');assert.equal(A.linha({km:6,min:45,es:1,ef:0}),'6 km em 45:00, 8 km/h, fácil, na esteira')});
test('dica do ritmo leve, pelas corridas leves mais recentes',()=>{
  const leve=(w,min,ef,x={})=>reg(w,0,{min,ef,...x}),com=(...log)=>poe({ela:{lv:'7:00',log}});
  poe();assert.equal(A.dica(),null);com(leve(0,35,0));assert.equal(A.dica(),null);com(leve(0,30,0),leve(1,30,1));assert.match(A.dica().t,/a 6:00 por km sem esforço/);assert.equal(A.dica().v,6);
  com(leve(0,35,0),leve(1,35,0));assert.equal(A.dica(),null);com(leve(0,40,0),leve(1,40,0));assert.match(A.dica().t,/Ajustar o leve/);assert.equal(A.dica().v,8);com(leve(0,35,2),leve(1,35,3));assert.match(A.dica().t,/pareceram pesadas/);
  com(leve(0,5,0,{km:1}),leve(1,30,0));assert.equal(A.dica(),null)});
test('caminhada no lugar da corrida: o tempo dela, entre 30 e 60 minutos, sem mexer na planilha',()=>{
  poe();const km=A.kmS(0),vs=A.dicaVS();poe({ela:{tr:{'10-0-3':'c','10-0-1':'c','10-0':'d'}}});
  for(const w of BL)for(const r of[0,1,2,3]){const x=A.sess(w,r,'10','c');assert.equal(x.cam,1);assert.ok(x.min>=26&&x.min<=60,`${x.min}`);perto(x.km/x.min*60,5.6,1e-9)}
  assert.equal(A.altC(0,'10',3),'c');assert.equal(A.altC(0),'c');assert.equal(A.altC(0,'10',0),'d');assert.match(A.sess(0,3).t,/^Caminhada de/);assert.match(A.sess(0,0).t,/^Leve/);assert.equal(A.kmS(0),km);assert.equal(A.dicaVS(),vs)});
test('caminhada fica fora dos ritmos e dos quilômetros de corrida, mas cumpre a vez dela',()=>{
  poe({ela:{lv:'7:00',log:[reg(0,0,{cam:1,min:55}),reg(1,0,{cam:1,min:55}),reg(0,1)]}});assert.equal(A.dica(),null);assert.equal(A.somaKm(A.feitoB(0)),5);assert.equal(A.corridas().length,1);assert.equal(A.andadas().length,2);igual(A.proxima(),{w:0,r:2});
  const f=A.feitos()[0];assert.equal(f.cam,1);poe({ela:{log:[reg(0,0,{cam:1,km:5.6})]}});perto(A.feitos()[0].min,60)});
test('caminhada: gasto menor que o da corrida, com inclinação, e tempo até 30 minutos por km',()=>{
  poe({ela:{kg:'70'}});assert.ok(A.rk(5,0,0,1)<A.rk(5));assert.ok(A.rk(5,1,5,1)>A.rk(5,1,0,1));assert.equal(A.lerT('1:10',3,A.limR(1)),70);assert.equal(A.lerT('50:00',5,A.limR(1)),50);assert.ok(A.lerT('1:10',3)<2)});
test('a troca por caminhada fica guardada por corrida, sem apagar as outras escolhas',()=>{
  poe({ela:{tr:{'10-0':'d'}}});A.poeCam(A.S,0,3,1);igual(A.S.ela.tr,{'10-0':'d','10-0-3':'c'});A.poeCam(A.S,0,3,0);igual(A.S.ela.tr,{'10-0':'d'})});
test('corrida livre na planilha: cumpre a vez, soma quilômetros e fica fora do ritmo das leves',()=>{
  poe();const x=A.sess(0,0,'10','v'),o=A.sess(0,0);assert.equal(x.liv,1);assert.equal(x.t,'Atividade livre');assert.equal(x.km,o.km);assert.equal(A.noLugar(0,0),`No lugar de “${o.t}”.`);
  poe({ela:{lv:'7:00',log:[reg(0,0,{liv:1,min:25}),reg(1,0,{liv:1,min:25})]}});assert.equal(A.dica(),null);assert.equal(A.somaKm(A.feitoB(0)),5);assert.equal(A.corridas().length,2);igual(A.proxima(),{w:0,r:1});assert.equal(A.avulsas().length,0)});
test('corrida livre avulsa: entra no que foi feito, sem ocupar a planilha nem a sequência dos treinos',()=>{
  const l=n=>({p:'L'+(AGORA+n),w:0,r:2,km:5,min:27,at:AGORA+n,nm:'Corrida livre',liv:1});poe({log:[{t:0,at:AGORA-DIA}],ela:{log:[l(0),l(1)]}});
  assert.equal(A.avulsas().length,2);assert.equal(A.next(),1);igual(A.proxima(),{w:0,r:0});igual(A.feitos().map(e=>[e.q,e.km]),[['t',0],['r',5],['r',5]]);assert.equal(A.comE().length,3);
  assert.equal(new Set(A.S.ela.log.map(x=>A.itemK('ela.log',x))).size,2); // a junção com a conta não confunde uma com a outra
  assert.equal(A.nmT(l(0)),'Corrida livre');poe({},{LG:'en'});assert.equal(A.nmT(l(0)),'Free run')});
test('caminhada livre: cumpre a meta sem entrar nos números de corrida',()=>{
  const l={p:'L'+AGORA,w:0,r:2,km:4,min:48,at:AGORA,nm:'Caminhada livre',liv:1,cam:1};poe({ela:{log:[l,reg(0,0,{liv:1,cam:1,min:60})]}});assert.equal(A.nmT(l),'Caminhada livre');assert.equal(A.corridas().length,0);assert.equal(A.andadas().length,2);assert.equal(A.avulsas().length,1);igual(A.proxima(),{w:0,r:1});
  const O=A.conta();assert.equal(O['pri-c'].at.length,1);assert.equal(O['pri-r'].at.length,0);assert.equal(O.km5.tem,0);assert.equal(O.seq3.tem,1);poe({},{LG:'en'});assert.equal(A.nmT(l),'Free walk')});
test('corrida livre: o nome da opção e a limpeza do registro',()=>{
  poe();assert.equal(A.altDe({liv:1}),'v');assert.equal(A.altDe({cam:1}),'c');assert.equal(A.altDe({}),undefined);assert.equal(A.altDe(),undefined);igual(Object.keys(A.semV({a:1,b:undefined})),['a']);
  assert.equal(A.tempoR({km:5}),'');assert.equal(A.tempoR({km:5,min:27}),' Em 27:00, a 5:24 por km.');assert.equal(A.tempoR({km:3,min:20,es:1}),' Em 20:00, a 9 km/h.');
  assert.equal(A.ritmoR({km:5}),'');assert.equal(A.ritmoR({km:5,min:27}),'Ritmo médio: 5:24 por km.');assert.equal(A.ritmoR({km:3,min:20},true),'Ritmo médio: 6:40 por km, ou 9 km/h.')});
