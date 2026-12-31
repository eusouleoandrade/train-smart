"""Prepara o navegador e roda um teste: python3 -m apoio.executa teste.py"""
import sys,os
from playwright.sync_api import Locator,Playwright,BrowserType
if os.environ.get('MOTOR')=='webkit': # o motor do Safari no lugar do Chromium, com o mesmo teste
    l0=BrowserType.launch;Playwright.chromium=property(lambda s:s.webkit);BrowserType.launch=lambda s,**k:l0(s,**{a:v for a,v in k.items() if a!='args'})
# todos os testes rodam em 25 de novembro de 2026, na hora de agora: sem isto, uma medalha de edição limitada mudaria a festa em algumas datas do ano
import time,datetime
RELOGIO=time.time;ATRASO=(datetime.date(2026,11,25)-datetime.date.today()).days*86400;time.time=lambda:RELOGIO()+ATRASO
DIA="(()=>{const D=Date,k=%d;window.Date=class Date extends D{constructor(...a){a.length?super(...a):super(D.now()+k)}static now(){return D.now()+k}}})()"%(ATRASO*1000)
J="e=>{const p=e.closest('[data-p]');if(p&&p.hidden)document.querySelector(`[data-aba=\"${p.dataset.p}\"]`)?.click()}"
# as fontes do Google são baixadas uma vez e guardadas para todos os testes: menos espera, e a rede não causa falha falsa
import hashlib,pathlib
from playwright.sync_api import Browser
GF=pathlib.Path(os.environ.get('FONTES') or __import__('tempfile').mkdtemp());nc=Browser.new_context
def fonte(r):
    f=GF/hashlib.md5(r.request.url.encode()).hexdigest()
    try:
        if not f.exists():
            x=r.fetch()
            if not x.ok:return r.fulfill(response=x)
            t=f.with_suffix(f'.{os.getpid()}');t.write_bytes(x.body());t.rename(f)
        r.fulfill(body=f.read_bytes(),content_type='text/css; charset=utf-8' if 'googleapis' in r.request.url else 'font/woff2',headers={'access-control-allow-origin':'*'})
    except Exception:pass # a página fechou no meio
# cada página nova fecha as anteriores do mesmo navegador: o 3D delas seguia rodando e atrasava os outros testes
def nctx(b,**k):
    for c in b.contexts:c.close()
    k.setdefault('locale','pt-BR') # sem isto, o navegador de teste abre em inglês, e o app também
    c=nc(b,**k);c.add_init_script(DIA)
    # com "reduzir movimento", 8 quadros por segundo bastam: o 3D sem placa de vídeo tomava quase todo o processador
    if k.get('reduced_motion')=='reduce':c.add_init_script("window.requestAnimationFrame=f=>setTimeout(()=>f(performance.now()),120);window.cancelAnimationFrame=clearTimeout")
    c.route(__import__('re').compile(r'^https://fonts\.(googleapis|gstatic)\.com/'),fonte);return c
Browser.new_context=nctx
# FOLGA=3 triplica o tempo que cada ação pode levar, para máquinas lentas. É só um limite: não acrescenta espera a quem responde logo
from playwright.sync_api import Page
FOLGA=float(os.environ.get('FOLGA',1))
def folga(c,n):
    o=getattr(c,n)
    setattr(c,n,lambda s,*a,**k:o(s,*a,**({**k,'timeout':k['timeout']*FOLGA} if k.get('timeout') else k)))
if FOLGA!=1:
    limite=Page.set_default_timeout;Page.set_default_timeout=lambda s,t:limite(s,t*FOLGA)
    for c,n in((Page,'wait_for_function'),(Page,'wait_for_selector'),(Locator,'wait_for'),(Locator,'click')):folga(c,n)
AUTO=os.path.basename(sys.argv[1]) not in('confirmacoes.py',)
def w(n):
    o=getattr(Locator,n)
    def f(s,*a,**k):
        try:
            if s.count():
                s.first.evaluate(J)
                if n=='click':s.first.evaluate("e=>{if(e.id==='wzn'&&document.querySelector('#callb [data-v]')&&!document.querySelector('#callb [data-v][aria-pressed=true]'))document.querySelector('#callb [data-v]').click()}")
        except Exception:pass
        x=o(s,*a,**k)
        if n=='click' and AUTO:
            try:
                if s.page.evaluate("(()=>{const h=document.querySelector('#callh'),c=document.querySelector('#call');return !c.hidden&&h&&/^(Desfazer|Apagar as)/.test(h.textContent)})()"):s.page.evaluate("document.querySelector('#jok').click()")
            except Exception:pass
        return x
    setattr(Locator,n,f)
for n in('click','fill','press','check','scroll_into_view_if_needed','tap'):
    if hasattr(Locator,n):w(n)
from apoio.cobertura import liga
liga()
f=sys.argv[1];exec(compile(open(f).read(),f,'exec'),{'__name__':'__main__'})
