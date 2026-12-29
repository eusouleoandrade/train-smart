# com a conta aberta: guia, backup, apagar tudo, sair com mudança pendente, volta ao app, mudança em dois aparelhos no mesmo dia e falha da biblioteca
from apoio.app import app
from apoio.conta import nuvem,falha
from apoio.dados import guarda,ha,ELE,ELA
import json
BASE={'log':[{'t':0,'at':ha(9)}],'kg':ELE,'ela':{**ELA,'log':[]},'sw':{'su':'sc'},'hc':{'su':[{'at':ha(9),'kg':10}]},'ds':{'ele':[ha(8)],'ela':[],'no':{}}}
def conta(dados=BASE,local=None,google=False,**c):return guarda(local or dados,pl=True,c={'uid':'ana','email':'ana@example.com','g':google,'ok':False,'rev':1,**c},cd='ana')+"if(!localStorage.nv)localStorage.nv=JSON.stringify({contas:{'ana@example.com':{uid:'ana',email:'ana@example.com',google:%s,ok:true}},docs:{ana:{v:1,rev:1,dados:%s}},eu:'ana@example.com'});"%(str(google).lower(),json.dumps(json.dumps(dados)))
with app(8223,boneco=False) as (b,pg,ok,er):
    t=lambda q:g.locator(q).first.click();J=lambda x:g.evaluate(x);S=lambda:J('JSON.parse(localStorage.trainsmart1)');tit=lambda:g.locator('#callh').inner_text();X=lambda q='#callb':g.locator(q).inner_text()
    abre=lambda *a,**k:pg(semente=False,antes=nuvem(),init=conta(*a,**k))
    emdia=lambda:g.wait_for_function("document.querySelector('#cst')?.textContent==='Tudo salvo na conta'")
    aj=lambda:t('[data-tab=ajustes]')
    def volta():J("Object.defineProperty(document,'hidden',{value:false,configurable:true});document.dispatchEvent(new Event('visibilitychange'))")
    def some():J("Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))")
    g=abre();aj();emdia();ok('conta confirmada',J("JSON.parse(localStorage.trainsmart1c).ok")==True)
    # ---- guia: com a conta, o nome é obrigatório
    for quem in('ele','ela'):
        if quem=='ela':t('[data-tab=""]') if g.locator('[data-tab=""]').count() else J("location.hash=''");g.wait_for_timeout(200)
        if quem=='ela':t('#who-ela');aj()
        t('#wzr');ok('explica o nome','na sua conta' in X());g.locator('#kg-wz').fill('');t('#wzn');ok('pede o nome '+quem,g.locator('#callm').inner_text()!='',X());t('#calln')
    g.locator('#kg-eno').fill('');g.locator('#kg-eno').press('Tab');ok('nome não pode ficar vazio nos Ajustes',g.locator('#kg-eno').get_attribute('aria-invalid') is not None);g.locator('#kg-eno').fill('Ana');g.locator('#kg-eno').press('Tab')
    # ---- backup e apagar tudo citam a conta
    ok('backup é cópia extra','cópia extra' in X('#app'));J("window.B=JSON.stringify({app:'TrainSmart',S:JSON.parse(localStorage.trainsmart1)})");g.locator('#bkr').set_input_files({'name':'b.json','mimeType':'application/json','buffer':J('B').encode()});g.locator('#callh:has-text("Restaurar")').wait_for();ok('restaurar cita a conta','e na sua conta' in X('#call'));t('#jx')
    t('#zera');ok('apagar cita a conta','Também sai da sua conta' in X('#call'))
    # janela fechada antes de o backup acabar
    J("HTMLAnchorElement.prototype.click=function(){}");J("(()=>{document.querySelector('#jb').click();document.querySelector('#callb').innerHTML='';document.querySelector('#call').hidden=true})()");g.wait_for_timeout(200);J("location.hash=''")
    # ---- o app volta depois de 20 segundos: busca o que mudou
    g=abre();aj();emdia();n=J("JSON.parse(localStorage.nv)");d=json.loads(n['docs']['ana']['dados']);d['log'].append({'t':1,'at':ha(3)});n['docs']['ana'].update(dados=json.dumps(d),rev=5);g.evaluate("n=>{localStorage.nv=JSON.stringify(n)}",n);volta();g.wait_for_timeout(200);ok('antes de 20 s, espera',len(S()['log'])==1);J("void(Date.now=(f=>()=>f()+25000)(Date.now))");volta();g.wait_for_timeout(500);ok('depois, busca',len(S()['log'])==2)
    # sai da tela sem nada pendente, e com algo pendente
    some();volta();aj();g.locator('#kg-p').fill('91');g.locator('#kg-p').press('Tab');some();g.wait_for_timeout(300);ok('ao sair, envia o que falta',json.loads(J("JSON.parse(localStorage.nv).docs.ana.dados"))['kg']['_peso']=='91');volta()
    # ---- dois aparelhos no mesmo dia: carga e descanso valem um por dia; escolha apagada aqui continua apagada
    L=json.loads(json.dumps(BASE));R=json.loads(json.dumps(BASE));L.pop('sw');L['hc']['su']+=[{'at':ha(2)-5000,'kg':12}];R['hc']['su']+=[{'at':ha(2),'kg':14}];L['ds']['ele']+=[ha(4)-5000];R['ds']['ele']+=[ha(4)];L['log'].append({'t':1,'at':ha(6)});R['log'].append({'t':2,'at':ha(5)})
    g=pg(semente=False,antes=nuvem(),init=conta(R,L)+guarda(cb=BASE).replace('sessionStorage.g)','sessionStorage.h)').replace('sessionStorage.g=1','sessionStorage.h=1'));aj();emdia();s=S();ok('juntou os dois',len(s['log'])==3 and len(s['hc']['su'])==2 and len(s['ds']['ele'])==2 and not s['sw'],json.dumps(s)[:900])
    # ---- sair com mudança pendente: nada é apagado, e volta a perguntar
    g=abre();aj();emdia();t('#csa');t('[data-fc="0"]');falha(g,troca='unavailable');J("(()=>{const k='trainsmart1cb';localStorage.removeItem(k)})()");t('#jok');g.wait_for_function("document.querySelector('#callb').innerText.includes('Sair')&&!document.querySelector('[data-fc]')");ok('avisa que falta enviar','ainda não foram' in X('#call'));t('#jok');g.locator('#porta').wait_for();ok('guardou a cópia',len(S()['log'])==1)
    # ---- a nuvem não responde quem é, e a pessoa abre o app do mesmo jeito
    g=pg(semente=False,antes=nuvem(),init="window.FALHA={quem:'x'};"+conta());aj();g.wait_for_timeout(300);ok('sem resposta, o app segue','Vai para a conta' in X('#cst') or 'Salv' in X('#cst'),X('#cst'))
    # ---- sem internet na hora de entrar: explica; conta do Google que não abre, na exclusão
    g=pg(semente=False,antes=lambda g:(nuvem()(g),g.route('**/nuvem.js',lambda r:r.abort())),init=guarda(BASE,pl=True));aj();t('#cin') if g.locator('#cin').count() else t('#app button:has-text("Entrar")');g.locator('#callm:has-text("internet")').wait_for();ok('entrar sem internet explica',True)
    g=pg(semente=False,antes=lambda g:(nuvem()(g),g.route('**/nuvem.js',lambda r:r.abort())),init=conta(google=True));aj();t('#cex');g.wait_for_timeout(200);t('#jok');g.locator('#callm:not(:empty)').wait_for();ok('excluir sem internet explica',True);t('#jx')
    # a janela fecha enquanto a nuvem ainda responde
    g=pg(semente=False,antes=nuvem(),init=guarda(BASE,pl=True)+"window.DEMORA={entrar:400};window.FALHA={entrar:'unavailable'};");aj();t('#cin') if g.locator('#cin').count() else t('#app button:has-text("Entrar")');t('#eja');g.locator('#cem').fill('ana@example.com');g.locator('#cse').fill('senha1234');t('#ce');J("location.hash='dieta'");g.wait_for_timeout(700);ok('janela fechada no meio não volta',g.locator('#call').is_hidden())
    # ---- outro aparelho apaga registros enquanto esta tela está parada em um campo: tocar no que já não existe não mexe no resto
    def outro(muda):
        n=J("JSON.parse(localStorage.nv)");d=json.loads(n['docs']['ana']['dados']);muda(d);n['docs']['ana'].update(dados=json.dumps(d),rev=n['docs']['ana']['rev']+1);g.evaluate("n=>{localStorage.nv=JSON.stringify(n);dispatchEvent(new Event('online'))}",n);g.wait_for_timeout(400)
    DOIS={**BASE,'kg':{**ELE,'_w':[{'at':ha(9),'kg':96}]},'log':[{'t':0,'at':ha(9)},{'t':1,'at':ha(1)}]}
    g=abre(DOIS,p='ele');g.wait_for_timeout(500);g.locator('#kg-lp').focus();outro(lambda d:d.update(log=[x for x in d['log'] if x['t']==0]));ok('a tela não muda com o campo em uso',g.locator('[data-m1="1"]').get_attribute('aria-pressed')=='true' and len(S()['log'])==1)
    J("[...document.querySelectorAll('[data-h]')].find(b=>b.textContent.includes('Ombro')).click()");ok('registro apagado não abre',g.locator('#call').is_hidden());J("document.querySelector('[data-m1=\"1\"]').click()");t('#jok');g.wait_for_timeout(200);ok('desmarcar o que já saiu não apaga outro',[x['t'] for x in S()['log']]==[0],S()['log'])
    g=abre(DOIS);g.wait_for_timeout(500);J("location.hash='progresso'");g.wait_for_timeout(300);campo=J("[...document.querySelectorAll('input[id^=kg-]')].find(e=>e.offsetParent)?.id");g.locator('#'+campo).focus();outro(lambda d:d['kg'].update(_w=[]));J("document.querySelector('#del').click()");g.wait_for_timeout(200);ok('pesagem que já saiu não abre a pergunta',g.locator('#call').is_hidden() and not S()['kg']['_w'],S()['kg'])
    # ---- conta excluída em outro aparelho enquanto esta tenta sair: a cópia fica
    g=abre();aj();emdia();t('#csa');t('[data-fc="0"]');J("(()=>{const n=JSON.parse(localStorage.nv);n.docs={};localStorage.nv=JSON.stringify(n)})()");t('#jok');g.wait_for_function("!localStorage.trainsmart1c&&document.querySelector('#jok')&&!document.querySelector('#jok').disabled");t('#jok');g.wait_for_timeout(300);ok('sai sem perder o histórico',len(S()['log'])==1 and J("!localStorage.trainsmart1cd"))
    # ---- login com o Google: a janela fecha enquanto a biblioteca carrega; e o botão Criar conta volta ao normal depois de um erro
    g=pg(semente=False,antes=nuvem(),init="window.DEMORA={abre:2500};");t('#pgo');g.keyboard.press('Escape');g.wait_for_timeout(2500);ok('fechar durante o carregamento',g.locator('#call').is_hidden())
    g=pg(semente=False,antes=nuvem(),init=guarda(BASE,pl=True));aj();t('#app button:has-text("Entrar")');g.wait_for_function("!document.querySelector('#cg').disabled");falha(g,google='auth/popup-closed-by-user');t('#cg');g.locator('#callm:has-text("foi fechada")').wait_for();ok('os botões voltam ao texto deles',g.locator('#enova').inner_text()=='Criar conta',X())
    print('ERROS',er)
