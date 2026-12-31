# abdômen, repetições, sugestão de carga e correção do histórico
from playwright.sync_api import sync_playwright as P
from apoio.app import ARGS
from apoio.dados import seed
from apoio.fotos import sheet
import json
with P() as p:
    b=p.chromium.launch(args=ARGS);er=[]
    def pg(l,e,w=390,k=''):
        g=b.new_context(viewport={'width':w,'height':664},reduced_motion='reduce').new_page();g.set_default_timeout(8000);g.on('pageerror',lambda x:er.append(str(x)));g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript'))
        if l is not None:g.add_init_script("if(!sessionStorage.z){sessionStorage.z=1;"+seed(l,e)+"}")
        g.goto('file://'+__import__('os').getcwd()+'/index.html');g.wait_for_timeout(900);return g
    g=pg('{t:1,at:n-9*D,d:60},{t:2,at:n-3*D,d:50}',"{p:'10',w:0,r:0,km:6,min:46,at:n-4*D}")
    T=lambda q:g.locator(q).first.inner_text().replace('\n',' ');W=lambda:g.wait_for_timeout(250);C=lambda q:g.locator(q).count();S=lambda:json.loads(g.evaluate('localStorage.trainsmart1'))
    print('--- ABDOMEN');g.locator('[data-t="0"]').click();W();pass
    print('--- REPETICOES');g.locator('[data-e="1"]').click();W();print(C('.sg'),T('.rps'))
    g.locator('#kg-su').fill('10');g.locator('#kg-su').press('Tab')
    for i in range(4):
        (g.locator('#nx').inner_text().startswith(('Começar','Pular')) and g.locator('#nx').click(),g.locator('#nx').click());g.wait_for_timeout(120)
        if i==0:print(T('#rst'));g.evaluate('scrollTo(0,0)');g.wait_for_timeout(400);g.screenshot(path='e1.png')
        if i==3:g.screenshot(path='e2.png')
        g.locator('[data-rp="12"]').click();g.wait_for_timeout(120)
        if i==0:print('conta o descanso:',g.locator('#clock').is_visible(),g.locator('#rst').is_visible())
    print(T('.rps'),'barra some no fim:',g.locator('#rest').is_visible());g.reload();g.wait_for_timeout(700);print('recarrega mantem',T('.rps'))
    g.locator('#nx').click();W()
    for i in range(4):(g.locator('#nx').inner_text().startswith(('Começar','Pular')) and g.locator('#nx').click(),g.locator('#nx').click());g.locator(f'[data-rp="{[9,7,6,6][i]}"]').click()
    g.locator('#nx').click();W();g.locator('#nx').click();W();print('5a etapa:',T('h1'),T('#nx'),'campo de peso',C('#app input'));g.evaluate('scrollTo(0,0)');g.wait_for_timeout(300);g.screenshot(path='e3.png');g.locator('#swp').click();g.wait_for_timeout(400);print(T('#swt'));g.locator('[data-x="db"]').click();g.locator('#swu').click();W();print(T('h1'))
    g.locator('#cx').click();W();g.wait_for_timeout(250);[x.click() or g.wait_for_timeout(120) for x in [g.locator('.rsm.fal [data-fz]').first for _ in range(g.locator('.rsm.fal').count())]];g.locator('#fin').click();g.wait_for_timeout(300);print('FIM',T('#dp'));g.locator('#dc').click();print(S()['log'][-1])
    print('--- SUGESTAO');g.evaluate("location.hash='treino-1'");W();(g.locator('#menu').click(),g.locator('.mnu [data-s=\"1\"]').click());W();print(T('.sg'));g.locator('.sg').scroll_into_view_if_needed();g.screenshot(path='e4.png');g.locator('#usaP').click();print('->',g.input_value('#kg-su'),T('.sg'));(g.locator('#menu').click(),g.locator('.mnu [data-s=\"2\"]').click());W();print('sem peso anotado:',T('.sg'))
    print('--- CORRIGIR');g.evaluate("location.hash=''");W();print(len(S()['log']),T('#hist'));g.locator('#hist [data-h^="t"]').nth(1).click();W();print(T('#callb'));g.screenshot(path='e5.png');g.locator('#h-m').fill('700');g.locator('#jok').click();print(T('#callm'));g.locator('#h-m').fill('45');g.locator('[data-ht="4"]').click();g.locator('#h-d').fill('2026-11-20');g.locator('#jok').click();W();print(T('#hist'))
    g.locator('#hist [data-h^="t"]').nth(2).click();g.locator('#h-x').click();print(T('#h-x'),len(S()['log']));g.locator('#h-x').click();W();print('apagou',len(S()['log']),T('.rows'))
    g.locator('#hist [data-h^="t"]').first.click();g.locator('#h-d').evaluate("e=>{e.removeAttribute('max');e.value='2030-01-01'}");g.locator('#jok').click();print(T('#callm'));g.locator('#jx').click()
    g.locator('#who-ela').click();W();g.locator('#hist [data-h^="r"]').first.click();g.locator('#h-t').fill('4830');g.locator('#h-k').fill('6,2');g.screenshot(path='e6.png');g.locator('#jok').click();W();print(T('#hist'));g.locator('.mk[data-ds]').click();g.locator('#hist [data-h^="d"]').first.click();g.locator('#h-x').click();g.locator('#h-x').click();W();print(T('#hist li'))
    g=pg(None,None);g.locator('#pre').click()
    for v in('Bia','170','80'):g.locator('#kg-wz').fill(v);g.locator('#wzn').click()
    print(T('#callh'));g.locator('[data-v="f"]').click();g.locator('#wzn').click()
    for v in('30','70'):g.locator('#kg-wz').fill(v);g.locator('#wzn').click()
    g.locator('#wzn').click();g.locator('#wzn').click();g.locator('#wzf').click();W();g.locator('#who-ela').click();W();g.locator('#pre').click();print('1a pergunta:',T('#callh'));g.locator('#wzn').click();print(T('#callm'));g.screenshot(path='e8.png');q=[]
    for i in range(8):
        g.locator('#wzn').click()
        if C('#wzf'):break
        q.append(T('#callh'));
        if C('#kg-wz') and not g.input_value('#kg-wz'):g.locator('#kg-wz').fill('30')
    print('so pergunta:',q);g.locator('#wzf').click();W();print(T('.tag'),{k:S()['ela'].get(k) for k in('nome','kg','alt','id','sx')})
    for w in(320,390):
        g=pg("{t:1,at:n-3*D,d:60}","",w);g.evaluate("location.hash='treino-1'");W();(g.locator('#menu').click(),g.locator('.mnu [data-s=\"1\"]').click());W();g.locator('#nx').click();W();print(w,g.evaluate("[document.documentElement.scrollWidth-innerWidth,...[...document.querySelectorAll('#rest button,.rps button')].map(b=>b.scrollWidth-b.clientWidth)].reduce((a,b)=>Math.max(a,b))"));g.evaluate("location.hash='ajustes'");W();print(' ajustes',g.evaluate("Math.max(document.documentElement.scrollWidth-innerWidth,...[...document.querySelectorAll('.seg button')].map(b=>b.scrollWidth-b.clientWidth))"))
    print('ERROS',er);sheet([f'e{i}.png' for i in(1,2,3,4,5,6,8)],'s28.png',664,1)
