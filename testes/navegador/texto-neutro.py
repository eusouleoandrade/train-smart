# textos neutros, sem marca de gênero
from playwright.sync_api import sync_playwright as P
from apoio.app import ARGS
from apoio.dados import seed
from apoio.fotos import sheet
import re
with P() as p:
    b=p.chromium.launch(args=ARGS);er=[];bad=set();R=re.compile(r".{0,30}\b(?:ela|ele|dela|dele|nela|vocês|os dois|dos dois|esposa|casal)\b.{0,30}",re.I)
    for l,e,tag in(('{t:0,at:n-9*D},{t:1,at:n-2*D},{t:2,at:n-D}',"{p:'10',w:0,r:0,km:6,min:50,ef:0,at:n-3*D},{p:'10',w:0,r:3,km:12,at:n-D}",'cheio'),('','','vazio'),(None,None,'novo')):
        g=b.new_context(viewport={'width':390,'height':664},reduced_motion='reduce').new_page();g.set_default_timeout(8000);g.on('pageerror',lambda x:er.append(str(x)));g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript'))
        if l is not None:g.add_init_script(seed(l,e))
        g.goto('file://'+__import__('os').getcwd()+'/index.html');g.wait_for_timeout(900)
        def scan(w):
            g.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)");t=g.evaluate("document.body.innerText+' '+[...document.querySelectorAll('[aria-label],[placeholder]')].map(e=>(e.getAttribute('aria-label')||'')+' '+(e.placeholder||'')).join(' | ')")
            for m in R.findall(t.replace('\n',' ')): bad.add(w+': '+m)
        for q,L in(('ele',['','ver-2','treino-2','dieta','progresso','ajustes']),('ela',['','corrida-1-1','corrida-12-3','dieta','progresso','ajustes'])):
            g.evaluate("location.hash=''");g.wait_for_timeout(150);g.locator('#who-'+q).click()
            for a in L:
                g.evaluate(f"location.hash='{a}'");g.wait_for_timeout(200);scan(tag+' '+q+' '+a)
                if tag=='cheio' and a in('','ajustes','progresso','dieta'):g.evaluate("document.querySelectorAll('details').forEach(d=>d.open=false)");g.evaluate('scrollTo(0,0)');g.screenshot(path=f'k{q}{a}.png')
            g.locator('#zera').click();scan(tag+' zera');g.locator('#jx').click();g.locator('#wzr').click()
            for i in range(12):
                scan(tag+' wizard '+q)
                if g.locator('#wzf').count():g.locator('#wzf').click();break
                if g.locator('.wzc').count() and not g.locator('.wzc [aria-pressed=true]').count(): g.locator('.wzc button').last.click()
                if g.locator('#kg-wz:not(.nm)').count() and not g.input_value('#kg-wz'):g.locator('#kg-wz').fill('170' if 'altura' in g.locator('#callh').inner_text() else '35' if 'idade' in g.locator('#callh').inner_text() else '70')
                g.locator('#wzn').click()
    print('\n'.join(sorted(bad)) or 'nenhum texto sobrando')
    for w in(320,360,375,390,430):
        g=b.new_context(viewport={'width':w,'height':664}).new_page();g.goto('file://'+__import__('os').getcwd()+'/index.html');g.wait_for_timeout(300);print(w,g.evaluate("[document.documentElement.scrollWidth-innerWidth,document.querySelector('.wb').scrollWidth-document.querySelector('.wb').clientWidth,...[...document.querySelectorAll('.who button,.logo')].map(b=>b.scrollWidth-b.clientWidth)]"))
    print('ERROS',er);sheet(['kele.png','kela.png','keledieta.png','kelaprogresso.png','kelaajustes.png'],'s25.png',664,1)
