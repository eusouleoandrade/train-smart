import test from 'node:test';
import assert from 'node:assert/strict';
import {A,perto} from './apoio/carrega.mjs';
const txt=(b,a,n)=>String.fromCharCode(...b.subarray(a,a+n));

test('o aviso é um WAV válido, com som só onde há nota e sem estourar',()=>{
  const seg=2,R=22050,b=A.onda(seg,[[784,.5,.2]],R),d=new DataView(b.buffer,b.byteOffset),n=seg*R;
  assert.equal(txt(b,0,4),'RIFF');assert.equal(txt(b,8,4),'WAVE');assert.equal(d.getUint32(40,true),n*2);assert.equal(b.length,44+n*2);assert.equal(d.getUint32(24,true),R);
  const v=i=>Math.abs(d.getInt16(44+i*2,true)),pico=(a,z)=>{let m=0;for(let i=Math.floor(a*R);i<z*R;i++)m=Math.max(m,v(i));return m};assert.equal(pico(0,.49),0);assert.ok(pico(.5,.7)>3000);assert.ok(pico(0,2)<=32767)});
test('nota que passa do fim é cortada, e o arquivo sai pronto para tocar',()=>{
  const N=[[784,.05,.2]],b=A.onda(.1,N);assert.equal(b.length,44+2205*2);assert.deepEqual(Buffer.from(A.wav(.1,N).split('base64,')[1],'base64'),Buffer.from(b))});
test('geometria do boneco: o joelho fica à distância certa e o pé não estica demais',()=>{
  for(const f of[[0,-60],[80,-40],[0,-500]]){const[h,k,p]=A.ik([0,0],f);perto(Math.hypot(k[0]-h[0],k[1]-h[1]),66,1e-6);assert.ok(Math.hypot(p[0],p[1])<=132)}
  perto(A.mix(0,10,.3),3,1e-9);perto(A.dir([0,0],90,5)[1],5,1e-9);assert.equal(A.ease(0),0);assert.equal(A.ease(1),1);perto(A.ease(.5),.5);const a=A.arm([10,0],[0,0,90,90],0,-1);perto(a.p[1][0],-62,1e-9);assert.equal(A.J.h[0],a.h[0]);A.J={h:[1,2]};assert.equal(A.anchor(['x','h'])[1],2);assert.equal(A.anchor(['x',[3,4]])[0],3)});
test('dicas de postura: ponto do corpo e texto',()=>{assert.deepEqual(JSON.parse(JSON.stringify(A.q3(['Costas','Retas.'],['Punhos','Retos.']))),[['Costas',[0,0],'Retas.'],['Punhos',[0,0],'Retos.']])});
test('campos de texto: tipo de teclado',()=>{assert.match(A.modo('nome'),/words/);assert.match(A.modo('ft'),/data-ft/);assert.match(A.modo('text'),/data-tm/);assert.match(A.modo(''),/decimal/);assert.match(A.modo('numeric'),/numeric/);assert.match(A.yt('abc'),/v=abc$/)});
