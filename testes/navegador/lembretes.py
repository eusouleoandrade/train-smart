# lembretes semanais de peso e de backup
from apoio.app import app
from apoio.dados import seed
from apoio.fotos import sheet
import json,re,time
with app(8179) as (b,pg,ok,er):
    T=lambda q:g.locator(q).first.inner_text().replace('\n',' ');W=lambda n=300:g.wait_for_timeout(n);C=lambda q:g.locator(q).count();S=lambda:json.loads(g.evaluate('localStorage.trainsmart1'))
    D=864e5
    def ini(o,w=390):
        [c.close() for c in b.contexts]
        global g
        x=b.new_context(viewport={'width':w,'height':760},reduced_motion='reduce').new_page();x.set_default_timeout(6000);x.on('pageerror',lambda e:er.append(str(e)));x.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript'));x.add_init_script("if(!sessionStorage.z){sessionStorage.z=1;const n=Date.now(),D=864e5;localStorage.trainsmart1=JSON.stringify("+o+");localStorage.trainsmart1md='true'}");x.goto('http://localhost:8179/index.html');x.wait_for_timeout(700);return x
    B="kg:{_nome:'Alex',_peso:'88',_alt:'180',_id:'33',_meta:'80',_sx:'m',_w:[{at:n-8*D,kg:89}]}"
    g=ini("{log:[{t:0,at:n-9*D}],"+B+"}");ok('peso primeiro',C('#lemps')==1 and C('#lembk')==0);print(T('#lemps'));g.screenshot(path='l1.png',full_page=True);ok('nao abre teclado',g.evaluate("document.activeElement.id")!='kg-lp')
    g.locator('#lps').click();ok('erro',T('#lpe')!='');g.locator('#lpn').click();W();ok('adiou e mostra backup',C('#lemps')==0 and C('#lembk')==1);g.locator('#who-ela').click();W();ok('adiou nos dois',C('#lemps')==0)
    g.evaluate("(()=>{const s=JSON.parse(localStorage.trainsmart1);s.ps.no-=864e5+9;localStorage.trainsmart1=JSON.stringify(s)})()");g.reload();W(700);ok('volta amanha',C('#lemps')==1);g.locator('#kg-lp').fill('87,4');g.locator('#kg-lp').press('Enter');W();s=S();ok('salvou',s['kg']['_peso']=='87,4' and s['ela']['kg']=='87,4' and s['kg']['_w'][-1]['kg']==87.4 and C('#lemps')==0,s['kg'])
    ok('agora o backup',C('#lembk')==1);print(T('#lembk'));g.locator('#bkn').click();W();ok('backup adiado',C('#lembk')==0);g.reload();W(600);ok('continua adiado',C('#lembk')==0);g.evaluate("(()=>{const s=JSON.parse(localStorage.trainsmart1);s.bk.no-=864e5+9;localStorage.trainsmart1=JSON.stringify(s)})()");g.reload();W(700);ok('backup volta amanha',C('#lembk')==1);g.screenshot(path='l2.png',full_page=True)
    g=ini("{log:[{t:0,at:n-3*D}],kg:{_peso:'88'}}");ok('recente nao lembra',C('#lemps')==0);g=ini("{log:[{t:0,at:n-8*D}],kg:{_peso:'88'}}");ok('nunca pesou',C('#lemps')==1);print(T('#lemps'));g=ini("{log:[{t:0,at:n-8*D}],kg:{}}");ok('sem peso nao lembra',C('#lemps')==0)
    # uma pessoa: migra dados antigos separados
    g=ini("{um:false,log:[{t:0,at:n-2*D}],kg:{_nome:'Alex',_peso:'96',_alt:'180',_id:'33'},ela:{nome:'Ana',kg:'60',alt:'160',id:'30',sx:'f',lv:'7:40',log:[]},ds:{ele:[n-5*D],ela:[n-5*D+5,n-3*D]}}");g.locator('[data-tab=ajustes]').click();W();ok('sem quem usa',C('[data-um]')==0);print([g.locator(q).input_value() for q in('#kg-no','#kg-p','#kg-a','#kg-i')],g.locator('[data-sx=m]').get_attribute('aria-pressed'));g.locator('[data-tab=inicio],[data-tab=treino]').first.click() if C('[data-tab=treino]') else g.evaluate("location.hash=''");W();g.locator('#who-ela').click();W();g.locator('[data-tab=ajustes]').click();W();ok('corrida igual',[g.locator(q).input_value() for q in('#kg-eno','#kg-ep','#kg-ea','#kg-ei')]==['Alex','96','180','33']);g.locator('#kg-ep').fill('100');g.locator('#kg-ep').press('Tab');W();s=S();ok('espelha',s['kg']['_peso']=='100' and s['um'] is True);ok('descanso junto',len(s['ds']['ele'])==2 and s['ds']['ela']==[],s['ds'])
    g.evaluate("location.hash=''");W();g.locator('#pre').click();W();ok('nao repete cadastro','ajuste' not in T('#callh'));tot=T('.wzt');print(tot,T('#callh'))
    g=ini("{log:[{t:0,at:n-2*D}],"+B.replace('8*D','D')+",ela:{lv:'7:40',log:[]}}");g.evaluate("location.hash='dieta'");W();a=T('#kk');g.evaluate("location.hash=''");W();g.locator('#who-ela').click();g.evaluate("location.hash='dieta'");W();ok('mesma porcao',T('#kk')==a,(a,T('#kk')));g.evaluate("location.hash='progresso'");W();print(T('#en'));print(g.locator('section:has(#en)').inner_text()[:140])
    print('ERROS',er);sheet(['l1.png','l2.png'],'s41.png',1500,1)
