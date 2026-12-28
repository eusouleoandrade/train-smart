# com animações ligadas: abertura, passagem depois da entrada, festa, contadores, boneco girado com o dedo e placa de vídeo que falha
from apoio.app import app
from apoio.conta import nuvem
from apoio.dados import guarda,ha,ELE
Z={'log':[{'t':0,'at':ha(1)}],'kg':ELE}
with app(8220) as (b,pg,ok,er):
    t=lambda q:g.locator(q).first.click();fim="!document.querySelector('#abertura')?.isConnected"
    # ---- entrada, com a abertura no meio, e a cena seguinte
    g=pg(semente=False,anima=True,antes=nuvem(),init=guarda(Z),w=260,h=360);g.wait_for_function(fim,timeout=25000);c=g.evaluate('window.abreC');ok('abertura tocou e saiu',c in('ele','ela'))
    t('#psem');ok('toca a outra cena',g.locator('#abertura').get_attribute('data-cena')==('ele' if c=='ela' else 'ela'));t('#abertura');g.wait_for_timeout(300);ok('um toque pula a cena',g.evaluate(fim));g.wait_for_timeout(500)
    # as duas cenas inteiras, com a conta demorando: o boneco espera no movimento
    for primeira in('ele','ela'):
        g=pg(semente=False,anima=True,antes=nuvem(),init=guarda({'log':[],'kg':{}},ab=primeira)+"window.DEMORA={troca:3500};",w=220,h=300);g.wait_for_function(fim,timeout=25000)
        t('#pnova');g.locator('#cem').fill('ana@example.com');g.locator('#cse').fill('senha1234');t('#ce');g.locator('#cno').fill('Ana');t('#ce');g.locator('#abertura').wait_for(state='attached');g.locator('#callh:has-text("Pronto")').wait_for(timeout=20000,state='attached');g.wait_for_function(fim,timeout=20000);ok('a cena espera a conta e sai',g.locator('#callh').is_visible());print('cena',g.evaluate('window.abreC'))
    # ---- festa com confete, contadores e gráficos
    g=pg(semente=False,anima=True,init=guarda(Z),w=320,h=480);g.wait_for_function(fim,timeout=25000);t('.mk[data-m1="1"]');g.wait_for_timeout(300);ok('confete na tela',g.evaluate("(()=>{const c=document.querySelector('#conf');return c.getContext('2d').getImageData(0,0,c.width,c.height).data.some(v=>v)})()"));t('#dc')
    t('[data-tab=dieta]');g.wait_for_timeout(100);t('[data-m="0-3"]');t('[data-m="0-4"]');g.wait_for_timeout(1500);ok('contador chega ao valor',g.locator('#kk').inner_text().replace('.','').isdigit())
    t('[data-tab=progresso]');t('[data-tab=dieta]');g.evaluate("Object.defineProperty(document,'hidden',{value:true,configurable:true})");t('[data-m="0-1"]');ok('fora da tela, o contador vai direto',g.locator('#kk').inner_text()!='');g.evaluate("delete document.hidden")
    # ---- boneco: arrastar, ponto de atenção e perda da placa de vídeo
    g.evaluate("location.hash='treino-1'");g.wait_for_timeout(400);t('#menu');t('#callb [data-s="1"]');g.wait_for_timeout(500);c=g.locator('.stage canvas').bounding_box();x,y=c['x']+c['width']/2,c['y']+c['height']/2;g.mouse.move(x,y);g.mouse.down();g.mouse.move(x+50,y+30,steps=5);ok('mão fechada ao arrastar',g.evaluate("document.querySelector('.stage canvas').style.cursor")=='grabbing');g.mouse.up();ok('e aberta ao soltar',g.evaluate("document.querySelector('.stage canvas').style.cursor")=='grab')
    g.evaluate("document.querySelector('.stage canvas').dispatchEvent(new Event('webglcontextlost',{cancelable:true}))");g.wait_for_timeout(500);ok('sem a placa de vídeo, entra o desenho',g.locator('svg#stage').count()==1)
    # biblioteca 3D que chega quebrada: o app segue sem ela
    def quebrada(g):g.route('**/three.min.js',lambda r:r.fulfill(body='window.THREE={}',content_type='text/javascript'))
    g=pg(semente=False,anima=True,antes=quebrada,init=guarda(Z));g.wait_for_function(fim,timeout=25000);ok('sem o 3D, a abertura não prende',g.locator('svg#stage').count()==1)
    # placa de vídeo que falha durante a abertura
    g=pg(semente=False,anima=True,init=guarda(Z)+"document.addEventListener('DOMContentLoaded',()=>{const o=new MutationObserver(()=>{const c=document.querySelector('#abertura canvas');if(c){o.disconnect();setTimeout(()=>c.dispatchEvent(new Event('webglcontextlost',{cancelable:true})),200)}});o.observe(document.body,{childList:true,subtree:true})});");g.wait_for_function(fim,timeout=25000);ok('falha no meio da abertura não trava',g.locator('#start').is_visible())
    print('ERROS',er)
