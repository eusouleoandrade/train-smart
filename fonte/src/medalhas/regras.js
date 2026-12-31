// ---------- medalhas: regras ----------
// Nada é guardado: as medalhas saem sempre do histórico. Por isso valem para o que já foi feito, seguem a conta e o backup, e somem se o registro for apagado.
// conta() devolve, por medalha, as datas em que ela foi conquistada (at) e quanto já foi feito (tem) do que é preciso (de)
const SEQS=[3,5,7,14,30,60,100],TOTS=[10,25,50,100,250,500],KMS=[5,10,15,21.1,42.2],BLS=[1,6,12];
const dn=ms=>{const d=new Date(ms);return Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())/864e5},daD=n=>{const d=new Date(n*864e5);return[d.getUTCFullYear(),d.getUTCMonth(),d.getUTCDate()]};
// corridas e cardio correndo do treino. Sem a distância exata anotada, vale a planejada
const correu=()=>[...corridas().map(l=>({at:l.at,km:qk(l),min:+l.min||0})),...S.log.filter(l=>l.c?.km>0&&l.c.q!=='cam').map(l=>({at:l.at,km:+l.c.km,min:+l.c.min||0}))].sort((a,b)=>a.at-b.at);
// a primeira quarta-feira de junho é o Dia Mundial da Corrida; 22 de abril, o Dia da Terra
const quarta=a=>1+(3-new Date(Date.UTC(a,5,1)).getUTCDay()+7)%7;
const conta=(vale=()=>true)=>{const F=feitos().filter(e=>vale(e.at)),A=F.filter(e=>e.q!=='d'),C1=correu().filter(e=>vale(e.at)),O={},hj=dn(Date.now()),[ano,mes]=daD(hj),p=(id,at,tem,de)=>{O[id]={at,tem:at.length?de:Math.min(tem,de),de}},um=e=>e?[e.at]:[];
  const D=new Map;for(const e of A){const n=dn(e.at),d=D.get(n)||{n,at:e.at,min:0,kc:0};d.min+=e.min;d.kc+=e.kc;D.set(n,d)}const L=[...D.values()],des=new Set(F.filter(e=>e.q==='d').map(e=>dn(e.at)));
  // dias seguidos: o descanso marcado não soma nem quebra, como pausar os anéis no app Fitness
  const emenda=(a,b)=>{for(let i=a+1;i<b;i++)if(!des.has(i))return false;return true},segue1=X=>{let q=0,a=null;return X.map(d=>{q=a!==null&&emenda(a,d.n)?q+1:1;a=d.n;return{...d,q}})},Q=segue1(L),u=Q.at(-1),agora=u&&emenda(u.n,hj)?u.q:0;
  for(const n of SEQS)p('seq'+n,Q.filter(d=>d.q===n).map(d=>d.at),agora,n);
  for(const n of TOTS)p('tot'+n,um(A[n-1]),A.length,n);
  // semana e mês perfeitos: todos os dias com atividade ou descanso marcado
  const grupo=(f,min,tam)=>{const G1=new Map;for(const e of F){const n=dn(e.at),k=f(n),g=G1.get(k)||{k,at:0,d:new Set,a:new Set};g.at=e.at;g.d.add(n);if(e.q!=='d')g.a.add(n);G1.set(k,g)}return[...G1.values()].map(g=>({...g,ok:g.a.size>=min&&g.d.size===tam(g.k)}))},doMes=n=>{const[a,m]=daD(n);return a*12+m};
  const W1=grupo(n=>Math.floor((n+3)/7),5,()=>7),M1=grupo(doMes,20,k=>new Date(Date.UTC(Math.floor(k/12),k%12+1,0)).getUTCDate()),mk=ano*12+mes,nm=new Date(Date.UTC(ano,mes+1,0)).getUTCDate(),dia=(G2,k)=>G2.find(g=>g.k===k)?.d.size||0;
  p('sem',W1.filter(g=>g.ok).map(g=>g.at),dia(W1,Math.floor((hj+3)/7)),7);p('mesp',M1.filter(g=>g.ok).map(g=>g.at),dia(M1,mk),nm);
  // desafio do mês: um por mês, e o deste mês aparece mesmo antes de conquistado
  for(const k of new Set([...L.map(d=>doMes(d.n)),mk])){const X=L.filter(d=>doMes(d.n)===k);if(X.length>=12||k===mk)p('des-'+k,um(X[11]),X.length,12)}
  p('pri-t',um(A.find(e=>e.q==='t')),0,1);p('pri-r',um(A.find(e=>e.q==='r'&&!e.cam)),0,1);p('pri-c',um(A.find(e=>e.cam)),0,1);
  let f=new Set;const V=[];for(const l of S.log.filter(e=>vale(e.at))){f.add(l.t);if(f.size===5){V.push(l.at);f=new Set}}p('volta',V,f.size,5);
  const mxk=Math.max(0,...C1.map(e=>e.km));for(const n of KMS)p('km'+n,C1.filter(e=>e.km>=n*.995).map(e=>e.at),mxk,n);
  // recordes: só contam quando superam uma marca anterior. min diz quantas marcas é preciso ter antes
  const rec=(id,X,min)=>{const at=[];let m=-Infinity;X.forEach((e,i)=>{if(e.v>m){if(i>=min)at.push(e.at);m=e.v}});p(id,at,X.length,min+1);O[id].v=at.length?Math.abs(m):0};
  for(const n of KMS)if(n!==15)rec('rap'+n,C1.filter(e=>e.min&&e.km>=n*.995).map(e=>({at:e.at,v:-e.min*Math.min(1,n/e.km)})),1);
  rec('longa',C1.map(e=>({at:e.at,v:e.km})),5);rec('kcal',L.map(d=>({at:d.at,v:d.kc})),10);rec('minu',L.map(d=>({at:d.at,v:d.min})),10);
  // planilha: a regenerativa é opcional, porque quem faz 3 corridas por bloco não tem
  const B=Object.keys(GOAL).map(g=>W12.map(w=>[0,1,3].map(r=>S.ela.log.find(l=>l.p===g&&l.w===w&&l.r===r&&vale(l.at))?.at)).filter(b=>b.every(Boolean)).map(b=>Math.max(...b)).sort((a,b)=>a-b)),mb=Math.max(...B.map(b=>b.length));
  for(const n of BLS)p('bl'+n,B.filter(b=>b.length>=n).map(b=>b[n-1]).sort((a,b)=>a-b),mb,n);
  // edição limitada: cada ano tem a sua. Sem conquistar, aparece a próxima data
  const lim=(id,fim,X,de)=>{const prox=hj<=fim(ano)?ano:ano+1;for(const a of new Set([...L.map(d=>daD(d.n)[0]),prox])){const[at,tem]=X(a);if(at.length||a===prox)p(`${id}-${a}`,at,tem,de)}},no=(a,m,d)=>Date.UTC(a,m,d)/864e5;
  lim('ano',a=>no(a,0,31),a=>{const J1=segue1(L.filter(d=>d.n>=no(a,0,1)&&d.n<=no(a,0,31)));return[um(J1.find(d=>d.q===7)),J1.at(-1)?.q||0]},7);
  lim('cor',a=>no(a,5,quarta(a)),a=>{const X=C1.filter(e=>dn(e.at)===no(a,5,quarta(a)));return[um(X.find(e=>e.km>=4.975)),Math.max(0,...X.map(e=>e.km))]},5);
  lim('ter',a=>no(a,3,22),a=>{const d=D.get(no(a,3,22));return[d?.min>=30?[d.at]:[],d?.min||0]},30);
  return O};
// ---------- medalhas: catálogo ----------
// a ordem e os grupos seguem a tela de prêmios do app Fitness. v é o peso: em uma conquista com várias, a de maior peso aparece primeiro
const GRUPOS=()=>({des:['Desafio do mês','Um novo a cada mês'],con:['Constância','Dias, semanas e meses sem parar'],tre:['Treinos e corridas','Primeiras vezes e distâncias'],rec:['Recordes','Você contra você'],pla:['Planilha de corrida','Os 12 blocos até a meta'],lim:['Edição limitada','Só valem na data']});
const dataM=(at,ano=true)=>new Date(at).toLocaleDateString(LOC(),{day:'numeric',month:'short',...(ano?{year:'numeric'}:{})}).replace(/ de |\./g,' ').replace(/ +/g,' ').trim();
const quebra=(t,n=19)=>t.split(' ').reduce((L,p)=>{const u=L.at(-1);if(u&&(u+' '+p).length<=n)L[L.length-1]=u+' '+p;else L.push(p);return L},[]);
const catalogo=(O=conta())=>{const L=[],MB=['bronze','prata','ouro'];
  // n: nome. r: o que fazer. f: o que foi feito, para o verso
  const m=(id,g,v,forma,metal,cor,cena,letra,n,r,f,x={})=>{const o=O[id],on=o.at.length>0,at=o.at.at(-1),pt=x.pt||(g!=='rec'?`${nf(o.tem)} de ${nf(o.de)}`:o.tem>=o.de-1?'Falta superar a sua marca':`${nf(o.tem)} de ${nf(o.de-1)}`),W=quebra(f.toUpperCase()),z=W.length>2?18:21,y0=2-(W.length-1)*z*.56;
    L.push({id,g,v,forma,metal,cor,cena,letra,n,r,f,on,at,vz:o.at.length,tem:o.tem,de:o.de,pt,verso:[[on?'META BATIDA':'META',13,y0-z*1.25,78],...W.map((t,i)=>[t,z,y0+i*z*1.12]),[on?dataM(at).toUpperCase():pt.toUpperCase(),15,y0+W.length*z*1.12+5,84]],...x})};
  const dist=o=>`${kmT(Math.round(o.tem*10)/10)} de ${kmT(o.de)}`,vezes=(o,b)=>o.v?b(o.v):'?';
  for(const id of Object.keys(O).filter(k=>k.startsWith('des-')).sort((a,b)=>b.slice(4)-a.slice(4))){const k=+id.slice(4),d=new Date(Math.floor(k/12),k%12,15),mm=d.toLocaleDateString(LOC(),{month:'long'}),ab=d.toLocaleDateString(LOC(),{month:'short'}).replace('.','').toUpperCase();
    m(id,'des',45,'sol','ouro',[(k%12*30+200)%360,72],'louros',[[ab,46,-9,70],[String(d.getFullYear()),25,25]],`Desafio de ${mm}`,`Registre atividade em 12 dias de ${mm}.`,`12 dias com atividade em ${mm}`)}
  SEQS.forEach((n,i)=>m('seq'+n,'con',30+i*9,'flor',['bronze','bronze','prata','prata','ouro','ouro','grafite'][i],[[28,85],[14,88],[2,82],[340,78],[318,70],[285,68],[262,75]][i],'chama',[[String(n),n>99?66:80,15],['DIAS',23,58]],`${n} dias seguidos`,`Registre atividade em ${n} dias seguidos. O descanso marcado não quebra a sequência.`,`${n} dias seguidos com atividade`));
  m('sem','con',40,'hexa','prata',[330,72],'semana',[['7',76,12],['DIAS',22,56]],'Semana perfeita','De segunda a domingo, todos os dias com atividade ou descanso marcado. São pelo menos 5 dias de atividade.','Uma semana inteira, de segunda a domingo');
  m('mesp','con',85,'hexa','ouro',[268,68],'semana',[['MÊS',56,12],['PERFEITO',20,52]],'Mês perfeito','Todos os dias do mês com atividade ou descanso marcado. São pelo menos 20 dias de atividade.','Um mês inteiro sem falhar');
  TOTS.forEach((n,i)=>m('tot'+n,'con',28+i*10,'octo',['bronze','bronze','prata','prata','ouro','grafite'][i],[[172,65],[188,75],[202,80],[218,78],[236,70],[4,80]][i],'halter',[[String(n),70,13],['ATIVIDADES',20,52]],`${n} atividades`,`Complete ${n} treinos, corridas ou caminhadas.`,`${n} atividades concluídas`));
  m('pri-t','tre',10,'octo','bronze',[14,82],'halter',[['1º',62,12],['TREINO',22,50]],'Primeiro treino','Conclua um treino.','O primeiro treino');
  m('pri-r','tre',12,'roda','bronze',[222,72],'estrada',[['1ª',62,-32],['CORRIDA',21,6]],'Primeira corrida','Registre uma corrida.','A primeira corrida');
  m('pri-c','tre',8,'roda','bronze',[140,55],'estrada',[['1ª',62,-32],['CAMINHADA',19,6]],'Primeira caminhada','Registre uma caminhada na Corrida.','A primeira caminhada');
  m('volta','tre',26,'octo','prata',[348,75],'halter',[['A–E',58,13],['5 TREINOS',21,50]],'Volta completa','Faça os 5 treinos, do A ao E.','Os 5 treinos, do A ao E');
  KMS.forEach((n,i)=>m('km'+n,'tre',[50,60,66,90,100][i],'roda',[...MB,'ouro','grafite'][i],[[12,85],[222,80],[165,65],[282,65],[348,80]][i],'estrada',[[String(Math.floor(n)),74,-32],['KM',25,9]],['5 km','10 km','15 km','Meia maratona','Maratona'][i],`Corra ${kmT(n)} de uma vez, na rua ou na esteira.`,`${kmT(n)} em uma corrida só`,{pt:dist(O['km'+n]),um:1}));
  KMS.filter(n=>n!==15).forEach((n,i)=>{const o=O['rap'+n],N=['5 km','10 km','Meia','Maratona'][i];m('rap'+n,'rec',[52,58,68,72][i],'escudo',[...MB,'grafite'][i],[[262,70],[202,80],[330,72],[20,85]][i],'raio',[[vezes(o,hms),50,4,112],[N.toUpperCase(),23,42]],['5 km mais rápidos','10 km mais rápidos','Meia mais rápida','Maratona mais rápida'][i],`Corra ${kmT(n)} em menos tempo do que antes. Vale a média da corrida.`,`${kmT(n)} em ${vezes(o,hms)}`)});
  m('longa','rec',48,'escudo','ouro',[232,72],'monte',[[vezes(O.longa,kmN),50,8,110],[UD.toUpperCase(),23,44]],'Corrida mais longa','Supere a sua maior distância, depois de 5 corridas.',`${vezes(O.longa,kmT)}, a maior distância`);
  m('kcal','rec',34,'escudo','prata',[14,88],'chama',[[vezes(O.kcal,nf),46,8,110],['KCAL',23,44]],'Recorde de calorias','Gaste mais em um dia do que em qualquer outro, depois de 10 dias de atividade.',`${vezes(O.kcal,nf)} kcal em um dia`);
  m('minu','rec',32,'escudo','bronze',[165,65],'raio',[[vezes(O.minu,nf),50,4,110],['MINUTOS',21,42]],'Recorde de minutos','Treine por mais tempo em um dia do que em qualquer outro, depois de 10 dias de atividade.',`${vezes(O.minu,nf)} minutos em um dia`);
  BLS.forEach((n,i)=>m('bl'+n,'pla',[36,64,98][i],'losango',MB[i],[[190,70],[212,80],[250,72]][i],'monte',[[String(n),56,24],[i?'BLOCOS':'BLOCO',21,57]],['Primeiro bloco','Meia planilha','Planilha completa'][i],['Complete as corridas de um bloco da planilha.','Complete 6 dos 12 blocos da planilha.','Complete os 12 blocos da planilha.'][i],['O primeiro bloco da planilha','6 blocos da planilha','Os 12 blocos da planilha'][i]));
  for(const id of Object.keys(O).filter(k=>/^(ano|cor|ter)-/.test(k)).sort((a,b)=>b.slice(4)-a.slice(4))){const[q,a]=id.split('-');
    if(q==='ano')m(id,'lim',74,'sol','ouro',[232,82],'fogos',[[a,50,44]],`Ano novo ${a}`,`Registre atividade em 7 dias seguidos de janeiro de ${a}.`,`7 dias seguidos em janeiro de ${a}`);
    if(q==='cor')m(id,'lim',76,'sol','prata',[350,80],'estrada',[['5',66,-34],[a,25,8]],`Dia da Corrida ${a}`,`Corra ${kmT(5)} no Dia Mundial da Corrida, ${dataM(new Date(+a,5,quarta(+a)),false)}.`,`${kmT(5)} no Dia Mundial da Corrida`,{pt:dist(O[id])});
    if(q==='ter')m(id,'lim',70,'sol','bronze',[128,55],'louros',[['30',50,-9],['MIN',22,24]],`Dia da Terra ${a}`,`Faça 30 minutos de atividade em ${dataM(new Date(+a,3,22),false)}.`,'30 minutos no Dia da Terra')}
  return L};
// o que o último registro trouxe. guardaM() anota, antes de cada mudança, o que já existia. Distância repetida não comemora de novo
let antesM=new Set;const guardaM=()=>{antesM=new Set([...S.log,...S.ela.log].map(l=>l.at))};
const novasM=()=>{const a=conta(at=>antesM.has(at)||S.ds.ele.includes(at)||S.ds.ela.includes(at));return catalogo().filter(m=>{const n=a[m.id]?.at.length||0;return m.vz>n&&!(m.um&&n)}).sort((x,y)=>y.v-x.v)};
// a mais perto de sair, para o destaque: só as que já começaram
const pertoM=L=>L.filter(m=>!m.on&&m.tem>0&&m.g!=='rec').sort((a,b)=>b.tem/b.de-a.tem/a.de)[0];
