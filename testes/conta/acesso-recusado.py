# acesso recusado pelo App Check: mensagem, nova tentativa sem travar por 1 dia, estado em Ajustes
from playwright.sync_api import sync_playwright as P
import os,time,json,secrets,urllib.request as R
A=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../fonte'));O='https://eusouleoandrade.github.io/train-smart';K=json.load(open(A+'/src/firebase.json'))['apiKey'];EM=f'teste-r-{secrets.token_hex(4)}@example.com';SE='T3ste-'+secrets.token_hex(8)
def au(m,d):
    try:return json.loads(R.urlopen(R.Request('https://identitytoolkit.googleapis.com/v1/accounts:'+m+'?key='+K,json.dumps(d).encode(),{'Content-Type':'application/json','Referer':O+'/'})).read())
    except Exception as e:return {}
try:
 with P() as p:
  b=p.chromium.launch(proxy={'server':os.environ['HTTPS_PROXY']});c=b.new_context(locale='pt-BR',viewport={'width':390,'height':760},reduced_motion='reduce');g=c.new_page();g.set_default_timeout(25000);g.on('pageerror',lambda e:print('ERRO',e));T0=time.time();ex=[]
  tipo=lambda u:'text/html' if u.endswith('html') else 'text/javascript'
  def f(r):
    q=A+r.request.url.split('?')[0][len(O):]
    if not os.path.exists(q):q=A+'/'+os.path.basename(q)
    r.fulfill(path=q,content_type=tipo(r.request.url)) if os.path.exists(q) else r.fulfill(status=404)
  c.route(O+'/**',f);c.route('**/three.min.js',lambda r:r.fulfill(path=A+'/../assets/js/three.min.js',content_type='text/javascript'));c.route('**/accounts:sendOobCode*',lambda r:r.abort());c.route('**/fonts.g*/**',lambda r:r.abort())
  c.route('**/recaptcha/enterprise.js*',lambda r:r.fulfill(content_type='text/javascript',body="window.grecaptcha={enterprise:{ready:f=>f(),render:(e,o)=>{window._o=o;return 0},execute:async()=>{window._o.callback();return 'x'}}}"))
  def rec(r):
    if r.request.method=='OPTIONS':return r.fulfill(status=200,headers={'access-control-allow-origin':'*','access-control-allow-headers':'*'})
    ex.append(round(time.time()-T0));r.fulfill(status=403,headers={'access-control-allow-origin':'*'},json={'error':{'code':403,'message':'App attestation failed.'}})
  c.route('**/*exchangeRecaptcha*',rec)
  g.goto(O+'/index.html',wait_until='domcontentloaded');g.locator('#pnova').click();g.locator('#cem').fill(EM);g.locator('#cse').fill(SE);g.locator('#ce').click();g.locator('#callm:not(:empty)').wait_for();print('mensagem:',g.locator('#callm').inner_text());g.screenshot(path='/tmp/recusa1.png');n=len(ex)
  u=au('signInWithPassword',{'email':EM,'password':SE,'returnSecureToken':True});g.evaluate("([u,e])=>{localStorage.trainsmart1c=JSON.stringify({uid:u,email:e,ok:true,aceite:1});localStorage.trainsmart1cd=JSON.stringify(u)}",[u['localId'],EM]);g.wait_for_timeout(1000)
  g.reload(wait_until='domcontentloaded');g.locator('[data-tab=ajustes]').click();g.locator('#cst:has-text("Google")').wait_for();print('Ajustes:',g.locator('#cst').inner_text());g.locator('#cst').scroll_into_view_if_needed();g.screenshot(path='/tmp/recusa2.png');m=len(ex);g.wait_for_timeout(66000);print('tentativas (s):',ex,'| tentou de novo sozinho:',len(ex)>m)
finally:
  u=au('signInWithPassword',{'email':EM,'password':SE,'returnSecureToken':True})
  if u:au('delete',{'idToken':u['idToken']})
  print('resta login:',bool(au('signInWithPassword',{'email':EM,'password':SE})))
