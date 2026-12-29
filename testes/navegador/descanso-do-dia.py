# descanso do dia: sugestão, registro e desfazer
from playwright.sync_api import sync_playwright as P
from apoio.app import ARGS
from apoio.fotos import sheet
import subprocess,time
sv=subprocess.Popen(['python3','-m','http.server','8140'],stdout=-3,stderr=-3);time.sleep(1)
K="kg:{_peso:'96',_meta:'84',_alt:'180',_id:'33',_fq:3}";E="kg:'62',alt:'165',id:'29',vs:'29',lv:'7:40',gd:'10',gt:{10:'1:00:00'}"
def seed(l,e): return "if(!localStorage.trainsmart1){const D=864e5,n=Date.now();localStorage.trainsmart1=JSON.stringify({%s,log:[%s],ela:{%s,log:[%s]}})}"%(K,l,E,e)
try:
  with P() as p:
    b=p.chromium.launch(args=ARGS);er=[]
    def pg(l,e,w=390):
        g=b.new_context(viewport={'width':w,'height':664},reduced_motion='reduce').new_page();g.set_default_timeout(6000);g.add_init_script(seed(l,e));g.on('pageerror',lambda x:er.append(str(x)));g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript'));g.goto('http://localhost:8140/index.html');g.wait_for_timeout(900);return g
    A="{t:0,at:n-2*D},{t:1,at:n-D}";L="{p:'10',w:0,r:0,km:6,at:n-4*D},{p:'10',w:0,r:3,km:12,at:n-D}"
    g=pg(A,L);T=lambda q:g.locator(q).first.inner_text().replace('\n',' ');S=lambda:g.locator('#sugd').count()
    print('ele:',T('#sugd'));g.screenshot(path='q1.png',full_page=True);nx=T('.hero h1');g.locator('#dsim').click();print('registrado:',S(),T('#hist li'),T('.row.ok:has-text("Descanso")'),nx==T('.hero h1'))
    g.reload();g.wait_for_timeout(700);print('apos recarregar:',T('#hist li'));g.screenshot(path='q2.png',full_page=True)
    g.locator('#who-ela').click();g.wait_for_timeout(200);print('ela sem sugestao, ja descansou:',g.locator('#sugd').count());g.screenshot(path='q3.png',full_page=True);g.reload();g.wait_for_timeout(700);print('continua:',S());
    g.locator('#who-ele').click();g.locator('[data-tab=progresso]').click();print('progresso:',T('#app .log li:has-text("Descanso")'),T('.fz'));g.locator('#undo').click();print('desfez so o descanso:',g.locator('li:has-text("Descanso")').count(),g.evaluate("JSON.parse(localStorage.trainsmart1).log.length"))
    for n,l,e in(('treinou hoje',"{t:0,at:n-D},{t:1,at:n}",''),('1 dia so',"{t:0,at:n-D}","{p:'10',w:0,r:0,km:6,at:n-D}"),('parado',"{t:0,at:n-5*D},{t:1,at:n-4*D}",''),('vazio','','')):
        g=pg(l,e,320);x=[S()];w=[g.evaluate('document.documentElement.scrollWidth-innerWidth')];g.locator('#who-ela').click();x.append(S());print(n,x,w,g.evaluate('document.documentElement.scrollWidth-innerWidth'))
    g=pg(A,L,320);print('320',g.evaluate("Math.max(document.documentElement.scrollWidth-innerWidth,...[...document.querySelectorAll('.par button')].map(b=>b.scrollWidth-b.clientWidth))"))
    print('ERROS',er);sheet(['q1.png','q2.png','q3.png'],'s19.png',1900,.8)
finally: sv.kill()
