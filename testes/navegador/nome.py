# nome da pessoa nas telas, também com símbolos
from playwright.sync_api import sync_playwright as P
from apoio.app import ARGS
from apoio.dados import seed
from apoio.fotos import sheet
with P() as p:
    b=p.chromium.launch(args=ARGS);er=[]
    def pg(w=390):
        g=b.new_context(viewport={'width':w,'height':664},reduced_motion='reduce').new_page();g.set_default_timeout(8000);g.on('pageerror',lambda x:er.append(str(x)));g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript'));g.goto('file://'+__import__('os').getcwd()+'/index.html');g.wait_for_timeout(900);return g
    g=pg();T=lambda q:g.locator(q).first.inner_text().replace('\n',' ');W=lambda:g.wait_for_timeout(300)
    print('sem nome',T('.tag'));g.locator('#pre').click();W();g.screenshot(path='j1.png');print(T('#callh'),g.evaluate('document.activeElement.id'));g.locator('#kg-wz').fill("Alex");
    g.locator('#wzn').click()
    for v in('180','96',None,'33','84'):v and g.locator('#kg-wz').fill(v);g.locator('#wzn').click()
    g.locator('[data-v="4"]').click();g.locator('#wzn').click();g.locator('#wzn').click();print(T('#callh'));g.locator('#wzf').click();W();print(T('.tag'));g.screenshot(path='j2.png');g.locator('.mk[data-m1="0"]').click();print(T('#dt'));g.locator('#dc').click()
    g.locator('#who-ela').click();W();print('corrida nao herda:',T('.tag'));g.locator('[data-tab=ajustes]').click();W();g.locator('#kg-eno').fill("<img src=x onerror=window.p=1>D'Ávila");g.locator('#kg-eno').press('Tab');g.screenshot(path='j3.png');g.locator('#kg-eno').scroll_into_view_if_needed();g.screenshot(path='j4.png');g.locator('[data-tab=""]').click();W();print(T('.tag'),'injecao',g.evaluate('window.p'));g.locator('#kg-eno').count()
    g.locator('[data-tab=ajustes]').click();g.locator('#kg-eno').fill("Maria Fernanda");g.locator('#kg-eno').press('Tab');g.locator('[data-tab=""]').click();W();print(T('.tag'));g.screenshot(path='j5.png')
    for w in(320,390):
        g.set_viewport_size({'width':w,'height':600})
        for a in('','ajustes'): g.locator(f'[data-tab="{a}"]').click();W();print(w,a,g.evaluate('document.documentElement.scrollWidth-innerWidth'))
    g.locator('[data-tab=ajustes]').click();g.locator('#kg-eno').fill('');g.locator('#kg-eno').press('Tab');g.locator('[data-tab=""]').click();W();print('apagou',T('.tag'))
    print('ERROS',er);sheet([f'j{i}.png' for i in range(1,6)],'s26.png',664,1)
