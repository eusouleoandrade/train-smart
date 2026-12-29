# configuração guiada no celular: foco e teclado
from playwright.sync_api import sync_playwright as P
import subprocess,time
sv=subprocess.Popen(['python3','-m','http.server','8137'],stdout=-3,stderr=-3);time.sleep(1)
try:
  with P() as p:
    b=p.chromium.launch();er=[]
    g=b.new_context(viewport={'width':390,'height':844},reduced_motion='reduce',has_touch=True,is_mobile=True).new_page();g.set_default_timeout(8000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/three.min.js',lambda r:r.abort());g.goto('http://localhost:8137/index.html');g.wait_for_timeout(400);g.locator('#pre').click()
    A=lambda:g.evaluate("document.activeElement.tagName+'#'+document.activeElement.id")
    for w,vals in(('ele',['Alex','180','96','','33','84']),('ela',None)):
        if w=='ela': g.locator('#who-ela').click();g.locator('#pre').click();g.wait_for_timeout(300)
        for i in range(12):
            if g.locator('#wzf').count() or not g.locator('#wzn').count(): break
            k=g.locator('#kg-wz').count();h=g.locator('#callh').inner_text();print(w,h,'| foco:',A())
            if 'nome' in h:
                g.locator('#wzn').click();continue
            if k:
                g.locator('#wzn').click()
                if g.locator('#callm').inner_text(): print('   vazio -> foco',A())
                if g.locator('#callh').count() and g.locator('#callh').inner_text()==h:
                    g.locator('#kg-wz').tap();assert A()=='INPUT#kg-wz'
                    g.set_viewport_size({'width':390,'height':480});g.wait_for_timeout(150);bx=g.locator('#wzn').bounding_box();ib=g.locator('#kg-wz').bounding_box();print('   teclado aberto: campo',round(ib['y']),'botao ate',round(bx['y']+bx['height']),'de 480')
                    if i==2:g.screenshot(path='K1.png')
                    v=(vals[i] if vals else {'altura':'165','peso':'62','idade':'29','anos':'29','semana':'25'}.get(next((q for q in('semana','altura','peso','idade','anos') if q in h.lower()),''),'7:40'))
                    g.locator('#kg-wz').fill(v);g.set_viewport_size({'width':390,'height':844});g.locator('#wzn').click()
            else:
                if not g.locator('.wzc [aria-pressed=true]').count(): g.locator('.wzc button').last.click()
                g.locator('#wzn').click()
        if g.locator('#wzf').count(): g.locator('#wzf').click()
    print('ERROS',er)
finally: sv.kill()
