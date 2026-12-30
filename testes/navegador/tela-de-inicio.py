# tela que sugere adicionar o app à tela de início: no Android, com a janela de instalação do navegador; no iPhone, com o caminho pelo Compartilhar
from apoio.app import app
from apoio.conta import nuvem
from apoio.dados import ELE,guarda,ha
SAFARI='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.0 Mobile/15E148 Safari/604.1'
MAC='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.0 Safari/605.1.15'
IPHONE=dict(has_touch=True,is_mobile=True,user_agent=SAFARI)
ANDROID=dict(has_touch=True,is_mobile=True,user_agent='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36')
USO={'log':[{'t':0,'at':ha(1)}],'kg':ELE};ANTIGO='https://eusouleoandrade.github.io/train-smart/index.html'
# o evento do Chrome, com a resposta que a pessoa daria na janela dele
PEDE="r=>{const e=new Event('beforeinstallprompt',{cancelable:true});window.ABRIU=0;e.prompt=()=>{ABRIU++};e.userChoice=Promise.resolve({outcome:r});dispatchEvent(e);return e.defaultPrevented}"
with app(8231,boneco=False) as (b,pg,ok,er):
    tem=lambda:g.locator('#inst').is_visible();txt=lambda:g.locator('#inst').inner_text();t=lambda q:g.locator(q).first.click();W=lambda n=200:g.wait_for_timeout(n)
    def abre(dados=None,ap=IPHONE,init='',w=390,h=664,**chaves):return pg(w=w,h=h,semente=False,init=guarda(dados,**chaves)+init,**{'locale':'pt-BR',**ap})
    def passa(dias):g.evaluate(f"localStorage.trainsmart1in=JSON.parse(localStorage.trainsmart1in)-{dias}*864e5");g.reload();W(700)
    # cobre a tela, nada passa da largura e os botões aparecem sem rolar
    cabe=lambda:g.evaluate("(()=>{const e=document.querySelector('#inst'),r=e.getBoundingClientRect(),n=document.querySelector('#inn').getBoundingClientRect();return r.top===0&&r.width===innerWidth&&r.height===innerHeight&&e.scrollWidth<=innerWidth&&e.scrollHeight<=e.clientHeight&&n.bottom<=innerHeight})()")
    preso=lambda:g.evaluate("document.querySelector('#app').inert&&document.querySelector('#tabs').inert")
    # ---- iPhone: ensina o caminho. "Agora não" vale 7 dias; "Já adicionei" não volta
    g=abre();ok('iPhone: três passos',tem() and preso() and g.locator('.ips li').count()==3 and 'Compartilhar' in txt() and 'Adicionar à Tela de Início' in txt() and 'histórico' not in txt());ok('cabe',cabe());g.screenshot(path='iphone.png')
    t('#inn');W();ok('Agora não libera o app',not tem() and not preso() and g.locator('#start').is_visible());passa(6);ok('6 dias depois, ainda não',not tem());passa(1.01);ok('7 dias depois, volta',tem())
    t('#ini');W();ok('Já adicionei fecha',not tem());passa(400);ok('e não volta',not tem())
    g=abre(USO);ok('com histórico, avisa que ele não vai junto','não vai junto' in txt() and cabe());g.screenshot(path='iphone-historico.png')
    g=pg(semente=False,antes=nuvem(),init=guarda(USO,pl=True,c={'uid':'u1','email':'ana@example.com','ok':True,'em':ha(0),'rev':1}),locale='pt-BR',**IPHONE);ok('com conta, entrar com a mesma','mesma conta' in txt() and 'não vai junto' not in txt())
    g=abre(lg='en');ok('em inglês','Add to Home Screen' in txt() and 'Already added' in txt() and cabe());g.screenshot(path='ingles.png')
    g=abre(USO,w=320,h=568);ok('iPhone pequeno: cabe',tem() and cabe());g.screenshot(path='pequeno.png');g=abre(USO,p='ela',th='dark');ok('Corrida, no escuro',tem() and cabe());g.screenshot(path='escuro.png')
    # ---- depois da entrada, e nunca por cima do que a pessoa está fazendo
    g=pg(semente=False,antes=nuvem(),locale='pt-BR',**IPHONE);ok('primeiro a entrada',g.locator('#porta').is_visible() and not tem());t('#psem');W();ok('depois, a tela',g.locator('#porta').is_hidden() and tem() and preso());t('#inn');W();ok('e o app fica livre',not preso() and not tem())
    g=abre(USO);t('#inn');W();g.evaluate("location.hash='treino-1'");W();g.reload();W(700);g.evaluate("localStorage.removeItem('trainsmart1in')");ok('no treino, não',not tem());g.evaluate("location.hash=''");W();ok('nem ao voltar dele',not tem());g.reload();W(700);ok('só na próxima abertura',tem())
    # ---- quem não deve ver
    g=abre(init="Object.defineProperty(navigator,'standalone',{value:true});");ok('aberto pelo ícone, no iPhone',not tem())
    g=abre(init="const mm=matchMedia;window.matchMedia=q=>q.includes('standalone')?{matches:true}:mm(q);",ap=ANDROID);g.evaluate(PEDE,'accepted');ok('aberto pelo ícone, no Android',not tem())
    g=abre(ap={**IPHONE,'user_agent':SAFARI.replace(' Safari/604.1','')});ok('dentro de outro app do iPhone, que não tem a opção',not tem())
    g=abre(ap={'user_agent':MAC},init="Object.defineProperty(navigator,'maxTouchPoints',{value:0});");ok('Mac',not tem());g=abre(ap={'user_agent':MAC,'has_touch':True},init="Object.defineProperty(navigator,'maxTouchPoints',{value:5});",w=820,h=1100);ok('iPad, que se apresenta como Mac',tem() and cabe());g.screenshot(path='ipad.png')
    g=abre(init="window.claude={};");ok('no artefato',not tem())
    g=pg(semente=False,antes=lambda g:(nuvem()(g),g.route('https://trainsmart.com.br/versao.json',lambda r:r.abort())),init=guarda({},pl=True),locale='pt-BR',**IPHONE);g.goto(ANTIGO);W(700);ok('no endereço antigo',not tem())
    g=abre(ap={});ok('computador',not tem() and g.evaluate(PEDE,'accepted')==False and not tem())
    # ---- Android: só com o pedido do navegador, e o botão abre a janela dele
    g=abre(USO,ap=ANDROID);ok('Android sem o pedido do navegador: nada',not tem());ok('segura o aviso do Chrome',g.evaluate(PEDE,'accepted'));ok('Android: Instalar, sem passos',tem() and g.locator('#ini').inner_text()=='Instalar' and g.locator('.ips').count()==0 and 'histórico' not in txt() and cabe());g.screenshot(path='android.png')
    t('#ini');W();ok('abre a janela e libera o app',g.evaluate('ABRIU')==1 and not tem() and not preso() and g.evaluate('localStorage.trainsmart1in')is None)
    g=abre(ap=ANDROID);g.evaluate(PEDE,'dismissed');t('#ini');W();ok('recusou na janela',not tem());g.evaluate(PEDE,'dismissed');ok('espera os 7 dias',not tem());passa(7.01);g.evaluate(PEDE,'accepted');ok('e volta',tem())
    g.evaluate("dispatchEvent(new Event('appinstalled'))");ok('instalou pelo menu do Chrome: some',not tem() and not preso())
    g=abre(ap=ANDROID);t('[data-tab=ajustes]');W();g.evaluate(PEDE,'accepted');ok('o pedido chegou com a pessoa em outra tela',not tem());t('[data-tab=""]');W();ok('fica para a próxima abertura',not tem())
    g=abre({'log':[{'t':0,'at':ha(9)}],'kg':ELE},ap=ANDROID);g.locator('#kg-lp').fill('80');g.evaluate(PEDE,'accepted');ok('não cobre um campo em uso',not tem() and g.locator('#kg-lp').input_value()=='80')
    g=abre(ap=ANDROID);t('[data-m1="0"]');W();g.evaluate("document.querySelector('#dc')?.click()");W();t('[data-m1="0"]');W();ok('janela aberta',g.locator('#call').is_visible());g.evaluate(PEDE,'accepted');ok('não cobre uma janela',not tem())
    print('ERROS',er)
