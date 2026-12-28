# confirmação antes de desfazer ou apagar
from apoio.app import app
from apoio.dados import seed
from apoio.fotos import sheet
import json,re,time
with app(8183) as (b,pg,ok,er):
    T=lambda q:g.locator(q).first.inner_text().replace('\n',' ');W=lambda n=300:g.wait_for_timeout(n);C=lambda q:g.locator(q).count();J=lambda k:json.loads(g.evaluate('localStorage.'+k));S=lambda:J('trainsmart1');U=lambda:J('trainsmart1u');V=lambda q:g.locator(q).first.is_visible()
    def abre(o,w=390,m='light'):
        global g
        [c.close() for c in b.contexts]
        g=b.new_context(viewport={'width':w,'height':760},reduced_motion='reduce').new_page();g.set_default_timeout(6000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript'));g.add_init_script("if(!sessionStorage.z){sessionStorage.z=1;localStorage.trainsmart1th='"+m+"';const n=Date.now(),D=864e5;localStorage.trainsmart1=JSON.stringify("+o+")}");g.goto('http://localhost:8183/index.html');W(700)
    def pede(n,q,estado,conf='jok'):
        a=estado();g.locator(q).first.click();W();t=T('#callh')+' | '+T('#callb p');ok(n+': pergunta',V('#jx') and estado()==a,t);print('    ',t);g.locator('#jx').click();W();ok(n+': cancelar mantem',estado()==a and not V('#call'));g.locator(q).first.click();W();g.locator('#jok').click();W();ok(n+': confirma',estado()!=a and not V('#call'))
    B="{bk:{at:n},log:[{t:0,at:n-3*D,d:50},{t:1,at:n-2*D,d:55}],kg:{_nome:'Alex',_peso:'95',_alt:'180',_id:'33',_meta:'84',_fq:3,_sx:'m',_w:[{at:n-6*D,kg:96},{at:n-D,kg:95}]},ela:{lv:'7:40',gd:'10',log:[{p:'10',w:0,r:0,km:6,min:44,at:n-D}]}}"
    abre(B);print(T('#tudo'));g.locator('#hist').scroll_into_view_if_needed();g.screenshot(path='m1.png',full_page=True);g.locator('#tudo').click();W();ok('vai ao progresso',g.evaluate('location.hash')=='#progresso')
    print(T('#pn'));g.locator('#pn').screenshot(path='m2.png');g.locator('section:has(#pn)').screenshot(path='m2.png')
    pede('pesagem','#del',lambda:len(S()['kg']['_w']));ok('peso volta',S()['kg']['_peso']=='96');pede('ultimo treino','#undo',lambda:len(S()['log']))
    g.locator('#aj').click();W();ok('ajustes',g.evaluate('location.hash')=='#ajustes');g.evaluate("location.hash=''");W();g.locator('.mk[data-ds]').click();W();g.evaluate("location.hash='progresso'");W();pede('descanso','#undo',lambda:len(S()['ds']['ele']))
    g.evaluate("location.hash='ver-2'");W();g.locator('[data-c="3"]').click();W();pede('circulo da etapa','[data-c="3"]',lambda:U()['ok'])
    g.evaluate("location.hash='treino-2'");W();g.locator('#menu').click();g.locator('.mnu [data-s="1"]').click();W();g.locator('#nx').click();W();g.locator('[data-rp="12"]').click();pede('voltar no descanso','#ant',lambda:U()['ticks']);g.locator('#nx').click();W();g.locator('[data-rp="11"]').click();g.locator('#nx').click();W();g.locator('[data-aba=peso]').click();g.locator('[data-ri="0"]').click();W();a0=U()['rp'];g.locator('#jlp').click();W();ok('jlp pergunta',T('#callh').startswith('Apagar') and U()['rp']==a0);g.locator('#jok').click();W();ok('jlp confirma',U()['rp']!=a0);pede('ultima serie','#dsf',lambda:U()['ticks'])
    g.locator('#pula').click();W();g.locator('#ant').click();W();pede('etapa pulada','#pula',lambda:U()['pl']);g.locator('#cx').click();W();g.locator('#ant').click();W();pede('etapa concluida','#pula',lambda:U()['ok'])
    g.evaluate("location.hash=''");W();g.locator('#who-ela').click();W();g.locator('#tudo').click();W();print(T('#pn'));g.locator('section:has(#pn)').screenshot(path='m3.png')
    for w,m in((320,'light'),(390,'dark')):
        abre("{log:[{t:0,at:n-D}],kg:{}}",w,m);g.evaluate("location.hash='progresso'");W();print(w,T('#pn'),g.evaluate("[document.documentElement.scrollWidth-innerWidth,...[...document.querySelectorAll('.dds>div')].map(e=>e.scrollWidth-e.clientWidth)]"));g.locator('section:has(#pn)').screenshot(path=f'm{w}.png')
    print('ERROS',er)
from PIL import Image
I=[Image.open(f) for f in('m1.png','m2.png','m3.png','m320.png','m390.png')];I[0]=I[0].crop((0,max(0,I[0].height-820),390,I[0].height));s=Image.new('RGB',(sum(i.width+12 for i in I),max(i.height for i in I)),'gray');x=0
for i in I:s.paste(i,(x,0));x+=i.width+12
s.save('m.png')
