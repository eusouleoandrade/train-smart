# login de verdade no emulador: dois celulares, duas contas, sem internet, regras de acesso
from playwright.sync_api import sync_playwright as P
import sys,subprocess,time,json,tempfile,shutil,os,urllib.request as R,urllib.error
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../navegador')
from apoio.cobertura import liga
liga()
A=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../fonte');T=tempfile.mkdtemp();shutil.copytree(A,T+'/app');W=T+'/app'
json.dump({'apiKey':'demo','authDomain':'demo-trainsmart.firebaseapp.com','projectId':'demo-trainsmart','appId':'x','measurementId':'G-TESTE','emulador':True},open(W+'/src/firebase.json','w'))
subprocess.run(['python3','monta.py'],cwd=W,check=True)
sv=subprocess.Popen(['python3','-m','http.server','8191'],cwd=W,stdout=-3,stderr=-3);time.sleep(1)
FS='http://127.0.0.1:8080/v1/projects/demo-trainsmart/databases/(default)/documents';AU='http://127.0.0.1:9099'
def http(m,u,d=None,tok=None):
    q=R.Request(u,method=m,data=json.dumps(d).encode() if d is not None else None,headers={'Content-Type':'application/json',**({'Authorization':'Bearer '+tok} if tok else {})})
    try:
        with R.urlopen(q) as r:return r.status,json.loads(r.read() or b'{}')
    except urllib.error.HTTPError as e:return e.code,{}
# 8 quadros por segundo, como nos testes do navegador: sem placa de vídeo, o 3D de vários celulares ao mesmo tempo tomava o processador e os toques não respondiam
QUADROS="window.requestAnimationFrame=f=>setTimeout(()=>f(performance.now()),120);window.cancelAnimationFrame=clearTimeout"
falhou=[];MDC=os.environ.get('MDC') # pasta do material-components-web@10, se unpkg.com estiver bloqueado
def ok(n,c,x=''):
    print('ok ' if c else 'FALHOU',n,'' if c else x)
    if not c:falhou.append(n)
D=864e5;agora=int(time.time()*1000)
def semente(logs,nome='Teste'):return json.dumps({'log':[{'t':t,'at':int(agora-d*D)} for d,t in logs],'kg':{'_nome':nome,'_peso':'80','_alt':'170','_id':'30','_meta':'75','_fq':3,'_sx':'m','_w':[{'at':int(agora-D),'kg':80}],'si':'12'},'hc':{'si':[{'at':int(agora-2*D),'kg':12}]},'bk':{'at':agora}})
try:
  with P() as p:
    b=p.chromium.launch(args=['--disable-features=LocalNetworkAccessChecks,IsolateOrigins,site-per-process']);er=[] # sem estas opções, o iframe do emulador não carrega
    def cel(s=None,passa=True):
        c=b.new_context(locale='pt-BR',viewport={'width':390,'height':760},has_touch=True,is_mobile=True,reduced_motion='reduce');c.add_init_script(QUADROS);g=c.new_page();g.set_default_timeout(20000);g.on('pageerror',lambda e:er.append(str(e)))
        c.route('**/three.min.js',lambda r:r.fulfill(path=A+'/../assets/js/three.min.js',content_type='text/javascript'));c.route('**/fonts.g*/**',lambda r:r.abort());c.route('https://unpkg.com/material-components-web@10/**',lambda r:r.fulfill(path=MDC+r.request.url.split('@10')[1],content_type='text/css' if r.request.url.endswith('css') else 'text/javascript')) if MDC else None
        if s:g.add_init_script(f"if(!localStorage.semeado){{localStorage.semeado=1;localStorage.trainsmart1md='true';localStorage.trainsmart1={json.dumps(s)}}}")
        g.goto('http://127.0.0.1:8191/index.html');g.wait_for_timeout(500);passa and sem(g);return g
    def sem(g):
        if g.locator('#porta').is_visible():g.locator('#psem').click();g.wait_for_timeout(150)
    J=lambda g,x:g.evaluate(x);S=lambda g:J(g,"JSON.parse(localStorage.trainsmart1||'{}')");C=lambda g:J(g,"JSON.parse(localStorage.trainsmart1c||'null')")
    def aj(g):sem(g);g.locator('[data-tab=ajustes]').click();g.wait_for_timeout(200)
    def ini(g):g.locator('[data-tab=""]').click();g.wait_for_timeout(200)
    def conta(g,m,s='senha1234',nova=True,auto=True):
        aj(g);g.locator('#cen').click();g.locator('#enova' if nova else '#eja').click();g.locator('#cem').fill(m);g.locator('#cse').fill(s);g.locator('#ce').click()
        if auto and nova and len(s)>7:autoriza(g)
    autoriza=lambda g:(g.locator('#callh:has-text("autorize")').wait_for(),g.locator('#cno').input_value() or g.locator('#cno').fill('Bia'),g.locator('#ce').click())
    fim=lambda g:(g.locator('#callh:has-text("Pronto"),#callh:has-text("Você entrou")').wait_for(),g.locator('#jx').click(),g.wait_for_timeout(200))
    def espera(g,x,t=8):
        for _ in range(int(t*5)):
            if J(g,x):return True
            g.wait_for_timeout(200)
        return False
    salvo="JSON.stringify(JSON.parse(localStorage.trainsmart1cb||'{}').log)===JSON.stringify(JSON.parse(localStorage.trainsmart1).log)&&JSON.parse(localStorage.trainsmart1cb).kg._peso===JSON.parse(localStorage.trainsmart1).kg._peso"
    marca=lambda g,t:(sem(g),ini(g),g.locator(f'[data-m1="{t}"]').click(),g.wait_for_timeout(200),g.locator('#dc').click() if g.locator('#done').is_visible() else None,fechaS(g))
    def fechaS(g):
        if g.locator('#call').is_visible() and g.locator('#jx').count():g.locator('#jx').click()
    n=lambda g:sorted(l['t'] for l in S(g)['log'])
    # sem conta o app não baixa a biblioteca nem muda
    k=cel(semente([(5,0),(3,1)]),False);ok('tela de entrada, com o histórico citado','2 treinos' in k.locator('#porta').inner_text() and n(k)==[0,1]);k.locator('#psem').click();ok('sem conta, segue para o app',not k.locator('#porta').is_visible() and n(k)==[0,1])
    k.locator('[data-tab=ajustes]').click();k.reload();k.wait_for_timeout(500);ok('não pergunta de novo',not k.locator('#porta').is_visible())
    k=cel(None,False);k.locator('#pnova').click();k.locator('#jx').click();ok('voltar cai na tela de entrada',k.locator('#porta').is_visible() and not k.locator('#call').is_visible());k.locator('#pnova').click();k.locator('#cem').fill('kim@example.com');k.locator('#cse').fill('senha1234');k.locator('#ce').click();k.locator('#callh:has-text("autorize")').wait_for();k.locator('#cno').fill('Kim');k.locator('#ce').click();fim(k);ok('entrou pela tela de entrada',not k.locator('#porta').is_visible())
    k.route('**/nuvem.js',lambda r:r.abort());k.reload();k.wait_for_timeout(500);ok('quem entrou abre direto, mesmo sem a biblioteca',not k.locator('#porta').is_visible() and C(k)['email']=='kim@example.com');k.unroute('**/nuvem.js')
    k.reload();k.wait_for_timeout(500);aj(k);k.locator('#csa').click();k.locator('#jok').click();k.locator('#porta').wait_for();ok('sair volta à tela de entrada',True)
    a=cel(semente([(5,0),(3,1)]));a.reload();a.wait_for_timeout(500);ok('sem conta, sem Firebase',J(a,"performance.getEntriesByType('resource').every(x=>!x.name.includes('nuvem'))"))
    ok('estatísticas desligadas de início',J(a,"!localStorage.trainsmart1an&&performance.getEntriesByType('resource').every(x=>!/medida|googletagmanager/.test(x.name))"))
    ok('sem conta, histórico intacto',n(a)==[0,1])
    conta(a,'ana@example.com','curta');ok('senha curta','8 caracteres' in a.locator('#callm').inner_text());a.locator('#cse').fill('senha1234');a.locator('#ce').click();a.locator('#callh:has-text("autorize")').wait_for();ok('nada sobe antes de autorizar',C(a) is None and len(http('GET',FS+'/usuarios',tok='owner')[1].get('documents',[]))==1)
    a.locator('#jx').click();a.locator('#call').wait_for(state='hidden');ok('cancelar não deixa conta',http('POST',AU+'/identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key=demo',{'email':'ana@example.com','password':'senha1234'})[0]==400 and n(a)==[0,1]);conta(a,'ana@example.com',auto=False);a.locator('#callh:has-text("autorize")').wait_for();ok('não pede telefone','elefone' not in a.locator('#callb').inner_text() and a.locator('#callb input').count()==1);a.locator('#cno').fill('  ');a.locator('#ce').click();ok('sem nome não cria',a.locator('#callm').inner_text()=='Digite o seu nome.' and C(a) is None);a.locator('#cno').fill('Teste');a.locator('#ce').click();fim(a);aj(a);a.locator('#kg-no').fill('');a.locator('#kg-no').press('Tab');ok('com conta, Ajustes não aceita nome vazio',S(a)['kg']['_nome']=='Teste' and 'nome' in a.locator('#kg-no-e').inner_text());a.locator('#kg-no').fill('Teste');a.locator('#kg-no').press('Tab')
    ok('conta criada e histórico enviado',C(a)['email']=='ana@example.com' and J(a,salvo),C(a));ok('nada se perdeu',n(a)==[0,1] and S(a)['kg']['si']=='12')
    # segundo celular vazio
    c=cel();ini(c);ok('convite Já tenho conta',c.locator('#cja').count()==1);conta(c,'ana@example.com','errada123',False);c.locator('#callm:has-text("incorretos")').wait_for();ok('senha errada avisa',True)
    c.locator('#cse').fill('senha1234');c.locator('#ce').click();fim(c);ok('segundo celular recebe tudo',n(c)==[0,1] and S(c)['kg']['_nome']=='Teste' and S(c)['hc']['si'][0]['kg']==12,S(c))
    # os dois sem internet, mudando coisas diferentes
    a.context.set_offline(True);c.context.set_offline(True);marca(a,2);marca(c,3);aj(c);c.locator('#kg-p').fill('78');c.locator('#kg-p').press('Tab');c.wait_for_timeout(2500)
    ok('sem internet, salva no aparelho',n(a)==[0,1,2] and n(c)==[0,1,3]);ok('avisa que falta subir','quando houver internet' in c.locator('#cst').inner_text(),c.locator('#cst').inner_text())
    a.context.set_offline(False);ok('a sobe ao voltar a internet',espera(a,salvo));c.context.set_offline(False);ok('c sobe ao voltar a internet',espera(c,"JSON.parse(localStorage.trainsmart1).log.length===4") and espera(c,salvo),n(c))
    a.reload();espera(a,"JSON.parse(localStorage.trainsmart1).log.length===4&&JSON.parse(localStorage.trainsmart1).kg._peso==='78'");ok('os dois juntos nos dois celulares',n(a)==n(c)==[0,1,2,3] and S(a)['kg']['_peso']=='78',(n(a),n(c)))
    # idioma e unidades seguem a conta
    subiu="['_lg','_up'].every(k=>JSON.parse(localStorage.trainsmart1cb).kg[k]===JSON.parse(localStorage.trainsmart1).kg[k])"
    L=lambda g:J(g,"['lg','up','ud'].map(k=>JSON.parse(localStorage['trainsmart1'+k])).join()+' '+document.documentElement.lang+' '+document.querySelector('#tabs').innerText.split('\\n')[0]");tr=lambda g,k,v:(aj(g),g.locator(f'[data-{k}={v}]').click())
    tr(a,'lg','en');tr(a,'up','lb');espera(a,subiu);c.reload();espera(c,"document.documentElement.lang==='en'");ok('idioma e unidade chegam ao outro celular',L(c)=='en,lb,km en Home',L(c));ok('histórico igual depois da troca',n(c)==[0,1,2,3] and S(c)['kg']['_peso']=='78',S(c)['kg'])
    z=cel();conta(z,'ana@example.com',nova=False);z.locator('#callh:has-text("All set")').wait_for();z.locator('#jx').click();ok('celular novo já entra no idioma da conta',L(z)=='en,lb,km en Home',L(z));aj(z);z.locator('#csa').click();z.locator('[data-fc="0"]').click();z.locator('#jok').click();z.locator('#porta').wait_for()
    tr(c,'lg','pt');tr(c,'up','kg');espera(c,subiu);a.reload();espera(a,"document.documentElement.lang==='pt-BR'");ok('volta ao português nos dois',L(a)==L(c)=='pt,kg,km pt-BR Início',(L(a),L(c)))
    # apagar em um some no outro
    J(c,"document.querySelector('[data-tab=\"\"]').click()");c.wait_for_timeout(200);c.locator('[data-m1="3"]').click();c.wait_for_timeout(200)
    if c.locator('#jok').is_visible():c.locator('#jok').click()
    ok('desmarcou em c',n(c)==[0,1,2],n(c));espera(c,salvo);a.reload();espera(a,"JSON.parse(localStorage.trainsmart1).log.length===3");ok('some também em a',n(a)==[0,1,2],n(a))
    # recarregar sem internet mantém a conta: a página vem do teste, a biblioteca falha
    # outra conta no mesmo aparelho não mistura
    aj(c);c.locator('#csa').click();c.locator('#jok').click();c.wait_for_timeout(500);ok('sair mantém a cópia',C(c) is None and n(c)==[0,1,2]);marca(c,4)
    conta(c,'bia@example.com');fim(c);ok('conta nova não herda o histórico de outra',S(c)['log']==[] and S(c)['kg'].get('_nome')=='Bia',S(c));marca(c,0);espera(c,salvo)
    aj(c);c.locator('#csa').click();c.locator('[data-fc="0"]').click();c.locator('#jok').click();espera(c,"!JSON.parse(localStorage.trainsmart1).log.length");ok('sair e apagar limpa o aparelho',S(c)['log']==[] and C(c) is None)
    conta(c,'ana@example.com',nova=False);fim(c);ok('ana volta com o que marcou desconectada',n(c)==[0,1,2,4],n(c))
    # aparelho com histórico sem dono entrando em conta com histórico
    d=cel(semente([(9,2),(8,4)],'Outro'));conta(d,'bia@example.com',nova=False);d.locator('#callh:has-text("Juntar")').wait_for();ok('pergunta antes de juntar',S(d)['log'].__len__()==2);d.locator('#jok').click();fim(d);ok('junta',n(d)==[0,2,4],n(d))
    e=cel(semente([(9,2)],'Outro'));conta(e,'bia@example.com',nova=False);e.locator('#callh:has-text("Juntar")').wait_for();e.locator('#jx').click();e.wait_for_timeout(300);ok('cancelar não mexe em nada',n(e)==[2] and C(e) is None)
    # conta em dia dispensa o lembrete de backup
    ini(d);J(d,"(()=>{const s=JSON.parse(localStorage.trainsmart1);s.bk={at:1};s.kg._w=[{at:Date.now(),kg:80}];localStorage.trainsmart1=JSON.stringify(s)})()");d.reload();d.wait_for_timeout(700);ok('com conta, sem lembrete de backup',d.locator('#lembk').count()==0)
    # regras
    tk=lambda m:http('POST',AU+'/identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key=demo',{'email':m,'password':'senha1234','returnSecureToken':True})[1]
    x,y=tk('ana@example.com'),tk('bia@example.com');ux=FS+'/usuarios/'+x['localId']
    ok('regra: dona lê',http('GET',ux,tok=x['idToken'])[0]==200);ok('regra: outra conta não lê',http('GET',ux,tok=y['idToken'])[0]==403);ok('regra: sem login não lê',http('GET',ux)[0]==403)
    ok('regra: outra conta não grava',http('PATCH',ux,{'fields':{'dados':{'stringValue':'x'}}},y['idToken'])[0]==403);ok('regra: outra conta não apaga',http('DELETE',ux,tok=y['idToken'])[0]==403)
    ok('regra: ninguém lista as contas',http('GET',FS+'/usuarios',tok=x['idToken'])[0]==403);ok('regra: outras coleções fechadas',http('PATCH',FS+'/outra/a',{'fields':{}},x['idToken'])[0]==403)
    ok('regra: dona não grava fora do formato',http('PATCH',ux+'?updateMask.fieldPaths=lixo',{'fields':{'lixo':{'stringValue':'x'}}},x['idToken'])[0]==403)
    # recuperar a senha
    f=cel();aj(f);f.locator('#cen').click();f.locator('#eja').click();f.locator('#cem').fill('ana@example.com');f.locator('#cesq').click();f.locator('#ce').click();f.locator('#callh:has-text("Confira o seu")').wait_for()
    ok('recuperar envia o link',any(o['requestType']=='PASSWORD_RESET' for o in http('GET',AU+'/emulator/v1/projects/demo-trainsmart/oobCodes')[1]['oobCodes']))
    # Google, na janela simulada do emulador
    # a janela usa apis.google.com: sem acesso a ele, esta parte é pulada
    try:R.urlopen('https://apis.google.com/js/api.js',timeout=5);tem=True
    except Exception:tem=False
    if not tem:print('PULADO entrar com o Google (sem acesso a apis.google.com)')
    else:
        h=cel();aj(h);h.locator('#cen').click();h.locator('#cg:not([disabled])').wait_for()
        with h.expect_popup() as pp:h.locator('#cg').click()
        w=pp.value;w.wait_for_load_state();w.locator('#add-account-button').click();w.locator('#email-input').fill('gil@example.com');w.locator('#display-name-input').fill('Gil Exemplo');w.locator('#sign-in').click();h.locator('#callh:has-text("autorize")').wait_for();ok('Google: nome e e-mail preenchidos',h.locator('#cno').input_value()=='Gil Exemplo' and 'gil@example.com' in h.locator('#callb').inner_text());ok('estatística vem marcada, sem coletar antes',h.locator('#callb [data-an="1"]').get_attribute('aria-pressed')=='true' and J(h,"!localStorage.trainsmart1an&&performance.getEntriesByType('resource').every(x=>!/medida|googletagmanager/.test(x.name))"));h.locator('#callb [data-an="0"]').click();autoriza(h);fim(h);ok('nome do Google entra no cadastro',S(h)['kg']['_nome']=='Gil Exemplo');ok('desmarcar vale',J(h,'localStorage.trainsmart1an')=='false');ok('entra com o Google',C(h)['g'] is True,C(h))
    # excluir
    aj(a);a.locator('#cex').click();a.locator('#cse').fill('errada123');a.locator('#jok').click();a.locator('#callm:has-text("incorretos")').wait_for();a.locator('#cse').fill('senha1234');a.locator('#jok').click();a.locator('#callh:has-text("Conta excluída")').wait_for();a.locator('#jx').click()
    ok('excluir mantém o aparelho',len(n(a))>=3 and C(a) is None);ok('excluir apaga na nuvem',http('GET',ux,tok='owner')[0]==404);ok('login apagado',http('POST',AU+'/identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key=demo',{'email':'ana@example.com','password':'senha1234','returnSecureToken':True})[0]==400)
    marca(c,3);c.wait_for_timeout(3000);ok('outro celular não recria a conta excluída',http('GET',ux,tok='owner')[0]==404 and 3 in n(c),C(c))
    print('ERROS',er)
    if er:falhou.append('erros')
finally:sv.kill();shutil.rmtree(T)
raise SystemExit(1 if falhou else 0)
