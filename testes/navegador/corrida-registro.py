# corrida: registro com distância e tempo, correção, desmarcar, bloco completo e meta
from playwright.sync_api import sync_playwright as P
from apoio.app import ARGS
from apoio.dados import MOCK,ANTIGO
from apoio.fotos import sheet
import subprocess,time
sv=subprocess.Popen(['python3','-m','http.server','8128'],stdout=-3,stderr=-3);time.sleep(1);U='http://localhost:8128/index.html'
try:
  with P() as p:
    b=p.chromium.launch(args=ARGS);er=[]
    def pg(w=390,h=844,rm='reduce',g3=False,mock=True):
        g=b.new_context(viewport={'width':w,'height':h},reduced_motion=rm).new_page();g.set_default_timeout(8000);g.add_init_script("""addEventListener('DOMContentLoaded',()=>{const c=document.getElementById('call'),f=()=>{if(!c.hidden)(document.getElementById('wzs')||document.getElementById('calln'))?.click()};new MutationObserver(f).observe(c,{attributes:true});f()});""");g.on('pageerror',lambda e:er.append(str(e)));g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript') if g3 else r.abort())
        if mock:g.add_init_script(ANTIGO+MOCK)
        g.goto(U);g.wait_for_timeout(1300 if g3 else 300);return g
    g=pg(g3=True);T=lambda q:g.locator(q).first.inner_text().replace('\n',' ');g.locator('#who-ela').click();print('dados atuais:',T('.rows')[:60],T('h1'));g.locator('#abre').click();g.wait_for_timeout(300);print(T('.hero'),g.input_value('#kg-km'),T('#rit'))
    for km,t in(('6','44:30'),('6,2','46'),('6','abc'),('6','6'),('0','30'),('12','1:34:00'),('12','1:34'),('12','1h34'),('6','46:30')):
        g.locator('#kg-km').fill(km);g.locator('#kg-tp').fill(t);print(f'  {km} km, {t} ->',T('#rit'))
    g.locator('#kg-tp').fill('1099');g.locator('#salva').click();print('invalido fica na tela:',g.locator('#salva').count());g.locator('#kg-tp').fill('44:00');g.locator('[data-ef="0"]').click();g.locator('#kg-nc').fill('calor <b>');g.screenshot(path='u1.png',full_page=True);g.locator('#salva').click();print('FESTA',T('#done .sheet'));g.locator('#dc').click();print(T('h1'),T('.rows')[:60],'|',T('.rows'))
    g.reload();g.wait_for_timeout(700);g.locator('[data-r="0"]').click();print('check com dados abre:',g.input_value('#kg-tp'),g.input_value('#kg-nc'),T('.act'));g.locator('#kg-km').fill('5');g.locator('#kg-tp').fill('37:00');g.locator('#salva').click();print('editou:',T('.rows')[:90],g.locator('#done').is_visible(),g.evaluate('__db.ela.log.length'))
    F=lambda:(g.wait_for_timeout(200),g.locator('#done').is_visible() and g.locator('#dc').click());g.locator('[data-r="1"]').click();F();g.locator('[data-r="1"]').click();g.locator('#jok').click();print('marca/desmarca rapido:',T('.rows')[:60]);g.locator('.mk[data-r][aria-pressed=false]').first.click();F();g.locator('.mk[data-r][aria-pressed=false]').first.click();print('BLOCO',T('#done .sheet'));g.locator('#dc').click();g.locator('#abre').click();g.locator('#kg-tp').fill('43:30');g.locator('[data-ef="1"]').click();g.locator('#salva').click();g.locator('#dc').click();print('dica:',T('.box:has(#usa)'));g.screenshot(path='u2.png',full_page=True);g.locator('#usa').click();print('leve:','',g.locator('#usa').count(),'')
    g.locator('[data-tab=progresso]').click();g.wait_for_timeout(200);print('PROJ',T('#ps'),'|',T('#fz'));g.screenshot(path='u3.png',full_page=True)
    g.evaluate("location.hash='corrida-12-3'");g.wait_for_timeout(200);g.locator('#kg-tp').fill('59:20');print(T('#rit'));g.locator('#salva').click();print('META',T('#done .sheet'));g.locator('#dc').click()
    g.evaluate("location.hash='corrida-12-3'");g.wait_for_timeout(200);g.locator('#tira').click();g.wait_for_timeout(200);print('desmarcou:',g.evaluate("__db.ela.log.filter(l=>l.w===11).length"));g.evaluate("location.hash='corrida-99-3'");g.wait_for_timeout(200);print('rota invalida:',T('.hero .tag'));g.evaluate("location.hash='corrida-2-1'");g.wait_for_timeout(200);g.locator('#back').click();g.wait_for_timeout(300);g.locator('#who-ele').click();print('troca p/ ele:',T('h1'))
    for w in(320,360,720,1200):
        g=pg(w,700,mock=False);o=[]
        for h in('','progresso','dieta','corrida-1-1','corrida-9-3'): g.evaluate("location.hash=''");g.wait_for_timeout(120);g.locator('#who-ela').click();g.evaluate(f"location.hash='{h}'");g.wait_for_timeout(150);o.append(g.evaluate('document.documentElement.scrollWidth-innerWidth'))
        print(w,max(o))
    print('ERROS',er);sheet(['u1.png','u2.png','u3.png'],'s10.png',2200,.8)
finally: sv.kill()
