import test from 'node:test';
import assert from 'node:assert/strict';
import {A,poe,igual,perto,AGORA,DIA} from './apoio/carrega.mjs';

test('gasto do corpo: Mifflin-St Jeor com pouco movimento',()=>{perto(A.base(80,{alt:180,id:30,sx:'m'}),(800+1125-150+5)*1.35);perto(A.base(60,{alt:165,id:30,sx:'f'}),(600+1031.25-150-161)*1.35)});
test('projeção: desce até a meta, no máximo 1% por semana, e avisa quando não chega',()=>{
  poe({kg:{_peso:'96'}});const o={alt:180,id:33,sx:'m',fq:3,kc:1900},p=A.projeta(96,84,o,1);assert.equal(p.ok,true);assert.equal(p.pts.at(-1),84);p.pts.slice(1).forEach((v,i)=>assert.ok(v<p.pts[i]&&v>=p.pts[i]*.99-1e-9));
  assert.ok(A.projeta(96,84,o,.7).pts.length>p.pts.length);assert.equal(A.projeta(96,84,{...o,kc:5000},1).ok,false);igual(A.projeta(84,84,o,1),{pts:[84],ok:true});
  const lento=A.projeta(250,30,{alt:230,id:18,sx:'m',fq:0,kc:3300},.2);assert.ok(lento.pts.length<=157);assert.equal(lento.ok,false)});
test('campo fora do limite usa o padrão, e pesagens estranhas saem',()=>{
  poe({kg:{_alt:'180',_id:'x',_w:[null,{at:1,kg:80},{at:2,kg:900},{kg:80}]}});assert.equal(A.num('_alt',170,120,230),180);assert.equal(A.num('_id',35,14,99),35);igual(A.pesagens(),[{at:1,kg:80}]);poe({kg:{_w:'x'}});igual(A.pesagens(),[])});
test('datas da projeção',()=>{poe();assert.equal(A.em(1).getTime(),AGORA+7*DIA);assert.equal(A.mes(new Date(AGORA)),'março');assert.equal(A.mes(new Date(AGORA),1),'março de 2026');assert.equal(A.meses(1),1);assert.equal(A.meses(26),6);assert.equal(A.MSN(new Date(AGORA)),'18 de mar');assert.equal(A.SEM7().split(' ').length,7)});
test('dieta: calorias e proteína do dia somam as quatro refeições; a porção segue o peso ou o sexo',()=>{
  poe({kg:{_peso:'80'},m:[1,2,3,4]});assert.equal(A.porcao(),'ele');assert.equal(A.tt('k'),[1,2,3,4].reduce((a,v,i)=>a+A.MENU.ele[i].o[v].k,0));assert.ok(A.tt('p')>50);poe({kg:{_peso:'60'}});assert.equal(A.porcao(),'ela');poe({kg:{_sx:'f'}});assert.equal(A.porcao(),'ela');poe({kg:{_sx:'m'}});assert.equal(A.porcao(),'ele');
  for(const q of['ele','ela'])for(const r of A.MENU[q])for(const o of r.o){assert.equal(o.k,o.it.reduce((a,x)=>a+x[1],0));assert.equal(o.p,o.it.reduce((a,x)=>a+x[2],0));assert.ok(o.it.every(x=>x[0]))}});
test('emagrecer só com meta abaixo do peso',()=>{poe({kg:{_peso:'80',_meta:'75'}});assert.equal(A.emagrece(),75);poe({kg:{_peso:'80',_meta:'80'}});assert.equal(A.emagrece(),0);poe({kg:{_peso:'80'}});assert.equal(A.emagrece(),0)});
test('meta com IMC abaixo de 18,5 é recusada',()=>{poe({kg:{_alt:'180'}});assert.ok(A.imcOk('60'));assert.ok(!A.imcOk('59'));poe();assert.ok(A.imcOk('30'))});
test('número inteiro ou com uma vírgula, dentro do limite',()=>{const f=A.faixaN(30,250);for(const v of['30','250','80,5','80.5'])assert.ok(f(v),v);for(const v of['29,9','251','','80,','-80','8e1','80kg'])assert.ok(!f(v),v);assert.ok(A.nomeId('kg-no')&&A.nomeId('kg-eno')&&!A.nomeId('kg-p'))});
test('cadastro: o que falta perguntar',()=>{
  poe();assert.equal(A.jaTem(),false);const n=A.faltaD().length;assert.ok(n>0);poe({kg:{_peso:'80',_alt:'180',_id:'33',_meta:'75',_sx:'m',_fq:3}});assert.equal(A.jaTem(),true);assert.ok(A.faltaD().length<n);A.W0='ela';assert.ok(Array.isArray([...A.faltaD()]));
  assert.equal(A.tem1({v:()=>'',ok:()=>true}),false);assert.equal(A.tem1({v:()=>null}),false);assert.equal(A.tem1({v:()=>undefined}),false);assert.equal(A.tem1({v:()=>3,c:[['3','x']]}),true);assert.equal(A.tem1({v:()=>3,c:()=>[['4','x']]}),false);assert.equal(A.tem1({v:()=>'5',ok:v=>v==='5'}),true)});
test('listas e plurais',()=>{poe();assert.equal(A.lista(['a']),'a');assert.equal(A.lista([]),'');assert.equal(A.lista(['a','b','c']),'a, b e c');assert.equal(A.qt(1,'treino','treinos'),'1 treino');assert.equal(A.qt(0,'treino','treinos'),'0 treinos')});
test('lembrete de backup: 7 dias depois do último, só com registros e sem conta em dia',()=>{
  const t=k=>({log:[{t:0,at:AGORA-k*DIA}]});poe();assert.equal(A.venceB(),0);poe(t(6));assert.equal(A.venceB(),0);poe(t(7));assert.equal(A.venceB(),7);poe({...t(30),bk:{at:AGORA-2*DIA}});assert.equal(A.venceB(),0);poe({...t(30),bk:{at:AGORA-9*DIA}});assert.equal(A.venceB(),9);poe({...t(30),bk:{no:AGORA-36e5}});assert.equal(A.venceB(),0);poe({...t(30),bk:{no:AGORA-2*DIA}});assert.equal(A.venceB(),30);
  A.C={em:AGORA};assert.equal(A.venceB(),0);poe({ds:{ele:[AGORA-8*DIA]}});assert.equal(A.venceB(),8)});
test('lembrete de pesagem: 7 dias depois da última ou do primeiro registro',()=>{
  const p={_peso:'80'};poe();assert.equal(A.vencePs(),0);poe({kg:p});assert.equal(A.vencePs(),0);poe({kg:p,log:[{t:0,at:AGORA-8*DIA}]});assert.equal(A.vencePs(),8);poe({kg:{...p,_w:[{at:AGORA-3*DIA,kg:80}]},log:[{t:0,at:AGORA-8*DIA}]});assert.equal(A.vencePs(),0);poe({kg:{...p,_w:[{at:AGORA-10*DIA,kg:80}]}});assert.equal(A.vencePs(),10);poe({kg:{...p,_w:[{at:AGORA-10*DIA,kg:80}]},ps:{no:AGORA-1}});assert.equal(A.vencePs(),0)});
test('tudo o que foi feito, em ordem, com quilômetros, minutos e calorias',()=>{
  const d={log:[{t:0,at:AGORA-3*DIA,d:50,k:400,c:{km:4}},{t:1,at:AGORA-1*DIA,m:45},{t:2,at:AGORA}],ds:{ele:[AGORA-2*DIA]},ela:{log:[{p:'10',w:0,r:0,km:6,min:45,at:AGORA-4*DIA},{p:'10',w:0,r:1,km:5,at:AGORA-5*DIA}]}};poe(d);
  const f=A.feitos();igual(f.map(x=>x.q),['r','r','t','d','t','t']);igual([f[2].km,f[2].min,f[2].kc],[4,50,400]);assert.equal(f[4].min,45);assert.equal(f[5].min,A.tot(2));perto(f[0].min,5*A.LV());assert.equal(f[1].min,45);assert.match(f[2].n,/^Treino A, /);
  A.S.um=false;A.S.ds.ela=[AGORA];igual(A.feitos().map(x=>x.q),['t','d','t','t']);A.W0='ela';igual(A.feitos().map(x=>x.q),['r','r','d']);
  igual(A.comD([{at:AGORA-9*DIA,t:0}]).map(x=>x.ds||0),[0,1])});
