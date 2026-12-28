# configuração guiada: passo a passo do Treino e da Corrida
from playwright.sync_api import sync_playwright as P
from apoio.app import ARGS
from apoio.dados import MOCK,ANTIGO_COMPLETO
from apoio.fotos import sheet
import subprocess,time
sv=subprocess.Popen(['python3','-m','http.server','8132'],stdout=-3,stderr=-3);time.sleep(1);U='http://localhost:8132/index.html'
try:
  with P() as p:
    b=p.chromium.launch(args=ARGS);er=[]
    def pg(w=390,h=844,g3=False,init=None,rm='reduce'):
        g=b.new_context(viewport={'width':w,'height':h},reduced_motion=rm).new_page();g.set_default_timeout(8000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript') if g3 else r.abort())
        if init:g.add_init_script(init)
        g.goto(U);g.wait_for_timeout(1300 if g3 else 350);g.locator('#pre').count() and g.locator('#pre').click();return g
    g=pg(g3=True);T=lambda q:g.locator(q).first.inner_text().replace('\n',' ');vis=lambda:g.locator('#call').is_visible()
    print('abre sozinho:',vis(),T('#callb'));g.screenshot(path='A1.png')
    def resp(L):
        for a in L:
            if a is None: pass
            elif a.startswith('#'): g.locator(f'[data-v="{a[1:]}"]').click()
            else: g.locator('#kg-wz').fill(a)
            print('   ',T('.wzt span'),'|',T('#callh'),'|',a);g.locator('#wzn').click();m=g.locator('#callm').inner_text() if g.locator('#callm').count() else ''
            if m: print('      aviso:',m)
    resp([None,'','1,80','180','96',None,'33','40','84','#5']);g.locator('#wzv').click();print('voltar mantem:',T('#callh'),T('.wzc [aria-pressed=true]'));g.locator('#wzn').click();g.screenshot(path='A2.png');resp(['#3']);print('FIM',T('#callb'));g.screenshot(path='A3.png');g.locator('#wzf').click();print(vis(),T('.hero h1'),g.locator('.cta').count(),g.evaluate("JSON.stringify(JSON.parse(localStorage.trainsmart1).kg)"))
    (g.locator('#who-ela').click(),g.locator('#pre').count() and g.locator('#pre').click());print('ela abre sozinho:',vis());resp(['#10','7:40','20','1:00:00','25']);g.screenshot(path='A4.png') ;resp(['#4']);print('FIM',T('#callb'));g.locator('#wzf').click();print(g.evaluate("JSON.stringify(JSON.parse(localStorage.trainsmart1).ela)"));g.reload();g.wait_for_timeout(400);print('recarregou, abre?',vis());g.locator('#abre').click();print('direto:',T('h1'));g.locator('#back').click()
    g.locator('[data-tab=ajustes]').click();print('ajustes:',g.input_value('#kg-t10'),g.input_value('#kg-gt'),g.input_value('#kg-ep'));g.locator('#kg-t10').fill('7:30');g.locator('#kg-t10').press('Tab');g.locator('#wzr').click();g.locator('#wzn').click();g.locator('#wzn').click();print('refazer traz:',T('#callh'),g.input_value('#kg-wz'));g.keyboard.press('Escape');print(vis())
    # depois / falta parcial
    g=pg(init=ANTIGO_COMPLETO+MOCK);print('conta: ele',vis(),end=' ');(g.locator('#who-ela').click(),g.locator('#pre').count() and g.locator('#pre').click());print('ela',vis(),T('#callb') if vis() else '')
    for w,h in((320,568),(360,740),(720,900),(1200,800)):
        g=pg(w,h);o=[]
        for q in('ele','ela'):
            if q=='ela':(g.locator('#who-ela').click(),g.locator('#pre').count() and g.locator('#pre').click())
            for k in range(11):
                o.append(g.evaluate("document.querySelector('#call').scrollWidth-document.querySelector('#call').clientWidth"))
                if g.locator('#wzf').count():break
                if g.locator('.wzc').count() and not g.locator('.wzc [aria-pressed=true]').count(): g.locator('.wzc button').last.click()
                if g.locator('#kg-wz:not(.nm)').count() and not g.input_value('#kg-wz'): g.locator('#kg-wz').fill({'altura':'170'}.get('x','170') if 'altura' in T('#callh') else '35' if 'idade' in T('#callh') else '70')
                g.locator('#wzn').click()
            g.locator('#wzf').click()
        print(w,max(o))
    g=pg(320,568);g.screenshot(path='A5.png');g=pg(g3=True,rm='no-preference');g.locator('#calln').click();g.add_init_script('0');(g.locator('#start').click(),g.wait_for_timeout(250),'#ver-' in g.url and g.locator('#start').click(),g.locator('#wzs').click());g.wait_for_timeout(1500)
    print('ERROS',er);sheet(['A1.png','A2.png','A3.png','A4.png','A5.png'],'s14.png',680,.8)
finally: sv.kill()
