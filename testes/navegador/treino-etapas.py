# treino: etapas, pular, desfazer, retomar e finalizar
from playwright.sync_api import sync_playwright as P
from apoio.app import ARGS
from apoio.dados import seed
from apoio.fotos import sheet
import json,sys
with P() as p:
    b=p.chromium.launch(args=ARGS);er=[]
    def pg(w=390,h=664,l='',e=''):
        [c.close() for c in b.contexts]
        g=b.new_context(viewport={'width':w,'height':h},reduced_motion='reduce').new_page();g.set_default_timeout(6000);g.on('pageerror',lambda x:er.append(str(x)));g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript'));g.add_init_script("if(!sessionStorage.z){sessionStorage.z=1;"+seed(l,e)+"}");g.goto('http://localhost:8170/index.html');g.wait_for_timeout(900);return g
    import subprocess,time;sv=subprocess.Popen(['python3','-m','http.server','8170'],stdout=-3,stderr=-3);time.sleep(1)
    try:
        g=pg();T=lambda q:g.locator(q).first.inner_text().replace('\n',' ');W=lambda n=250:g.wait_for_timeout(n);S=lambda:json.loads(g.evaluate('localStorage.trainsmart1'));C=lambda q:g.locator(q).count();N=lambda:(g.locator('#nx').click(),W());V=lambda q:g.locator(q).is_visible()
        dk=lambda:T('#nx')+' ['+T('.tb')+']'
        print('INICIO botoes no banner:',C('.hero button'));g.screenshot(path='n1.png');g.locator('#start').click();W();print('PAGINA banner:',C('.hero button'),T('.ptop'),'|',T('#start'),'[',T('.prn'),']');g.screenshot(path='n2.png');g.locator('#start').click();W()
        print('CARDIO banner:',C('.hero button'),T('.ptop'),dk());g.wait_for_timeout(300);g.screenshot(path='n3.png');N();print('PERGUNTA',T('#callb'));W(400);g.screenshot(path='n10.png');g.locator('#c2k').fill('4');g.locator('#c2t').fill('700');g.locator('#jok').click();print(T('#callm'));g.locator('#c2t').fill('3000');g.locator('#jok').click();W();print('->',T('h1'),dk());W(300);g.screenshot(path='n4.png')
        for _ in range(4):N();print(dk(),T('#rst')[:90]);N()
        g.locator('#ant').click();W();print('voltar:',T('h1'),dk());N();print('segue da onde parou:',T('h1'));g.locator('#pula').click();W();print('pulou ->',T('h1'));g.locator('#ant').click();W();print(T('.opc'),dk());g.locator('#pula').click();W();print('desfez ->',dk());g.locator('#cx').click();W();print('concluir inteiro ->',T('h1'));N();print(T('h1'))
        g.locator('#menu').click();W(500);print('MENU',T('#callb'));g.screenshot(path='n7.png');g.locator('.mnu [data-s="4"]').click();W();g.locator('#cx').click();W();print('RESUMO',T('h1'),'banner',C('.hero button'),'[',T('.prn'),']',[x.split('\n')[1] for x in g.locator('.rsm').all_inner_texts()]);g.screenshot(path='n8.png')
        g.locator('#menu').click();W();g.locator('#mzer').click();W();print(T('#callb'));g.locator('#jok').click();W();print('ZEROU ->',g.evaluate('location.hash'),T('.ptop'),T('#start'),C('#zt'),'historico',len(S()['log']));g.locator('#back').click();W();print('inicio:',T('.tag'),g.evaluate('[location.hash,history.state&&history.state.n]'))
        g.locator('#start').click();W();g.locator('[data-c="0"]').click();W();print('na pagina:',T('.tb'));g.locator('#zt').click();g.locator('#jok').click();W();print('zerou',C('.row.ok'),T('.tb'))
        g.locator('#start').click();W();g.locator('#ant').click();W();print('voltar na 1a etapa ->',g.evaluate('location.hash'),'marcado?',T('.ptop'))
        g.locator('#start').click();W();g.locator('#menu').click();g.locator('#msai').click();W(700);print('sair ->',g.evaluate('location.hash'))
        # prancha
        g.evaluate("location.hash='treino-1'");W();g.locator('#menu').click();g.locator('.mnu [data-s="4"]').click();W();g.locator('#swp').click();W();g.locator('[data-x="pr"]').click();g.locator('#swu').click();W();print('PRANCHA',dk());N();print(dk(),T('#rslot'));N();print(dk());N();N();N();N();print(dk());N();print(T('h1'))
        # corrida
        g.evaluate("location.hash=''");W();g.locator('#who-ela').click();W();print('CORRIDA inicio banner',C('.hero button'));g.locator('[data-o="1"]').click();W();print('banner',C('.hero button'),T('.ptop'),T('#salva'),'[',T('.prn'),']');g.screenshot(path='n9.png');g.locator('#trc').click();W();g.locator('#swc').click();g.locator('#back').click();W();print(g.evaluate('location.hash'))
        for w,h in((320,560),(375,553),(375,667),(390,664),(430,770)):
            g=pg(w,h);o=[]
            for i in range(5):
                g.evaluate("location.hash='treino-1'");W();g.locator('#menu').click();g.locator(f'.mnu [data-s="{i}"]').click();W(350);g.evaluate('scrollTo(0,0)');o.append(g.evaluate("(()=>{const e=document.querySelector('.hero').getBoundingClientRect(),d=document.querySelector('.act').getBoundingClientRect();return[Math.round(d.top-e.bottom),Math.round(document.querySelector('.stage').offsetHeight),Math.max(document.documentElement.scrollWidth-innerWidth,...[...document.querySelectorAll('button')].filter(b=>b.offsetWidth).map(b=>b.scrollWidth-b.clientWidth)),Math.min(...[...document.querySelectorAll('.act button')].filter(b=>b.offsetWidth).map(b=>Math.min(b.offsetWidth,b.offsetHeight)))]})()"))
            print(w,h,o)
        print('ERROS',er);sheet([f'n{i}.png' for i in (3,10,4,7)],'s35.png',664,1)
    finally: sv.kill()
