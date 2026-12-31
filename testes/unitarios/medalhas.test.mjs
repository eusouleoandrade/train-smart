import test from 'node:test';
import assert from 'node:assert/strict';
import {A,poe,igual,AGORA,DIA,hora} from './apoio/carrega.mjs';

// AGORA é quarta-feira, 18 de março de 2026. dia(0) é hoje, dia(1) é ontem
const dia=n=>AGORA-n*DIA,em=(a,m,d,h=9)=>new Date(a,m-1,d,h).getTime(),T=(n,x={})=>({t:0,at:dia(n),d:40,...x}),C=(n,km,x={})=>({p:'livre',w:0,r:0,km,at:dia(n),...x});
const vezes=id=>A.conta()[id]?.at.length??null,quanto=id=>{const o=A.conta()[id];return[o.tem,o.de]};

test('sem histórico: nenhuma medalha, e as do mês e das próximas datas à vista',()=>{
  poe();const L=A.catalogo();assert.equal(L.filter(m=>m.on).length,0);for(const id of['des-24314','ano-2027','ter-2026','cor-2026','seq5','km5','bl12'])assert.ok(L.some(m=>m.id===id),id);
  assert.equal(new Set(L.map(m=>m.id)).size,L.length);assert.equal(A.pertoM(L),undefined);igual([...new Set(L.map(m=>m.g))],Object.keys(A.GRUPOS()))});
test('dias seguidos: conta dias, não registros, e um dia vazio quebra',()=>{
  poe({log:[4,3,2,1,0].map(n=>T(n)).concat(T(0,{at:dia(0)+1}))});assert.equal(vezes('seq5'),1);assert.equal(vezes('seq3'),1);igual(quanto('seq7'),[5,7]);assert.equal(A.conta().seq5.at[0],dia(0));
  poe({log:[5,4,3,1,0].map(n=>T(n))});assert.equal(vezes('seq5'),0);igual(quanto('seq5'),[2,5]);
  poe({log:[9,8,7,6,5].map(n=>T(n))});assert.equal(vezes('seq5'),1);igual(quanto('seq7'),[0,7]); // a sequência antiga valeu, mas já acabou
  poe({log:[20,19,18,3,2,1].map(n=>T(n))});assert.equal(vezes('seq3'),2);igual(quanto('seq5'),[3,5])}); // hoje ainda dá tempo
test('dias seguidos: treino, corrida e caminhada se juntam, e o descanso marcado não soma nem quebra',()=>{
  poe({log:[T(5)],ela:{log:[C(4,5),C(2,4,{cam:1}),C(1,5),C(0,5)]},ds:{ele:[dia(3)]}});assert.equal(vezes('seq5'),1);
  poe({log:[T(3),T(2)],ds:{ele:[dia(1)]}});igual(quanto('seq3'),[2,3])});
test('total de atividades: a data é a da décima',()=>{poe({log:Array.from({length:12},(_,i)=>T(40-i*3))});assert.equal(A.conta().tot10.at[0],dia(40-27));igual(quanto('tot25'),[12,25])});
test('semana perfeita: segunda a domingo, com 5 dias ativos e o resto de descanso marcado',()=>{
  const seg=em(2026,3,9),s=[0,1,2,3,4].map(i=>({t:i,at:seg+i*DIA,d:30})),d=[seg+5*DIA,seg+6*DIA];
  poe({log:s,ds:{ele:d}});assert.equal(vezes('sem'),1);assert.equal(A.conta().sem.at[0],d[1]);poe({log:s,ds:{ele:[d[0]]}});assert.equal(vezes('sem'),0);
  poe({log:s.slice(0,4),ds:{ele:[seg+4*DIA,...d]}});assert.equal(vezes('sem'),0);
  poe({log:[1,2,3,4,5].map(i=>({t:0,at:seg+(i+3)*DIA,d:30}))});assert.equal(vezes('sem'),0);igual(quanto('sem'),[2,7])}); // cinco dias em semanas diferentes
test('mês perfeito e desafio do mês',()=>{
  const fev=n=>em(2026,2,n),at=Array.from({length:28},(_,i)=>fev(i+1));poe({log:at.slice(0,20).map(x=>({t:0,at:x,d:30})),ds:{ele:at.slice(20)}});assert.equal(vezes('mesp'),1);igual(quanto('des-24314'),[0,12]);assert.equal(A.conta()['des-24313'].at[0],fev(12));
  poe({log:at.slice(0,11).map(x=>({t:0,at:x,d:30}))});assert.equal(vezes('des-24313'),null);assert.equal(vezes('mesp'),0)});
test('primeiras vezes e volta completa',()=>{
  poe({log:[0,1,2,2,3,4,0].map((t,i)=>T(20-i*2,{t})),ela:{log:[C(3,4,{cam:1}),C(2,6)]}});igual(['pri-t','pri-r','pri-c','volta'].map(vezes),[1,1,1,1]);assert.equal(A.conta().volta.at[0],dia(10));poe({log:[T(1,{t:0}),T(0,{t:1})]});igual(quanto('volta'),[2,5])});
test('distâncias: em uma corrida só, também no cardio correndo; caminhada não vale',()=>{
  poe({ela:{log:[C(9,5),C(8,10.02),C(7,3),C(6,12,{cam:1})]},log:[T(5,{c:{q:'lev',km:5.2}}),T(4,{c:{q:'cam',km:6}}),T(3,{c:{q:'lev',min:30}})]});
  igual([vezes('km5'),vezes('km10'),vezes('km15')],[3,1,0]);igual(quanto('km15'),[10.02,15]);poe({ela:{log:[C(1,21),C(0,42.1)]}});igual([vezes('km21.1'),vezes('km42.2')],[2,1])});
test('recordes: só ao superar uma marca, e o tempo vale pela média da corrida',()=>{
  poe({ela:{log:[C(9,5,{min:30}),C(8,5,{min:31}),C(7,10,{min:58}),C(6,5)]}});let o=A.conta().rap5;igual([o.at,o.v],[[dia(7)],29]);assert.equal(vezes('rap10'),0);
  assert.equal(A.catalogo().find(m=>m.id==='rap10').pt,'Falta superar a sua marca');assert.equal(A.catalogo().find(m=>m.id==='rap21.1').pt,'0 de 1');
  poe({ela:{log:[5,6,7,6,5,8,8,9].map((km,i)=>C(20-i,km))}});o=A.conta().longa;igual([o.at,o.v],[[dia(15),dia(13)],9])});
test('recordes do dia: depois de 10 dias de atividade',()=>{
  const L=Array.from({length:11},(_,i)=>T(30-i*2,{d:30,k:200}));poe({log:L});igual([vezes('kcal'),vezes('minu')],[0,0]);poe({log:[...L.slice(0,10),T(1,{d:50,k:190}),T(1,{at:dia(1)+5,d:20,k:190})]});let o=A.conta();igual([o.kcal.v,o.minu.v],[380,70])});
test('planilha completa: vale para quem já terminou, com 3 ou 4 corridas por bloco',()=>{
  const P=(p,n,rs)=>Array.from({length:n},(_,w)=>rs.map(r=>({p,w,r,km:5,at:dia(200-w*4-r)}))).flat();poe({ela:{log:P('10',12,[0,1,3])}});igual(['bl1','bl6','bl12'].map(vezes),[1,1,1]);assert.equal(A.conta().bl12.at[0],dia(200-47));
  poe({ela:{log:P('10',12,[0,1,2])}});igual(quanto('bl1'),[0,1]);poe({ela:{log:[...P('10',6,[0,1,2,3]),...P('5',3,[0,1,3])]}});igual([vezes('bl1'),vezes('bl6')],[2,1]);igual(quanto('bl12'),[6,12])});
test('edição limitada: cada data vale só no dia, com a sua meta',()=>{
  igual([2025,2026,2027].map(A.quarta),[4,3,2]);
  const jan=[28,29,30,31].map(d=>em(2025,12,d)).concat([1,2,3,4,5,6].map(d=>em(2026,1,d)));poe({log:jan.map(at=>({t:0,at,d:30}))});assert.equal(vezes('ano-2026'),null);igual(quanto('ano-2027'),[0,7]); // dezembro não conta
  poe({log:[...jan,em(2026,1,7)].map(at=>({t:0,at,d:30}))});assert.equal(vezes('ano-2026'),1);assert.equal(vezes('vir-2025'),1);
  poe({log:[{t:0,at:em(2025,4,22),d:31},{t:0,at:em(2025,4,7),d:39},{t:0,at:em(2025,12,25),d:26}],ela:{log:[{p:'livre',w:0,r:0,km:5,at:em(2025,6,4)}]}});igual(['ter-2025','cor-2025','nat-2025','sau-2025','ter-2026'].map(vezes),[1,1,1,null,0]);
  poe({ela:{log:[{p:'livre',w:0,r:0,km:4,at:em(2026,6,3)}]}});hora(em(2026,6,3,20));igual(quanto('cor-2026'),[4,5]);assert.equal(vezes('ter-2027'),0);assert.equal(A.catalogo().find(m=>m.id==='cor-2026').pt,'4 km de 5 km');hora(AGORA)});
test('edição limitada: as conquistadas, da mais nova para a mais antiga, e depois as próximas, na ordem do calendário',()=>{
  poe({log:[{t:0,at:em(2025,4,22),d:40},{t:0,at:em(2026,3,8),d:40},{t:0,at:AGORA,d:9}]});const L=A.catalogo().filter(m=>m.g==='lim');igual(L.map(m=>m.id.slice(0,3)),['mul','ter','sau','ter','tra','mov','cor','ami','juv','cur','men','hal','gen','nat','vir','ano','val','mul']);igual(L.filter(m=>m.on).map(m=>m.id),['mul-2026','ter-2025']);
  assert.equal(L[2].pt,'7 abr 2026');assert.equal(L.find(m=>m.id==='nat-2026').r,'Faça 25 minutos de atividade em 24 dez ou 25 dez.');hora(em(2026,4,22,20));A.S.log.push({t:0,at:em(2026,4,22),d:12});assert.equal(A.catalogo().find(m=>m.id==='ter-2026').pt,'12 de 30');hora(AGORA)});
test('pausa: guarda a sequência, não soma dias e termina na primeira atividade',()=>{
  const h=A.dn(AGORA);poe({log:[9,8,1,0].map(n=>T(n)),ds:{pa:{[h-7]:h-1}}});igual(quanto('seq5'),[4,5]);igual(A.pausas(),[[h-7,h-2]]); // a de ontem encerrou
  poe({log:[9,8,0].map(n=>T(n)),ds:{pa:{[h-7]:h-3}}});igual(quanto('seq3'),[1,3]);assert.equal(A.pausaH(),undefined); // dois dias sem nada depois da pausa
  poe({log:[T(3)],ds:{pa:{[h-2]:h+400}}});igual(A.pausaH(),[h-2,h+87]);igual(quanto('seq3'),[1,3]); // no máximo 90 dias
  poe({log:[T(0)],ds:{pa:{[h]:h+5}}});igual(A.pausas(),[]);igual(A.daD(h),[2026,2,18]);assert.equal(A.dataN(h).getDate(),18)});
test('o que o último registro trouxe, do maior peso para o menor',()=>{
  poe({log:[4,3,2,1].map(n=>T(n)),ds:{ele:[dia(6)],ela:[]}});A.guardaM();A.S.log.push(T(0));igual(A.novasM().map(m=>m.id),['seq5']);A.guardaM();igual(A.novasM(),[]);
  poe({ela:{log:[C(1,5)]}});A.guardaM();A.S.ela.log.push(C(0,5));igual(A.novasM(),[]); // 5 km de novo não comemora
  poe();A.guardaM();A.S.ela.log.push(C(0,10.5));igual(A.novasM().map(m=>m.id),['km10','km5','pri-r'])});
test('a mais perto de sair, sem contar recordes',()=>{poe({log:[3,2,1,0].map(n=>T(n))});assert.equal(A.pertoM(A.catalogo()).id,'seq5')});
test('textos do verso cabem em linhas curtas, com a data ou o que falta',()=>{
  igual(A.quebra('OS 12 BLOCOS DA PLANILHA'),['OS 12 BLOCOS DA','PLANILHA']);igual(A.quebra('A',3),['A']);poe({log:[T(0)]});const L=A.catalogo(),m=L.find(q=>q.id==='pri-t'),f=L.find(q=>q.id==='seq5');
  assert.equal(m.verso[0][0],'META BATIDA');assert.equal(m.verso.at(-1)[0],'18 MAR 2026');assert.equal(f.verso[0][0],'META');assert.equal(f.verso.at(-1)[0],'1 DE 5');for(const q of L)assert.ok(q.verso.length<=6,q.id);
  assert.equal(A.dataM(AGORA,false),'18 mar')});
test('em inglês e em milhas',()=>{poe({ela:{log:[C(0,5.1)]}},{LG:'en',UD:'mi'});const L=A.catalogo(),m=L.find(q=>q.id==='km5');igual([m.n,m.f],['5K','3.1 mi in a single run']);assert.equal(L.find(q=>q.id==='km10').pt,'3.2 mi of 6.2 mi');assert.equal(A.dataM(AGORA),'Mar 18, 2026')});
test('listas: quantas, as mais recentes e a ordem dos meses e dos anos',()=>{
  poe({log:Array.from({length:14},(_,i)=>({t:0,at:em(2026,2,i+1),d:30})).concat({t:0,at:em(2025,4,22),d:40})});const L=A.catalogo(),r=A.recentes(L);assert.equal(A.contaM(L),r.length);assert.ok(r.every((m,i)=>!i||r[i-1].at>=m.at));
  igual(L.filter(m=>m.g==='des').map(m=>m.id),['des-24314','des-24313']);
  poe({log:[T(0)],ela:{log:[C(0,5)]}});igual(A.recentes(A.catalogo()).map(m=>m.id),['km5','pri-r','pri-t'])}); // no mesmo instante, a de maior peso primeiro
test('desenho: toda forma cabe no círculo de raio 1 e encosta nele',()=>{
  for(const f of Object.keys(A.FO)){const r=A.borda(f).map(([x,y])=>Math.hypot(x,y)),m=Math.max(...r);assert.ok(Math.abs(m-1)<1e-9&&Math.min(...r)>.6,f)}assert.equal(A.borda('roda',8).length,8);
  igual([A.leque(3,0,0,1).split('Z').length,A.estrela(0,0,1).split('L').length],[4,10]);assert.equal(A.tom(10,20,30),'hsl(10 20% 30%)');
  assert.equal(A.bola(0,0,2),'M-2 0A2 2 0 0 1 2 0A2 2 0 0 1 -2 0Z');assert.equal(A.traco(0,0,10,0,4),'M0.0 2.0A2 2 0 0 1 0.0 -2.0L10.0 -2.0A2 2 0 0 1 10.0 2.0Z');assert.ok(A.coracao(0,0,1).startsWith('M0.0 44.0C'));igual(A.gira(4,1,x=>Math.round(x)),[1,0,-1,0])});
test('desenho: o metal fecha a volta na mesma cor, e a que falta não tem cor',()=>{
  const q=[],x={createConicGradient:()=>({addColorStop:(...a)=>q.push(a)})};A.polido(x,['a','b','c','d'],0);igual([q[0],q.at(-1)],[[0,'b'],[1,'b']]);
  const m={on:true,cor:[1,2]};igual(A.matizM(m),[1,2]);igual(A.matizM({...m,on:false}),[220,7])});
