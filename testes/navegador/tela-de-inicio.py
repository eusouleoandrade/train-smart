# aviso para adicionar o app à tela de início: no Android, com a janela de instalação do navegador; no iPhone, com o caminho pelo Compartilhar
from apoio.app import app
from apoio.conta import nuvem
from apoio.dados import ELE,guarda,ha
SAFARI='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.0 Mobile/15E148 Safari/604.1'
MAC='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.0 Safari/605.1.15'
IPHONE=dict(has_touch=True,is_mobile=True,user_agent=SAFARI)
ANDROID=dict(has_touch=True,is_mobile=True,user_agent='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36')
VE="document.querySelector('#start').getBoundingClientRect().bottom-document.querySelector('#tabs').getBoundingClientRect().top"
USO={'log':[{'t':0,'at':ha(1)}],'kg':ELE};ANTIGO='https://eusouleoandrade.github.io/train-smart/index.html'
# o evento do Chrome, com a resposta que a pessoa daria na janela dele
PEDE="r=>{const e=new Event('beforeinstallprompt',{cancelable:true});window.ABRIU=0;e.prompt=()=>{ABRIU++};e.userChoice=Promise.resolve({outcome:r});dispatchEvent(e);return e.defaultPrevented}"
with app(8231,boneco=False) as (b,pg,ok,er):
    tem=lambda:g.locator('#lemi').count()==1;txt=lambda:g.locator('#lemi').inner_text();t=lambda q:g.locator(q).first.click()
    def abre(dados=None,ap=IPHONE,init='',**chaves):return pg(semente=False,init=guarda(dados,**chaves)+init,**{'locale':'pt-BR',**ap})
    def passa(dias):g.evaluate(f"localStorage.trainsmart1in=JSON.parse(localStorage.trainsmart1in)-{dias}*864e5");g.reload();g.wait_for_timeout(700)
    cabe=lambda:g.evaluate('document.documentElement.scrollWidth<=innerWidth')
    # ---- iPhone: ensina o caminho. Fechado, volta depois de 7 dias; "Já adicionei" não volta
    g=abre();ok('iPhone: avisa',tem() and 'Compartilhar' in txt() and 'Adicionar à Tela de Início' in txt() and 'histórico' not in txt());ok('cabe na largura',cabe());g.screenshot(path='iphone.png');print('botão do treino e rodapé:',g.evaluate(VE))
    t('#inn');g.wait_for_timeout(200);ok('Agora não fecha',not tem());passa(6);ok('6 dias depois, ainda não',not tem());passa(1.01);ok('7 dias depois, volta',tem())
    t('#ini');g.wait_for_timeout(200);ok('Já adicionei fecha',not tem());passa(400);ok('e não volta',not tem())
    g=abre();t('#who-ela');g.wait_for_timeout(200);ok('na Corrida também',tem());t('[data-tab=dieta]');g.wait_for_timeout(200);ok('só no Início',not tem())
    g=abre(USO);ok('com histórico, avisa que ele não passa','não vai junto' in txt() and cabe());g.screenshot(path='iphone-historico.png');print('botão do treino e rodapé:',g.evaluate(VE))
    g=pg(semente=False,antes=nuvem(),init=guarda(USO,pl=True,c={'uid':'u1','email':'ana@example.com','ok':True,'em':ha(0),'rev':1}),locale='pt-BR',**IPHONE);ok('com conta, entrar com a mesma','mesma conta' in txt() and 'não vai junto' not in txt())
    g=abre({'log':[{'t':0,'at':ha(9)}],'kg':ELE});ok('um lembrete de cada vez: antes, o peso',not tem() and g.locator('.lem').count()==1)
    g=abre(lg='en');ok('em inglês','Add to Home Screen' in txt() and 'Already added' in txt() and cabe());g.screenshot(path='ingles.png')
    g=pg(w=320,h=568,semente=False,init=guarda(USO),locale='pt-BR',**IPHONE);ok('iPhone pequeno: cabe',tem() and cabe());g.screenshot(path='pequeno.png')
    # ---- quem não deve ver
    g=abre(init="Object.defineProperty(navigator,'standalone',{value:true});");ok('aberto pelo ícone, no iPhone',not tem())
    g=abre(init="const mm=matchMedia;window.matchMedia=q=>q.includes('standalone')?{matches:true}:mm(q);",ap=ANDROID);g.evaluate(PEDE,'accepted');ok('aberto pelo ícone, no Android',not tem())
    g=abre(ap={**IPHONE,'user_agent':SAFARI.replace(' Safari/604.1','')});ok('dentro de outro app do iPhone, que não tem a opção',not tem())
    g=abre(ap={'user_agent':MAC},init="Object.defineProperty(navigator,'maxTouchPoints',{value:0});");ok('Mac',not tem());g=abre(ap={'user_agent':MAC,'has_touch':True},init="Object.defineProperty(navigator,'maxTouchPoints',{value:5});");ok('iPad, que se apresenta como Mac',tem())
    g=abre(init="window.claude={};");ok('no artefato',not tem())
    g=pg(semente=False,antes=lambda g:(nuvem()(g),g.route('https://trainsmart.com.br/versao.json',lambda r:r.abort())),init=guarda({},pl=True),locale='pt-BR',**IPHONE);g.goto(ANTIGO);g.wait_for_timeout(700);ok('no endereço antigo',not tem())
    g=abre(ap={});ok('computador',not tem() and g.evaluate(PEDE,'accepted')==False and not tem())
    # ---- Android: só com o pedido do navegador, e o botão abre a janela dele
    g=abre(USO,ap=ANDROID);ok('Android sem o pedido do navegador: nada',not tem());ok('segura o aviso do Chrome',g.evaluate(PEDE,'accepted'));ok('Android: avisa',tem() and g.locator('#ini').inner_text()=='Instalar' and 'Compartilhar' not in txt() and cabe());g.screenshot(path='android.png')
    t('#ini');g.wait_for_timeout(200);ok('abre a janela e some',g.evaluate('ABRIU')==1 and not tem() and g.evaluate('localStorage.trainsmart1in')is None)
    g=abre(ap=ANDROID);g.evaluate(PEDE,'dismissed');t('#ini');g.wait_for_timeout(200);ok('recusou na janela',not tem());g.evaluate(PEDE,'dismissed');ok('espera os 7 dias',not tem());passa(7.01);g.evaluate(PEDE,'accepted');ok('e volta',tem())
    g.evaluate("dispatchEvent(new Event('appinstalled'))");ok('instalou pelo menu do Chrome: some',not tem())
    g=abre(ap=ANDROID);t('[data-tab=ajustes]');g.wait_for_timeout(200);g.evaluate(PEDE,'accepted');ok('não redesenha outra tela',not tem());t('[data-tab=""]');g.wait_for_timeout(200);ok('aparece ao voltar ao Início',tem())
    g=abre({'log':[{'t':0,'at':ha(9)}],'kg':ELE},ap=ANDROID);g.locator('#kg-lp').fill('80');g.evaluate(PEDE,'accepted');ok('não apaga o que está sendo digitado',g.locator('#kg-lp').input_value()=='80')
    print('ERROS',er)
