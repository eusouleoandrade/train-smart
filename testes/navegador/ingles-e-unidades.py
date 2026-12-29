# inglês e unidades: primeira abertura por aparelho, passo a passo em lb e milhas, troca sem recarregar, e os dados sempre em kg, km e português
from playwright.sync_api import sync_playwright as P
from apoio.app import ARGS
import subprocess,time,json,re
sv=subprocess.Popen(['python3','-m','http.server','8198'],stdout=-3,stderr=-3);time.sleep(1);U='http://localhost:8198/index.html'
D=864e5;n=int(time.time()*1000)
SE={'trainsmart1pl':'true','trainsmart1':json.dumps({'bk':{'at':n},'kg':{'_nome':'Alex','_peso':'88','_meta':'80','_alt':'178','_id':'35','_fq':4,'su':'12','_w':[{'at':n-7*D,'kg':90},{'at':n-D,'kg':88}]},'log':[{'t':0,'at':n-3*D,'d':58},{'t':1,'at':n-D,'d':61,'c':{'q':'lev','km':4.2,'min':31}}],'ela':{'vs':'25','lv':'7:20','gd':'10','kg':'60','alt':'165','id':'30','log':[]}})}
try:
  with P() as p:
    b=p.chromium.launch(args=ARGS);er=[];ok=lambda n,c,x='':print('ok ' if c else 'FALHOU',n,'' if c else x)
    def pg(lo,s=None):
        g=b.new_context(viewport={'width':390,'height':700},reduced_motion='reduce',locale=lo).new_page();g.set_default_timeout(6000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript'))
        if s:g.add_init_script("if(!localStorage.trainsmart1pl){const s="+json.dumps(s)+";for(const k in s)localStorage[k]=s[k]}")
        g.goto(U);g.wait_for_timeout(500);return g
    S=lambda:g.evaluate("JSON.parse(localStorage.trainsmart1||'{}')");ID=lambda:g.evaluate("['lg','up','ud'].map(k=>JSON.parse(localStorage['trainsmart1'+k]||'null')).join()+' '+document.documentElement.lang")
    T=lambda q='#app':re.sub(r'\s+',' ',g.locator(q).first.inner_text());W=lambda m=200:g.wait_for_timeout(m);H=lambda h:(g.evaluate(f"location.hash='{h}'"),W())
    for lo,s,q in(('en-US',None,'en,lb,mi en'),('en-GB',None,'en,kg,km en'),('es-ES',None,'en,kg,km en'),('pt-PT',None,'pt,kg,km pt-BR'),('en-US',SE,'pt,kg,km pt-BR')):
        g=pg(lo,s);ok(f'primeira abertura {lo}{" com histórico" if s else ""}',ID()==q,ID())
    # troca nos Ajustes, sem recarregar, e nada muda no que está guardado
    a=S();H('ajustes');g.evaluate("window.mesma=1");g.locator('[data-lg=en]').click();W();ok('inglês na hora','Language and units' in T() and T('#tabs').startswith('Home'),T('#tabs'))
    g.locator('[data-up=lb]').click();g.locator('[data-ud=mi]').click();W();ok('mesma página',g.evaluate("window.mesma")==1);ok('peso em lb',g.locator('#kg-p').input_value()=='194',g.locator('#kg-p').input_value());ok('altura em pés',g.locator('#kg-a').input_value().startswith("5'10"),g.locator('#kg-a').input_value())
    z=S();ok('escolha vai no cadastro',[z['kg'].pop('_'+k,None) for k in('lg','up','ud')]==['en','lb','mi']);ok('dados iguais depois da troca',z['log']==a['log'] and all(z['ela'].get(k)==a['ela'][k] for k in('vs','lv','gd','log')) and all(z['kg'].get(k)==v for k,v in a['kg'].items()),z);H('');ok('histórico em milhas','2.6 mi' in T() and 'Shoulders and Biceps' in T(),T())
    # digitar em lb e pés guarda kg e cm
    H('ajustes');g.locator('#kg-p').fill('200');g.locator('#kg-p').press('Tab');g.locator('#kg-a').fill("6'0");g.locator('#kg-a').press('Tab');W();k=S()['kg'];num=lambda v:float(str(v).replace(',','.'));ok('200 lb vira kg',abs(num(k['_peso'])-90.7)<.1,k['_peso']);ok("6'0 vira cm",abs(num(k['_alt'])-183)<.6,k['_alt'])
    # carga do exercício e registro de corrida
    H('treino-3');g.locator('#menu').click();g.locator('.mnu [data-s="1"]').click();W();g.locator('[data-aba=peso]').click();g.locator('[id^="kg-"]:visible').first.fill('25');g.locator('[id^="kg-"]:visible').first.press('Tab');W();v=[x for i,x in S()['kg'].items() if i not in a['kg'] and i not in('_sx','_lg','_up','_ud')];ok('25 lb vira kg',len(v)==1 and abs(num(v[0])-11.34)<.05,v)
    H('');g.locator('#who-ela').click();W();H('corrida-1-1');g.locator('#salva').click();W()
    g.locator('#kg-km').fill('4');g.locator('#kg-tp').fill('4000');g.locator('#kg-tp').press('Tab');W();t=T();ok('ritmo por milha','10:00 per mi' in t,t[:500]);g.locator('#salva').click();W(400);l=S()['ela']['log'][0];ok('4 mi vira km',abs(l['km']-6.437)<.02,l);ok('nome da corrida guardado em português',not re.search(r'\b(run|mi|easy|Intervals)\b',json.dumps(l,ensure_ascii=False)),l)
    c=S();g.locator('#done button').last.click();W();H('ajustes');g.locator('[data-lg=pt]').click();g.locator('[data-up=kg]').click();g.locator('[data-ud=km]').click();W();z=S();ok('volta ao português',T('#tabs').startswith('Início') and [z['kg'][k] for k in('_lg','_up','_ud')]==['pt','kg','km'] and all(z[k]==c[k] for k in('log','ela','hc')));H('progresso');ok('ritmo por km',('6,4 km' in T()) and '6:13' in T(),T()[-900:])
    g.reload();W(500);ok('escolha fica guardada',ID()=='pt,kg,km pt-BR',ID())
    # quem trocou na 1.6.0, quando a escolha ficava só no aparelho: a escolha entra no cadastro. O padrão do aparelho, não
    g=pg('pt-BR',{**SE,'trainsmart1lg':'"en"','trainsmart1up':'"kg"','trainsmart1ud':'"km"'});k=S()['kg'];ok('escolha antiga entra no cadastro',k.get('_lg')=='en' and '_up' not in k and '_ud' not in k,k)
    g=pg('en-US',SE);ok('padrão não vira escolha',not {'_lg','_up','_ud'}&set(S()['kg']))
    # passo a passo em um aparelho novo dos Estados Unidos
    g=pg('en-US')
    g.locator('#pre').click();R=['Alex',"5'9",'176','m','35','165','4','3'];q=[]
    for r in R:
        W(100);q.append(T('#callh'));(g.locator('#kg-wz').fill(r) if g.locator('#kg-wz').count() else g.locator(f'#callb [data-v="{r}"]').click());g.locator('#wzn').click()
    W();t=T('#callb');ok('passo a passo em inglês',"you're all set" in t.lower() or 'all set' in t.lower(),t);k=S()['kg'];ok('passo a passo guarda kg e cm',abs(num(k['_peso'])-79.8)<.1 and abs(num(k['_meta'])-74.8)<.1 and abs(num(k['_alt'])-175)<.6,k);print(q,t)
    print('ERROS',er)
finally:sv.kill()
