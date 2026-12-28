# Progresso: gráficos, desfazer, pesagem e larguras de tela
from playwright.sync_api import sync_playwright as P
from apoio.app import ARGS
from apoio.fotos import sheet
from apoio.dados import SEMANA
import subprocess,time
sv=subprocess.Popen(['python3','-m','http.server','8131'],stdout=-3,stderr=-3);time.sleep(1);U='http://localhost:8131/index.html'
try:
  with P() as p:
    b=p.chromium.launch(args=ARGS);er=[]
    def pg(w=390,h=844,g3=True,seed=True):
        g=b.new_context(viewport={'width':w,'height':h},reduced_motion='reduce').new_page();g.set_default_timeout(8000);g.add_init_script("""addEventListener('DOMContentLoaded',()=>{const c=document.getElementById('call'),f=()=>{if(!c.hidden)(document.getElementById('wzs')||document.getElementById('calln'))?.click()};new MutationObserver(f).observe(c,{attributes:true});f()});""");g.on('pageerror',lambda e:er.append(str(e)));g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript') if g3 else r.abort())
        if seed:g.add_init_script(SEMANA)
        g.goto(U);g.wait_for_timeout(1200 if g3 else 300);return g
    g=pg();H=lambda:g.eval_on_selector_all('#app h2','e=>e.map(x=>x.textContent)');T=lambda q:g.locator(q).first.inner_text().replace('\n',' ')
    print('TREINO ele',H());g.screenshot(path='z1.png',full_page=True);g.locator('[data-tab=progresso]').click();g.wait_for_timeout(200);print('PROGRESSO ele',H(),T('.fz'),T('#pn'));g.screenshot(path='z2.png',full_page=True);g.locator('#undo').click();print('desfez',T('.fz'));g.locator('#kg-n').fill('95');g.locator('#add').click();print(T('#pl'),T('#ph'))
    g.locator('#who-ela').click();g.wait_for_timeout(200);print('PROGRESSO ela',H(),T('.fz'),T('#pn'));g.screenshot(path='z3.png',full_page=True);g.locator('#aj').click();print(T('h1'));g.locator('[data-tab=""]').click();print('TREINO ela',H());g.screenshot(path='z4.png',full_page=True);g.locator('[data-w="4"]').click();print(T('.bl + h3'));g.evaluate("location.hash='projecao'");g.wait_for_timeout(200);print('link antigo:',T('.tag'))
    ids=g.evaluate("[...document.querySelectorAll('[id]')].map(e=>e.id).filter((x,i,a)=>a.indexOf(x)!==i)");print('ids repetidos',ids)
    for w in(320,360,720,1200):
        for sd in(True,False):
            g=pg(w,700,False,sd);o=[]
            for q in('ele','ela'):
                g.locator('#who-'+q).click()
                for z in('progresso','dieta','ajustes',''): g.locator(f'[data-tab="{z}"]').click();g.wait_for_timeout(80);o.append(g.evaluate("Math.max(document.documentElement.scrollWidth-innerWidth,...[...document.querySelectorAll('#tabs button,.seg button,.stats div')].map(b=>b.scrollWidth-b.clientWidth))"))
            print(w,sd,max(o))
    print('ERROS',er);sheet(['z1.png','z2.png','z3.png','z4.png'],'s13.png',2700,.75)
finally: sv.kill()
