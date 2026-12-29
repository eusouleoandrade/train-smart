# Dieta: todas as opções de jantar
from playwright.sync_api import sync_playwright as P
import subprocess,time
sv=subprocess.Popen(['python3','-m','http.server','8133'],stdout=-3,stderr=-3);time.sleep(1)
try:
  with P() as p:
    b=p.chromium.launch();g=b.new_context(viewport={'width':390,'height':844},reduced_motion='reduce').new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.route('**/three.min.js',lambda r:r.abort());g.goto('http://localhost:8133/index.html');g.wait_for_timeout(300);g.locator('[data-tab=dieta]').click()
    for w in('ele','ela'):
        g.locator('#who-'+w).click()
        if g.locator('#call').is_visible(): g.locator('#calln').click()
        for i in range(10): g.locator(f'[data-m="3-{i}"]').click();print(w,g.locator(f'[data-m="3-{i}"]').inner_text(),'|',g.locator('#mk3').inner_text(),g.locator('#m3 li:last-child').inner_text().replace('\n',' '))
        if w=='ele': g.locator('.meal').nth(3).screenshot(path='B1.png')
    g.set_viewport_size({'width':320,'height':600});print(g.evaluate('document.documentElement.scrollWidth-innerWidth'));print('ERROS',er)
finally: sv.kill()
