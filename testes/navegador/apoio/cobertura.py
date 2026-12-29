"""Guarda o que o navegador executou do app, quando COBERTURA=pasta. Só no Chromium, que é o motor com essa medida.
liga() passa a medir cada página aberta e grava o resultado antes de ela fechar."""
import gzip,itertools,json,os
from playwright.sync_api import Browser,BrowserContext,Page
PASTA=os.environ.get('COBERTURA');N=itertools.count(1);abertas={};tamanho={}
def mede(g):
    try:s=g.context.new_cdp_session(g);s.send('Profiler.enable');s.send('Profiler.startPreciseCoverage',{'callCount':True,'detailed':True});abertas[g]=s
    except Exception as e:
        if 'CDP' not in str(e):raise # no WebKit não há o que medir
def grava(g,fim=True):
    s=(abertas.pop if fim else abertas.get)(g,None)
    if not s:return
    try:r=s.send('Profiler.takePreciseCoverage')['result']
    except Exception:return # a página já tinha fechado
    # o app é o maior script da página; a mesma página recarregada aparece mais de uma vez
    for x in r:
        # na segunda medida da mesma página vêm só as funções que rodaram de novo: o tamanho do script é o da primeira
        k=(s,x['scriptId']);todo=[f['ranges'][0]['endOffset'] for f in x['functions'] if f['ranges'][0]['startOffset']==0];n=tamanho[k]=todo[0] if todo else tamanho.get(k,0)
        if n>250000 and 'index.html' in x['url']:
            with gzip.open(f"{PASTA}/{os.environ.get('TESTE','conta')}-{os.getpid()}-{next(N)}.json.gz",'wt',compresslevel=3) as f:json.dump({'len':n,'funcoes':[{'ranges':q['ranges']} for q in x['functions']]},f,separators=(',',':'))
def liga():
    if not PASTA:return
    os.makedirs(PASTA,exist_ok=True);np,fp,fc,fb=BrowserContext.new_page,Page.close,BrowserContext.close,Browser.close
    def nova(c):g=np(c);mede(g);return g
    def fecha(g,**k):grava(g);return fp(g,**k)
    def fechac(c,**k):[grava(g) for g in list(c.pages)];return fc(c,**k)
    def fechab(b,**k):[grava(g) for c in b.contexts for g in list(c.pages)];return fb(b,**k)
    # recarregar ou mudar de página joga fora a medida do que já rodou: grava antes
    def antes(f):return lambda g,*a,**k:(grava(g,False),f(g,*a,**k))[1]
    for n in('reload','goto','go_back','go_forward'):setattr(Page,n,antes(getattr(Page,n)))
    BrowserContext.new_page,Page.close,BrowserContext.close,Browser.close=nova,fecha,fechac,fechab
    # muitos testes terminam sem fechar o navegador: grava na saída do "with sync_playwright()"
    from playwright.sync_api._context_manager import PlaywrightContextManager as M
    sai=M.__exit__
    def saida(m,*a):[grava(g) for g in list(abertas)];return sai(m,*a)
    M.__exit__=saida
