# campos de tempo: os dois-pontos entram sozinhos
from playwright.sync_api import sync_playwright as P
from apoio.dados import SEMANA
import subprocess,time
S0=SEMANA.replace("ela:{","ela:{lv:'7:40',gd:'10',gt:{10:'1:00:00'},")
sv=subprocess.Popen(['python3','-m','http.server','8138'],stdout=-3,stderr=-3);time.sleep(1)
try:
  with P() as p:
    b=p.chromium.launch();er=[];g=b.new_context(viewport={'width':390,'height':844},reduced_motion='reduce').new_page();g.set_default_timeout(6000);g.add_init_script(S0);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/three.min.js',lambda r:r.abort())
    g.goto('http://localhost:8138/index.html#corrida-1-2');g.wait_for_timeout(400)
    def ty(q,s): g.locator(q).click();g.keyboard.press('Control+A');g.keyboard.type(s);return g.input_value(q)
    for s in('4630','13400','42','05500'): print(s,'->',ty('#kg-tp',s),'|',g.locator('#rit').inner_text()[:60])
    ty('#kg-tp','4130');g.keyboard.press('Backspace');print('apagar',g.input_value('#kg-tp'));g.keyboard.press('Home');g.keyboard.type('9');print('meio',g.input_value('#kg-tp'))
    ty('#kg-km','5,2');ty('#kg-tp','4200');g.locator('#salva').click();g.wait_for_timeout(300);print(g.locator('#dp').inner_text());g.locator('#dc').click()
    g.locator('[data-tab=ajustes]').click();print('meta',ty('#kg-gt','5530'),'ritmo',ty('#kg-t10','730'));g.keyboard.press('Tab');print(g.evaluate("JSON.stringify([JSON.parse(localStorage.trainsmart1).ela.gt,JSON.parse(localStorage.trainsmart1).ela.lv])"))
    ty('#kg-gt','10000');g.keyboard.press('Tab');print(g.input_value('#kg-gt'))
    for h in('ajustes','progresso'):
        for w in('ele','ela'):
            g.evaluate(f"location.hash='{h}'");g.locator('#who-'+w).click();g.wait_for_timeout(100);print(h,w,g.eval_on_selector_all('input:not([type])',"e=>e.map(x=>x.id+':'+x.inputMode).join(' ')"))
    print('ERROS',er)
finally: sv.kill()
