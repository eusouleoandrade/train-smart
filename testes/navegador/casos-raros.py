# situações pouco comuns: dados de versões antigas, navegador sem recursos novos, teclado, etapas puladas, série sem repetições e biblioteca que demora
from apoio.app import app
from apoio.conta import nuvem,falha
from apoio.dados import guarda,ha,ELE,ELA,MOCK
import json
with app(8225,boneco=False) as (b,pg,ok,er):
    t=lambda q:g.locator(q).first.click();J=lambda x:g.evaluate(x);S=lambda:J('JSON.parse(localStorage.trainsmart1)');U=lambda:J('JSON.parse(localStorage.trainsmart1u)');H=lambda h:(J(f"location.hash='{h}'"),g.wait_for_timeout(200));T=lambda q='#app':g.locator(q).first.inner_text()
    B={'log':[],'kg':ELE}
    # ---- músculo e cadência gravados por versões antigas
    for k,v in(('d',[1,2,3]),('d',[1,2,0,3]),('d','x'),('d2',[1,1,1,1])):g=pg(semente=False,init=guarda({'log':[],'kg':{**ELE,'_nome':'Alex'}},pl=True,**{k:v}));ok(f'abre com {k}={v}','Alex' in T())
    # cadastro de quando Treino e Corrida eram separados: só com a Corrida e sem corridas, continua feminino
    g=pg(semente=False,init=guarda({'log':[],'kg':{},'ela':{'kg':'60','alt':'165','id':'29','log':[]}},pl=True));H('ajustes');ok('cadastro antigo da Corrida continua feminino',g.locator('[data-sx="f"]').get_attribute('aria-pressed')=='true' and g.locator('#kg-p').input_value()=='60')
    # ---- sem visualViewport, e idioma já escolhido no cadastro
    g=pg(semente=False,init="Object.defineProperty(window,'visualViewport',{value:undefined});"+guarda({'log':[],'kg':{**ELE,'_lg':'en','_up':'lb','_ud':'mi'}},lg='en',up='lb',ud='mi',pl=True));ok('segue em inglês',T('#tabs').startswith('Home'))
    # etapas puladas em inglês: uma, e mais de uma
    H('ver-2');ok('cargas e tempos na lista','12' in T());KG={**ELE,**{k:'10' for k in('su','ro','de','lb','ma','rc','al')}}
    for n in(1,3):
        g=pg(semente=False,init=guarda({'log':[],'kg':KG},u={'v':2,'t':0,'s':4,'st':ha(.02),'ok':{str(i):1 for i in range(4)} if n<3 else {'0':1,'1':1},'pl':{} if n<3 else {'2':1,'3':1}},lg='en',pl=True));H('ver-1');ok('cargas na lista','10' in T());H('treino-1')
        for _ in range(4):
            if g.locator('#done').is_visible():break
            t('#pula') if g.locator('#pula').is_visible() else t('#fin');g.wait_for_timeout(150)
        ok(f'resumo cita as puladas ({n})',('which does not count' if n<3 else 'which do not count') in T('#done'),T('#done'));t('#dc')
    # ---- janela fecha com Esc e com toque fora
    H('ajustes');t('#zera');g.keyboard.press('Escape');ok('Esc fecha',g.locator('#call').is_hidden());g.keyboard.press('Escape');g.keyboard.press('a')
    # ---- pesagem com o teclado
    g=pg(semente=False,init=guarda({'log':[{'t':0,'at':ha(10)}],'kg':ELE},pl=True));g.locator('#kg-lp').press_sequentially('95');g.locator('#kg-lp').press('Enter');g.wait_for_timeout(200);ok('Enter salva o peso',S()['kg']['_peso']=='95');H('ajustes');J("window.setTimeout=(f=>(g,t)=>f(g,t===6e4?50:t))(window.setTimeout)")
    with g.expect_download():t('#bks')
    g.wait_for_timeout(200);ok('backup marcado',S()['bk'].get('at',0)>0)
    # ---- cardio: fechar a janela sem anotar conclui; zerar um treino que não é o atual
    g=pg(semente=False,init=guarda(B,pl=True));H('treino-1');t('#nx');t('#call #jx');g.wait_for_timeout(200);ok('sem anotar também conclui',U()['ok'].get('0')==1);H('treino-3');t('[data-aba=anota]');g.locator('#kg-cdk').fill('4');g.locator('#kg-cdk').press('Tab');t('[data-aba=como]');t('#nx');t('#call #jx');g.wait_for_timeout(200);ok('com algo anotado, Cancelar não conclui',not U()['ok'].get('0'),U())
    H('treino-2');t('#pula');g.wait_for_timeout(200);H('ver-1');t('#zt');t('#jok');g.wait_for_timeout(200);ok('zera só o outro',U()['t']==1 and U()['pl'].get('0')==1,U())
    # ---- desfaz uma série em que ninguém marcou as repetições
    H('treino-2');g.wait_for_timeout(100);t('#nx');g.wait_for_timeout(200);t('#nx') if g.locator('#rst').is_visible() else None;g.wait_for_timeout(200);t('#dsf');g.wait_for_timeout(200);ok('série desfeita',U()['ticks'].get('1',0)==0,U())
    # ---- desenho dos exercícios que alternam os braços, no segundo lado
    g=pg(semente=False,anima=True,init=guarda({**B,'sw':{'ab':'pr'}},pl=True));H('ver-4');ok('prancha é por tempo','30 a 45 s' in T());H('treino-4');t('#menu');t('#callb [data-s="2"]');g.wait_for_timeout(200);t('#play') if g.locator('#play').get_attribute('aria-label')=='Rodar' else None;a=g.locator('svg#stage').inner_html();ok('é a rosca que alterna',T('h1')=='Rosca martelo',T('h1'));g.wait_for_timeout(6500);ok('desenho anda',a!=g.locator('svg#stage').inner_html())
    # ---- guia no artefato: diz que ficou salvo na conta do Claude
    g=pg(semente=False,init=MOCK+';'+guarda({'log':[],'kg':ELE,'ela':{**ELA,'log':[]}},p='ela',ud='mi',pl=True));H('ajustes');t('#wzr');milhas=False
    for _ in range(14):
        if g.locator('#wzf').count():break
        milhas|='Quantas milhas' in T('#callb');t('#wzn')
    ok('pergunta em milhas',milhas);ok('salvo na conta','salvo na sua conta' in T('#callb'),T('#callb'))
    # ---- telefone girado no Progresso antes de haver peso; backup recusado depois de sair da tela
    g=pg(semente=False,init=guarda({'log':[],'kg':{}},pl=True));H('progresso');g.set_viewport_size({'width':700,'height':390});g.wait_for_timeout(200);ok('girar sem peso não quebra',len(T())>50)
    g=pg(semente=False,has_touch=True,is_mobile=True,init=guarda({'log':[{'t':0,'at':ha(10)}],'kg':{**ELE,'_w':[{'at':ha(1),'kg':96}]}},pl=True)+"navigator.canShare=()=>true;navigator.share=()=>new Promise((_,n)=>setTimeout(()=>n(new Error('x')),500));");t('#bks');H('dieta');g.wait_for_timeout(700);ok('recusa depois de trocar de tela',g.locator('#call').is_hidden() and 'at' not in S().get('bk',{}))
    # ---- conta: janela fechada antes de a biblioteca falhar; conta sem nome; e-mail apagado ao recuperar a senha; erro desconhecido sem internet
    com=guarda({'log':[{'t':0,'at':ha(1)}],'kg':{'_peso':'80'}},pl=True)+"if(!localStorage.nv)localStorage.nv=JSON.stringify({contas:{'ana@example.com':{uid:'ana',email:'ana@example.com',ok:true}},docs:{ana:{v:1,rev:1,dados:JSON.stringify({log:[],kg:{_peso:'80'}})}},eu:null});"
    def entra():H('ajustes');t('#cin') if g.locator('#cin').count() else t('#app button:has-text("Entrar")')
    g=pg(semente=False,antes=nuvem(),init=com+"window.FALHA={abre:'x'};window.DEMORA={abre:500};");entra();t('#jx');g.wait_for_timeout(800);ok('a falha não reabre a janela',g.locator('#call').is_hidden())
    entra();J("document.querySelector('#callm').remove()");g.wait_for_timeout(800)
    g=pg(semente=False,antes=nuvem(),init=com);entra();t('#eja');g.locator('#cem').fill('ana@example.com');t('#callb button:has-text("Esqueci")');g.locator('#cem').fill('');t('#jx');ok('volta com o e-mail',g.locator('#cem').input_value()=='ana@example.com')
    falha(g,entrar='x');g.context.set_offline(True);g.locator('#cse').fill('senha1234');t('#ce');g.locator('#callm:has-text("internet")').wait_for();ok('sem internet, diz isso',True);g.context.set_offline(False);falha(g);t('#ce');g.locator('#jso').click();J("(()=>{window.B0=File.prototype.text;navigator.canShare=()=>true;navigator.share=()=>Promise.reject(new Error('x'));URL.createObjectURL=()=>{throw new Error('x')}})()");t('#jb');g.wait_for_timeout(200);print('erro do backup',T('#callm'));J("(()=>{document.querySelector('#jb').click();document.querySelector('#jb').remove()})()");g.wait_for_timeout(100);t('#jok');g.locator('#callh:has-text("Você entrou")').wait_for();ok('conta sem nome entra',True)
    print('ERROS',er)
