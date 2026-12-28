# cada campo e cada botão dos Ajustes, do treino e da corrida, digitado à mão; e o passo a passo com respostas erradas
from apoio.app import app
from apoio.dados import guarda,ha,ELE,ELA
with app(8215,boneco=False) as (b,pg,ok,er):
    S=lambda:g.evaluate("JSON.parse(localStorage.trainsmart1)");t=lambda q:g.locator(q).click()
    def poe(i,v):g.locator('#'+i).fill(v);g.locator('#'+i).press('Tab')
    def confere(campos,plano):
        for i,k,ruim,bom,fica in campos:
            poe(i,ruim);ok(f'{i} recusa {ruim}',g.locator(f'#{i}-e').inner_text()!='' and g.locator('#'+i).get_attribute('aria-invalid') is not None)
            poe(i,bom);v=S()[plano].get(k);ok(f'{i} aceita {bom}',str(v)==fica and g.locator(f'#{i}-e').inner_text()=='',v)
    # ---- treino
    g=pg(semente=False);t('[data-tab=ajustes]')
    poe('kg-no','Kim');ok('nome',S()['kg']['_nome']=='Kim')
    confere([('kg-p','_peso','20','80,5','80,5'),('kg-m','_meta','900','75','75'),('kg-a','_alt','50','170','170'),('kg-i','_id','7','30','30')],'kg')
    t('[data-sx=f]');t('[data-q="5"]');t('[data-ns="4"]');k=S()['kg'];ok('sexo, treinos e séries',(k['_sx'],k['_fq'],k['_ns'])==('f',5,4) and g.locator('[data-ns="4"]').get_attribute('aria-pressed')=='true')
    t('[data-th="1"]');ok('tema escuro',g.evaluate("document.documentElement.dataset.mode")=='dark');t('#mode');ok('e de volta pelo topo',g.evaluate("document.documentElement.dataset.mode")=='light');t('#mode');t('[data-th="0"]')
    # ---- corrida
    t('#who-ela');t('[data-tab=ajustes]');poe('kg-eno','Bia');ok('o nome vale para os dois planos',S()['kg']['_nome']=='Bia')
    confere([('kg-ep','kg','10','62','62'),('kg-ea','alt','10','165','165'),('kg-ei','id','3','29','29'),('kg-t10','lv','99','7:20','7:20'),('kg-vs','vs','900','29','29')],'ela')
    poe('kg-gt','5');ok('tempo de meta impossível',g.locator('#kg-gt-e').inner_text()!='');poe('kg-gt','5800');ok('tempo de meta',S()['ela']['gt']['10']=='58:00');poe('kg-gt','');ok('sem tempo, volta à estimativa',S()['ela']['gt']['10']=='' and g.locator('#kg-gt').input_value()!='')
    t('[data-gd="21"]');ok('outra distância',S()['ela']['gd']=='21');t('[data-fq="3"]');t('[data-sx=m]');ok('corridas por bloco e sexo',S()['ela']['fq']==3 and S()['kg']['_sx']=='m')
    # ---- inglês, libras e milhas
    t('[data-lg=en]');t('[data-up=lb]');t('[data-ud=mi]');g.wait_for_timeout(200)
    poe('kg-ep','150');ok('150 lb guardado em kg',S()['ela']['kg'].startswith('68'));poe('kg-ea','5');ok('altura de um número só',g.locator('#kg-ea').input_value()=='5' and g.locator('#kg-ea-e').inner_text()!='');poe('kg-ea','510');ok("510 vira 5'10",g.locator('#kg-ea').input_value()=="5'10" and S()['ela']['alt']=='178')
    poe('kg-t10','0');ok('ritmo por milha sem número',g.locator('#kg-t10-e').inner_text()!='');poe('kg-t10','1130');ok('ritmo por milha guardado por km',S()['ela']['lv']=='7:09',S()['ela']['lv']);poe('kg-vs','20');ok('20 mi guardado em km',S()['ela']['vs'].startswith('32'))
    poe('kg-t10','1190');ok('mais de 59 segundos',g.locator('#kg-t10-e').inner_text()!='');poe('kg-t10','1130')
    # ---- passo a passo: Enter, resposta inválida, voltar
    def passo(v,erro=False):
        g.locator('#kg-wz').fill(v);g.locator('#kg-wz').press('Enter')
        if erro:ok(f'passo a passo recusa {v!r}',g.locator('#callm').inner_text()!='')
    g=pg(semente=False);t('#pre');passo('Alex');passo('50',True);passo('',True);passo('180');passo('10',True);passo('96');t('[data-v=m]');t('#wzn');passo('5',True);passo('33');passo('40',True);t('#wzv');ok('voltar',g.locator('#kg-wz').input_value()=='33');t('#wzn');passo('84');t('[data-v="4"]');t('#wzn');t('#wzn');t('#wzf');ok('cadastro completo',S()['kg']['_fq']==4)
    g=pg(semente=False,init=guarda(p='ela'));t('#pre');passo('Bia');t('[data-v="10"]');t('#wzn');passo('99',True);passo('7:40');passo('1',True);passo('10000');passo('999',True);passo('20');t('[data-v="4"]');t('#wzn');passo('300',True);passo('165');passo('5',True);passo('62');t('[data-v=f]');t('#wzn');passo('2',True);passo('29');ok('primeira da fila',g.locator('#callb').inner_text().find('Primeira da fila')>0);t('#wzf');ok('corrida completa',S()['ela']['vs']=='20')
    # abrir a corrida pelo passo a passo, com um dado só faltando
    e={**ELA};e.pop('vs');g=pg(semente=False,init=guarda({'kg':ELE,'ela':e},p='ela'));t('#abre');passo('29');ok('leva à corrida',g.locator('#wzf').inner_text()=='Abrir a corrida');t('#wzf');ok('abriu',g.evaluate('location.hash').startswith('#corrida'))
    k={**ELE};k.pop('_meta');g=pg(semente=False,init=guarda({'kg':k}));g.locator('#start').click();g.locator('#start').click();passo('84');ok('leva ao treino',g.locator('#wzf').inner_text()=='Começar treino');t('#wzf');ok('começou',g.evaluate('location.hash')=='#treino-1')
    # planilha já concluída
    T=[{'p':'10','w':w,'r':r,'km':8,'min':60,'at':ha(100-w*7-r)} for w in range(12) for r in range(4)];g=pg(semente=False,init=guarda({'kg':ELE,'ela':{**e,'log':T}},p='ela'));t('#pre');passo('29');ok('planilha completa','completa' in g.locator('#callb').inner_text())
    print('ERROS',er)
