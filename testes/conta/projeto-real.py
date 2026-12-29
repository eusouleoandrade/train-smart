# login no projeto de verdade: duas contas de teste, dois celulares e as regras. Apaga as contas no fim, mesmo se falhar.
# Não testa o Google (precisa de uma conta real) e não manda e-mail. Uso: python3 projeto-real.py
# O reCAPTCHA recusa o navegador automático. Com TOKEN_APP_CHECK, um token de depuração do App Check, o SDK usa o token no lugar dele.
# O token é secreto: vem só do ambiente, nunca é escrito na saída, e este teste não grava fotos nem o tráfego.
from playwright.sync_api import sync_playwright as P
import signal,subprocess,time,json,os,secrets,sys,urllib.request as R,urllib.error
A=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../fonte'));cfg=json.load(open(A+'/src/firebase.json'));K=cfg['apiKey'];O='https://eusouleoandrade.github.io/train-smart';NOAR='NOAR' in os.environ # a chave só vale no endereço do site: sem NOAR=1, os arquivos daqui são servidos nesse endereço, dentro do navegador de teste
FS=f"https://firestore.googleapis.com/v1/projects/{cfg['projectId']}/databases/(default)/documents";AU='https://identitytoolkit.googleapis.com/v1/accounts:'
AC='';vistos=[] # autorização do App Check, copiada do navegador: com a exigência ligada, o banco recusa quem chega sem ela
def http(m,u,d=None,tok=None,ac=True):
    q=R.Request(u,method=m,data=json.dumps(d).encode() if d is not None else None,headers={'Content-Type':'application/json','Referer':O+'/',**({'X-Firebase-AppCheck':AC} if ac and AC else {}),**({'Authorization':'Bearer '+tok} if tok else {})})
    try:
        with R.urlopen(q,timeout=30) as r:return r.status,json.loads(r.read() or b'{}')
    except urllib.error.HTTPError as e:return e.code,json.loads(e.read() or b'{}')
TD=os.environ.get('TOKEN_APP_CHECK','').strip()
if TD: # confere o token antes de criar qualquer conta. A autorização que ele dá também serve para as conferências das regras
    s,r=http('POST',f"https://content-firebaseappcheck.googleapis.com/v1/projects/{cfg['projectId']}/apps/{cfg['appId']}:exchangeDebugToken?key={K}",{'debug_token':TD})
    if s!=200:sys.exit(f'::error::O Firebase não aceitou o token de depuração (resposta {s}). Gere outro em App Check > Apps > Gerenciar tokens de depuração e troque o segredo APP_CHECK_DEBUG_TOKEN.')
    AC=r['token'];print('token de depuração aceito',flush=True)
signal.signal(signal.SIGTERM,lambda *a:sys.exit('interrompido')) # se passar do tempo, ainda apaga as contas de teste
falhou=[];RC=os.environ.get('RECAPTCHA','') # bloqueado ou lento (nunca responde): o login precisa funcionar assim mesmo
def ok(n,c,x=''):
    print('ok ' if c else 'FALHOU',n,'' if c else x,flush=True)
    if not c:falhou.append(n)
SE='T3ste-'+secrets.token_hex(8);i=secrets.token_hex(4);EA,EB=f'teste-a-{i}@example.com',f'teste-b-{i}@example.com'
entra=lambda m:http('POST',AU+'signInWithPassword?key='+K,{'email':m,'password':SE,'returnSecureToken':True})
D=864e5;agora=int(time.time()*1000)
SEM=json.dumps({'log':[{'t':t,'at':int(agora-d*D)} for d,t in((5,0),(3,1))],'kg':{'_nome':'Teste','_peso':'80','_alt':'170','_id':'30','_meta':'75','_fq':3,'_sx':'m','_w':[{'at':int(agora-D),'kg':80}]},'bk':{'at':agora}})
try:
  with P() as p:
    px=os.environ.get('HTTPS_PROXY');b=p.chromium.launch(**({'proxy':{'server':px,'bypass':'localhost,127.0.0.1'}} if px else {}));er=[]
    def cel(s=None):
        c=b.new_context(locale='pt-BR',viewport={'width':390,'height':760},has_touch=True,is_mobile=True,reduced_motion='reduce');g=c.new_page();g.set_default_timeout(25000);g.on('pageerror',lambda e:er.append(str(e)));g.on('requestfailed',lambda r:'googleapis' in r.url and 'Oob' not in r.url and print('  rede:',r.url[:90],r.failure))
        if not NOAR:c.route(O+'/**',lambda r:r.fulfill(path=A+r.request.url.split('?')[0][len(O):],content_type='text/html' if r.request.url.endswith('html') else 'text/javascript') if os.path.exists(A+r.request.url.split('?')[0][len(O):]) else r.fulfill(status=404))
        c.on('response',lambda x:':exchange' in x.url and (print('  App Check:',x.status,flush=True),x.ok and vistos.append(x)))
        c.route('**/three.min.js',lambda r:r.fulfill(path=A+'/../assets/js/three.min.js',content_type='text/javascript'));c.route('**/fonts.g*/**',lambda r:r.abort());RC=='bloqueado' and c.route('**/recaptcha/**',lambda r:r.abort());RC=='lento' and c.route('**/recaptcha/**',lambda r:None);c.route('**/accounts:sendOobCode*',lambda r:r.abort())
        if TD:g.add_init_script(f"if(self===top&&location.href.startsWith('{O}/'))self.FIREBASE_APPCHECK_DEBUG_TOKEN={json.dumps(TD)}") # só na página do app, nunca nas janelas internas do Google
        if s:g.add_init_script(f"if(!localStorage.semeado){{localStorage.semeado=1;localStorage.trainsmart1={json.dumps(s)}}}")
        g.goto(O+'/index.html',wait_until='domcontentloaded');g.locator('#porta').wait_for();return g
    S=lambda g:json.loads(g.evaluate("localStorage.trainsmart1||'{}'"));n=lambda g:sorted(l['t'] for l in S(g)['log']);C=lambda g:g.evaluate("JSON.parse(localStorage.trainsmart1c||'null')")
    fim=lambda g:(g.locator('#callh:has-text("Pronto"),#callh:has-text("Você entrou")').wait_for(),g.locator('#jx').click(),g.wait_for_timeout(200))
    def conta(g,m,nova):
        g.locator('#pnova' if nova else '#pja').click();g.locator('#cem').fill(m);g.locator('#cse').fill(SE);g.locator('#ce').click()
        if nova:g.locator('#callh:has-text("autorize")').wait_for();g.locator('#cno').fill('Teste');g.locator('#callb [data-an="0"]').click();g.locator('#ce').click()
        fim(g)
    def espera(g,x):
        for _ in range(75):
            if g.evaluate(x):return True
            g.wait_for_timeout(200)
        return False
    salvo="JSON.stringify(JSON.parse(localStorage.trainsmart1cb||'{}').log)===JSON.stringify(JSON.parse(localStorage.trainsmart1).log)"
    def marca(g,t):
        g.locator('[data-tab=""]').click();g.locator(f'[data-m1="{t}"]').click();g.wait_for_timeout(300)
        if g.locator('#done').is_visible():g.locator('#dc').click()
        if g.locator('#call').is_visible() and g.locator('#jx').count():g.locator('#jx').click()
    a=cel(SEM);conta(a,EA,True);AC=vistos[-1].json()['token'] if vistos else AC;ok('conta criada, histórico enviado',C(a) and not C(a).get('erro') and espera(a,salvo),C(a))
    c=cel();conta(c,EA,False);ok('segundo celular recebe o histórico',n(c)==[0,1],n(c))
    marca(c,2);ok('mudança sobe',espera(c,salvo));a.reload(wait_until='domcontentloaded');ok('e aparece no primeiro',espera(a,"JSON.parse(localStorage.trainsmart1).log.length===3"),n(a))
    a.context.set_offline(True);marca(a,3);a.wait_for_timeout(2500);marca(c,4);espera(c,salvo);a.context.set_offline(False);ok('sem internet nos dois lados, junta tudo',espera(a,"JSON.parse(localStorage.trainsmart1).log.length===5") and espera(a,salvo),n(a))
    d=cel();conta(d,EB,True);ok('segunda conta começa vazia',n(d)==[])
    x,y=entra(EA)[1],entra(EB)[1];ux=FS+'/usuarios/'+x['localId'];tx,ty=x['idToken'],y['idToken'];cod=lambda *k:http(*k)[0]
    ok('App Check: sem ele, nem a dona lê',http('GET',ux,tok=tx,ac=False)[0]==403);ok('regra: dona lê',cod('GET',ux,None,tx)==200);ok('regra: outra conta não lê',cod('GET',ux,None,ty)==403);ok('regra: sem login não lê',cod('GET',ux)==403)
    ok('regra: outra conta não grava',cod('PATCH',ux,{'fields':{'dados':{'stringValue':'x'}}},ty)==403);ok('regra: outra conta não apaga',cod('DELETE',ux,None,ty)==403)
    ok('regra: ninguém lista as contas',cod('GET',FS+'/usuarios',None,tx)==403);ok('regra: outras coleções fechadas',cod('PATCH',FS+'/outra/a',{'fields':{}},tx)==403)
    ok('regra: dona não grava fora do formato',cod('PATCH',ux+'?updateMask.fieldPaths=lixo',{'fields':{'lixo':{'stringValue':'x'}}},tx)==403)
    a.locator('[data-tab=ajustes]').click();a.locator('#cex').click();a.locator('#cse').fill(SE);a.locator('#jok').click();a.locator('#callh:has-text("Conta excluída")').wait_for()
    ok('excluir pelo app apaga o documento',cod('GET',ux,None,tx) in(403,404));ok('e o login',entra(EA)[0]==400);ok('e mantém o aparelho',len(n(a))==5)
    ok('sem erros na página',not er,er)
finally:
    for m in(EA,EB):
        s,r=entra(m)
        if s==200:print('apagando',m,http('DELETE',FS+'/usuarios/'+r['localId'],tok=r['idToken'])[0],http('POST',AU+'delete?key='+K,{'idToken':r['idToken']})[0])
        s,r=entra(m);print('resta login de',m+':',s==200,r.get('error',{}).get('message',''))
        if s==200:falhou.append('apagar '+m)
raise SystemExit(1 if falhou else 0)
