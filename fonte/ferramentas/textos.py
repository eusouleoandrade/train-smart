# lista todos os textos que aparecem nas telas, para revisar
import os;os.chdir(os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright as P
ARGS=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
import subprocess,time,re
sv=subprocess.Popen(['python3','-m','http.server','8178','-d','..'],stdout=-3,stderr=-3);time.sleep(1)
S=re.search(r'S="""(.*?)"""',open('fotos.py').read(),re.S).group(1)
with P() as p:
    b=p.chromium.launch(args=ARGS);vis=set();er=[]
    def novo(seed):
        g=b.new_context(locale='pt-BR',viewport={'width':390,'height':760},reduced_motion='reduce').new_page();g.on('pageerror',lambda e:er.append(str(e)));g.route('**/three.min.js',lambda r:r.fulfill(path='../../assets/js/three.min.js',content_type='text/javascript'));g.add_init_script(seed);g.goto('http://localhost:8178/index.html');g.wait_for_timeout(700);return g
    def le(g,n,q='body'):
        g.wait_for_timeout(150);print('\n#####',n)
        for l in g.locator(q).first.evaluate("e=>{const o=[];const w=document.createTreeWalker(e,NodeFilter.SHOW_ELEMENT);let n;while(n=w.nextNode()){if(/^(SCRIPT|STYLE)$/.test(n.tagName))continue;if([...n.childNodes].some(c=>c.nodeType===3&&c.textContent.trim())&&!n.closest('svg')){if([...n.parentElement.childNodes].some(c=>c.nodeType===3&&c.textContent.trim())&&n.parentElement!==e)continue;o.push(n.textContent.trim())}const a=n.getAttribute('aria-label');if(a)o.push('['+a+']')}return o}"):
            l=re.sub(r'\s+',' ',l)
            if l and l not in vis and len(l)>3:vis.add(l);print(l)
    g=novo(S);le(g,'inicio treino')
    for t in range(1,6):
        g.evaluate(f"location.hash='ver-{t}'");le(g,f'ver {t}');g.evaluate(f"location.hash='treino-{t}'")
        for i in range(5):
            g.wait_for_timeout(200);g.locator('#menu').click()
            if t==1 and i==0:le(g,'menu','#callb')
            g.locator(f'.mnu [data-s="{i}"]').click();g.wait_for_timeout(150);le(g,f'treino {t} etapa {i}')
            if g.locator('#swp').count():
                g.locator('#swp').click();g.wait_for_timeout(150);q='#swap' if g.locator('#swap').is_visible() else '#call'
                for a in range(g.locator('#swt button').count() if q=='#swap' else 0):g.locator('#swt button').nth(a).click();le(g,'troca',q)
                le(g,'troca',q);g.keyboard.press('Escape');g.wait_for_timeout(150)
        g.locator('#avan').click();g.wait_for_timeout(200);le(g,'resumo')
    for h in('dieta','progresso','ajustes','sobre'):g.evaluate(f"location.hash='{h}'");le(g,h+' treino')
    g.evaluate("location.hash=''");g.wait_for_timeout(200);g.locator('#who-ela').click();le(g,'inicio corrida')
    for w in range(1,13):
        for r in range(1,5):g.evaluate(f"location.hash='corrida-{w}-{r}'");le(g,f'corrida {w}-{r}')
    for h in('dieta','progresso','ajustes'):g.evaluate(f"location.hash='{h}'");le(g,h+' corrida')
    for ew in('ele','ela'):
        g=novo('');g.locator('#who-'+ew).click();le(g,'vazio '+ew)
        for h in('dieta','progresso','ajustes'):g.evaluate(f"location.hash='{h}'");le(g,'vazio '+h)
        g.evaluate("location.hash=''");g.wait_for_timeout(200);g.locator('#pre').click()
        for i in range(12):
            le(g,'passo','#callb')
            if not g.locator('#wzn').count():break
            if g.locator('#callb [data-v]').count():g.locator('#callb [data-v]').first.click()
            elif g.locator('#kg-wz').count():
                t=g.locator('#callh').inner_text();g.locator('#wzn').click();le(g,'erro','#callm') if 'nome' not in t.lower() else None
                if g.locator('#kg-wz').count() and g.locator('#callh').inner_text()==t:g.locator('#kg-wz').fill({'altura':'170','pesa':'80','idade':'35','peso':'75'}.get(next((k for k in('altura','pesa','idade','peso') if k in t.lower()),''),'7:30' if 'ritmo' in t.lower() else '20' if 'km' in t.lower() else '60:00'))
                else:continue
            g.locator('#wzn').click()
    print('ERROS',er)
sv.kill()
