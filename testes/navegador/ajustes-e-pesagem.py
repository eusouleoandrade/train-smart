# Ajustes: cadastro, limites dos campos, pesagem e tema, com os dados no banco do artefato
from playwright.sync_api import sync_playwright as P
from apoio.app import ARGS
from apoio.dados import MOCK,ANTIGO_COMPLETO
from apoio.fotos import sheet
import subprocess,time
sv=subprocess.Popen(['python3','-m','http.server','8129'],stdout=-3,stderr=-3);time.sleep(1);U='http://localhost:8129/index.html'
try:
  with P() as p:
    b=p.chromium.launch(args=ARGS);er=[]
    def pg(w=390,h=844,rm='reduce',g3=False,mock=True):
        g=b.new_context(viewport={'width':w,'height':h},reduced_motion=rm).new_page();g.set_default_timeout(8000);g.add_init_script("""addEventListener('DOMContentLoaded',()=>{const c=document.getElementById('call'),f=()=>{if(!c.hidden)(document.getElementById('wzs')||document.getElementById('calln'))?.click()};new MutationObserver(f).observe(c,{attributes:true});f()});""");g.on('pageerror',lambda e:er.append(str(e)));g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript') if g3 else r.abort())
        if mock:g.add_init_script(ANTIGO_COMPLETO+MOCK)
        g.goto(U);g.wait_for_timeout(1300 if g3 else 300);return g
    g=pg(g3=True);T=lambda q:g.locator(q).first.inner_text().replace('\n',' ');tab=lambda t:g.locator(f'[data-tab="{t}"]').click()
    def put(i,v): g.locator('#'+i).fill(v);g.locator('#'+i).press('Tab')
    tab('progresso');print(T('#ph'),'|',T('#pn'),'| inputs:',g.locator('#app input').count());g.locator('#aj').click();print(T('h1'),[g.input_value('#'+i) for i in('kg-p','kg-m','kg-a','kg-i')],T('.seg [aria-pressed=true]'));g.screenshot(path='w1.png',full_page=True)
    put('kg-p','95,5');print(T('#salvo'),g.evaluate('__db.kg._peso'));put('kg-a','17');print('invalido:',T('#kg-a-e'),g.evaluate('__db.kg._alt'));put('kg-a','180');print('ok:',repr(g.locator('#kg-a-e').inner_text()));put('kg-m','abc');print(T('#kg-m-e'));put('kg-m','84')
    g.locator('[data-q="3"]').click();g.locator('[data-ns="3"]').click();tab('progresso');print(T('#ph'),'|',T('#pn'));g.locator('#kg-n').fill('94');g.locator('#add').click();print('pesagem:',T('#pn')[:30]);tab('ajustes');print('peso nos ajustes:',g.input_value('#kg-p'));tab('');(g.locator('#start').click(),g.wait_for_timeout(250),'#ver-' in g.url and g.locator('#start').click());g.locator('#nx').click();print('series',g.locator('[data-i]').count(),'campos:',g.locator('#app input').count());g.evaluate("location.hash=''");g.wait_for_timeout(300)
    g.locator('#who-ela').click();print('TREINO ELA campos:',g.locator('#app input').count());tab('ajustes');print([g.input_value('#'+i) for i in('kg-t10','kg-ep','kg-ea','kg-ei')],T('#t10n'));g.screenshot(path='w2.png',full_page=True)
    put('kg-t10','7:55');print(T('#t10n'));put('kg-t10','oi');print(T('#kg-t10-e'));put('kg-t10','7:40');g.locator('[data-fq="3"]').click();tab('');print(T('.rows'));tab('ajustes');g.locator('[data-fq="4"]').click();g.locator('[data-th="1"]').click();print(g.evaluate('document.documentElement.dataset.mode'));g.screenshot(path='w3.png',full_page=True);tab('progresso');print(T('#pn'));g.reload();g.wait_for_timeout(600);tab('ajustes');print('persistiu:',g.input_value('#kg-t10'),T('[data-th][aria-pressed=true]'));g.locator('#who-ele').click();print(T('.tag'),g.input_value('#kg-p'))
    g=pg(mock=False);T=lambda q:g.locator(q).first.inner_text().replace('\n',' ');tab=lambda t:g.locator(f'[data-tab="{t}"]').click();tab('progresso');print('NOVO:',T('#ph'),T('#ps'),T('#pn'));g.locator('#who-ela').click();print(T('#pn'))
    for w in(320,360,720,1200):
        g=pg(w,700,mock=False);o=[]
        for q in('ele','ela'):
            g.locator('#who-'+q).click()
            for h in('','progresso','dieta','ajustes'): g.locator(f'[data-tab="{h}"]').click();g.wait_for_timeout(100);o.append(g.evaluate("Math.max(document.documentElement.scrollWidth-innerWidth,...[...document.querySelectorAll('#tabs button')].map(b=>b.scrollWidth-b.clientWidth))"))
        if w==320:g.screenshot(path='w4.png',full_page=True)
        print(w,max(o))
    print('ERROS',er);sheet(['w1.png','w2.png','w3.png','w4.png'],'s11.png',1100,.8)
finally: sv.kill()
