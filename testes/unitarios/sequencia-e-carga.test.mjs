import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {A,poe,igual,perto,AGORA,DIA} from './apoio/carrega.mjs';
const log=(...t)=>({log:t.map((x,i)=>({t:x,at:AGORA-(t.length-i)*DIA}))});

test('a sequência só anda quando a pessoa marca, e uma volta são os 5 treinos em qualquer ordem',()=>{
  poe();assert.equal(A.next(),0);for(const[l,n,v]of[[[0],1,1],[[1],0,1],[[0,2,1],3,1],[[0,0,0],1,1],[[4,3,2,1,0],0,2],[[4,3,2,1,0,0],1,2],[[0,1,2,3],4,1]]){poe(log(...l));assert.equal(A.next(),n,l.join());assert.equal(A.volta().n,v,l.join())}});
test('estado de um treino: etapas que faltam',()=>{
  poe(log(1),{U:{v:2,t:0,ok:{0:1},pl:{3:1}},UA:{2:{v:2,ticks:{1:2}}}});const e=A.estado(0);assert.equal(e.p,true);assert.equal(e.falta,3);assert.equal(e.feito,false);assert.equal(A.estado(1).feito,true);assert.equal(A.estado(1).falta,5);assert.equal(A.estado(2).falta,5);assert.equal(A.tem(null),false);assert.equal(A.tem({}),false);assert.equal(A.tem({pl:{1:1}}),true);
  A.U={t:0,ticks:{1:1}};assert.equal(A.estado(0).falta,5)});
test('troca de exercício só por um da mesma lista',()=>{poe({sw:{su:'sc',re:'su'}});assert.equal(A.sw('su'),'sc');assert.equal(A.sw('re'),'re');assert.equal(A.sw('inexistente'),'inexistente');for(const b in A.TROCA)for(const k of A.TROCA[b])assert.ok(A.X[k],`${b} oferece ${k}`)});
test('todo exercício dos treinos e das trocas tem vídeo',()=>{
  // parte dos vídeos é ligada depois que a página abre, em um passo que não é cálculo: aqui, lida da fonte
  const depois=new Set([...readFileSync(new URL('../../fonte/src/app.js',import.meta.url),'utf8').match(/^for\(const\[k,v\]of Object\.entries\(.*$/m)[0].matchAll(/'(\w+)':'[\w-]{11}'/g)].map(m=>m[1]));
  for(const k of[...A.T.flatMap(t=>t.e),...Object.keys(A.TROCA),...Object.values(A.TROCA).flat()])assert.ok(A.X[k].v||depois.has(k),k)});
test('sugestão de carga: 12 em todas sobe, duas séries com 7 ou menos desce',()=>{
  poe();igual(A.veR({r:[12,12,13],kg:10}),{v:1,kg:12});igual(A.veR({r:[12,12,12],kg:9}),{v:1,kg:10});igual(A.veR({r:[12,12,12]}),{v:1,kg:0});igual(A.veR({r:[12,12],kg:10}),{v:0,kg:10});igual(A.veR({r:[12,12,11],kg:10}),{v:0,kg:10});
  igual(A.veR({r:[7,6,12],kg:10}),{v:-1,kg:8});igual(A.veR({r:[7,6],kg:2}),{v:-1,kg:1});igual(A.veR({r:[7,6],kg:1}),{v:-1,kg:0});igual(A.veR({r:[7,12,12],kg:10}),{v:0,kg:10})});
test('em libras, a carga anda de 2,5 em 2,5 até 22 lb e de 5 em 5 acima',()=>{
  poe({},{UP:'lb'});perto(A.vP(A.veR({r:[12,12,12],kg:9.0718}).kg),22.5);perto(A.vP(A.veR({r:[12,12,12],kg:11.3398}).kg),30);perto(A.vP(A.veR({r:[6,6],kg:11.3398}).kg),20);igual(A.veR({r:[6,6],kg:3}),{v:-1,kg:0})});
test('última vez com repetições anotadas',()=>{
  poe({log:[{t:0,at:1,ex:{su:{r:[10],kg:8}}},{t:0,at:2,ex:{su:{r:[],kg:9}}},{t:0,at:3,ex:{su:null}},{t:1,at:4}]});igual(A.ultR('su'),{r:[10],kg:8,at:1});assert.equal(A.ultR('re'),null);assert.equal(A.nR(6),'até 6');assert.equal(A.nR(13),'13+');assert.equal(A.nR(9),9)});
test('resumo de cada etapa',()=>{
  poe({kg:{su:'12'}});const s=A.stepsOf(0);assert.equal(A.serTxt(s[0]),'30 min');assert.equal(A.serTxt({kind:'stairs'}),'13 andares');assert.equal(A.serTxt({k:'pr',still:1}),'3x 30 a 45 s');assert.equal(A.serTxt({k:'su'}),'4x 10 a 12, 12 kg');assert.equal(A.serTxt({k:'re'}),'4x 10 a 12');
  assert.equal(A.nEt({kind:'cardio'}),'cardio');assert.equal(A.nEt({kind:'stairs'}),'escada');assert.equal(A.nEt({b:'ab'}),'abdômen');assert.equal(A.nEt({n:'Supino Reto'}),'supino reto');assert.equal(A.nomeE({b:'ab'}),'Abdômen');assert.equal(A.nomeE({kind:'cardio'}),'Cardio');assert.equal(A.nomeE({kind:'stairs'}),'Escada');assert.equal(A.nomeE({n:'Supino com halteres'}),'Supino');poe({},{LG:'en'});assert.equal(A.nomeE({n:'Bench press'}),'Bench press')});
test('sugestão de descanso: 2 dias seguidos, ou o dia seguinte a uma corrida longa ou forte',()=>{
  const d=k=>AGORA-k*DIA,c=(k,r)=>({p:'10',w:0,r,at:d(k)});
  poe();assert.equal(A.sugD(),'');poe({log:[{t:0,at:d(1)}]});assert.equal(A.sugD(),'');poe({log:[{t:0,at:d(2)},{t:1,at:d(1)}]});assert.match(A.sugD(),/2 dias seguidos/);poe({log:[{t:0,at:d(2)}]});assert.equal(A.sugD(),'');
  poe({log:[{t:0,at:d(2)},{t:1,at:d(1)},{t:2,at:d(0)}]});assert.equal(A.sugD(),'');poe({ela:{log:[c(1,3)]}});assert.match(A.sugD(),/corrida longa/);poe({ela:{log:[c(1,1)]}});assert.match(A.sugD(),/treino forte de corrida/);poe({ela:{log:[c(1,0)]}});assert.equal(A.sugD(),'');poe({ela:{log:[{...c(1,3),cam:1}]}});assert.equal(A.sugD(),'');poe({ela:{log:[{...c(1,1),cam:1}]}});assert.equal(A.sugD(),'');
  const dois={log:[{t:0,at:d(2)},{t:1,at:d(1)}]};poe({...dois,ds:{ele:[AGORA]}});assert.equal(A.sugD(),'');assert.equal(A.dsHoje(),AGORA);poe({...dois,ds:{no:{ele:AGORA}}});assert.equal(A.sugD(),'');poe({...dois,ds:{no:{ela:AGORA}}});assert.equal(A.sugD(),'')});
test('nome: até 20 letras, com símbolos seguros na tela',()=>{
  poe({kg:{_nome:'  Maria Fernanda de Souza Lima '}});assert.equal(A.nomeP('ele'),'Maria Fernanda de So');poe();assert.equal(A.nomeP('ela'),'');assert.equal(A.esc('<b>"&\''),'&#60;b&#62;&#34;&#38;&#39;');assert.equal(A.min1('Leve'),'leve');assert.equal(A.min1(''),'')});
