# Dieta: quanto beber de água
from playwright.sync_api import sync_playwright as P
from apoio.fotos import sheet
import subprocess,time
sv=subprocess.Popen(['python3','-m','http.server','8134'],stdout=-3,stderr=-3);time.sleep(1)
try:
  with P() as p:
    b=p.chromium.launch();er=[]
    def pg(seed,w=390):
        g=b.new_context(viewport={'width':w,'height':844},reduced_motion='reduce').new_page();g.set_default_timeout(8000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/three.min.js',lambda r:r.abort())
        if seed:g.add_init_script("if(!localStorage.trainsmart1)localStorage.trainsmart1=JSON.stringify({kg:{_peso:'96',_meta:'84',_alt:'180',_id:'33',_fq:5},ela:{kg:'62',alt:'165',id:'29',lv:'7:40',gd:'10',gt:{10:'1:00:00'},log:[]}})")
        g.goto('http://localhost:8134/index.html#dieta');g.wait_for_timeout(300);return g
    g=pg(1);A=lambda:g.locator('#agua')
    print(A().inner_text().replace('\n',' '));A().screenshot(path='C0.png');g.screenshot(path='C1.png',full_page=True);g.locator('#who-ela').click();print(A().inner_text().replace('\n',' '));g.screenshot(path='C2.png',full_page=True);g.locator('[data-tab=ajustes]').click();g.locator('#kg-ep').fill('62');g.locator('#kg-ep').press('Tab');g.locator('[data-tab=dieta]').click();print(A().inner_text()[:40].replace('\n',' '))
    g=pg(0);print(A().inner_text().replace('\n',' '));g.locator('#calln').count() and g.locator('#calln').click();g.locator('#agd').click()
    for v in('Ana','180','96',None,'33','84'):v and g.locator('#kg-wz').fill(v);g.locator('#wzn').click()
    g.locator('#wzn').click();g.locator('#wzn').click();g.locator('#wzf').click();print('depois do passo a passo:',A().inner_text()[:48].replace('\n',' '))
    print(pg(1,320).evaluate('document.documentElement.scrollWidth-innerWidth'));print('ERROS',er);sheet(['C1.png','C2.png'],'s15.png',1500,.9)
finally: sv.kill()
