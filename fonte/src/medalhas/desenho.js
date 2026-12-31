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
// membros de um boneco: um traço grosso de pontas redondas. bola e gira ajudam nas outras cenas
const traco=(x,y,a,b,w=9)=>{const d=Math.hypot(a-x,b-y),u=(a-x)/d*w/2,v=(b-y)/d*w/2,n=q=>q.toFixed(1),r=w/2;return`M${n(x-v)} ${n(y+u)}A${r} ${r} 0 0 1 ${n(x+v)} ${n(y-u)}L${n(a+v)} ${n(b-u)}A${r} ${r} 0 0 1 ${n(a-v)} ${n(b+u)}Z`},bola=(x,y,r,s=r)=>`M${x-r} ${y}A${r} ${s} 0 0 1 ${x+r} ${y}A${r} ${s} 0 0 1 ${x-r} ${y}Z`;
const coracao=(x,y,k)=>{const p=(a,b)=>`${(x+a*k).toFixed(1)} ${(y+b*k).toFixed(1)}`;return`M${p(0,44)}C${p(-62,2)} ${p(-60,-30)} ${p(-44,-42)}C${p(-28,-54)} ${p(-8,-46)} ${p(0,-26)}C${p(8,-46)} ${p(28,-54)} ${p(44,-42)}C${p(60,-30)} ${p(62,2)} ${p(0,44)}Z`};
const gira=(n,r,f)=>Array.from({length:n},(_,i)=>{const a=i*2*Math.PI/n;return f(Math.cos(a)*r,Math.sin(a)*r,a)});
const CENA={
  estrada:{luz:[leque(18,0,30,160)],pe:[['M-34 32A34 34 0 0 1 34 32Z',1],['M-110 34C-70 10-40 24-7 32L-58 110H-110Z',-.35],['M110 38C76 6 42 22 7 32L58 110H110Z',-.2],['M-7 32H7L58 110H-58Z',-.9]],solto:['M-1.500 37h3l1 7h-5zM-3 50h6l1.500 10h-9zM-5.200 67h10.400l2.400 17h-15.200z']},
  chama:{luz:[leque(24,0,0,150)],pe:[['M4-78C12-54 52-36 50 14C49 52 24 74 0 74C-26 74-50 54-50 18C-50-6-36-20-28-38C-22-28-18-22-10-20C-14-42-10-62 4-78Z',.55],['M2-34C8-16 33-6 32 28C31 52 16 66 0 66C-18 66-32 52-32 30C-32 14-22 6-17-6C-12 0-10 4-5 5C-8-10-6-24 2-34Z',-.55]],solto:[]},
  halter:{luz:[leque(20,0,-24,150)],pe:[],solto:['M-22-46h44v8h-44zM-36-62h12a3 3 0 0 1 3 3v34a3 3 0 0 1-3 3h-12a3 3 0 0 1-3-3v-34a3 3 0 0 1 3-3zM24-62h12a3 3 0 0 1 3 3v34a3 3 0 0 1-3 3h-12a3 3 0 0 1-3-3v-34a3 3 0 0 1 3-3zM-51-54h7a2.500 2.500 0 0 1 2.500 2.500v19a2.500 2.500 0 0 1-2.500 2.500h-7a2.500 2.500 0 0 1-2.500-2.500v-19a2.500 2.500 0 0 1 2.500-2.500zM44-54h7a2.500 2.500 0 0 1 2.500 2.500v19a2.500 2.500 0 0 1-2.500 2.500h-7a2.500 2.500 0 0 1-2.500-2.500v-19a2.500 2.500 0 0 1 2.500-2.500z']},
  louros:{luz:[leque(24,0,0,150)],pe:[['M46 0A46 46 0 1 1-46 0A46 46 0 1 1 46 0Z',-.45]],solto:[louro]},
  monte:{luz:[leque(18,24,-30,150)],pe:[['M38-34A14 14 0 1 1 10-34A14 14 0 1 1 38-34Z',1],['M-110 60L-46-6L-20 22L10-18L110 70V110H-110Z',-.35],['M-110 110V74L-40 34L20 62L60 44L110 78V110Z',-.8]],solto:['M-47.500-8V-46L-20-37L-44.500-28V-8z']},
  raio:{luz:[leque(22,0,-6,150)],pe:[['M12-80L-34-8H-6L-16 44L36-28H6Z',.9]],solto:[]},
  fogos:{luz:[],pe:[],solto:[[0,-20,48,16],[-46,18,24,12],[46,14,26,12]].map(([x,y,r,n])=>Array.from({length:n},(_,i)=>{const a=i*2*Math.PI/n,c=Math.cos(a),s=Math.sin(a),q=i%2?.72:1;return`M${x+c*r*.38} ${y+s*r*.38}L${x+c*r*q-s*2} ${y+s*r*q+c*2}A2.200 2.200 0 0 0 ${x+c*r*q+s*2} ${y+s*r*q-c*2}Z`}).join('')).concat(estrela(-28,-58,6),estrela(56,-34,5),estrela(-62,-22,5))},
  semana:{luz:[leque(28,0,0,150)],pe:[],solto:Array.from({length:7},(_,i)=>{const a=(-162+i*24)*R;return estrela(Math.cos(a)*60,Math.sin(a)*60+6,9.5)})},
  // as da edição limitada. O terceiro valor é a cor própria da peça
  par:{luz:[leque(24,0,-10,150)],pe:[[coracao(18,-22,.86),-.2,[350,80]],[coracao(-16,-4,.92),.7,[345,90]]],solto:[]},
  flores:{luz:[leque(20,0,-12,150)],pe:[...gira(8,30,(x,y)=>[bola(x,y-14,17),.9,[320,78]]),[bola(0,-14,17),1,[44,95]]],solto:gira(6,8,(x,y)=>bola(x,y-14,2))},
  cruz:{luz:[leque(24,0,-10,150)],pe:[[bola(0,-12,56),-.75],['M-15-54h30v27h27v30h-27v27h-30v-27h-27v-30h27z',1,[150,70]]],solto:[]},
  globo:{luz:[leque(28,0,-12,150)],pe:[[bola(0,-12,54),.35,[205,85]],['M-44-34C-30-56-8-62 2-58C6-50-6-46-4-38C-12-30-22-34-24-24C-18-16-30-10-34-14C-42-16-48-24-44-34Z',.4,[135,55]],['M-22-6C-10-10 2-4 2 6C-4 14-6 28-14 36C-22 28-26 8-22-6Z',.3,[135,55]],['M16-46C30-46 46-30 50-14C42-10 44 4 36 14C26 16 26 0 16-6C8-16 22-24 14-32C10-38 12-44 16-46Z',.4,[135,55]]],solto:[]},
  engrenagem:{luz:[leque(22,0,-12,150)],pe:[[gira(48,1,(x,y,a)=>{const r=Math.floor((a/2/Math.PI*48+.5))%6<3?54:42;return`${(x*r).toFixed(1)} ${(y*r-12).toFixed(1)}`}).map((q,i)=>(i?'L':'M')+q).join('')+'Z',.75,[34,90]],[bola(0,-12,27),-.7]],solto:[estrela(0,-11,17)]},
  corredor:{luz:[leque(18,-10,-10,150)],pe:[['M-110 42H110V110H-110Z',-.6]],solto:[bola(19,-58,9.5),traco(12,-40,-3,-8,15),traco(13,-41,28,-24,7.5),traco(28,-24,42,-34,7.5),traco(10,-42,-12,-38,7.5),traco(-12,-38,-20,-22,7.5),traco(-2,-8,18,4,9.5),traco(18,4,12,28,9.5),traco(-4,-8,-14,14,9.5),traco(-14,14,-38,12,9.5),traco(-66,-38,-34,-38,4),traco(-72,-18,-32,-18,4),traco(-64,34,-30,34,4)]},
  amigos:{luz:[leque(20,0,-50,160)],pe:[['M-110 38C-50 28 50 28 110 38V110H-110Z',-.55]],solto:[-1,1].flatMap(k=>[bola(k*29,-38,10),traco(k*30,-18,k*32,8,17),traco(k*25,-20,k*3,-48,8),traco(k*36,-20,k*50,0,8),traco(k*28,10,k*21,34,9),traco(k*35,10,k*43,34,9)]).concat(traco(0,-60,0,-70,4),traco(-10,-58,-16,-66,4),traco(10,-58,16,-66,4))},
  foguete:{luz:[],pe:[['M-12 22C-16 36-8 44 0 54C8 44 16 36 12 22Z',.7,[28,95]],['M-20-8L-38 14V30L-18 20ZM20-8L38 14V30L18 20Z',-.1,[350,80]],['M0-74C20-56 24-26 18 22H-18C-24-26-20-56 0-74Z',1,[210,25]],[bola(0,-26,10),.2,[200,85]]],solto:[estrela(-52,-34,8),estrela(50,-46,6),estrela(56,-4,7),estrela(-56,8,5),estrela(-34,-62,4),estrela(34,-68,4)]},
  pulso:{luz:[leque(24,0,-10,150)],pe:[[coracao(0,-10,1.12),.35,[352,85]]],solto:[[-74,-14,-28,-14],[-28,-14,-17,-34],[-17,-34,-3,12],[-3,12,10,-26],[10,-26,18,-14],[18,-14,74,-14]].map(q=>traco(...q,6))},
  calma:{luz:[leque(28,0,-14,150)],pe:[[bola(0,-16,50),-.1,[262,45]],['M-110 36C-60 26 60 26 110 36V110H-110Z',-.5]],solto:[bola(0,-47,11.5),'M-13-30C-6-33 6-33 13-30L11 6H-11Z',traco(-17,-25,-31,-4,7.5),traco(-31,-4,-43,14,7.5),traco(17,-25,31,-4,7.5),traco(31,-4,43,14,7.5),'M-9 12C-26 12-50 20-54 27C-52 34-36 34-20 31L4 24ZM9 12C26 12 50 20 54 27C52 34 36 34 20 31L-1 26Z',estrela(-34,-44,5),estrela(35,-42,4),estrela(22,-55,3)]},
  abobora:{luz:[leque(20,0,-10,150)],pe:[['M-5-46C-6-58 2-66 12-68L15-60C8-58 6-52 7-46Z',.2,[110,50]],[bola(-30,-6,25,36),.05,[24,95]],[bola(30,-6,25,36),.05,[24,95]],[bola(0,-6,27,40),.35,[28,95]],['M-34-12L-22-26L-12-10ZM34-12L22-26L12-10ZM-5 0L0-8L5 0ZM-36 6L-24 12L-18 7L-8 14L0 8L8 14L18 7L24 12L36 6C28 26 14 28 0 28C-14 28-28 26-36 6Z',-.95,[30,90]]],solto:[]},
  sorriso:{luz:[leque(18,0,-12,160)],pe:[[gira(24,1,(x,y,a)=>{const r=Math.round(a/Math.PI*12)%2?47:62;return`${(x*r).toFixed(1)} ${(y*r-12).toFixed(1)}`}).map((q,i)=>(i?'L':'M')+q).join('')+'Z',.3,[30,95]],[bola(0,-12,42),1,[46,95]]],solto:[bola(-14,-22,5,7),bola(14,-22,5,7),'M-25-6C-20 20 20 20 25-6C14 4-14 4-25-6Z']},
  pinheiro:{luz:[],pe:[['M-8 28H8V44H-8Z',-.4,[24,60]],['M0-22L44 32H-44Z',-.15,[145,60]],['M0-42L34 8H-34Z',.1,[142,60]],['M0-62L24-16H-24Z',.35,[138,58]]],solto:[estrela(0,-62,13),bola(-10,-24,3.500),bola(9,-20,3.500),bola(-18,-1,4),bola(4,-4,4),bola(20,2,3.500),bola(-26,24,4),bola(-4,18,4),bola(18,23,4),...[[-56,-30],[-40,-56],[42,-54],[58,-26],[-62,6],[62,8]].map(([x,y])=>bola(x,y,2.800))]},
  relogio:{luz:[leque(32,0,-12,150)],pe:[[bola(0,-12,54),-.85],[bola(0,-12,45),1,[44,60]]],solto:[...gira(12,37,(x,y,a)=>{const k=Math.round(a/Math.PI*6)%3?.9:.78;return traco(x*k,y*k-12,x,y-12,3.500)}),traco(0,-12,-1.500,-34,6),traco(0,-12,3,-44,4),bola(0,-12,5.500)]}};
const tom=(h,s,l)=>`hsl(${h} ${s}% ${l}%)`;
// N é o lado em pixels. letra: [texto, tamanho, altura, largura máxima]
const camadas=(m,N,raio=84)=>{const E=N/208,e=tela2(N),r=tela2(N),x=e.getContext('2d'),y=r.getContext('2d'),C=CENA[m.cena],[h,s]=m.cor,cam=contorno(m.forma,raio);for(const c of[x,y]){c.translate(N/2,N/2);c.scale(E,E);c.clip(cam)}
  const g=x.createRadialGradient(0,-30,6,0,0,108);g.addColorStop(0,tom(h,s,50));g.addColorStop(.6,tom(h,s,33));g.addColorStop(1,tom(h,s,17));x.fillStyle=g;x.fillRect(-104,-104,208,208);
  x.fillStyle=tom(h+14,Math.min(100,s+8),74);x.globalAlpha=.2;for(const p of C.luz)x.fill(new Path2D(p));x.globalAlpha=1;
  y.fillStyle=y.strokeStyle='#fff';y.lineJoin=y.lineCap='round';y.lineWidth=2;
  for(const[p,t,u]of C.pe){const q=new Path2D(p),[H,Z,H2]=u&&m.cor!==CINZA?[u[0],u[1],u[0]-6]:[h+t*22,s,h+t*12],z=x.createLinearGradient(0,-80,0,90),l=40+t*24;z.addColorStop(0,tom(H,Z,Math.min(88,l+12)));z.addColorStop(1,tom(H2,Z,Math.max(7,l-10)));x.fillStyle=z;x.fill(q);y.save();y.globalCompositeOperation='destination-out';y.fill(q);y.restore();y.stroke(q)}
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
