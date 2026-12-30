// ---------- conta e sincronização ----------
// O aparelho continua sendo a base: tudo é gravado aqui primeiro e sobe quando há internet.
// Chaves do aparelho: c = conta em uso; cb = cópia do que está na nuvem; cd = de qual conta são os dados daqui;
// cg_<conta> = dados de outra conta guardados neste aparelho; cn = "Agora não" do convite; pl = escolheu continuar sem conta.
const FB=/*FIREBASE*/null/*FIM*/,CONTATO='apptrainsmart@gmail.com',temConta=!!window.SIMULA||!!(FB&&!window.claude),ESQ=1;
let C=null,nuv=null,abrindo=null,rodando=null,denovo=false,espC=0,ultS=0,recusa=false;
const copia=x=>x===undefined?x:JSON.parse(JSON.stringify(x));
const ordena=x=>Array.isArray(x)?x.map(ordena):x&&typeof x==='object'?Object.fromEntries(Object.keys(x).sort().map(k=>[k,ordena(x[k])])):x;
const igual=(a,b)=>a===b||JSON.stringify(ordena(a))===JSON.stringify(ordena(b));
// listas de registros: juntam item por item; o resto junta campo por campo
const itemK=(p,x)=>p==='ela.log'?`${x?.p}|${x?.w}|${x?.r}`:p==='log'?`${x?.at}|${x?.t}`:String(x?.at??x);
const ehLista=p=>!p.endsWith('[]')&&(p==='log'||p==='ela.log'||p==='kg._w'||/^hc\./.test(p)||/^ds\.(ele|ela)$/.test(p));
// b = como estava na última vez que subiu; l = este aparelho; r = nuvem.
// Quem mudou desde então vale. Se os dois mudaram a mesma coisa, vale o aparelho ou, no primeiro encontro (nuvem=true), a conta.
const junta=(b,l,r,nuvem=false,p='')=>{
  if(igual(l,r))return l;
  if(ehLista(p)){const M=a=>new Map((Array.isArray(a)?a:[]).map(x=>[itemK(p,x),x])),B=M(b),L=M(l),Q=M(r),o=[];
    for(const k of new Set([...L.keys(),...Q.keys()])){const v=junta(B.get(k),L.get(k),Q.get(k),nuvem,p+'[]');if(v!==undefined)o.push(v)}
    o.sort((x,y)=>(x.at??x)-(y.at??y));
    // descanso e carga valem um por dia
    return/^(hc|ds)\./.test(p)?o.filter((x,i)=>!o[i+1]||!mesmo(x.at??x,d0(o[i+1].at??o[i+1]))):o}
  const ob=x=>x&&typeof x==='object'&&!Array.isArray(x);
  if(!p.endsWith('[]')&&ob(l)&&ob(r)){const o={},B=ob(b)?b:{};for(const k of new Set([...Object.keys(l),...Object.keys(r)])){const v=junta(B[k],l[k],r[k],nuvem,p?p+'.'+k:k);if(v!==undefined)o[k]=v}return o}
  if(igual(l,b))return b===undefined||!vz(r)||!nuvem?r:l;if(igual(r,b))return l;
  if(vz(l))return r;if(vz(r))return l;return nuvem?r:l};
const guardaC=()=>C?put(LS+'c',C):delK(LS+'c');
const pendente=()=>!!C&&!igual(S,get(LS+'cb'));
const MSG={'auth/invalid-credential':'E-mail ou senha incorretos.','auth/wrong-password':'E-mail ou senha incorretos.','auth/user-not-found':'E-mail ou senha incorretos.','auth/invalid-email':'Confira o e-mail.','auth/email-already-in-use':'Este e-mail já tem conta. Volte e toque em Entrar.','auth/weak-password':'Use uma senha com pelo menos 8 caracteres.','auth/password-does-not-meet-requirements':'Use uma senha mais forte, com letras e números.','auth/too-many-requests':'Muitas tentativas. Espere alguns minutos e tente de novo.','auth/user-disabled':'Esta conta foi desativada.','auth/user-mismatch':'Escolha a mesma conta do Google que você usa aqui.','auth/popup-blocked':'O navegador bloqueou a janela do Google. Permita janelas ou use e-mail e senha.','auth/popup-closed-by-user':'A janela do Google foi fechada antes do fim.','auth/cancelled-popup-request':'','auth/network-request-failed':'Sem internet agora. Conecte e tente de novo.','unavailable':'Sem internet agora. Conecte e tente de novo.','robo':'O Google não confirmou este acesso. Espere um minuto e tente de novo. Nada se perdeu.','cheio':'O navegador está sem espaço para guardar os dados. Nada foi mudado.'};
const erroC=e=>MSG[e?.code]??(navigator.onLine===false?MSG.unavailable:'Não deu certo agora. Tente de novo em instantes.');
const falha=c=>Object.assign(new Error(c),{code:c});
// a biblioteca do Firebase só é baixada quando há conta ou quando a janela de entrar abre
const abreN=()=>nuv?Promise.resolve(nuv):abrindo||(abrindo=(window.SIMULA?window.SIMULA():import('./nuvem.js').then(m=>m.abre(FB))).then(n=>nuv=n).finally(()=>{abrindo=null}));
const statusC=()=>!C?'':C.erro==='entrar'?'Entre de novo para continuar salvando na conta':C.erro==='versao'?'Atualize o app para continuar salvando na conta':C.erro==='tamanho'?'O histórico passou do tamanho que a conta aceita':rodando&&navigator.onLine!==false?'Salvando na conta':recusa?'O Google não confirmou este acesso. Tudo segue salvo neste aparelho, e o app tenta de novo em um minuto':pendente()?'Salvo neste aparelho. Vai para a conta quando houver internet':'Tudo salvo na conta';
// ---------- estatísticas de uso (Google Analytics) ----------
// Desligadas até a pessoa ligar. Só vão o nome da tela e a forma de entrar: nada de peso, treinos, nome ou e-mail
const temMed=!!window.SIMULA||!!(FB?.measurementId&&!window.claude);let med=null,telaM='',medP=Promise.resolve();
const mede=(n,p)=>{try{if(med&&get(LS+'an')===true)med.evento(n,p)}catch{}};
const TELA={t:'treino',c:'corrida'}; // códigos enviados ao Analytics, iguais em qualquer idioma
const medeTela=()=>{if(!med)return;const t=route()>=0?TELA.t:rotaC()?TELA.c:tab()||'inicio';if(t!==telaM){telaM=t;mede('screen_view',{firebase_screen:t,firebase_screen_class:'app'})}};
const abreMed=()=>medP=(async()=>{if(!temMed||window.SIMULA||get(LS+'an')!==true)return;try{if(!med)med=await(await import('./medida.js')).abre(FB);med?.liga(true);telaM='';medeTela()}catch{}})();
addEventListener('hashchange',()=>setTimeout(medeTela,100));document.addEventListener('click',()=>setTimeout(medeTela,100));
// devolve a promessa da biblioteca, para quem precisa medir algo logo depois de ligar
const poeMed=v=>{if(v!==get(LS+'an')){put(LS+'an',v);if(v)abreMed();else med?.liga(false)}return medP};
const medF=()=>`<div class="fld" style="margin-top:0"><span>Estatísticas de uso<small>Quais telas são abertas. Não inclui peso, treinos, nem quem você é</small></span><div class="seg" role="group" aria-label="Estatísticas de uso"><button data-an="0" aria-pressed="${get(LS+'an')!==true}">Não</button><button data-an="1" aria-pressed="${get(LS+'an')===true}">Sim</button></div></div>`;
const medS=()=>temMed?`<section class="s"><h2>Ajude a melhorar o app</h2><div class="box">${medF()}</div></section>`:'';
const ligaMed=(e,f=v=>{poeMed(v);avisa()})=>qa('[data-an]',e).forEach(b=>b.onclick=()=>{const v=b.dataset.an==='1';qa('[data-an]',e).forEach(x=>x.setAttribute('aria-pressed',x===b));f(v)});
const pintaC=()=>{const e=$('cst');if(e)e.textContent=statusC()};
// tela nova só quando não atrapalha: fora do treino, sem janela aberta e sem campo em uso
const refaz=()=>{if(route()<0&&$('call').hidden&&$('swap').hidden&&!/^kg-/.test(document.activeElement?.id||'')){const y=scrollY;view();scrollTo(0,y)}};
const lerN=r=>{if(!r)return null;if(r.v>ESQ)throw falha('versao');return copia(clean(JSON.parse(r.dados)))};
const umaVez=async nuvem=>{
  const uid=C.uid,L=copia(S),base=get(LS+'cb')||undefined;let M;
  const g=await nuv.troca(uid,r=>{
    // conta excluída em outro aparelho: não recria
    if(!r&&C.rev)throw falha('excluida');
    const q=lerN(r);M=copia(clean(q?junta(base,L,q,nuvem):L));if(q&&igual(M,q))return null;
    const d=JSON.stringify(M);if(new Blob([d]).size>=9e5)throw falha('tamanho');return{v:ESQ,dados:d,aceite:r?.aceite||C.aceite||Date.now()}});
  if(!C||C.uid!==uid)return;
  // o que foi marcado enquanto a internet respondia não se perde
  const antes=S;S=igual(S,L)?clean(M):clean(junta(L,copia(S),M));
  if(!put(LS,S)||!put(LS+'cb',M)){S=antes;put(LS,S);throw falha('cheio')}
  put(LS+'cd',uid);C={...C,rev:g.rev,em:Date.now()};delete C.erro;guardaC();if(!igual(S,antes))refaz()};
const esquece=()=>{C=null;guardaC();delK(LS+'cb');delK(LS+'cd')};
const sincroniza=(nuvem=false)=>{if(!C||!temConta)return Promise.resolve();if(rodando){denovo=true;return rodando}clearTimeout(espC);
  rodando=(async()=>{pintaC();try{await abreN();const q=await nuv.quem();if(!q||q.uid!==C?.uid)throw falha('entrar');await umaVez(nuvem);ultS=Date.now();recusa=false;return''}
    catch(e){const c=e?.code||'';if(!C)return c;recusa=c==='robo';if(c==='excluida'){esquece();nuv.sair().catch(()=>{});refaz()}
      else if(['entrar','versao','tamanho'].includes(c)){C.erro=c;guardaC()}else if(/user-token-expired|user-not-found|user-disabled|invalid-user-token|requires-recent/.test(c)){C.erro='entrar';guardaC()}
      return c||'erro'}})().finally(()=>{rodando=null;pintaC();if(recusa){clearTimeout(espC);espC=setTimeout(sincroniza,6e4)}else if(denovo){denovo=false;mudou()}});return rodando};
const mudou=()=>{if(!C)return;pintaC();clearTimeout(espC);espC=setTimeout(sincroniza,1500)};
addEventListener('online',()=>sincroniza());
document.addEventListener('visibilitychange',()=>{if(!C)return;if(document.hidden){if(pendente())sincroniza()}else if(Date.now()-ultS>2e4)sincroniza()});
// ---------- entrar ----------
const trocaDados=(s,u,ua)=>{S=clean(s);UA={};for(const t in obj(ua))if(T[t])UA[t]=cleanU({...ua[t],t:+t});U=cleanU(u);put(LS,S);keep();sel=null;quiet()};
const marcas=()=>temD()||(S.kg._w||[]).length>0;
const contas=()=>`${qt(S.log.length,'treino','treinos')} e ${qt(S.ela.log.length,'corrida','corridas')}`;
// decide o que fazer com o que já está no aparelho. Nada é apagado sem a pessoa pedir
const entrou=async q=>{
  const dono=get(LS+'cd'),conta={uid:q.uid,email:q.email||'',g:!!q.google,ok:!!q.ok,...(q.aceite?{aceite:q.aceite}:{})},vai=async nuvem=>{C=conta;guardaC();if(q.aceite)change(s=>{s.kg._nome=q.nome});const solta=passagem(true);try{const e=await sincroniza(nuvem);fimE(e)}finally{solta()}};
  const kg='cg_'+q.uid,g=get(LS+kg);
  if(dono===q.uid)return vai(false);
  // conta nova: nada sobe antes da autorização
  const r=lerN(await nuv.ler(q.uid));if(!r&&!q.aceite)return autorizaV(q);
  if(dono){
    // o histórico daqui é de outra conta: fica guardado até ela voltar
    if(!put(LS+'cg_'+dono,{S,U,UA,b:get(LS+'cb')}))throw falha('cheio');trocaDados(null)}
  delK(LS+'cb');delK(LS+'cd');
  // esta conta já tinha deixado dados guardados aqui
  if(g&&!marcas()){trocaDados(g.S,g.U,g.UA);if(g.b)put(LS+'cb',g.b);put(LS+'cd',q.uid);delK(LS+kg);return vai(!g.b)}
  const soma=()=>{if(g){trocaDados(junta(undefined,copia(S),clean(g.S),true),U,UA);delK(LS+kg)}};
  if(!r||!marcas()){soma();return vai(true)}
  janela('Juntar os históricos?',`Este aparelho tem ${contas()}. A conta já tem ${qt(r.log.length,'treino','treinos')} e ${qt(r.ela.log.length,'corrida','corridas')}. Se tudo é seu, junte: nada se perde.`,'','<button id="jx">Cancelar</button><button class="go" id="jok">Juntar</button>');
  $('callb').insertAdjacentHTML('beforeend','<button class="sem" id="jso">Usar só o da conta</button>');
  const naoE=()=>{nuv.sair().catch(()=>{});fechaC();view()};$('jx').onclick=naoE;$('jok').onclick=()=>{ocupa('Juntando');soma();vai(true)};
  $('jso').onclick=()=>{janela('Trocar pelo histórico da conta?',`${contas()} deste aparelho serão apagados daqui.`,'<button class="lk" id="jb" style="width:100%">Fazer backup antes</button>','<button class="go" id="jx">Cancelar</button><button class="mal" id="jok">Sim, trocar</button>');$('jx').onclick=naoE;ligaJb();$('jok').onclick=()=>{ocupa('Trocando');trocaDados(null);soma();vai(true)}}};
const ligaJb=()=>{$('jb').onclick=async()=>{const e=await salvaB();if(!$('jb'))return;$('callm').textContent=e;if(!e)$('jb').textContent='Backup feito'}};
const ocupa=t=>{qa('button',$('callb')).forEach(b=>b.disabled=true);const g=$('callb').querySelector('.nav .go');g.dataset.t??=g.textContent;g.textContent=t};
const fimE=e=>{const n=nomeP();view();janela(n?`Pronto, ${esc(n)}!`:'Você entrou!',e==='robo'?'Você está na conta. O Google não confirmou este acesso agora, então o histórico deste aparelho sobe mais tarde.':e?'Você está na conta. O histórico deste aparelho sobe assim que a internet voltar.':marcas()?`Sua conta tem ${contas()}. Entre com ela em qualquer aparelho para ver tudo.`:'A partir de agora, tudo o que você marcar fica salvo na conta.',`<ul class="log"><li><span>Conta</span><b class="qe">${esc(C.email)}</b></li></ul>`,'<button class="go" id="jx">Fechar</button>');$('jx').onclick=()=>{fechaC();view();scrollTo(0,0)}};
// a pessoa pode ter fechado a janela enquanto a resposta não vinha
const erroEntrar=m=>{const e=$('callm');if(!e)return;qa('button',$('callb')).forEach(b=>b.disabled=false);const g=$('callb').querySelector('.nav .go');g.textContent=g.dataset.t;e.textContent=m};
const tenta=async(t,f)=>{$('callm').textContent='';ocupa(t);try{await f()}catch(e){if(!$('call').hidden&&$('callm'))erroEntrar(erroC(e))}};
const GSVG='<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="#4285F4" d="M22.560 12.250c0-.780-.070-1.530-.200-2.250H12v4.260h5.920a5.060 5.060 0 0 1-2.200 3.320v2.770h3.570c2.080-1.920 3.270-4.740 3.270-8.100z"/><path fill="#34A853" d="M12 23c2.970 0 5.460-.980 7.280-2.660l-3.570-2.770c-.980.660-2.230 1.060-3.710 1.060-2.860 0-5.290-1.930-6.160-4.530H2.180v2.840A11 11 0 0 0 12 23z"/><path fill="#FBBC05" d="M5.840 14.090a6.600 6.600 0 0 1 0-4.180V7.070H2.180a11 11 0 0 0 0 9.860z"/><path fill="#EA4335" d="M12 5.380c1.620 0 3.060.560 4.210 1.640l3.150-3.150A11 11 0 0 0 2.180 7.070l3.660 2.840C6.710 7.310 9.140 5.380 12 5.380z"/></svg>';
const aceite=()=>'<p class="mut acp">O cadastro pede só o e-mail e o nome. <button class="tx" id="cpv">Aviso de privacidade</button>'+(FB?.recaptcha?'<br>Protegido pelo reCAPTCHA: valem a <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">privacidade</a> e os <a href="https://policies.google.com/terms" target="_blank" rel="noopener">termos</a> do Google.':'')+'</p>';
const ligaPv=volta=>{if($('cpv'))$('cpv').onclick=()=>privacidade(volta)};
// criar conta e entrar ficam em blocos separados; o Google serve para os dois
const blocos=(p,g)=>`<div class="bc"><p>Primeira vez?</p><button class="go" id="${p}nova">Criar conta</button></div><div class="bc"><p>Já tem conta?</p><button class="go" id="${p}ja">Entrar</button></div><p class="ou"><span>ou</span></p><button class="gg" id="${g}">${GSVG}Continuar com o Google</button>`;
const entraV=()=>{janela('Sua conta','Seu histórico aparece em qualquer aparelho, e o app continua funcionando sem internet.',aceite(),blocos('e','cg')+'<button class="sem" id="jx">Agora não</button>');$('callb').querySelector('.nav').classList.add('pil');
  $('jx').onclick=()=>{fechaC();view()};$('enova').onclick=()=>emailV(true);$('eja').onclick=()=>emailV(false);ligaPv(()=>entraV());
  // a janela do Google precisa abrir no próprio toque, então a biblioteca carrega antes
  const g=$('cg');g.disabled=!nuv;abreN().then(()=>{g.disabled=false},()=>{if($('callm'))$('callm').textContent=erroC(falha('unavailable'))});
  g.onclick=()=>{const p=nuv.google();tenta('Entrando',async()=>entrou(await p))}};
// dados de saúde pedem autorização clara, com e-mail ou com o Google. Quem cancela não fica com conta criada
// com o Google, vem o nome da conta; senão, o do cadastro deste aparelho. O campo do app aceita 20 letras: nome longo vira só o primeiro
const nomeQ=q=>{const d=get(LS+'cd'),g=(q.nome||'').trim();return g?g.length>20?g.split(/\s+/)[0].slice(0,20):g:!d||d===q.uid?nomeP():''};
// a estatística vem marcada, a pedido do Leo, mas nada é coletado antes do toque em Aceito e autorizo
const autorizaV=(q,an=get(LS+'an')!==false,nome=nomeQ(q))=>{janela('Confira e autorize',`${q.google?'Dados da sua conta Google':'Sua conta'}: <b class="qe">${esc(q.email||'')}</b>`,'<label class="lc">Nome<input id="cno" placeholder="Seu nome" autocomplete="name" autocapitalize="words" maxlength="20"></label><p class="mut acp">Para salvar o histórico, a conta guarda dados de saúde: peso, altura, idade, sexo, treinos, corridas e dieta. Você pode excluir tudo quando quiser. Para maiores de 18 anos. <button class="tx" id="cpv">Aviso de privacidade</button></p>'+(temMed?medF():''),'<button id="jx">Cancelar</button><button class="go" id="ce" data-t="Aceito e autorizo">Aceito e autorizo</button>');
  $('cno').value=nome;$('cno').oninput=()=>{nome=$('cno').value;$('callm').textContent='';$('cno').removeAttribute('aria-invalid')};ligaPv(()=>autorizaV(q,an,nome));qa('[data-an]',$('callb')).forEach(b=>b.setAttribute('aria-pressed',(b.dataset.an==='1')===an));ligaMed($('callb'),v=>{an=v});
  $('ce').onclick=()=>!nome.trim()?($('callm').textContent='Digite o seu nome.',$('cno').setAttribute('aria-invalid','')):tenta('Guardando',()=>{if(temMed)poeMed(an).then(()=>mede('sign_up',{method:q.google?'google':'email'}));return entrou({...q,aceite:Date.now(),nome:nome.trim()})});$('jx').onclick=()=>tenta('Cancelando',async()=>{await nuv.excluir(q.uid);fechaC();view()})};
// ---------- tela de entrada ----------
// aparece antes do app para quem não entrou. Quem já entrou passa direto, mesmo sem internet: vale a conta guardada no aparelho
// true tira o "Continuar sem conta"
const LOGIN_OBRIGATORIO=false;
const naPorta=()=>!$('porta').hidden;
const porta=()=>{const e=$('porta'),v=temConta&&!C&&(LOGIN_OBRIGATORIO||!get(LS+'pl'));if(v===!e.hidden)return;e.hidden=!v;root.toggleAttribute('data-porta',v);for(const x of[$('bar'),app,$('tabs')])x.inert=v;if(!v){e.innerHTML='';return}
  const g=marcas()?`<p class="ph">Seu histórico continua neste aparelho: ${contas()}.</p>`:'';
  e.innerHTML=`<div class="pt">${document.querySelector('.mrk').outerHTML}<h1>TrainSmart</h1><p>Treino, corrida, dieta e progresso.</p>${g}</div><div class="pb">${blocos('p','pgo')}<div class="pl">${LOGIN_OBRIGATORIO?'':'<button id="psem">Continuar sem conta</button>'}<button id="ppv">Aviso de privacidade</button><button id="plg" lang="${LG==='en'?'pt-BR':'en'}">${LG==='en'?'Português':'English'}</button></div></div>`;
  $('pnova').onclick=()=>emailV(true);$('pja').onclick=()=>emailV(false);$('ppv').onclick=()=>privacidade();$('plg').onclick=()=>{poeId('lg',LG==='en'?'pt':'en');e.hidden=true;view();$('plg').focus()};if($('psem'))$('psem').onclick=()=>{put(LS+'pl',true);view(true);scrollTo(0,0);passagem()};
  abreN().catch(()=>{});$('pgo').onclick=()=>{
    // a janela do Google abre no próprio toque; se a biblioteca ainda não chegou, a pessoa toca de novo
    const p=nuv?nuv.google():null;janela('Entrar com o Google',p?'Escolha a sua conta na janela do Google.':'Preparando o login.','','<button id="jx">Voltar</button><button class="go" id="ce" data-t="Tentar de novo">Tentar de novo</button>');$('jx').onclick=fechaC;$('ce').onclick=()=>{fechaC();$('pgo').click()};
    p?tenta('Entrando',async()=>entrou(await p)):tenta('Carregando',async()=>{await abreN();erroEntrar('Tudo pronto. Toque em Tentar de novo.')})}};
const senhaH=(n,ac,h='')=>`<label class="lc">Senha${h?`<small>${h}</small>`:''}<span class="sen"><input id="${n}" type="password" autocomplete="${ac}" autocapitalize="none" spellcheck="false" maxlength="128"><button type="button" id="cver" aria-label="Mostrar a senha">Mostrar</button></span></label>`;
const ligaVer=n=>{$('cver').onclick=()=>{const e=$(n),v=e.type==='password';e.type=v?'text':'password';$('cver').textContent=v?'Ocultar':'Mostrar';$('cver').setAttribute('aria-label',v?'Ocultar a senha':'Mostrar a senha')}};
const okE=v=>/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v);
const emailV=(nova,em=window.SIMULA?.email||'')=>{const t=nova?'Criar conta':'Entrar';
  janela(t,nova?'Use um e-mail que você acessa. Ele serve para recuperar a senha.':'',`<label class="lc">E-mail<input id="cem" type="email" inputmode="email" autocomplete="username" autocapitalize="none" spellcheck="false" maxlength="120"></label>${senhaH('cse',nova?'new-password':'current-password',nova?'Pelo menos 8 caracteres':'')}${nova?aceite():'<button class="tx" id="cesq">Esqueci a senha</button>'}`,`<button id="jx">Voltar</button><button class="go" id="ce" data-t="${t}">${t}</button>`);
  $('cem').value=em;$('cse').value=window.SIMULA?.senha||'';ligaVer('cse');ligaPv(()=>emailV(nova,em));abreN().catch(()=>{});
  $('jx').onclick=()=>naPorta()?fechaC():entraV();if($('cesq'))$('cesq').onclick=()=>recuperaV($('cem').value.trim());
  const vaiE=()=>{const m=em=$('cem').value.trim(),s=$('cse').value;if(!okE(m)){$('callm').textContent='Confira o e-mail.';return}if(!s||nova&&s.length<8){$('callm').textContent=nova?MSG['auth/weak-password']:'Digite a senha.';return}
    document.activeElement?.blur?.();tenta(nova?'Criando':'Entrando',async()=>{await abreN();await entrou(await(nova?nuv.criar(m,s):nuv.entrar(m,s)))})};
  $('ce').onclick=vaiE;for(const i of['cem','cse'])$(i).onkeydown=k=>{if(k.key==='Enter'){k.preventDefault();vaiE()}}};
const recuperaV=em=>{janela('Recuperar a senha','Você recebe um link por e-mail para criar uma senha nova.','<label class="lc">E-mail<input id="cem" type="email" inputmode="email" autocomplete="username" autocapitalize="none" spellcheck="false" maxlength="120"></label>','<button id="jx">Voltar</button><button class="go" id="ce" data-t="Enviar link">Enviar link</button>');$('cem').value=em;$('jx').onclick=()=>emailV(false,$('cem')?.value.trim()||em);
  $('ce').onclick=()=>{const m=$('cem').value.trim();if(!okE(m)){$('callm').textContent='Confira o e-mail.';return}tenta('Enviando',async()=>{await abreN();await nuv.recuperar(m);
    janela('Confira o seu e-mail',`Se houver uma conta com ${esc(m)}, o link chega em alguns minutos. Olhe também no spam.`,'','<button class="go" id="jx">Voltar para entrar</button>');$('jx').onclick=()=>emailV(false,m)})}};
// ---------- sair e excluir ----------
const sairV=async()=>{let fica=true;const p=pendente();janela('Sair da conta?',p?'Há mudanças que ainda não foram para a conta. Elas ficam guardadas neste aparelho até você entrar de novo.':'O histórico continua na conta. Escolha o que fazer com a cópia deste aparelho.',p?'':'<div class="seg cs" role="group" aria-label="Cópia neste aparelho"><button data-fc="1" aria-pressed="true">Manter aqui</button><button data-fc="0" aria-pressed="false">Apagar daqui</button></div>','<button id="jx">Cancelar</button><button class="go" id="jok">Sair</button>');
  qa('[data-fc]',$('callb')).forEach(b=>b.onclick=()=>{fica=b.dataset.fc==='1';qa('[data-fc]',$('callb')).forEach(x=>x.setAttribute('aria-pressed',x===b))});$('jx').onclick=fechaC;
  $('jok').onclick=async()=>{ocupa('Saindo');
    // confere na hora: se algo mudou e não subiu, a cópia daqui não é apagada
    if(!fica&&(await sincroniza()||pendente())){sairV();return}
    clearTimeout(espC);const b=get(LS+'cb'),d=C?.uid;C=null;guardaC();delK(LS+'pl');try{await(await abreN()).sair()}catch{}
    if(fica){if(d)put(LS+'cd',d);if(b)put(LS+'cb',b)}else{for(const k of['d','d2','cb','cd'])delK(LS+k);trocaDados(null)}fechaC();casa()}};
const excluiV=()=>{janela('Excluir a conta?','Apaga o login e o histórico guardado na conta. Não dá para desfazer. A cópia deste aparelho continua aqui.',C.g?'<p class="mut acp">Para confirmar, o Google vai pedir a sua conta de novo.</p>':senhaH('cse','current-password','Para confirmar que é você'),'<button class="go" id="jx">Cancelar</button><button class="mal" id="jok">Excluir conta</button>');
  if(!C.g){ligaVer('cse');$('cse').value=window.SIMULA?.senha||''}$('jx').onclick=fechaC;abreN().catch(()=>{});
  $('jok').onclick=()=>{const s=C.g?'':$('cse').value;if(!C.g&&!s){$('callm').textContent='Digite a senha.';return}clearTimeout(espC);const pop=C.g&&nuv?nuv.confirma():null;
    tenta('Cancelar',async()=>{await abreN();if(rodando)await rodando;await(pop||nuv.confirma(s));await nuv.excluir(C.uid);esquece();janela('Conta excluída','O login e os dados da conta foram apagados. O histórico deste aparelho continua aqui.','','<button class="go" id="jx">Fechar</button>');$('jx').onclick=()=>{fechaC();casa()}})}};
// ---------- telas ----------
const privacidade=volta=>{janela('Aviso de privacidade','Vale para quem cria uma conta. Sem conta, tudo fica só no aparelho.',`<div class="pv">${[['O que é guardado','Seu e-mail, o cadastro (nome, peso, altura, idade e sexo), treinos, corridas, descansos, cargas, anotações, escolhas da dieta, idioma e unidades.'],['Para quê','O e-mail serve para entrar e recuperar a senha. O resto serve para mostrar o seu histórico em outros aparelhos. Não há anúncios nem venda de dados.'],...(temMed?[['Estatísticas de uso','A opção vem marcada ao criar a conta e só vale depois que você conclui. O Google Analytics recebe as telas abertas e dados técnicos, como tipo de aparelho e região aproximada. Não recebe peso, treinos, nome nem e-mail. Você pode desmarcar antes de concluir. Para desligar depois, abra Ajustes e, em Ajude a melhorar o app, toque em Não.']]:[]),['Onde fica','No Firebase, um serviço do Google, que também cuida do login. A senha não fica visível para quem desenvolve o app.'],...(FB?.recaptcha?[['Proteção contra robôs','O reCAPTCHA, do Google, confere se quem acessa é uma pessoa. Para isso, recebe dados técnicos do aparelho e do uso da página.']]:[]),['Autorização','Peso, treinos e os outros dados de saúde só vão para a conta depois que você autoriza. Para retirar a autorização, exclua a conta.'],['Quem vê','Cada conta só abre os próprios dados. Quem administra o app tem acesso técnico ao banco de dados.'],['Como apagar','Em Ajustes, Excluir conta apaga o login e os dados da conta. Fazer backup gera uma cópia para você.'],['Idade','O app é para maiores de 18 anos.'],['Contato',CONTATO]].map(x=>`<h3>${x[0]}</h3><p class="qe">${x[1]}</p>`).join('')}</div>`,'<button class="go" id="jx">Voltar</button>');$('jx').onclick=()=>volta?volta():fechaC()};
const contaS=()=>!temConta?'':`<section class="s"><h2>Sua conta</h2>${C?`<div class="box"><p><b class="qe">${esc(C.email)}</b></p><p class="mut" id="cst" role="status">${statusC()}</p>${C.erro==='entrar'?'<button class="go" id="cen" style="width:100%;margin-top:14px">Entrar de novo</button>':''}${!C.ok&&!C.g&&!C.erro?'<p class="mut" style="margin-top:10px">Confirme o seu e-mail pelo link que enviamos. Ele serve para recuperar a senha.</p>':''}<div class="par" style="margin-top:14px"><button class="lk" id="csa">Sair</button><button class="mal" id="cex">Excluir conta</button></div></div>`:'<p class="mut">Entre para ter o histórico em qualquer aparelho, sem depender do backup.</p><div class="box"><button class="go" id="cen" style="width:100%">Entrar ou criar conta</button></div>'}<p style="margin-top:12px"><button class="tx" id="cpr">Aviso de privacidade</button></p></section>`;
const ligaC=()=>{if($('cen'))$('cen').onclick=()=>entraV();if($('csa'))$('csa').onclick=sairV;if($('cex'))$('cex').onclick=excluiV;if($('cpr'))$('cpr').onclick=()=>privacidade()};
const convite=()=>temConta&&!C&&temD()&&Date.now()-(get(LS+'cn')||0)>30*DIA?'<section class="s lem" id="lemc"><div class="box cta"><h3>Guarde seu histórico na conta</h3><p>Ele aparece em qualquer aparelho e você não depende do backup.</p><div class="par"><button class="go" id="cen">Criar conta</button><button class="lk" id="cna">Agora não</button></div></div></section>':'';
const ligaConv=re=>{if($('lemc')){$('cen').onclick=()=>entraV();$('cna').onclick=()=>{put(LS+'cn',Date.now());re()}}if($('cja'))$('cja').onclick=()=>emailV(false)};
const jaTenho=()=>temConta&&!C&&!temD()?'<button class="lk" id="cja" style="width:100%;margin-top:8px">Já tenho conta</button>':'';
// ---------- mudança de endereço ----------
// O navegador guarda o histórico por endereço, e ele não passa sozinho para o novo. Quem já usa o app continua vendo a cópia guardada no
// endereço antigo, mesmo depois do redirecionamento. O aviso aparece nela, sozinho, quando o endereço novo começa a responder
const VELHO='eusouleoandrade.github.io',NOVO='https://trainsmart.com.br/';let novoNoAr=false;
const cartaE=()=>{if(!novoNoAr)return'';const leva=!C&&temD(),abre=`<a class="vid ${leva?'lk':'go'}" id="mdl" href="${NOVO}" target="_blank" rel="noopener">Abrir o endereço novo</a>`;
  return`<section class="s lem" id="lemd"><div class="box cta"><h3>O app mudou de endereço</h3><p>${C?'Seu histórico está na conta. Veja em Ajustes se aparece "Tudo salvo na conta", abra o endereço novo e entre com a mesma conta.':leva?'O histórico deste aparelho não passa sozinho. Crie uma conta aqui e entre com ela no endereço novo, ou faça um backup e restaure lá.':'Use o endereço novo a partir de agora.'} Depois, adicione o app novo à tela de início.</p>${leva?`<div class="par"><button class="go" id="mdc">Criar conta</button><button class="lk" id="mdb">Fazer backup</button></div>`:''}${abre}<p class="err" id="mde" role="alert" style="margin:0"></p></div></section>`};
const ligaE=()=>{if($('mdc')){$('mdc').onclick=()=>entraV();$('mdb').onclick=async()=>{const e=await salvaB();if($('mde'))$('mde').textContent=e;if(!e&&$('mdb'))$('mdb').textContent='Backup feito'}}};
const naInicio=()=>!location.hash&&$('call').hidden;
const veNovo=()=>{if(location.hostname===VELHO)fetch(NOVO+'versao.json',{cache:'no-store'}).then(r=>{novoNoAr=r.ok;if(novoNoAr&&naInicio())view()}).catch(()=>{})};
// com a conta em dia, o app não pede backup
const contaOk=()=>!!C&&!C.erro&&Date.now()-(C.em||0)<7*DIA;
const abreConta=()=>{C=temConta?get(LS+'c'):null;if(C)sincroniza().then(async()=>{if(C&&!C.ok&&nuv){const q=await nuv.quem().catch(()=>null);if(C&&q?.ok){C.ok=true;guardaC()}}})};
