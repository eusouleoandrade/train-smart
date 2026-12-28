# Progresso em situações menos comuns: metas, pesagens, semanas e meses sem registro, planilha concluída, em português e em inglês
from apoio.app import app
from apoio.dados import guarda,ha,ELE,ELA
with app(8214,boneco=False) as (b,pg,ok,er):
    def abre(dados,**k):
        global g
        g=pg(semente=False,init=guarda(dados,**k));g.locator('[data-tab=progresso]').click();g.wait_for_timeout(200)
    T=lambda q:g.locator(q).inner_text();S=lambda:g.evaluate("JSON.parse(localStorage.trainsmart1)")
    ele=lambda **k:{'kg':{**ELE,**k}}
    # ---- o que a projeção diz em cada caso
    for nome,kg,diz in[('sem peso',{'_peso':''},'Quanto tempo'),('meta baixa',{'_meta':'50'},'baixa demais'),('na meta',{'_peso':'84'},'chegou à meta'),('gasto igual ao que come',{'_peso':'60','_meta':'52','_alt':'160','_id':'100','_fq':2,'_sx':'f'},'fica longe'),('perto da meta',{'_peso':'84,6'},'mês')]:
        abre(ele(**kg));ok(nome,diz in T('#ph'),T('#ph'));
    abre(ele(_peso='160',_meta='110',_fq=6),lg='en',up='lb');ok('muito peso a perder, em lb','lb' in T('#ph') and g.locator('#chart text').count()>5 and g.locator('#et li').count()>5);ok('déficit alto avisa','1,000' in T('#dn') or '1.000' in T('#dn'))
    abre(ele(_peso='160',_meta='110'));ok('muito peso a perder, em kg','110 kg' in T('#ph'))
    abre(ele(_peso='89',_meta='85'));ok('marcos de 1 em 1 kg',g.locator('#et li').count()==4)
    # ---- pesagens
    abre({'kg':{k:v for k,v in ELE.items()}});g.locator('#kg-n').fill('9');g.locator('#add').click();ok('peso inválido não entra','_w' not in S()['kg'] and g.evaluate('document.activeElement.id')=='kg-n')
    for v in('95','94'):g.locator('#kg-n').fill(v);g.locator('#add').click()
    def desfaz():
        g.locator('#del').click()
        if g.locator('#call').is_visible():g.locator('#jok').click()
    desfaz();ok('desfaz a última e volta à anterior',S()['kg']['_peso']=='95');desfaz();ok('desfaz a primeira',S()['kg']['_w']==[] and not g.locator('#del').is_visible())
    # ---- cargas que sobem e que descem
    abre({**ele(),'hc':{'su':[{'at':ha(9),'kg':12},{'at':ha(2),'kg':14}],'ro':[{'at':ha(9),'kg':10},{'at':ha(1),'kg':8}]}});ok('carga subiu e desceu','+2 kg' in g.locator('#app').inner_text() and '−2 kg' in g.locator('#app').inner_text())
    # ---- semana e mês vazios, para trás
    L=[{'t':0,'at':ha(1),'m':60,'k':400,'c':{'q':'cam','km':3}},{'t':1,'at':ha(1.01),'m':60,'k':400}]
    abre({**ele(),'log':L,'ela':{'log':[{'p':'10','w':0,'r':0,'km':6,'min':40,'at':ha(1.2)}]}});d=g.locator('[data-dia]').first
    if d.count():d.click();ok('dia com distância e sem','km' in T('#diaT'))
    else:g.locator('[data-ms="-1"]').click();g.locator('[data-dia]').first.click();ok('dia com distância e sem','km' in T('#diaT'))
    for _ in range(12):g.locator('[data-sm="-1"]').click();ok('semana anterior',' a ' in T('#sem [role=status]') )
    ok('semana sem nada','Nada registrado nessa semana' in T('#sem'));g.locator('[data-ms="-1"]').click();g.locator('[data-ms="-1"]').click();ok('mês sem nada','Nada registrado neste mês' in T('#mes'))
    abre({**ele(),'log':L},lg='en');[g.locator('[data-sm="-1"]').click() for _ in range(6)];ok('semanas em inglês',' to ' in T('#sem [role=status]'))
    # ---- corrida: planilha concluída e gráfico de ritmo com 2 pontos
    TUDO=[{'p':'10','w':w,'r':r,'km':8,'min':60,'at':ha(100-w*7-r)} for w in range(12) for r in range(4)]
    abre({**ele(),'ela':{**ELA,'log':TUDO}},p='ela');ok('planilha concluída','concluída' in T('#ph') and '48 corridas' in T('#ps'));g.locator('[data-tab=dieta]').click();ok('água sem próxima corrida','por dia' in T('#agua'))
    abre({'kg':{**ELE,'_meta':''},'ela':{**ELA,'log':[]}},p='ela');ok('sem corridas ainda','aparece aqui' in T('#fz'))
    for nome,kg in(('comida perto do gasto',{'_peso':'80','_meta':'78','_alt':'170'}),('comida acima do gasto',{'_peso':'50','_meta':'','_alt':'150','_id':'90','_sx':'f'}),('comida bem abaixo',{'_peso':'140','_meta':'','_alt':'190','_id':'20'}),('emagrecer, com pouco',{'_peso':'100','_meta':'80'}),('emagrecer, com muito',{'_peso':'170','_meta':'100','_alt':'200','_id':'18'})):
        abre({'kg':{**ELE,**kg},'ela':{'log':[]}},p='ela');ok(nome,len(T('#en'))>20,T('#en'))
    print('ERROS',er)
