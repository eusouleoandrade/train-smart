# aviso de endereço novo: só no endereço antigo, só quando o novo responde, e com um caminho para levar o histórico
from apoio.app import app
from apoio.conta import nuvem
from apoio.dados import ELE,guarda,ha
ANTIGO='https://eusouleoandrade.github.io/train-smart/index.html'
USO={'log':[{'t':0,'at':ha(9)}],'kg':ELE}
with app(8217,boneco=False) as (b,pg,ok,er):
    def abre(dados=None,resposta=200,h='',**chaves):
        def antes(g):
            nuvem()(g)
            def novo(r):r.abort() if resposta is None else r.fulfill(status=resposta,body='{}',content_type='application/json',headers={'access-control-allow-origin':'*'})
            g.route('https://trainsmart.com.br/versao.json',novo)
        g=pg(semente=False,antes=antes,init=guarda(dados,pl=True,**chaves));local=g.locator('#lemd').count();g.goto(ANTIGO+h);g.wait_for_timeout(900);ok('fora do endereço antigo, sem aviso',local==0);return g
    tem=lambda:g.locator('#lemd').count()==1;t=lambda q:g.locator(q).first.click()
    g=abre(USO,None);ok('o novo ainda não existe: sem aviso',not tem());g=abre(USO,404);ok('o novo responde com erro: sem aviso',not tem() and g.locator('.lem').count()==1)
    # ---- com histórico e sem conta: criar conta ou fazer backup
    g=abre(USO);ok('avisa',tem() and 'não passa sozinho' in g.locator('#lemd').inner_text());ok('um lembrete de cada vez',g.locator('.lem').count()==1)
    a=g.locator('#mdl');ok('leva ao endereço novo',a.get_attribute('href')=='https://trainsmart.com.br/');g.screenshot(path='sem-conta.png')
    ok('cabe na largura',g.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    g.evaluate("void(window.vai=URL.createObjectURL,URL.createObjectURL=()=>{throw 0})");t('#mdb');ok('backup que falha avisa',g.locator('#mde').inner_text()=='O backup não foi salvo.')
    g.evaluate("void(URL.createObjectURL=window.vai)")
    with g.expect_download() as d:t('#mdb')
    ok('backup feito',d.value.suggested_filename.startswith('trainsmart-backup-') and g.locator('#mdb').inner_text()=='Backup feito' and g.locator('#mde').inner_text()=='')
    g.evaluate("void(URL.createObjectURL=()=>{document.querySelector('#lemd').remove();return''},HTMLAnchorElement.prototype.click=()=>{})");t('#mdb');g.wait_for_timeout(200)
    g=abre(USO);t('#mdc');ok('abre a conta',g.locator('#call').is_visible() and 'conta' in g.locator('#callh').inner_text())
    # ---- com conta: entrar com a mesma
    g=abre(USO,c={'uid':'u1','email':'ana@example.com','ok':True,'em':ha(0),'rev':1});ok('com conta, explica',tem() and 'mesma conta' in g.locator('#lemd').inner_text() and g.locator('#mdc').count()==0);g.screenshot(path='com-conta.png')
    # ---- sem histórico, e fora da tela de início
    g=abre({});ok('sem histórico, só o endereço',tem() and 'a partir de agora' in g.locator('#lemd').inner_text() and g.locator('#mdc').count()==0)
    g=abre(USO,h='#ajustes');ok('não redesenha outra tela',not tem());t('[data-tab=""]');g.wait_for_timeout(200);ok('aparece ao voltar ao início',tem())
    g=abre(USO,lg='en');ok('em inglês','new address' in g.locator('#lemd').inner_text())
    print('ERROS',er)
