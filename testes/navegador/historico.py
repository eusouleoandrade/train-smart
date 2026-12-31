# corrigir e apagar registros no Progresso: treino, corrida e descanso, com a conta refeita e cada campo inválido recusado
from apoio.app import app
from apoio.dados import guarda,ha,ELE,ELA
import datetime,time
dia=lambda d:(datetime.datetime.fromtimestamp(time.time())-datetime.timedelta(days=d)).strftime('%Y-%m-%d')
A,B,C1,E1,F1,G1=ha(3),ha(4),ha(5),ha(6),ha(7),ha(8);R1,R2,R3=ha(2),ha(9),ha(10);D1=ha(1)
LOG=[{'t':0,'at':G1,'pu':[0],'es':1,'m':60,'k':400,'c':{'q':'cam','km':3}},{'t':0,'at':F1,'pu':[0],'m':60,'k':400},{'t':1,'at':E1,'es':1,'c':{'q':'cam','km':3}},{'t':1,'at':C1,'es':1,'c':{'q':'cam','km':3,'min':30,'inc':2},'m':70,'k':500,'ex':{'su':{'r':[12,13,6],'kg':10}}},{'t':0,'at':B,'pu':[0,2],'m':60,'k':400,'d':55},{'t':0,'at':A,'d':50}]
COR=[{'p':'10','w':0,'r':0,'km':6,'min':46,'es':1,'inc':1.5,'at':R3},{'p':'10','w':0,'r':1,'km':6,'es':1,'at':R2},{'p':'10','w':0,'r':3,'km':11.5,'min':91,'at':R1}]
with app(8213,boneco=False) as (b,pg,ok,er):
    def abre(dados,**k):
        global g
        g=pg(semente=False,init=guarda(dados,**k));g.locator('[data-tab=progresso]').click();g.wait_for_timeout(200)
    J=lambda x:g.evaluate(x);S=lambda:J("JSON.parse(localStorage.trainsmart1)");msg=lambda:g.locator('#callm').inner_text()
    def edita(q,at):g.locator(f'[data-h="{q}:{at}"]').first.click()
    def salva():g.locator('#jok').click()
    def poe(**k):[g.locator('#h-'+i).fill(v) for i,v in k.items()]
    reg=lambda at:next(l for l in S()['log'] if l['at']==at)
    cor=lambda at:next(l for l in S()['ela']['log'] if l['at']==at)
    abre({'log':LOG,'kg':{k:v for k,v in ELE.items() if k!='_peso'},'ela':{'log':COR},'ds':{'ele':[D1]}})
    # ---- recusas
    edita('t',A);poe(d='');salva();ok('sem dia','dia' in msg());poe(d=dia(-2));salva();ok('dia no futuro','futuro' in msg());poe(d=dia(3),m='900');salva();ok('duração fora','1 e 600' in msg());poe(m='50',ck='99');salva();ok('distância fora','distância' in msg());poe(ck='');g.locator('#jx').click()
    # ---- cardio pulado que passa a contar
    edita('t',B);ok('mostra o que pulou',g.locator('#h-ck').get_attribute('placeholder')=='Pulado' and 'Pulou:' in g.locator('#callb').inner_text());poe(ct='30:00');salva();l=reg(B);ok('com tempo, o cardio deixa de ser pulado',l['pu']==[2] and l['c']['min']==30 and l['k']>400)
    edita('t',F1);poe(ck='4');salva();l=reg(F1);ok('só com distância também','pu' not in l and l['c']['km']==4 and l['m']>60)
    edita('t',G1);poe(ck='');salva();l=reg(G1);ok('tirar a distância de um pulado','c' not in l and l['k']==400)
    # ---- esteira e séries anotadas
    edita('t',C1);ok('mostra inclinação e repetições',g.locator('#h-i').input_value()=='2' and '13+' in g.locator('#callb').inner_text() and 'até 6' in g.locator('#callb').inner_text());poe(i='4');salva();ok('mais inclinação, mais calorias',reg(C1)['c']['inc']==4 and reg(C1)['k']>500)
    edita('t',E1);ok('sem inclinação, campo vazio',g.locator('#h-i').input_value()=='');poe(ck='');salva();ok('sem cardio anotado, vale a média','c' not in reg(E1))
    # ---- mudar o treino feito e o dia, na mesma hora de outro registro
    edita('t',C1);g.locator('[data-ht="2"]').click();salva();ok('trocar o treino tira as séries do outro',reg(C1)['t']==2 and 'ex' not in reg(C1))
    edita('t',A);poe(d=dia(4));salva();ats=[x['at'] for x in S()['log']];ok('mesma hora de outro registro: não se sobrepõem',len(ats)==len(set(ats))==6 and A not in ats)
    # ---- descanso
    edita('d',D1);poe(d=dia(12));salva();ok('descanso muda de dia',S()['ds']['ele'][0]<ha(11));edita('d',S()['ds']['ele'][0]);g.locator('#h-x').click();ok('pede confirmação',g.locator('#h-x').inner_text()=='Toque de novo para apagar' and len(S()['ds']['ele'])==1);g.locator('#h-x').click();ok('descanso apagado',S()['ds']['ele']==[])
    # ---- corrida, com o Progresso refeito
    g.locator('#who-ela').click();g.wait_for_timeout(200);tot=lambda:g.locator('#fz').inner_text();antes=tot()
    edita('r',R1);poe(k='0');salva();ok('distância zero','distância' in msg());poe(k='11,5',t='5:00');salva();ok('ritmo impossível','tempo' in msg());poe(t='');salva();ok('corrida sem tempo','min' not in cor(R1))
    edita('r',R3);ok('esteira mostra a inclinação',g.locator('#h-i').input_value()=='1,5');poe(i='90');salva();ok('inclinação fora','inclinação' in msg().lower());poe(i='');salva();ok('inclinação apagada','inc' not in cor(R3))
    edita('r',R2);ok('sem inclinação na esteira',g.locator('#h-i').input_value()=='' and g.locator('#h-t').input_value()=='');poe(k='8',t='1:00:00');salva();ok('a soma acompanha',tot()!=antes and '25,5' in tot())
    edita('r',R2);g.locator('#h-x').click();g.locator('#h-x').click();ok('corrida apagada, e a soma cai',len(S()['ela']['log'])==2 and '17,5' in tot())
    # ---- listas longas e desfazer
    abre({'log':[{'t':i%5,'at':ha(i+1),'m':60,'k':400} for i in range(14)][::-1],'kg':ELE,'ds':{'ele':[ha(.5)]}})
    ok('10 à vista',g.locator('[data-h]:visible').count()==10);g.locator('[data-mais]').click();ok('e o resto a pedido',g.locator('[data-h]:visible').count()==15 and g.locator('[data-mais]').count()==0)
    g.locator('#undo').click();g.locator('#jok').click() if g.locator('#call').is_visible() else None;ok('desfez o descanso',S()['ds']['ele']==[]);g.locator('#undo').click();g.locator('#jok').click() if g.locator('#call').is_visible() else None;ok('desfez o treino',len(S()['log'])==13)
    print('ERROS',er)
