# treino e corrida com troca de lugar no meio: rua e esteira, app fechado e reaberto, até finalizar
from apoio.app import app
from apoio.dados import guarda,ELE,ELA
with app(8224,boneco=False) as (b,pg,ok,er):
    t=lambda q:g.locator(q).first.click();J=lambda x:g.evaluate(x);S=lambda:J('JSON.parse(localStorage.trainsmart1)');T=lambda q='#app':g.locator(q).first.inner_text();W=lambda n=200:g.wait_for_timeout(n);C=lambda q:g.locator(q).count()
    def lugar(e,abre):t(abre);t(f'#swap [data-on="{e}"]');t('#swu');W()
    def reabre():g.reload();g.locator('#app .hero, #app .ptop, #topo .ptop').first.wait_for(state='attached');W()
    # ---- treino A: começa na rua, anota, passa para a esteira, fecha o app, volta, passa para a rua e de novo para a esteira
    g=pg(semente=False,init=guarda({'log':[],'kg':{**ELE,'_w':[{'at':1,'kg':96}]}},pl=True));J("location.hash='treino-1'");W()
    ok('começa na rua',C('#kg-cdi')==0);t('[data-aba=anota]');g.locator('#kg-cdk').fill('3');g.locator('#kg-cdt').fill('20:00');W();lugar(1,'#swp');t('[data-aba=anota]');ok('a troca mantém o que foi anotado',C('#kg-cdi')==1 and g.locator('#kg-cdk').input_value()=='3' and g.locator('#kg-cdt').input_value()=='20:00')
    g.locator('#kg-cdi').fill('4');g.locator('#kg-cdi').press('Tab');W();reabre();t('[data-aba=anota]');ok('fechar e abrir mantém a etapa e os campos',g.locator('#kg-cdk').input_value()=='3' and g.locator('#kg-cdi').input_value()=='4')
    lugar(0,'#swp');t('[data-aba=anota]');ok('na rua, sem inclinação',C('#kg-cdi')==0);lugar(1,'#swp');t('[data-aba=anota]');g.locator('#kg-cdi').fill('4');g.locator('#kg-cdi').press('Tab');W()
    t('#nx');W(300)
    if g.locator('#call').is_visible():t('#jok');W(300)
    ok('foi para a etapa 2',J("JSON.parse(localStorage.trainsmart1u).s")==1);reabre();ok('reabre na etapa 2',J("JSON.parse(localStorage.trainsmart1u).s")==1 and T('#topo .pt1').startswith('Etapa 2'),T('#topo'))
    # pula as outras etapas, com o app fechado mais uma vez no caminho. Os fluxos completos, série por série, estão em fluxo-treinos-*.py
    for i in range(20):
        if g.locator('#done').is_visible():break
        if i==3:reabre()
        q=next((q for q in('#call:not([hidden]) #jok','#pula','#fin') if C(q) and g.locator(q).first.is_visible()),None)
        if not q:print('SEM BOTÃO',T('body')[:400]);break
        t(q);W(60)
    ok('finalizou',g.locator('#done').is_visible());l=S()['log'][-1];ok('na esteira, com distância e inclinação',l.get('es')==1 and l['c']['km']==3 and l['c'].get('inc')==4,l);t('#dc');ok('histórico diz que foi na esteira','esteira' in T(),T()[-600:])
    # ---- corrida: rua, esteira, fecha, volta para a rua e salva
    g=pg(semente=False,init=guarda({'log':[],'kg':ELE,'ela':{**ELA,'log':[]}},p='ela',pl=True));J("location.hash='corrida-1-1'");W();lugar(1,'#trc');reabre();ok('o lugar fica guardado',S().get('es') is True and C('#kg-ic')==1)
    t('[data-aba=reg]');g.locator('#kg-km').fill('6');g.locator('#kg-tp').fill('45:00');g.locator('#kg-ic').fill('2');lugar(0,'#trc');t('[data-aba=reg]');ok('mantém o digitado',g.locator('#kg-km').input_value()=='6' and C('#kg-ic')==0);lugar(1,'#trc');t('[data-aba=reg]');g.locator('#kg-ic').fill('2');t('#salva');W(400);l=S()['ela']['log'][-1];ok('salvou na esteira',l['es']==1 and l['inc']==2 and l['km']==6,l);J("location.reload()");W(500);ok('no histórico depois de reabrir','na esteira' in T())
    # ---- a tela volta para onde estava
    g=pg(semente=False,init=guarda({'log':[],'kg':ELE,'ela':{**ELA,'log':[]}},pl=True));J("scrollTo(0,300)");W();t('[data-t="1"]');W();g.go_back();W(300);ok('volta para a mesma altura',abs(J('scrollY')-300)<60,J('scrollY'))
    # rolagem que chega no meio da troca de tela não é guardada como posição da tela nova
    J("scrollTo(0,250)");W();J("(()=>{location.hash='dieta';dispatchEvent(new Event('scroll'))})()");W(300);ok('a tela nova abre no topo',J('scrollY')==0,J('scrollY'))
    print('ERROS',er)
