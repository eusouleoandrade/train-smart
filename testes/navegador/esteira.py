# corrida e cardio na esteira: troca, km/h, inclinação, calorias, histórico
from apoio.app import app
from apoio.dados import seed
from apoio.fotos import sheet
import json,re,time
with app(8181) as (b,pg,ok,er):
    T=lambda q:g.locator(q).first.inner_text().replace('\n',' ');W=lambda n=300:g.wait_for_timeout(n);C=lambda q:g.locator(q).count();S=lambda:json.loads(g.evaluate('localStorage.trainsmart1'));kc=lambda q:int(re.search(r'(\d+) kcal',T(q))[1])
    import re
    aba=lambda k:(g.locator(f'[data-aba={k}]').click(),W())
    vai=lambda e:(g.locator('#trc').click(),W(),g.locator(f'#swap [data-on="{e}"]').click(),g.locator('#swu').click(),W(400))
    vaiT=lambda e,k:(g.locator('#swp').click(),W(),g.locator(f'[data-on="{e}"]').click(),W(),g.locator(f'#swap [data-k={k}]').click(),g.locator('#swu').click(),W(400))
    g=pg();g.evaluate("location.hash='corrida-1-0'");W(500);r0=T('.hero');ok('comeca ao ar livre','min por km' in r0 and C('#est')==0 and C('#trc')==1 and C('#kg-ic')==0,r0);g.screenshot(path='a1.png')
    aba('reg');g.locator('#kg-km').fill('5');g.locator('#kg-tp').fill('40:00');g.locator('#kg-nc').fill('teste');g.locator('[data-ef="1"]').click();a=kc('#rit');g.locator('#trc').click();W();print(T('#swap'));g.screenshot(path='e1.png');g.locator('#swap [data-on="1"]').click();W();g.screenshot(path='e5.png');g.locator('#swu').click();W(400)
    ok('mantem o digitado',g.locator('#kg-km').input_value()=='5' and g.locator('#kg-tp').input_value()=='40:00' and g.locator('#kg-nc').input_value()=='teste' and g.locator('[data-ef="1"]').get_attribute('aria-pressed')=='true')
    p0=kc('#rit');g.locator('#kg-ic').fill('1');p1=kc('#rit');g.locator('#kg-ic').fill('5');p5=kc('#rit');ok('calorias da corrida',p0<a==p1<p5,(a,p0,p1,p5));ok('km/h no registro','7,5 km/h' in T('#rit'),T('#rit'))
    g.locator('#kg-ic').fill('30');ok('inclinacao invalida','0 a 15' in T('#rit'));g.locator('#kg-ic').fill('2');W();g.screenshot(path='a2.png')
    aba('como');ok('km/h nas orientacoes','km/h' in T('[data-p=como]') and 'por km' not in T('[data-p=como]') and 'km/h' in T('.hero') and S()['es'] is True,T('[data-p=como]'));g.screenshot(path='a3.png');print(T('[data-p=como]'))
    aba('reg');g.locator('#salva').click();W(600);l=S()['ela']['log'][-1];ok('grava',l['es']==1 and l['inc']==2 and l['km']==5 and l['min']==40,l)
    if C('#callb') and g.locator('#call').is_visible():g.keyboard.press('Escape')
    g.reload();W(900);ok('historico','na esteira' in g.inner_text('#app') and 'km/h' in g.inner_text('#app'));g.screenshot(path='a4.png')
    g.evaluate("location.hash='corrida-1-0'");W(500);ok('reabre na esteira',C('#kg-ic')==1 and g.locator('#kg-ic').input_value()=='2');vai(0);g.locator('#salva').click();W(500);l=S()['ela']['log'][-1];ok('corrige para ar livre','es' not in l and 'inc' not in l and S()['es'] is True,l)
    for r in(1,2,3):
        for bl in(1,7,12):
            g.evaluate(f"location.hash='corrida-{bl}-{r}'");W(300);t=T('[data-p=como]') if g.locator('[data-p=como]').is_visible() else g.locator('[data-p=como]').text_content();ok(f'texto {bl}-{r}','por km' not in t and 'NaN' not in t and 'undefined' not in t,t);None
    for alt in('d','p'):
        g.evaluate("location.hash='corrida-3-1'");W(400);g.locator('#trc').click();W();ok('lugar atual',g.locator('[data-on="1"]').get_attribute('aria-pressed')=='true');g.screenshot(path='e2.png');g.locator(f'[data-k={alt}]').click();g.locator('#swu').click();W(400);ok('continua na esteira','na esteira' in T('.ptop'));print(T('[data-p=como]')[:420])
    # cardio do treino
    g=pg();g.evaluate("location.hash='treino-1'");W(600);k0=kc('.tit p');ok('rua','rua' in T('.tit p'));g.screenshot(path='b1.png');g.locator('#swp').click();W();g.screenshot(path='e3.png');g.locator('[data-on="1"]').click();W();ok('so ver nao troca',S().get('es') is None);g.screenshot(path='e4.png');g.locator('#swu').click();W(400);k1=kc('.tit p');ok('esteira','esteira' in T('.tit p') and k1<k0,(k0,k1));g.screenshot(path='b2.png');aba('como');print(T('[data-p=como]'));g.screenshot(path='b3.png')
    aba('mov');g.locator('#nx').click();W();g.locator('#c2k').fill('4');g.locator('#c2t').fill('3000');g.locator('#c2i').fill('1');g.screenshot(path='b4.png');g.locator('#jok').click();W()
    g.evaluate("(()=>{const u=JSON.parse(localStorage.trainsmart1u);u.s=5;u.ok={0:1,1:1,2:1,3:1,4:1};localStorage.trainsmart1u=JSON.stringify(u)})()");g.reload();W(900);ok('resumo','na esteira' in T('.rsm'),T('.rsm'));g.locator('#fin').click();W(500);l=S()['log'][-1];ok('treino gravado',l.get('es')==1 and l['c']=={'q':'lev','km':4,'min':30,'inc':1},l)
    g.reload();W(900);ok('historico treino','cardio na esteira' in g.inner_text('#app'))
    g.locator('#hist [data-h]').first.click();W();ok('editor tem inclinacao',g.locator('#h-i').input_value()=='1');g.locator('#h-i').fill('5');g.locator('#jok').click();W();m=S()['log'][-1];ok('corrige calorias',m['k']>l['k'] and m['es']==1 and m['c']['inc']==5,m)
    # caminhada: no plano empata com a rua
    g.evaluate("location.hash='treino-1'");W(500);vaiT(1,'cam');c1=kc('.tit p');vaiT(0,'cam');g.locator('#avan').click();W();g.locator('#swp').click();W();ok('titulo dos halteres',T('#swh')=='Trocar exercício' and C('#swap [data-on]')==0);g.locator('#swc').click();g.locator('#ant').click();W();ok('voltou ao ar livre','rua' in T('.tit p'));ok('caminhada plana empata',kc('.tit p')==c1,c1)
    for w,h in((320,560),(375,553),(390,664)):
        g=pg(w,h);g.evaluate("location.hash='treino-1'");W(400);g.locator('#swp').click();W();g.screenshot(path=f'f{w}.png');ok(f'janela sem rolar {w}',g.evaluate("document.querySelector('#swap').scrollHeight<=document.querySelector('#swap').clientHeight+1"));print(w,'janela',g.evaluate("[document.querySelector('#swap').scrollHeight,document.querySelector('#swap').clientHeight,document.querySelector('#swap').scrollWidth-innerWidth]"));g.locator('[data-on="1"]').click();W();print(g.evaluate("Math.max(...[...document.querySelectorAll('#swt span')].map(b=>b.scrollWidth-b.clientWidth))"));g.locator('#swu').click();W(400);o1=g.evaluate("[document.documentElement.scrollWidth-innerWidth,Math.max(...[...document.querySelectorAll('.tb button')].map(b=>b.scrollWidth-b.clientWidth)),new Set([...document.querySelectorAll('.tb button')].map(b=>b.offsetHeight)).size]");g.screenshot(path=f'c{w}.png');g.evaluate("location.hash='corrida-1-1'");W(500);o2=g.evaluate("[document.documentElement.scrollWidth-innerWidth,Math.max(...[...document.querySelectorAll('.tb button')].map(b=>b.scrollWidth-b.clientWidth))]");ok(f'cabe {w}',max(o1[:2]+o2)<=0,(o1,o2));g.screenshot(path=f'd{w}.png')
    print('ERROS',er);sheet(['e1.png','e2.png','e3.png','e4.png','e5.png','f320.png','f375.png'],'s58c.png',664,1);sheet(['a1.png','a2.png','a3.png','a4.png','b1.png','b2.png','b3.png','b4.png'],'s58.png',664,1);sheet(['c320.png','d320.png','c375.png','d375.png','c390.png','d390.png'],'s58b.png',664,1)
