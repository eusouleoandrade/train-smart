import test from 'node:test';
import assert from 'node:assert/strict';
import {A,poe,perto} from './apoio/carrega.mjs';

test('leitura do tempo, do jeito que a pessoa digitar',()=>{
  for(const[t,km,r]of[['',6,0],[null,6,0],['44:30',6,44.5],['46',6,46],['46 min',6,46],['46min',6,46],['1:34:00',12,94],['1h34',12,94],['1h',12,60],['1H05',12,65],['46,5',6,46.5]])assert.equal(A.lerT(t,km),r,String(t));
  assert.equal(A.lerT('1:34',12),94);     // 1:34 em 12 km só pode ser hora e minuto
  perto(A.lerT('1:34',.3),1+34/60);       // em 300 m, minuto e segundo
  for(const t of['abc','1:75','1:2:3:4','10:61:00'])assert.ok(Number.isNaN(A.lerT(t,6)),t)});
test('escrita do tempo',()=>{
  assert.equal(A.hms(46.5),'46:30');assert.equal(A.hms(94),'1:34:00');assert.equal(A.hms(0),'0:00');assert.equal(A.hm(59.4),'59 min');assert.equal(A.hm(61),'1h01');assert.equal(A.tx(60),'1 hora');assert.equal(A.tx(59.5),'59:30');assert.equal(A.tx(94),'1h34');
  for(let s=0;s<20000;s+=37)perto(A.lerT(A.hms(s/60),1e9)*60,s,.51)});
test('ritmo: arredonda de 5 em 5 segundos nas orientações e exato no registro',()=>{
  poe();assert.equal(A.pcT(7+42/60),'7:40');assert.equal(A.pc(5.999),'6:00');assert.equal(A.pc1(7+42/60),'7:42');assert.equal(A.pcS(5.999),'6:00');assert.equal(A.faixa(7),'6:50 a 7:10');poe({},{UD:'mi'});assert.equal(A.pc1(5),'8:03')});
test('ritmo leve: de 4:30 a 12:00 por km; fora disso, vale 7:40',()=>{
  for(const[v,r]of[['7:40',7+40/60],['7,40',7+40/60],['7',7],['4:30',4.5],['12:00',12]])perto(A.minp(v),r,1e-9);
  for(const v of['','x','4:29','12:01','7:75','7:10:10',null])assert.equal(A.minp(v),0,String(v));
  poe();perto(A.LV(),7+40/60,1e-9);poe({ela:{lv:'6:00'}});assert.equal(A.LV(),6)});
test('dois-pontos entram sozinhos, e a altura ganha o apóstrofo',()=>{
  for(const[v,r]of[['4','4'],['42','42'],['500','5:00'],['4630','46:30'],['13400','1:34:00'],['1234567','12:34:56'],['a4b6','46']])assert.equal(A.doisP(v),r);
  for(const[v,r]of[['5','5'],['59',"5'9"],['510',"5'10"],['5109',"5'10"]])assert.equal(A.pesP(v),r)});
test('dias: hoje, ontem e data',()=>{
  poe();const n=A.Date.now();assert.equal(A.day(n),'hoje');assert.equal(A.day(n+36e5),'hoje');assert.equal(A.day(n-11*36e5),'ontem');assert.match(A.day(n-5*864e5),/13 de mar/);assert.equal(A.isoD(n),'2026-03-18');
  assert.equal(A.d0(n).getHours(),0);assert.ok(A.mesmo(n,A.d0(n+1000)));assert.ok(!A.mesmo(n-864e5,A.d0(n)))});
test('data da versão nas duas línguas',()=>{
  const v=A.VDATA;poe();A.VDATA='28 de dez. de 2026';assert.equal(A.dataV(),'28 de dez. de 2026');poe({},{LG:'en'});assert.equal(A.dataV(),'Dec 28, 2026');A.VDATA='1 de maio de 2027';assert.equal(A.dataV(),'May 1, 2027');A.VDATA=v;assert.equal(A.dataV(),v)});
