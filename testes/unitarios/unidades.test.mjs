import test from 'node:test';
import assert from 'node:assert/strict';
import {A,poe,perto} from './apoio/carrega.mjs';

test('kg e lb, km e milhas: a conversão vai e volta',()=>{
  poe();assert.equal(A.vP(80),80);assert.equal(A.dP(80),80);assert.equal(A.vD(10),10);assert.equal(A.dD(10),10);assert.equal(A.vR(7),7);
  poe({},{UP:'lb',UD:'mi'});perto(A.vP(80),176.37);perto(A.dP(A.vP(80)),80,1e-9);perto(A.vD(10),6.2137);perto(A.dD(A.vD(10)),10,1e-9);perto(A.vR(5),8.0467)});
test('números na tela, na língua e na unidade escolhidas',()=>{
  poe();assert.equal(A.kgT(80.5),'80,5 kg');assert.equal(A.kmT(5.25),'5,3 km');assert.equal(A.kmhT(8),'8 km/h');assert.equal(A.nf(1234.6),'1.235');assert.equal(A.LOC(),'pt-BR');
  poe({},{LG:'en',UP:'lb',UD:'mi'});assert.equal(A.kgT(80.5),'177.5 lb');assert.equal(A.kmT(10),'6.2 mi');assert.equal(A.kmhT(8),'5 mph');assert.equal(A.nf(1234.6),'1,235');assert.equal(A.LOC(),'en-US')});
test('limites arredondam para dentro: o número mostrado é sempre aceito',()=>{
  poe({},{UP:'lb'});assert.deepEqual([...A.lim(30,250,A.vP)],[67,551]);poe();assert.deepEqual([...A.lim(30,250,A.vP)],[30,250])});
test('altura em pés e polegadas',()=>{
  poe();assert.equal(A.pes(175),"5'9");assert.equal(A.pes(180),"5'11");assert.equal(A.pes(183),"6'0");assert.equal(A.CPU.a.ve('175'),'175');assert.equal(A.CPU.a.le('175'),'175');
  poe({},{UP:'lb'});assert.equal(A.CPU.a.ve('175'),"5'9");assert.equal(A.CPU.a.ve(''),'');assert.equal(A.CPU.a.le("5'9"),'175');assert.equal(A.CPU.a.le("5'12"),'0');assert.equal(A.CPU.a.le('175'),'0');
  for(let c=120;c<=230;c++)assert.equal(A.pes(+A.CPU.a.le(A.pes(c))),A.pes(c))});
test('campo de peso e de distância: sem mexer, o valor não muda',()=>{
  poe({},{UP:'lb',UD:'mi'});for(let v=30;v<=250;v+=.5)assert.equal(A.CPU.p.ve(A.CPU.p.le(A.CPU.p.ve(String(v)))),A.CPU.p.ve(String(v)));
  for(let v=0;v<=60;v+=.5)assert.equal(A.CPU.d.ve(A.CPU.d.le(A.CPU.d.ve(String(v)))),A.CPU.d.ve(String(v)));
  assert.equal(A.CPU.p.ve(''),'');assert.equal(A.CPU.p.le('abc'),'abc');assert.equal(A.CPU.d.ve('x'),'x');assert.equal(A.CPU.d.le('x'),'x');
  poe();for(const c of['p','d'])for(const v of['80','80,5','abc','']){assert.equal(A.CPU[c].ve(v),v);assert.equal(A.CPU[c].le(v),v)}
  poe({},{LG:'en'});assert.equal(A.CPU.p.ve('80,5'),'80.5');assert.equal(A.sepN(undefined),'');assert.equal(A.sepN('1,5'),'1.5')});
test('campo de ritmo: min por km e min por milha',()=>{
  poe();assert.equal(A.CPU.r.ve('7:40'),'7:40');assert.equal(A.CPU.r.le('7:40'),'7:40');
  poe({},{UD:'mi'});assert.equal(A.CPU.r.ve('7:40'),'12:20');assert.equal(A.CPU.r.le('12:20'),'7:40');assert.equal(A.CPU.r.le('12'),'7:27');assert.equal(A.CPU.r.ve('x'),'x');for(const v of['x','','12:75','1:2:3'])assert.equal(A.CPU.r.le(v),v)});
test('distância já preenchida e não mexida volta exata',()=>{
  poe({},{UD:'mi'});const e={};A.poeK(e,5);assert.equal(e.value,'3,1');assert.equal(A.leK(e),5);e.value='3,2';perto(A.leK(e),5.15);A.poeK(e,0);assert.equal(e.value,'');assert.ok(Number.isNaN(A.leK(e)));perto(A.leK('3,1'),4.99)});
test('nomes das provas',()=>{
  poe();assert.equal(A.provaT(10),'10 km');assert.equal(A.provaT(21.1),'21,1 km');assert.equal(A.provaA(21.1),'21,1 km');assert.equal(A.distN('21'),'21 km');
  poe({},{LG:'en'});assert.equal(A.provaT(10),'10K');assert.equal(A.provaT(21.1),'half marathon');assert.equal(A.provaA(21.1),'a half marathon');assert.equal(A.provaA(5),'5K');assert.equal(A.distN('21'),'Half');assert.equal(A.distN('5'),'5K')});
test('exemplos e avisos dos campos acompanham a unidade',()=>{
  poe();assert.equal(A.uA(),'cm');assert.equal(A.mA(),'numeric');assert.equal(A.exA(175),'Ex.: 175');assert.equal(A.exP(80),'Ex.: 80');assert.equal(A.exD(),'Ex.: 15');assert.match(A.erP(30,250),/entre 30 e 250 kg/);assert.match(A.erM(),/entre 30 e 250 kg/);assert.match(A.erA(175),/centímetros, como 175/);assert.match(A.erD(),/0 a 200/);assert.equal(A.leve0(),'7:40');
  poe({},{UP:'lb',UD:'mi'});assert.equal(A.uA(),'pés e pol.');assert.equal(A.mA(),'ft');assert.equal(A.exA(175),"Ex.: 5'9");assert.equal(A.exP(80),'Ex.: 175');assert.equal(A.exD(),'Ex.: 10');assert.match(A.erP(30,250),/67 e 551 lb/);assert.match(A.erM(),/67 e 551 lb/);assert.match(A.erA(175),/5'9/);assert.match(A.erD(),/0 a 124/);assert.equal(A.leve0(),'12:20')});
test('altura em destaque no Progresso',()=>{poe();assert.deepEqual([...A.altT(175)],['1,75','metros']);poe({},{UP:'lb'});assert.deepEqual([...A.altT(175)],["5'9\"",'pés e pol.'])});
test('dec aceita vírgula e ponto',()=>{assert.equal(A.dec('80,5'),80.5);assert.equal(A.dec('80.5'),80.5);assert.ok(Number.isNaN(A.dec(null)))});
test('textos nas duas línguas, com os valores no lugar',()=>{
  poe();const i=A.PT.findIndex(t=>t.includes('{0}'));assert.equal(A.$t(i,'X','Y','Z'),A.PT[i].replace(/\{(\d)\}/g,(_,k)=>'XYZ'[k]));poe({},{LG:'en'});assert.equal(A.$t(i,'X','Y','Z'),A.EN[i].replace(/\{(\d)\}/g,(_,k)=>'XYZ'[k]));
  assert.equal(A.PT.length,A.EN.length);A.PT.forEach((t,k)=>assert.deepEqual([...new Set(t.match(/\{\d+\}/g))].sort(),[...new Set(A.EN[k].match(/\{\d+\}/g))].sort(),t))});
