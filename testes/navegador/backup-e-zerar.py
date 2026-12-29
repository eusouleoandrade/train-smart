# backup, restauração e apagar tudo
from playwright.sync_api import sync_playwright as P
from apoio.app import ARGS
from apoio.fotos import sheet
import subprocess,time,json
from apoio.dados import seed
sv=subprocess.Popen(['python3','-m','http.server','8141'],stdout=-3,stderr=-3);time.sleep(1)
A="{t:0,at:n-9*D,d:60},{t:1,at:n-3*D}";L="{p:'10',w:0,r:0,km:6,min:46,ef:0,nt:'calor <b>',at:n-4*D}"
try:
  with P() as p:
    b=p.chromium.launch(args=ARGS);er=[]
    def pg(l,e,w=390,s=True,init=''):
        [c.close() for c in b.contexts];g=b.new_context(viewport={'width':w,'height':664},reduced_motion='reduce',accept_downloads=True).new_page();g.set_default_timeout(15000)
        if s:g.add_init_script("if(!sessionStorage.z){sessionStorage.z=1;"+seed(l,e)+"}")
        if init:g.add_init_script(init)
        g.on('pageerror',lambda x:er.append(str(x)));g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript'));g.goto('http://localhost:8141/index.html');g.wait_for_timeout(800);return g
    g=pg(A,L);T=lambda q:g.locator(q).first.inner_text().replace('\n',' ');C=lambda q:g.locator(q).count();St=lambda:json.loads(g.evaluate('localStorage.trainsmart1'))
    print('ordem',[x.split('\n')[0] if len(x.split('\n')[0])>1 else x.split('\n')[1] for x in g.locator('.row .op').all_inner_texts()])
    g.locator('#lpn').count() and g.locator('#lpn').click();print('LEMBRETE',T('#lembk'));g.locator('#bkn').click();print('amanha:',C('#lembk'));g.evaluate("(()=>{const s=JSON.parse(localStorage.trainsmart1);s.bk={};localStorage.trainsmart1=JSON.stringify(s)})()");g.reload();g.wait_for_timeout(600)
    # tiros
    g.locator('#who-ela').click();g.wait_for_timeout(200);print('tambem para ela:',C('#lembk'));g.locator('#abre').click();g.wait_for_timeout(200);print(T('h1'));g.locator('#trc').click();print('OPCOES',T('#swap'));g.wait_for_timeout(500);g.screenshot(path='r1.png');g.locator('[data-k="d"]').click();g.locator('#swu').click();g.wait_for_timeout(600);print('DIRETO',T('h1'),T('.stats'));g.screenshot(path='r2.png',full_page=True)
    g.locator('#kg-tp').fill('4500');print(T('#rit'));g.locator('#salva').click();g.wait_for_timeout(200);g.locator('#dc').click();print('hist',T('#hist li'))
    bad=g.evaluate("location.hash")
    g.locator('[data-w="1"]').click();g.locator('[data-o="1"]').click();g.wait_for_timeout(200);print('bloco 2',T('h1'));g.locator('#trc').click();g.locator('[data-k="p"]').click();g.locator('#swu').click();g.wait_for_timeout(200);print(T('h1'),T('.stats'));g.locator('#trc').click();g.locator('[data-k=""]').click();g.locator('#swu').click();g.wait_for_timeout(200);print('volta',T('h1'));g.locator('#back').click()
    # todas as combinacoes
    print('faixas',g.evaluate("""()=>1"""))
    # backup
    g.locator('[data-tab=ajustes]').click();g.wait_for_timeout(200);print(T('#bku'))
    with g.expect_download() as d: g.locator('#bks').click()
    d.value.save_as('bk.json');print('ARQUIVO',d.value.suggested_filename,T('#bku'));g.wait_for_timeout(100);g.screenshot(path='r3.png',full_page=True);a0=St()
    g.locator('#zera').click();print('PERGUNTA',T('#callb'));g.wait_for_timeout(500);g.screenshot(path='r4.png');g.locator('#jx').click();assert St()['log'];g.locator('#zera').click();g.locator('#jok').click();g.wait_for_timeout(700);z=St();print('ZERADO',z['log'],z['ela'],z['kg'],'| wizard:',g.locator('#call').is_visible())
    if C('#calln'):g.locator('#calln').click()
    g.reload();g.wait_for_timeout(600);print('segue zerado',St()['log'])
    if C('#calln'):g.locator('#calln').click()
    g.locator('[data-tab=ajustes]').click();g.wait_for_timeout(200)
    open('ruim.json','w').write('{"a":1}');g.locator('#bkr').set_input_files('ruim.json');g.wait_for_timeout(200);print(T('#bke'))
    g.locator('#bkr').set_input_files('bk.json');g.wait_for_timeout(300);print('RESTAURAR',T('#callb'));g.locator('#jok').click();g.wait_for_timeout(400);a1=St();a0.pop('bk');a1.pop('bk');print('igual ao original:',a0==a1,'lembrete',C('#lembk'))
    j=json.load(open('bk.json'));j['S']['kg']['su']='<img src=x onerror=window.pwn=1>';j['S']['ela']['lv']='<i>';json.dump(j,open('mal.json','w'));g.locator('[data-tab=ajustes]').click();g.locator('#bkr').set_input_files('mal.json');g.wait_for_timeout(200);g.locator('#jok').click();g.wait_for_timeout(200);g.evaluate("location.hash='ver-1'");g.wait_for_timeout(300);print('injecao:',g.evaluate('window.pwn'))
    # dentro do Claude, com downloads e com recusa
    M="window.__s=[];window.claude={use:n=>Promise.resolve(n==='downloads'?{save:o=>window.rec?Promise.reject(1):(window.__s.push(o.filename),Promise.resolve())}:null)};"
    g=pg(A,L,init=M);g.locator('#lpn').click();g.evaluate('window.rec=1');g.locator('#bks').click();g.wait_for_timeout(200);print('recusou:',T('#bke'));g.evaluate('window.rec=0');g.locator('#bks').click();g.wait_for_timeout(200);print('claude:',g.evaluate('__s'),C('#lembk'))
    for n,l in(('6 dias',"{t:0,at:n-6*D}"),('7 dias',"{t:0,at:n-7*D}"),('vazio','')): g=pg(l,'');print(n,C('#lembk'))
    for w in(320,390):
        g=pg(A,L,w)
        if w==390:
            g.locator('#who-ela').click();g.locator('[data-tab=progresso]').click();g.wait_for_timeout(200);print('ETAPAS',T('#et'));g.locator('#et').screenshot(path='r5.png')
        for h in('ajustes','corrida-1-1'):
            g.evaluate(f"location.hash='{h}'");g.wait_for_timeout(200);x=g.evaluate("Math.max(document.documentElement.scrollWidth-innerWidth,...[...document.querySelectorAll('button')].filter(b=>b.offsetWidth).map(b=>b.scrollWidth-b.clientWidth))")
            if h!='ajustes': g.locator('#trc').click()
            else: g.locator('#zera').click()
            cx,fe=('#swap','#swc') if h!='ajustes' else('#callb','#jx');print(w,h,x,g.evaluate("c=>Math.max(...[...document.querySelectorAll(c+' button')].map(b=>b.scrollWidth-b.clientWidth))",cx));g.locator(fe).click()
    print('ERROS',er);sheet(['r1.png','r2.png','r3.png','r4.png','r5.png'],'s20.png',1700,.8)
finally: sv.kill()
