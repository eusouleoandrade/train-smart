# cardio com distância e tempo, e volume inicial da corrida
from playwright.sync_api import sync_playwright as P
from apoio.app import ARGS
from apoio.fotos import sheet
import subprocess,time,json
sv=subprocess.Popen(['python3','-m','http.server','8160','-d','.'],stdout=-3,stderr=-3);time.sleep(1)
def seed(um='',vs="vs:'29',",log='',ela=''): return "if(!sessionStorage.z){sessionStorage.z=1;const D=864e5,n=Date.now();localStorage.trainsmart1=JSON.stringify({%sbk:{at:n},kg:{_peso:'96',_meta:'84',_alt:'180',_id:'33',_fq:5},log:[%s],ds:{ele:[n-5*D],ela:[n-4*D],no:{}},ela:{kg:'62',alt:'165',id:'29',lv:'7:40',gd:'10',%sgt:{10:'1:00:00'},log:[%s]}})}"%(um,log,vs,ela)
A="{t:0,at:n-8*D,d:60},{t:1,at:n-6*D,d:55,c:{q:'lev',km:4.1,min:31},k:560},{t:2,at:n-2*D,d:54}"
R=",".join("{p:'10',w:%d,r:0,km:6,min:%s,ef:0,at:n-%d*D}"%(i,m,40-i*6) for i,m in enumerate((47,46.6,46.2,45.1,44.8,44)))+",{p:'10',w:0,r:3,km:12,min:95,at:n-2*D}"
try:
  with P() as p:
    b=p.chromium.launch(args=ARGS);er=[]
    def pg(sd,w=390,mode=None):
        [c.close() for c in b.contexts]
        g=b.new_context(viewport={'width':w,'height':664},reduced_motion='reduce').new_page();g.set_default_timeout(9000);g.on('pageerror',lambda x:er.append(str(x)));g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript'));g.add_init_script(sd)
        if mode:g.add_init_script("localStorage.trainsmart1th='\"dark\"'")
        g.goto('http://localhost:8160/index.html');g.wait_for_timeout(900);return g
    g=pg(seed(log=A));T=lambda q:g.locator(q).first.inner_text().replace('\n',' ');W=lambda:g.wait_for_timeout(250);C=lambda q:g.locator(q).count();S=lambda:json.loads(g.evaluate('localStorage.trainsmart1'))
    print('--- CARDIO');print(T('.hero .stats'));g.evaluate("location.hash='ver-2'");W();print('B corre por padrao:',T('[data-e="0"]'));g.locator('#start').click();W();print(T('h1'),T('.tit p'),'|',T('#cdr'))
    g.locator('#kg-cdk').fill('4,5');print(T('#cdr'));g.locator('#kg-cdt').fill('3230');print(T('#cdr'));g.locator('#kg-cdt').press('Tab');print(T('.tit p'));g.locator('#kg-cdk').scroll_into_view_if_needed();g.screenshot(path='g1.png')
    g.locator('#kg-cdt').fill('500');g.locator('#nx').click();print('invalido fica:',T('h1'),'|',T('#cdr'));g.locator('#kg-cdt').fill('3230');g.locator('#swp').click();print(T('#swap'));g.locator('[data-k="cam"]').click();g.locator('#swu').click();W();print('caminhada guarda valores:',T('h1'),g.input_value('#kg-cdk'),T('#cdr'));g.locator('#kg-cdk').fill('3');g.locator('#nx').click();W();g.reload();g.wait_for_timeout(600)
    for i in range(3):(g.locator('#cx') if g.locator('#cx').count() else g.locator('#nx')).click();W()
    g.locator('#cx').click();W();g.locator('#fin').click();W();print('FIM',T('#done .sheet'));l=S()['log'][-1];print(l);g.locator('#dc').click();print(T('#hist li'))
    g.locator('#hist [data-h]').first.click();print(g.input_value('#h-ck'),g.input_value('#h-ct'));g.locator('#h-ck').fill('');g.locator('#h-ct').fill('');g.locator('#jok').click();W();print('sem dados volta ao padrao',S()['log'][-1]);g.locator('#hist [data-h]').first.click();g.locator('#h-ck').fill('5');g.locator('#h-ct').fill('4000');g.locator('#jok').click();W();print('recalcula',S()['log'][-1])
    print('--- QUADROS');g=pg(seed(log=A,ela=R));g.locator('[data-tab=progresso]').click();W();print(T('#sem'));g.locator('[data-sm="-1"]').click();print(T('#sem'),'| proxima ativa',g.locator('[data-sm="1"]').is_enabled());print(T('#mes')[-90:],C('.cal .c-t'),C('.cal .c-d'),'corrida nao aparece no treino:',C('.cal .c-r'));g.locator('.cal .c-t').first.click();print(T('#diaT'));g.locator('#sem').scroll_into_view_if_needed();g.evaluate("document.querySelector('#sem').scrollIntoView();scrollBy(0,-120)");g.wait_for_timeout(200);g.screenshot(path='g6.png');g.locator('[data-ms="-1"]').click();print(T('#mes')[:30],T('#diaT'))
    g.locator('#who-ela').click();W();print(T('#sem'));print(T('#rtm'));g.locator('[data-pt="3"]').click();print(T('#rtx'));g.locator('#rtg').scroll_into_view_if_needed();g.screenshot(path='g7.png')
    g=pg(seed(um='um:true,',log=A,ela=R));g.locator('[data-tab=progresso]').click();W();print('uma pessoa:',T('#sem'),T('#mes')[-110:],C('.cal .c-r'),C('.c-t.c-r'));g.evaluate("document.querySelector('#mes').scrollIntoView();scrollBy(0,-120)");g.wait_for_timeout(200);g.screenshot(path='g8.png')
    g=pg(seed(um='um:true,',log=A,ela=R),390,'dark');g.locator('[data-tab=progresso]').click();W();g.evaluate("document.querySelector('#mes').scrollIntoView();scrollBy(0,-120)");g.wait_for_timeout(200);g.screenshot(path='g9.png')
    print('--- KM POR SEMANA');g=pg(seed(vs=''));g.locator('#who-ela').click();W();print(T('.cta'));g.locator('#pre').click();print(T('#callh'));g.locator('#kg-wz').fill('12');g.locator('#wzn').click();print(T('.wz .log'));g.locator('#wzf').click();W()
    for vs in(None,'0','8','12','15','20','29','40'):
        for gd in('5','10','21'):
            g.evaluate("([v,d])=>{const s=JSON.parse(localStorage.trainsmart1);if(v===null)delete s.ela.vs;else s.ela.vs=v;s.ela.gd=d;s.ela.gt={};localStorage.trainsmart1=JSON.stringify(s)}",[vs,gd]);g.reload();g.wait_for_timeout(250);g.locator('[data-tab=""]').click();v=[]
            for i in range(12):g.locator(f'[data-w="{i}"]').click();v.append(T('.bl + h3').split(': ')[1].replace(' km',''))
            if gd=='10' and vs in('12','20'):
                g.locator('[data-w="0"]').click();print('    b1:',[x.split('\n')[0] for x in g.locator('.row .op[data-o]').all_inner_texts()]);g.locator('[data-w="5"]').click();print('    b6:',[x.split('\n')[0] for x in g.locator('.row .op[data-o]').all_inner_texts()])
            print(vs,gd+'km',v, '| aviso' if C('text=/A planilha pede|a longa chega/') else '')
    for w in(320,360,390):
        g=pg(seed(um='um:true,',log=A,ela=R),w)
        for a in('progresso','ver-1','treino-1','ajustes'):g.evaluate(f"location.hash='{a}'");W();print(w,a,g.evaluate("Math.max(document.documentElement.scrollWidth-innerWidth,...[...document.querySelectorAll('button,.stats div')].filter(b=>b.offsetWidth).map(b=>b.scrollWidth-b.clientWidth))"),end='; ')
        print()
    print('ERROS',er);sheet([f'g{i}.png' for i in (1,6,7,8,9)],'s30.png',664,1)
finally: sv.kill()
