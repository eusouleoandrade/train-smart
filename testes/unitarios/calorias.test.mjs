import test from 'node:test';
import assert from 'node:assert/strict';
import {A,poe,igual,perto} from './apoio/carrega.mjs';

test('MET segue a tabela do Compêndio e liga os pontos em linha reta',()=>{
  for(const[v,m]of[[0,2],[5.6,4.3],[8,8.3],[16,14.5],[22,20]])perto(A.met(v),m,1e-9);
  perto(A.met(4),2.8+.7*(4-3.2)/1.6,1e-9);assert.equal(A.met(30),20);
  for(let v=0;v<25;v+=.1)assert.ok(A.met(v+.1)>=A.met(v),`mais rápido nunca gasta menos (${v})`)});
test('ao ar livre: distância e tempo mandam na conta',()=>{
  perto(A.cKg('lev',4,30),8.3*.5);          // 8 km/h por meia hora
  perto(A.cKg('lev',8,0),8.3);              // só a distância: velocidade típica da opção
  perto(A.cKg('cam',0,60),4.3);             // só o tempo, caminhando
  perto(A.cKg('lev',0,30),(5*3.5+25*8.3)/60);// só o tempo, correndo: 5 min de aquecimento
  perto(A.cKg('lev',0,3),3*3.5/60);         // menos que o aquecimento
  perto(A.cKg('lev','',''),A.cKg('lev',0,30));perto(A.cKg('cam',0,0),4.3/2)}); // nada anotado: 30 minutos
test('esteira, correndo: 1% iguala o ar livre, o plano gasta menos, e cada 1% soma igual',()=>{
  for(const[km,min]of[[5,40],[4,30],[10,55]]){const c=i=>A.cKg('lev',km,min,true,i),rua=A.cKg('lev',km,min);
    perto(c(1),rua,1e-9);assert.ok(c(0)<rua);
    for(let i=0;i<15;i++)perto(c(i+1)-c(i),.0429*km,1e-9)}});
test('esteira, caminhando: o plano iguala o ar livre',()=>{
  perto(A.cKg('cam',3,36,1,0),A.cKg('cam',3,36),1e-9);perto(A.cKg('cam',3,36,1,10)-A.cKg('cam',3,36),.857*3,1e-9);
  perto(A.cKg('lev',3,36,1,0),A.cKg('lev',3,36),1e-9)}); // abaixo de 7,2 km/h é caminhada, mesmo na opção de corrida
test('esteira sem distância: usa a velocidade da opção e desconta o aquecimento',()=>{
  perto(A.cKg('lev',0,30,1,1),A.cKg('lev',0,30),1e-9);perto(A.cKg('lev',0,30,1,2)-A.cKg('lev',0,30),.0429*25/60*8,1e-9);
  perto(A.cKg('cam',0,30,1,2)-A.cKg('cam',0,30),.0857*2*.5*5.6,1e-9);perto(A.cKg('lev',0,3,1,9),A.cKg('lev',0,3),1e-9);
  perto(A.cKg('lev',0,0,1,2)-A.cKg('lev',0,0),.0429*25/60*8,1e-9);perto(A.cKg('lev',5,0,1,0),A.cKg('lev',5,0)-.0429*5,1e-9)});
test('inclinação: vazio vale 0, vírgula ou ponto, de 0 a 15, com uma casa',()=>{
  poe();for(const[v,r]of[['',0],[null,0],[undefined,0],['0',0],['1,5',1.5],['1.5',1.5],[' 2 ',2],['15',15],['2,26',2.3]])assert.equal(A.leI(v),r,String(v));
  for(const v of['-1','15,1','99','abc'])assert.ok(Number.isNaN(A.leI(v)),v);assert.match(A.ERI(),/0 a 15%/)});
test('kcal usa o peso, arredonda de 5 em 5 e, sem peso, supõe 80 kg',()=>{
  const c={kind:'cardio',q:'lev',min:30};poe({kg:{_peso:'100'}});const cem=A.kcal(c);poe({kg:{_peso:'80'}});const oitenta=A.kcal(c);poe();
  assert.equal(A.kcal(c),oitenta);assert.equal(oitenta,Math.round((5*3.5+25*8.3)/60*80/5)*5);assert.ok(cem>oitenta);assert.equal(cem%5,0);
  assert.equal(A.kcal({...c,q:undefined}),oitenta);assert.equal(A.kcal({...c,fk:1}),80); // sem tipo vale leve; fk já vem calculado
  assert.equal(A.kcal({kind:'stairs'}),Math.round(8*3.5/60*16)*5);
  assert.equal(A.kcal({k:'su'}),Math.round(3.5*8/60*16)*5);assert.equal(A.kcal({k:'pr',still:1}),Math.round(2.8*4/60*16)*5)});
test('peso fora de 30 a 250 não vale',()=>{
  for(const[v,r]of[['80',80],['80,5',80.5],['29',0],['251',0],['',0],['x',0]]){poe({kg:{_peso:v}});assert.equal(A.peso(),r,v)}});
test('o treino soma as etapas, e três séries encurtam os exercícios',()=>{
  poe();for(let i=0;i<5;i++){const p=A.stepsOf(i);assert.equal(A.kt(i),p.reduce((a,x)=>a+A.kcal(x),0));assert.equal(A.tot(i),p.reduce((a,x)=>a+A.minOf(x),0));assert.equal(p.length,5);assert.equal(p[0].kind,'cardio');assert.equal(p.at(-1).b,'ab')}
  const q=A.minOf({k:'su'});assert.equal(A.nser(),4);poe({kg:{_ns:'3'}});assert.equal(A.nser(),3);assert.equal(A.minOf({k:'su'}),q-2);assert.equal(A.minOf({k:'pr',still:1}),4);assert.equal(A.minOf({min:7}),7)});
test('cardio anotado muda o tempo e o gasto da etapa',()=>{
  poe();const sem=A.passoC(0);assert.equal(sem.min,30);assert.equal(sem.es,undefined);assert.equal(A.cdDe(0),null);
  poe({},{U:{t:0,cd:{km:4,min:40}}});let c=A.passoC(0);assert.equal(c.min,40);perto(c.fk,A.cKg(A.ckey(0),4,40));
  poe({},{U:{t:0,cd:{km:4}}});c=A.passoC(0);assert.equal(c.min,Math.round(4/A.VEL[A.ckey(0)]*60));
  poe({es:true},{U:{t:1},UA:{0:{cd:{inc:3}}}});c=A.passoC(0);assert.equal(c.min,30);assert.equal(c.es,true);perto(c.fk,A.cKg(A.ckey(0),0,0,true,3));assert.match(c.how.join(' '),/clipe de segurança/);
  poe({},{U:{t:0,cd:{km:0,min:0}}});assert.equal(A.cdDe(0),null);assert.equal(A.cdDe(3),null)});
test('orientações da esteira: referência de velocidade e 1%, menos na caminhada',()=>{
  poe();assert.match(A.howE('lev').join(' '),/8 km\/h.*1% de inclinação/);assert.doesNotMatch(A.howE('cam').join(' '),/1%/);assert.match(A.howE('int')[0],/antes de cada minuto/)});
test('cardio trocado: a frase sobre ele sai da descrição do treino',()=>{
  poe();const o=A.corig(0),outro=['cam','fir'].find(k=>k!==o);assert.equal(A.ckey(0),o);assert.equal(A.dT(0),A.T[0].d);
  poe({sw:{c0:outro}});assert.equal(A.ckey(0),outro);assert.doesNotMatch(A.dT(0),/cardio/i);poe({sw:{c0:'nada'}});assert.equal(A.ckey(0),o)});
test('calorias da corrida pelo peso da Corrida; na esteira, pela inclinação',()=>{
  poe({ela:{kg:'70'}});assert.equal(A.eKg(),70);assert.equal(A.rk(10),700);assert.equal(A.rk(10,1,1),700);assert.equal(A.rk(10,1,0),Math.round(10*(1-.0429)*70/5)*5);poe();assert.equal(A.eKg(),60);poe({ela:{kg:'900'}});assert.equal(A.eKg(),60)});
test('leitura de distância, tempo e inclinação do cardio',()=>{
  poe();igual(A.leCd('4','30:00',''),{v:{km:4,min:30}});igual(A.leCd({value:'4,256'},'','1,5'),{v:{km:4.26,inc:1.5}});igual(A.leCd('','25',undefined),{v:{min:25}});igual(A.leCd('','',''),{});igual(A.leCd('','','2'),{v:{inc:2}});
  assert.match(A.leCd('4','30','16').e,/0 a 15/);assert.match(A.leCd('0','','').e,/distância em km/);assert.match(A.leCd('61','','').e,/distância/);assert.match(A.leCd('abc','','').e,/distância/);
  assert.match(A.leCd('4','abc','').e,/tempo/);assert.match(A.leCd('','0,5','').e,/tempo/);assert.match(A.leCd('','601','').e,/tempo/);
  assert.match(A.leCd('4','7','').e,/1:45 por km/);assert.match(A.leCd('4','121','').e,/Confira/)});
