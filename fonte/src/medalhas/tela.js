// ---------- medalhas: confete e serpentina ----------
// cores e serpentinas mudam quando há medalha
const confete=(co=['#d93f1d','#2548d4','#a9ecff','#ffffff','#ffb39e'],fitas=0)=>{if(still)return;const c=$('conf'),x=c.getContext('2d'),z=Math.min(2,devicePixelRatio),w=innerWidth,H=innerHeight,al=Math.random;c.width=w*z;c.height=H*z;x.scale(z,z);
  const y0=H*(fitas?.34:.55),P=Array.from({length:fitas?150:110},(_,i)=>({x:w/2+(al()-.5)*90,y:y0,a:(al()-.5)*(fitas?17:13),b:-(fitas?3:8)-al()*13,r:al()*6,s:6+al()*7,g:al()*.2+.06,c:co[i%co.length]}));
  // serpentinas: saem dos dois lados e desenrolam enquanto caem
  const F=Array.from({length:fitas},(_,i)=>{const e=i%2;return{x:e?w+12:-12,y:H*(.42+al()*.2),a:(e?-1:1)*(4+al()*7),b:-9-al()*7,f:al()*6,l:12+al()*7,c:co[i%co.length],p:[]}});let n=0;cancelAnimationFrame(cfr);
  const q=()=>{x.clearRect(0,0,w,H);x.globalAlpha=Math.min(1,(250-n)/50);
    for(const f of F){f.x+=f.a;f.y+=f.b;f.b+=.27;f.a*=.976;f.p.unshift([f.x+Math.sin(n*.34+f.f)*f.l,f.y+Math.cos(n*.34+f.f)*f.l*.45]);f.p.length=Math.min(f.p.length,34);x.strokeStyle=f.c;x.lineCap='round';for(let i=1;i<f.p.length;i++){x.lineWidth=1.5+3.5*Math.abs(Math.sin(i*.42+f.f));x.beginPath();x.moveTo(...f.p[i-1]);x.lineTo(...f.p[i]);x.stroke()}}
    for(const p of P){p.x+=p.a;p.y+=p.b;p.b+=.36;p.b*=fitas?.975:1;p.a*=.975;p.r+=p.g;x.save();x.translate(p.x,p.y);x.rotate(p.r);x.scale(1,Math.cos(p.r*1.7));x.fillStyle=p.c;x.fillRect(-p.s/2,-p.s/3,p.s,p.s/1.5);x.restore()}
    if(n++<250&&!$('done').hidden)cfr=requestAnimationFrame(q);else x.clearRect(0,0,w,H)};q()};
// ---------- medalhas: palco ----------
// a medalha gira com o dedo e, com um toque, mostra o verso. Uma mola leva sempre para a face mais próxima
let palco=null,V3=null;const visor=()=>{if(!V3){try{V3=window.THREE&&G3?faz3D(window.THREE):null}catch{}V3??=faz2D()}return V3};
const matizM=(m,on=m.on)=>on?m.cor:CINZA;
const abreP=(m,entra)=>{const v=visor(),h=$('palb'),e=h.clientWidth,P={m,a:entra&&!still?-9.4:0,v:0,alvo:0,k:entra&&!still?.05:1,t:0,arr:null};palco=P;v.poe(m,m.on);v.mede(e,e,Math.min(2,devicePixelRatio));h.replaceChildren(v.cv);
  const pinta=()=>v.pinta(P.a+(still||P.arr?0:.16*Math.sin(P.t*1.1)),.07+(still?0:.05*Math.sin(P.t*.8)),P.k),face=()=>{h.setAttribute('aria-pressed',Math.abs(Math.round(P.alvo/Math.PI))%2===1)};face();
  let ant=0;const passo=n=>{if(palco!==P)return;const d=Math.min(.04,(n-ant)/1000);ant=n;P.t+=d;if(!P.arr){P.v+=((P.alvo-P.a)*26-P.v*5.4)*d;P.a+=P.v*d}P.k+=(1-P.k)*Math.min(1,d*4.5);pinta();requestAnimationFrame(passo)};
  if(still)pinta();else requestAnimationFrame(n=>{ant=n;passo(n)});
  const vai=a=>{P.alvo=a;if(still){P.a=a;pinta()}face()};
  h.onpointerdown=e=>{P.arr={x:e.clientX,a:P.a,n:0,t:performance.now()};try{h.setPointerCapture(e.pointerId)}catch{}};
  h.onpointermove=e=>{const q=P.arr;if(!q)return;const x=e.clientX-q.x;q.n=Math.max(q.n,Math.abs(x));const a=q.a+x*.013,t=performance.now();P.v=(a-P.a)/Math.max(.008,(t-q.t)/1000);q.t=t;P.a=a;if(still)pinta()};
  h.onpointerup=h.onpointercancel=()=>{const q=P.arr;P.arr=null;if(q?.n>6){P.v=Math.max(-22,Math.min(22,P.v));P.giro=true;vai(Math.round((P.a+P.v*.16)/Math.PI)*Math.PI)}};
  // um toque dá uma volta e meia e para do outro lado. O clique que vem depois de arrastar não conta
  h.onclick=()=>{if(P.giro){P.giro=false;return}vai(P.alvo+Math.PI*(still?1:3))}};
const saiM=()=>{palco=null;$('pal').hidden=true;$('done').className='';$('dlm').hidden=$('dx').hidden=$('dz').hidden=true;$('de').textContent='';$('dc').textContent='Fechar'};
// abre uma medalha. F traz a festa: título, texto e números da atividade
const abreM=(L,i=0,F=null)=>{const m=L[i],[h,s]=matizM(m),D=$('done');D.className=['med',m.on?'':'falta',F?'festa':''].join(' ');D.style.setProperty('--h',h);D.style.setProperty('--s',s+'%');$('pal').hidden=false;$('palt').textContent=F?F.h:m.on?'':'Ainda não conquistada';
  $('dt').textContent=m.n;$('dp').textContent=m.on?`${m.f}, em ${dataM(m.at)}.${m.vz>1&&!m.um?` Já são ${m.vz} vezes.`:''}`:m.r;
  $('ds').innerHTML=F?F.st.map(x=>`<div><b>${x[0]}</b>${x[1]}</div>`).join(''):m.on?'':`<div class="bar"><i style="width:${Math.min(1,m.tem/m.de)*100}%"></i></div><span>${m.pt}</span>`;$('ds').className=F?'stats':'fal';
  $('dx').hidden=!F?.p;$('dx').textContent=F?.p||'';$('de').textContent='';
  const d=$('dlm');d.hidden=!F||L.length<2;d.replaceChildren(...(d.hidden?[]:L.map((q,j)=>{const b=document.createElement('button');b.setAttribute('aria-label',q.n);b.setAttribute('aria-pressed',i===j);b.append(mini(q,56));b.onclick=()=>{const x=d.scrollLeft;abreM(L,j,F);d.scrollLeft=x};return b})));
  $('dz').hidden=!m.on;$('dz').innerHTML=`${icoI('M12 15V3.500M8 7l4-3.500L16 7M8.500 10.500H5.500v10h13v-10h-3')}Compartilhar`;$('dz').onclick=()=>mandaM(m);D.hidden=false;abreP(m,!!F)};
// a festa: a medalha entra girando, com confete e serpentina nas cores dela
const festaM=(L,h,p,st)=>{put(LS+'md',true);abreM(L,0,{h,p,st});$('dc').focus({preventScroll:true});const m=L[0],[c,s]=m.cor;confete([...MT[m.metal].slice(0,2),tom(c,s,58),tom(c,s,76),'#ffffff'],10)};
// quem marca uma corrida direto na lista não vê a festa comum, só a da medalha
const soM=h=>{const L=novasM();if(L.length)festaM(L,h,'',[])};
// ---------- medalhas: imagem para compartilhar ----------
const imagemM=m=>{const W=1080,H=1350,c=tela2(H,W),x=c.getContext('2d'),[h,s]=m.cor,v=visor(),f=k=>`700 ${k}px "Barlow Condensed","Arial Narrow",sans-serif`,g=x.createRadialGradient(W/2,560,60,W/2,560,980);g.addColorStop(0,tom(h,s,42));g.addColorStop(.5,tom(h,s,20));g.addColorStop(1,tom(h,s,7));x.fillStyle=g;x.fillRect(0,0,W,H);
  x.save();x.translate(W/2,560);x.fillStyle=tom(h,s,80);const l=x.createRadialGradient(0,0,200,0,0,900);l.addColorStop(0,'#ffffff30');l.addColorStop(1,'#ffffff00');x.fillStyle=l;x.fill(new Path2D(leque(26,0,0,1300)));x.restore();
  // sombra no chão e a medalha, na mesma luz da tela
  x.save();x.translate(W/2,985);x.scale(1,.09);const z=x.createRadialGradient(0,0,20,0,0,330);z.addColorStop(0,'#000a');z.addColorStop(1,'#0000');x.fillStyle=z;x.fillRect(-340,-340,680,680);x.restore();
  v.poe(m,true);v.mede(960,960,1);v.pinta(-.3,.08);x.drawImage(v.cv,W/2-480,70,960,960);const e=$('palb').clientWidth;v.mede(e,e,Math.min(2,devicePixelRatio));v.pinta(palco.a,.07);
  const t=(q,k,y,cor='#fff')=>{x.font=f(k);x.fillStyle=cor;x.fillText(q,W/2,y,940)};x.textAlign='center';t(m.n.toUpperCase(),104,1112);t(m.f,46,1172,'#ffffffd9');t(dataM(m.at),40,1226,'#ffffffa6');
  x.font=f(46);const u=x.measureText('trainsmart.com.br').width,x0=(W-u-62)/2;x.save();x.translate(x0,1262);x.scale(1.05,1.05);x.fillStyle=x.strokeStyle='#fff';x.lineWidth=5.2;x.lineCap='round';x.fill(new Path2D(MARCA[0]));x.stroke(new Path2D(MARCA[1]));x.restore();x.textAlign='left';x.fillStyle='#fff';x.fillText('trainsmart.com.br',x0+62,1302);return c};
const mandaM=async m=>{const b=$('dz');b.disabled=true;$('de').textContent='';const n=m.n.normalize('NFD').replace(/[^\w ]/g,'').trim().toLowerCase().replace(/ +/g,'-'),q=await new Promise(r=>imagemM(m).toBlob(r,'image/png'));const ok=await entrega(new File([q],`trainsmart-${n}.png`,{type:'image/png'}));b.disabled=false;if(!ok)$('de').textContent='A imagem não foi compartilhada.'};
// ---------- medalhas: listas ----------
// as medalhas planas já desenhadas ficam guardadas, para a lista abrir sem espera
const feitasM=new Map,mini=(m,px)=>{const N=Math.round(px*Math.min(2,devicePixelRatio)),k=JSON.stringify([m.id,m.on,m.letra,N]);let o=feitasM.get(k);if(!o){o=plana(m,N,m.on);feitasM.set(k,o)}const c=tela2(N);c.getContext('2d').drawImage(o,0,0);c.style.width=px+'px';c.setAttribute('aria-hidden','true');return c};
const contaM=L=>L.filter(m=>m.on).length,recentes=L=>L.filter(m=>m.on).sort((a,b)=>b.at-a.at||b.v-a.v);
let LM=[];
// destaque no Progresso: as últimas conquistadas e a próxima
const cartaoM=()=>{LM=catalogo();const n=contaM(LM),p=pertoM(LM);return`<section class="s"><h2>Conquistas</h2><button id="mql"><span class="mds"></span><span class="mdt"><b>${n?`${qt(n,'medalha','medalhas')} de ${LM.length}`:'Suas medalhas começam aqui'}</b><small>${p?`Mais perto: ${p.n}, ${p.pt}`:'Veja o que dá para conquistar'}</small></span>${SETAD}</button></section>`};
const pintaL=()=>{const q=recentes(LM).slice(0,3);$('mql').querySelector('.mds').append(...(q.length?q:LM.filter(m=>/^(pri-t|seq5|km5)$/.test(m.id))).map(m=>mini(m,92)));$('mql').onclick=()=>go('medalhas')};
// pausa da sequência, para quem viaja ou adoece
const pausaT=()=>{const q=pausaH();return`<div class="mdq"><p>${q?`<b>Sequência pausada</b>Até ${dataM(dataN(q[1]))}, ou até a próxima atividade`:'<b>Vai viajar ou adoeceu?</b>A pausa guarda a sua sequência'}</p><button id="mpa">${q?'Retomar':'Pausar'}</button></div>`};
const ligaPa=()=>{$('mpa').onclick=()=>{const q=pausaH(),h=dn(Date.now()),pinta=()=>{const y=scrollY;view();scrollTo(0,y)};
  if(q){pergunta('Retomar a sequência?','A partir de hoje, um dia sem atividade volta a quebrar a sequência.','Retomar',()=>{change(s=>{if(q[0]>=h)delete s.ds.pa[q[0]];else s.ds.pa[q[0]]=h-1});pinta()});return}
  // quem já fez algo hoje pausa a partir de amanhã
  const de=[...S.log,...S.ela.log].some(l=>dn(l.at)===h)?h+1:h;let n=7;
  janela('Pausar a sequência','Os dias da pausa não quebram a sequência. Ela termina antes se você registrar uma atividade.',`<div class="seg mdo" role="group" aria-label="Tempo da pausa">${[[3,'3 dias'],[7,'1 semana'],[14,'2 semanas'],[30,'1 mês'],[90,'90 dias']].map(([v,t])=>`<button data-pn="${v}">${t}</button>`).join('')}</div>`,'<button id="jx">Cancelar</button><button class="go" id="jok"></button>');
  const L=qa('[data-pn]',$('callb')),poe=()=>{L.forEach(b=>b.setAttribute('aria-pressed',+b.dataset.pn===n));$('jok').textContent=`Pausar até ${dataM(dataN(de+n-1),false)}`};L.forEach(b=>b.onclick=()=>{n=+b.dataset.pn;poe()});poe();$('jx').onclick=fechaC;$('jok').onclick=()=>{fechaC();change(s=>{s.ds.pa[de]=de+n-1});pinta()}}};
const medalhasV=()=>{cur=null;LM=catalogo();const n=contaM(LM),p=pertoM(LM),g=GRUPOS();
  app.innerHTML=`<section class="hero slim mdh"><button id="mdv" aria-label="Voltar">${icoB('voltar')}</button><div><h1>Conquistas</h1><p>${n?`${qt(n,'medalha','medalhas')} de ${LM.length}`:'A primeira está a um treino de distância'}</p></div></section>${p?`<section class="s"><button class="mdp" data-md="${p.id}"><span class="mdc"></span><span><small>Mais perto de conquistar</small><b>${p.n}</b><span class="bar"><i style="width:${p.tem/p.de*100}%"></i></span><small>${p.pt}</small></span></button></section>`:''}
  ${Object.keys(g).map(k=>{const X=LM.filter(m=>m.g===k);return`<section class="s"><div class="mdg"><h2>${g[k][0]}</h2><b>${contaM(X)}/${X.length}</b></div><p class="mut">${g[k][1]}</p>${k==='con'?pausaT():''}<div class="mdx">${X.map(m=>`<button data-md="${m.id}" class="${m.on?'':'falta'}"><span class="mdc"></span><b>${m.n}</b><small>${m.on?dataM(m.at)+(m.vz>1&&!m.um?`, ${m.vz}×`:''):m.pt}</small></button>`).join('')}</div></section>`}).join('')}`;
  const acha=b=>LM.find(m=>m.id===b.dataset.md);qa('[data-md]',app).forEach(b=>b.querySelector('.mdc').append(mini(acha(b),104)));on('[data-md]',b=>abreM([acha(b)]));ligaPa();$('mdv').onclick=volta1};
// ---------- medalhas: aviso de quem já usava o app ----------
const cartaM=()=>{if(get(LS+'md')||!temD())return'';const n=contaM(catalogo());return n?`<section class="s lem" id="lemm"><div class="ban"><span class="mdc"></span><div><h3>${n===1?'Você já tem 1 medalha':`Você já tem ${n} medalhas`}</h3><p>Pelo que já fez no app</p></div><button class="go" id="mda">Ver</button><button class="fx" id="mdn" aria-label="Agora não">${icoI('M7 7l10 10M17 7L7 17')}</button></div></section>`:''};
const ligaM=re=>{if(!$('lemm'))return;const L=catalogo().filter(m=>m.on).sort((a,b)=>b.v-a.v);$('lemm').querySelector('.mdc').append(mini(L[0],56));$('mdn').onclick=()=>{put(LS+'md',true);re()};$('mda').onclick=()=>{festaM(L,`Você já tem ${qt(L.length,'medalha','medalhas')}!`,'Elas valem pelo que você já registrou. Veja todas em Progresso, Conquistas.',[]);re()}};
