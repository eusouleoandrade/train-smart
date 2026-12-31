// ---------- medalhas: desenho ----------
// Cada medalha tem uma forma, um metal, uma cor de esmalte e uma cena. O desenho sai em duas camadas: o esmalte (colorido) e o relevo (metal).
// As mesmas camadas servem para a medalha plana, da lista e da imagem compartilhada, e para as faces da medalha 3D. Medidas em um círculo de raio 100
const MT={ouro:['#fff0b8','#f3b73f','#9a5a10','#5a3006'],prata:['#ffffff','#c9d2dc','#6c7885','#363f4a'],bronze:['#ffdcc0','#d98a52','#80421b','#472009'],grafite:['#dfe6f0','#69758a','#2b3342','#10151f']};
// raio da borda em cada ângulo: ondas em volta de um círculo, ou um polígono de cantos redondos, dado pela direção e distância de cada lado
const poli=(n,a0=90,p=16)=>({L:Array.from({length:n},(_,i)=>[a0+i*360/n,1]),p}),FO={
  roda:{n:0,k:0},flor:{n:12,k:.045},sol:{n:20,k:.035},hexa:poli(6),octo:poli(8,90,22),
  escudo:{L:[[90,.86],[8,.86],[172,.86],[-48,.9],[-132,.9]],p:13},losango:{L:[[45,1],[135,1],[225,1],[315,1]],p:7}};
const raioF=(f,a)=>f.L?f.L.reduce((s,[d,r])=>s+Math.max(0,Math.cos(a-d*R)/r)**f.p,0)**(-1/f.p):1-f.k+f.k*Math.cos(a*f.n);
const borda=(nome,N=240)=>{const f=FO[nome],r=Array.from({length:N},(_,i)=>raioF(f,i/N*2*Math.PI)),m=Math.max(...r);return r.map((q,i)=>[q/m*Math.cos(i/N*2*Math.PI),q/m*Math.sin(i/N*2*Math.PI)])};
const contorno=(nome,e)=>{const p=new Path2D;borda(nome).forEach(([x,y],i)=>p[i?'lineTo':'moveTo'](x*e,-y*e));p.closePath();return p};
const tela2=(N,w=N)=>{const c=document.createElement('canvas');c.width=w;c.height=N;return c};
// esmalte: [caminho, tom]; tom de -1 (escuro) a 1 (claro). Entre as peças fica um fio de metal. solto: o que é todo de metal
const leque=(n,cx,cy,r)=>Array.from({length:n},(_,i)=>{const a=i*2*Math.PI/n,b=(i+.5)*2*Math.PI/n;return`M${cx} ${cy}L${cx+r*Math.cos(a)} ${cy+r*Math.sin(a)}L${cx+r*Math.cos(b)} ${cy+r*Math.sin(b)}Z`}).join('');
const estrela=(x,y,r)=>Array.from({length:10},(_,i)=>{const a=-Math.PI/2+i*Math.PI/5,q=i%2?r*.45:r;return`${i?'L':'M'}${(x+q*Math.cos(a)).toFixed(1)} ${(y+q*Math.sin(a)).toFixed(1)}`}).join('')+'Z';
const louro=(()=>{let s='';for(const m of[-1,1])for(let i=0;i<9;i++){const a=(84-i*17)*R,x=m*Math.cos(a)*64,y=Math.sin(a)*64,d=a-Math.PI/2+.45*(i%2?1:-1),l=21-i*.8,u=[m*Math.cos(d)*l,Math.sin(d)*l],v=[-u[1]*.4,u[0]*.4];
  s+=`M${x} ${y}Q${x+u[0]*.5+v[0]} ${y+u[1]*.5+v[1]} ${x+u[0]} ${y+u[1]}Q${x+u[0]*.5-v[0]} ${y+u[1]*.5-v[1]} ${x} ${y}Z`}return s})();
const CENA={
  estrada:{luz:[leque(18,0,30,160)],pe:[['M-34 32A34 34 0 0 1 34 32Z',1],['M-110 34C-70 10-40 24-7 32L-58 110H-110Z',-.35],['M110 38C76 6 42 22 7 32L58 110H110Z',-.2],['M-7 32H7L58 110H-58Z',-.9]],solto:['M-1.500 37h3l1 7h-5zM-3 50h6l1.500 10h-9zM-5.200 67h10.400l2.400 17h-15.200z']},
  chama:{luz:[leque(24,0,0,150)],pe:[['M4-78C12-54 52-36 50 14C49 52 24 74 0 74C-26 74-50 54-50 18C-50-6-36-20-28-38C-22-28-18-22-10-20C-14-42-10-62 4-78Z',.55],['M2-34C8-16 33-6 32 28C31 52 16 66 0 66C-18 66-32 52-32 30C-32 14-22 6-17-6C-12 0-10 4-5 5C-8-10-6-24 2-34Z',-.55]],solto:[]},
  halter:{luz:[leque(20,0,-24,150)],pe:[],solto:['M-22-46h44v8h-44zM-36-62h12a3 3 0 0 1 3 3v34a3 3 0 0 1-3 3h-12a3 3 0 0 1-3-3v-34a3 3 0 0 1 3-3zM24-62h12a3 3 0 0 1 3 3v34a3 3 0 0 1-3 3h-12a3 3 0 0 1-3-3v-34a3 3 0 0 1 3-3zM-51-54h7a2.500 2.500 0 0 1 2.500 2.500v19a2.500 2.500 0 0 1-2.500 2.500h-7a2.500 2.500 0 0 1-2.500-2.500v-19a2.500 2.500 0 0 1 2.500-2.500zM44-54h7a2.500 2.500 0 0 1 2.500 2.500v19a2.500 2.500 0 0 1-2.500 2.500h-7a2.500 2.500 0 0 1-2.500-2.500v-19a2.500 2.500 0 0 1 2.500-2.500z']},
  louros:{luz:[leque(24,0,0,150)],pe:[['M46 0A46 46 0 1 1-46 0A46 46 0 1 1 46 0Z',-.45]],solto:[louro]},
  monte:{luz:[leque(18,24,-30,150)],pe:[['M38-34A14 14 0 1 1 10-34A14 14 0 1 1 38-34Z',1],['M-110 60L-46-6L-20 22L10-18L110 70V110H-110Z',-.35],['M-110 110V74L-40 34L20 62L60 44L110 78V110Z',-.8]],solto:['M-47.500-8V-46L-20-37L-44.500-28V-8z']},
  raio:{luz:[leque(22,0,-6,150)],pe:[['M12-80L-34-8H-6L-16 44L36-28H6Z',.9]],solto:[]},
  fogos:{luz:[],pe:[],solto:[[0,-20,48,16],[-46,18,24,12],[46,14,26,12]].map(([x,y,r,n])=>Array.from({length:n},(_,i)=>{const a=i*2*Math.PI/n,c=Math.cos(a),s=Math.sin(a),q=i%2?.72:1;return`M${x+c*r*.38} ${y+s*r*.38}L${x+c*r*q-s*2} ${y+s*r*q+c*2}A2.200 2.200 0 0 0 ${x+c*r*q+s*2} ${y+s*r*q-c*2}Z`}).join('')).concat(estrela(-28,-58,6),estrela(56,-34,5),estrela(-62,-22,5))},
  semana:{luz:[leque(28,0,0,150)],pe:[],solto:Array.from({length:7},(_,i)=>{const a=(-162+i*24)*R;return estrela(Math.cos(a)*60,Math.sin(a)*60+6,9.5)})}};
const tom=(h,s,l)=>`hsl(${h} ${s}% ${l}%)`;
// N é o lado em pixels. letra: [texto, tamanho, altura, largura máxima]
const camadas=(m,N,raio=84)=>{const E=N/208,e=tela2(N),r=tela2(N),x=e.getContext('2d'),y=r.getContext('2d'),C=CENA[m.cena],[h,s]=m.cor,cam=contorno(m.forma,raio);for(const c of[x,y]){c.translate(N/2,N/2);c.scale(E,E);c.clip(cam)}
  const g=x.createRadialGradient(0,-30,6,0,0,108);g.addColorStop(0,tom(h,s,50));g.addColorStop(.6,tom(h,s,33));g.addColorStop(1,tom(h,s,17));x.fillStyle=g;x.fillRect(-104,-104,208,208);
  x.fillStyle=tom(h+14,Math.min(100,s+8),74);x.globalAlpha=.2;for(const p of C.luz)x.fill(new Path2D(p));x.globalAlpha=1;
  y.fillStyle=y.strokeStyle='#fff';y.lineJoin=y.lineCap='round';y.lineWidth=2;
  for(const[p,t]of C.pe){const q=new Path2D(p),z=x.createLinearGradient(0,-80,0,90),l=40+t*24;z.addColorStop(0,tom(h+t*22,s,Math.min(88,l+12)));z.addColorStop(1,tom(h+t*12,s,Math.max(7,l-10)));x.fillStyle=z;x.fill(q);y.save();y.globalCompositeOperation='destination-out';y.fill(q);y.restore();y.stroke(q)}
  for(const p of C.solto)y.fill(new Path2D(p));
  // cada letra abre um vão escuro em volta dela, para ler bem sobre a cena
  for(const c of[x,y]){c.textAlign='center';c.textBaseline='middle'}
  for(const[t,z,a,w=128]of m.letra){const f=k=>`700 ${k}px "Barlow Condensed","Arial Narrow",sans-serif`;y.font=f(z);const k=Math.min(z,z*w/y.measureText(t).width);x.font=y.font=f(k);x.lineJoin='round';x.lineWidth=k*.17;x.strokeStyle=x.fillStyle=tom(h,s,13);x.globalAlpha=.88;x.strokeText(t,0,a);x.globalAlpha=1;y.globalCompositeOperation='destination-out';y.lineWidth=k*.17;y.strokeText(t,0,a);y.globalCompositeOperation='source-over';y.fillText(t,0,a)}
  return{e,r}};
// pinta uma máscara com uma cor ou um degradê
const tinge=(c,f)=>{const o=tela2(c.height,c.width),x=o.getContext('2d');x.drawImage(c,0,0);x.globalCompositeOperation='source-in';x.fillStyle=f;x.fillRect(0,0,o.width,o.height);return o};
// a que ainda falta: aço escuro, sem cor
const CINZA=[220,7],APAGADA=['#8d9199','#5d6169','#3b3e45','#26282d'];
// metal polido visto de frente: reflexos claros e escuros em volta do centro
const polido=(x,[a,b,c,d],giro)=>{const g=x.createConicGradient(giro,0,0);[b,a,b,c,b,a,c,d,c,b,a,b,c,d,b].forEach((q,i,L)=>g.addColorStop(i/(L.length-1),q));return g};
const plana=(m,N,on=true,tras=false)=>{const o=tela2(N),x=o.getContext('2d'),M=on?MT[m.metal]:APAGADA,E=N/208,cam=k=>contorno(m.forma,k),no=f=>{x.save();x.translate(N/2,N/2);x.scale(E,E);f();x.restore()},{e,r}=tras?{e:null,r:verso(m,N)}:camadas(on?m:{...m,cor:CINZA},N);
  no(()=>{x.fillStyle=M[3];x.fill(cam(100));[[99,-.9],[92,2.2],[90,-.4]].forEach(([k,g])=>{x.fillStyle=polido(x,M,g);x.fill(cam(k))});x.fillStyle=tras?M[2]:M[3];x.fill(cam(85.5))});if(e)x.drawImage(e,0,0);
  // sombra de dentro da borda, relevo com luz de cima e brilho de vidro
  no(()=>{x.clip(cam(84));x.lineWidth=9;x.strokeStyle='#0005';x.translate(0,1.5);x.stroke(cam(86))});
  const d=N/300;x.globalAlpha=.7;x.drawImage(tinge(r,'#000'),d*.9,d*1.7);x.globalAlpha=1;x.drawImage(tinge(r,M[0]),-d*.5,-d*.9);const g=x.createLinearGradient(0,N*.12,0,N*.9);[[0,M[0]],[.3,M[1]],[.47,M[0]],[.52,M[tras?1:2]],[.72,M[1]],[1,M[0]]].forEach(q=>g.addColorStop(...q));x.drawImage(tinge(r,g),0,0);
  no(()=>{x.clip(cam(84));const v=x.createLinearGradient(-60,-90,30,30);v.addColorStop(0,'#fff7');v.addColorStop(1,'#fff0');x.fillStyle=v;x.beginPath();x.ellipse(-22,-62,104,62,-.35,0,7);x.fill()});return o};
// verso: a meta batida, gravada no metal. linhas: [texto, tamanho, altura]
const MARCA=['M8 7h7v18h-7zM33 7h7v18h-7zM3 11h6v10h-6zM39 11h6v10h-6zM14 13h20v6h-20z','M20.500 18V28.500A12 12 0 0 0 32.500 40.500H37M28.800 25.200V27.500A4.700 4.700 0 0 0 33.500 32.200H37'];
const verso=(m,N)=>{const E=N/208,r=tela2(N),y=r.getContext('2d');y.translate(N/2,N/2);y.scale(E,E);y.fillStyle=y.strokeStyle='#fff';y.textAlign='center';y.textBaseline='middle';y.lineCap='round';
  y.save();y.translate(-15,-73);y.scale(.62,.62);y.fill(new Path2D(MARCA[0]));y.lineWidth=5.2;y.stroke(new Path2D(MARCA[1]));y.restore();
  for(const[t,z,a,w=m.forma==='losango'?96:m.forma==='escudo'?104:126]of m.verso){const f=k=>`700 ${k}px "Barlow Condensed","Arial Narrow",sans-serif`;y.font=f(z);y.font=f(Math.min(z,z*w/y.measureText(t).width));y.fillText(t,0,a)}return r};
