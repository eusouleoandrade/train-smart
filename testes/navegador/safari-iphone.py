# motor do Safari (WebKit) em tamanho de iPhone, e telas de computador no WebKit e no Chromium
#   safari-iphone.py   iPhone: treino, descanso com som, esteira, corrida, abas, abertura
#   computador.py      as mesmas telas, abertura e som, nos dois motores
import json,re,subprocess,sys,time
from playwright.sync_api import sync_playwright as P
from apoio.dados import seed
PORTA='8189'
# trainsmart1in: sem a tela de adicionar à tela de início, que tem o seu próprio teste. N: sons tocados. PULO: adianta o relógio. A espera da abertura é esticada, porque o 3D demora a carregar com vários testes juntos
ESP="""window.N=0;const p0=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){if(this.src.length>20000)this.addEventListener('playing',()=>N++,{once:true});return p0.call(this)};
window.PULO=0;const dn=Date.now.bind(Date);Date.now=()=>dn()+window.PULO;const st=setTimeout;window.setTimeout=(f,t,...a)=>st(f,t===1800?15000:t,...a);
if(!sessionStorage.z){sessionStorage.z=1;localStorage.trainsmart1in='9e15';%s}"""%seed("{t:0,at:n-3*D}","{p:'10',w:0,r:0,km:6,min:46,ef:0,at:n-5*D}")
# o que passa da largura; o quanto o rodapé cobre o cartão do topo; o que fica escondido mesmo rolando até o fim
LADO="Math.max(document.documentElement.scrollWidth-innerWidth,...[...document.querySelectorAll('button')].filter(b=>b.offsetWidth).map(b=>b.scrollWidth-b.clientWidth))"
COBRE="(()=>{const h=document.querySelector('.hero'),a=document.querySelector('.act');return h&&a?Math.round(h.getBoundingClientRect().bottom-a.getBoundingClientRect().top):0})()"
FUNDO="(()=>{scrollTo(0,1e6);const f=[...document.querySelectorAll('.act,#tabs')].filter(e=>e.offsetHeight).map(e=>e.getBoundingClientRect().top),c=[...document.querySelectorAll('#app *')].filter(e=>e.offsetHeight&&!e.closest('.act')&&getComputedStyle(e).position!=='fixed').map(e=>e.getBoundingClientRect().bottom),r=Math.round(Math.max(...c)-Math.min(...f));scrollTo(0,0);return r})()"
er=[]
def ok(n,c,x=''):print('ok ' if c else 'FALHOU',n,x if not c else '')
def abre(b,fim='',anima=False,**c):
    g=b.new_context(reduced_motion='no-preference' if anima else 'reduce',**c).new_page();g.set_default_timeout(8000);g.on('pageerror',lambda e:er.append(str(e)))
    g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript'));g.route('**youtube-nocookie.com/**',lambda r:r.fulfill(body='video',content_type='text/html'))
    g.add_init_script(ESP);g.goto(f'http://localhost:{PORTA}/index.html{fim}',wait_until='domcontentloaded');return g
def vai(g,h,n=250):g.evaluate(f"location.hash='{h}'");g.wait_for_timeout(n)
def boneco(g):g.wait_for_selector('#stage canvas',state='attached',timeout=15000)
def abertura(b,n,foto,**c):
    g=abre(b,anima=True,**c);g.wait_for_selector('#abertura canvas',state='attached',timeout=20000);w=g.evaluate("(()=>{const r=e=>document.querySelector(e).getBoundingClientRect(),c=r('#abertura canvas'),t=r('.ab-n');return[innerWidth-c.width,innerHeight-c.height,Math.abs((t.left+t.right)/2-innerWidth/2),t.left<0||t.right>innerWidth||t.bottom>innerHeight]})()")
    ok(n+': abertura cobre a tela e centraliza o nome',abs(w[0])<2 and abs(w[1])<2 and w[2]<2 and not w[3],w);g.screenshot(path=foto);g.wait_for_selector('#abertura',state='detached',timeout=20000);boneco(g);ok(n+': abertura termina no Início',g.locator('#start').is_visible());g.context.close()
def som(g,n):
    vai(g,'treino-1');g.locator('#menu').click();g.locator('.mnu [data-s="1"]').click();g.wait_for_timeout(200);g.locator('#nx').click();g.wait_for_timeout(200);g.locator('[data-rm="1"]').click();g.wait_for_timeout(300);ok(n+': descanso conta em silêncio',g.evaluate('N')==0 and 'Descanse' in g.locator('#what').inner_text())
    ok(n+': descanso cabe',g.evaluate(LADO)<=0,g.evaluate(LADO));g.evaluate('PULO+=61000')
    try:g.wait_for_function('N===1',timeout=5000)
    except Exception:pass
    ok(n+': som no fim do descanso',g.evaluate('N')==1 and 'Pronto' in g.locator('#what').inner_text(),g.evaluate('N'))
def esteira(g,n): # liga pela escolha guardada, sem depender de onde fica o botão
    g.evaluate("(()=>{const s=JSON.parse(localStorage.trainsmart1);s.es=true;localStorage.trainsmart1=JSON.stringify(s)})()");g.reload();vai(g,'corrida-1-1',400);ok(n+': corrida na esteira','km/h' in g.locator('.hero').inner_text());g.locator('[data-aba=reg]').click();g.wait_for_timeout(150);ok(n+': campo de inclinação',g.locator('#kg-ic').is_visible() and g.evaluate(LADO)<=0)
    vai(g,'treino-1');ok(n+': cardio na esteira','esteira' in g.locator('.tit p').inner_text());ok(n+': tela da esteira cabe',g.evaluate(LADO)<=0 and g.evaluate(COBRE)<=0,(g.evaluate(LADO),g.evaluate(COBRE)))
TELAS=('','dieta','progresso','ajustes','sobre','ver-2','treino-1','treino-3','corrida-1-0','corrida-7-2')
def telas(g,n):
    m=[]
    for h in TELAS:
        vai(g,h,160);l,c,f=g.evaluate(LADO),g.evaluate(COBRE),g.evaluate(FUNDO)
        if l>0 or f>0 or (c>0 and h.startswith('treino')):m.append((h or 'inicio',l,c,f))
    ok(n+': nada cortado nem escondido',not m,m)
def iphone(p):
    b=p.webkit.launch();d={**p.devices['iPhone 15'],'device_scale_factor':1};d.pop('default_browser_type',None);v=d.pop('viewport')
    for w,h in((375,553),(v['width'],v['height']),(430,739)):
        g=abre(b,**d,viewport={'width':w,'height':h});boneco(g);telas(g,f'iPhone {w}')
        if w!=v['width']:g.context.close();continue
        # o Safari do iPhone dá zoom sozinho ao tocar em campo com letra menor que 16 px
        z=[]
        for x in('ajustes','progresso','treino-1','corrida-1-0'):
            vai(g,x)
            if g.locator('[data-aba=reg]').count():g.locator('[data-aba=reg]').click()
            z+=g.evaluate("[...document.querySelectorAll('input:not([type=file]),select,textarea')].filter(e=>parseFloat(getComputedStyle(e).fontSize)<16).map(e=>e.id)")
        ok('iPhone: campos sem zoom automático',not z,z)
        esteira(g,'iPhone');vai(g,'corrida-1-1');g.locator('[data-aba=reg]').click();g.locator('#kg-km').fill('5');g.locator('#kg-tp').fill('40:00');g.locator('#kg-ic').fill('2');g.locator('#salva').click();g.wait_for_timeout(400);g.screenshot(path='w1.png')
        g.reload();g.wait_for_timeout(500);l=json.loads(g.evaluate('localStorage.trainsmart1'))['ela']['log'][-1];ok('iPhone: corrida fica guardada',l['km']==5 and l['es']==1 and l['inc']==2,l)
        som(g,'iPhone');g.screenshot(path='w2.png');g.context.close()
    abertura(b,'iPhone','w3.png',**d,viewport=v)
def telas_grandes(p):
    for m,b in(('Safari',p.webkit.launch()),('Chrome',p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']))):
        for w,h in((1024,700),(1366,650),(1920,950)):
            v={'width':w,'height':h};n=f'{m} {w}';g=abre(b,viewport=v);boneco(g);telas(g,n)
            if w==1366:esteira(g,n);g.screenshot(path=f'{m}-esteira.png');som(g,n);g.screenshot(path=f'{m}-som.png')
            g.context.close()
        abertura(b,m+' 1440',f'{m}-abertura.png',viewport={'width':1440,'height':800});b.close()
def confere(computador=False):
    global PORTA
    if computador:PORTA='8190'
    sv=subprocess.Popen(['python3','-m','http.server',PORTA],stdout=-3,stderr=-3);time.sleep(1)
    try:
        with P() as p:(telas_grandes if computador else iphone)(p);print('ERROS',er)
    finally:sv.kill()
if __name__=='__main__':confere()
