# inglês: nome de cada tipo de corrida no histórico, dieta e progresso, data da versão, guia em milhas; dica do ritmo leve e volta ao treino original
from apoio.app import app
from apoio.dados import guarda,ha,ELE,ELA
NOMES=['Leve de 6 km','Regenerativa de 4 km','Longa de 12 km','Progressivo de 8 km','5 km direto, forte','Tiros: 6 × 400 m','Tiros: 5 × 1 km','Ritmo: 3 × 2 km','Ritmo de meta: 2 × 3 km','4 km em ritmo forte','6 km em ritmo de meta','Prova de 10 km','10 km em 1 hora','10 km em 55 min','Corrida com amigos']
run=lambda i,nm=None,**x:{'p':'10','w':i//4,'r':i%4,'km':6,'min':46,'at':ha(1+i),**({'nm':nm} if nm else {}),**x}
EN=dict(lg='en',up='lb',ud='mi',pl=True)
with app(8222,boneco=False) as (b,pg,ok,er):
    t=lambda q:g.locator(q).first.click();J=lambda x:g.evaluate(x);S=lambda:J('JSON.parse(localStorage.trainsmart1)');H=lambda h:(J(f"location.hash='{h}'"),g.wait_for_timeout(200));T=lambda q='#app':g.locator(q).first.inner_text()
    for parte in range(0,15,5):
        n=NOMES[parte:parte+5];g=pg(semente=False,init=guarda({'log':[{'t':0,'at':ha(1)}],'kg':ELE,'ela':{**ELA,'log':[run(i,x) for i,x in enumerate(n)]}},p='ela',**EN));x=T();ok('corridas em inglês e milhas',not any(q in x for q in n if q!='Corrida com amigos') and x.count('3.7 mi in')>=5,x[-900:])
    ok('nome próprio fica como está','Corrida com amigos' in x);ok('escolha antiga passa para o cadastro',[S()['kg'].get('_'+k) for k in('lg','up','ud')]==['en','lb','mi'])
    for h in('dieta','sobre','ajustes','treino-1','ver-1','corrida-1-1'):H(h);ok('abre '+h,len(T())>100)
    # guia em milhas, até o fim, com o banco do artefato
    H('ajustes');g.locator('#kg-t10').fill('11');g.locator('#kg-t10').press('Tab');ok('ritmo sem os segundos',S()['ela']['lv']!=ELA['lv'],S()['ela']['lv'])
    # data da versão. O comentário que sai compensa o tamanho, para a cobertura cair nas mesmas posições
    def data(d):
        def antes(g):
            h=open('index.html').read();a=h.index("VDATA='")+7;f=h.index("'",a);dif=len(d)-(f-a);h=h[:a]+d+h[f:];c=h.index('// ',a);fim=h.index('\n',c);h=h[:fim]+' '*-dif+h[fim:] if dif<0 else h[:fim-dif]+h[fim:]
            g.route('**/index.html',lambda r:r.fulfill(body=h,content_type='text/html; charset=utf-8'))
        return antes
    for d,q in(('28 de dezembro de 2026','Dec 28, 2026'),('ontem','ontem')):g=pg(semente=False,antes=data(d),init=guarda({'log':[],'kg':ELE},**EN));H('sobre');ok('data da versão: '+q,q in T(),T())
    # ---- ritmo leve: mais lento que o combinado, e igual
    for m,q in((52,'Ajustar o leve'),(46,'')):
        g=pg(semente=False,init=guarda({'log':[],'kg':ELE,'ela':{**ELA,'log':[run(i*4,min=m,ef=0) for i in range(3)]}},p='ela',pl=True));ok('dica com '+str(m)+' min',(q in T()) if q else 'O seu corpo está dizendo' not in T(),T()[:600])
    # ---- troca o treino forte e volta ao original
    g=pg(semente=False,init=guarda({'log':[],'kg':ELE,'ela':{**ELA,'log':[]}},p='ela',pl=True));H('corrida-1-1')
    def troca(k):t('#trc');t(f'#swap [data-k="{k}"]');t('#swu');g.wait_for_timeout(200);return S()['ela'].get('tr')
    ok('treino trocado',troca('p')=={'10-0':'p'});ok('e de volta ao original',troca('')=={})
    print('ERROS',er)
