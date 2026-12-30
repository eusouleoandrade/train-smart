# caminhada no lugar da corrida: trocar, registrar, corrigir, desmarcar e voltar para a corrida, sem mexer nos números de corrida
from apoio.app import app
from apoio.dados import ELE,ELA,guarda,ha
CEL=dict(has_touch=True,is_mobile=True)
def corrida(w,r,dias,**x):return {'p':'10','w':w,'r':r,'km':6,'min':46,'at':ha(dias),'nm':'Leve de 6 km',**x}
with app(8232,boneco=False) as (b,pg,ok,er):
    J=lambda x:g.evaluate(x);T=lambda q='#app':g.locator(q).first.inner_text();W=lambda n=200:g.wait_for_timeout(n);C=lambda q:g.locator(q).count();L=lambda:J('JSON.parse(localStorage.trainsmart1).ela.log');TR=lambda:J('JSON.parse(localStorage.trainsmart1).ela.tr||{}')
    def t(q):g.locator(q).first.tap();W(150)
    def abre(log=(),lg='pt',ud='km',**ela):
        return pg(semente=False,init=guarda({'log':[],'kg':{**ELE,'_w':[{'at':ha(1),'kg':96}],'_lg':lg,'_ud':ud},'bk':{'at':ha(0)},'ela':{**ELA,'log':list(log),**ela}},p='ela',lg=lg,ud=ud),locale='pt-BR',**CEL)
    def troca(k,lugar=None):
        t('#trc');t(f'#swt [data-k="{k}"]')
        if lugar is not None:t(f'#swi [data-on="{lugar}"]')
        t('#swu')
    def fecha():
        if g.locator('#done').is_visible():t('#dc')
        if not g.locator('#app .rows').count():J("location.hash=''")
        W()
    cabe=lambda:g.evaluate('document.documentElement.scrollWidth<=innerWidth')
    # ---- o fluxo inteiro, com toques, a partir do Início; duas vezes seguidas
    g=abre();ok('começa com a corrida',T('#abre')=='Abrir corrida');nome=T('.hero h1');vol=T('#app .rows >> xpath=preceding-sibling::h3')
    t('#abre');t('#trc');ok('a caminhada é uma opção',C('#swt [data-k]')==2 and 'Caminhada' in T('#swt'));t('#swt [data-k="c"]');ok('mostra o que é','Caminhada de' in T('#swi h3') and cabe());g.screenshot(path='trocar.png');t('#swu')
    ok('a tela vira caminhada',T('.tit h1').startswith('Caminhada de'));ok('orientações de caminhada','Passos rápidos' in T() and 'conversar' not in T('[data-p=como]'));ok('botão de registrar',T('#salva')=='Registrar caminhada');g.screenshot(path='caminhada.png')
    g.reload();W(700);ok('fechar e abrir mantém a troca',T('.tit h1').startswith('Caminhada de'));t('#back');fecha();ok('o Início mostra a caminhada','róxima caminhada' in T('.hero') and T('#abre')=='Abrir caminhada');ok('o volume do bloco é o da corrida',T('#app .rows >> xpath=preceding-sibling::h3')==vol);g.screenshot(path='inicio.png')
    t('#abre');t('[data-aba=reg]');planejado=g.locator('#kg-km').input_value();ok('distância da caminhada já preenchida',0<float(planejado.replace(',','.'))<=6)
    g.locator('#kg-km').fill('4');g.locator('#kg-tp').fill('20:00');ok('ritmo de corrida não vale','Isso daria' in T('#rit'));t('#salva');ok('e não salva',L()==[]);g.locator('#kg-tp').fill('48:00');ok('conta de caminhada','kcal' in T('#rit') and '12:00' in T('#rit') and 'planejado' not in T('#rit'),T('#rit'));t('[data-ef="0"]');g.screenshot(path='registrar.png');t('#salva');W(300)
    ok('comemora','Caminhada salva' in T('#done') and '1 caminhada' in T('#done').replace('\n',' '),T('#done'));g.screenshot(path='salva.png');fecha();l=L();ok('registrou',len(l)==1 and l[0]['cam']==1 and l[0]['km']==4 and l[0]['min']==48 and l[0]['ef']==0 and l[0]['nm'].startswith('Caminhada de'),l);ok('no histórico','Caminhada de' in T('#hist') and '12:00/km' in T('#hist'),T('#hist'));ok('a próxima é a corrida seguinte',T('#abre')=='Abrir corrida' and T('.hero h1')!=nome)
    t('#abre');t('#trc');ok('no treino forte, as opções são quatro',C('#swt [data-k]')==4 and cabe());g.screenshot(path='trocar-forte.png');t('#swt [data-k="c"]');t('#swi [data-on="1"]');t('#swu');ok('na esteira',C('#kg-ic')==1 and 'Calorias na esteira' in T() and '1% de inclinação para' not in T());t('[data-aba=reg]');g.locator('#kg-tp').fill('3500');g.locator('#kg-ic').fill('4');t('#salva');W(300);fecha();l=L()[-1];ok('segunda caminhada, na esteira',l['cam']==1 and l['es']==1 and l['inc']==4 and str(l['km']).replace('.',',')==T('#hist li b').split(' de ')[1].split(' ')[0],l)
    # ---- progresso: fora dos números de corrida, dentro da semana e do mês
    J("location.hash='progresso'");W(300);ok('resumo só de caminhadas','2 caminhadas' in T('#fz') and 'Quando você registrar' in T('#fz'),T('#fz'));ok('semana','atividades' in T('#sem'),T('#sem'));ok('mês','2 caminhadas' in T('#diaT') and 'corrida' not in T('#diaT') and 'Corrida e caminhada' in T('#mes'),T('#diaT'));ok('fora do ritmo das leves','pelo menos 2 corridas' in T('#rtm'));g.screenshot(path='progresso.png',full_page=True)
    # ---- corrigir e desmarcar
    J("location.hash=''");W();g.locator('#hist [data-h]').last.tap();W();ok('corrigir caminhada',T('#callh')=='Corrigir caminhada');g.locator('#h-t').fill('10:00');t('#jok');ok('ritmo impossível','Confira o tempo' in T('#callm'));g.locator('#h-t').fill('1:10');g.locator('#h-k').fill('3');t('#jok');ok('corrigiu',L()[0]['min']==70 and L()[0]['cam']==1,L()[0])
    t('[data-r="0"]');ok('com anotações, abre o registro',T('.tit h1').startswith('Caminhada') and 'Feita' in T('#topo'));t('#tira');ok('pergunta certa','esta caminhada' in T('#call'));t('#jok');W();ok('voltou para a fila',len(L())==1 and T('#abre')=='Abrir caminhada')
    # marcar pelo círculo, sem abrir
    t('[data-r="0"]');fecha();ok('pelo círculo',any(x['r']==0 and x.get('cam')==1 for x in L()));t('[data-r="0"]');ok('desmarcar pelo círculo','esta caminhada' in T('#call'));t('#jok')
    # ---- voltar para a corrida, sem levar a distância da caminhada
    t('#abre');troca('');ok('volta para a corrida',T('.tit h1')==nome and '10-0-0' not in TR(),TR());t('[data-aba=reg]');ok('distância da corrida',g.locator('#kg-km').input_value()!=planejado);g.locator('#kg-km').fill('7');troca('c');t('[data-aba=reg]');ok('o que foi digitado fica',g.locator('#kg-km').input_value()=='7')
    # ---- registro já salvo: vira caminhada só ao salvar, e o contrário
    g=abre([corrida(0,0,3)]);t('[data-r="0"]');troca('c');ok('ainda é corrida','cam' not in L()[0] and '10-0-0' not in TR() and g.locator('#kg-tp').is_visible());g.locator('#kg-km').fill('4');t('#salva');W();ok('virou caminhada',L()[0].get('cam')==1 and TR().get('10-0-0')=='c' and L()[0]['nm'].startswith('Caminhada'),L());t('[data-r="0"]');troca('');t('#salva');W();ok('virou corrida',len(L())==1 and 'cam' not in L()[0] and '10-0-0' not in TR() and L()[0]['nm'].startswith('Leve'),L())
    # ---- treino forte: caminhada e depois outro jeito de fazer
    J("location.hash='corrida-2-1'");W();troca('c');troca('d');ok('direto',TR()=={'10-1':'d'},TR());troca('c');troca('');ok('original',TR()=={},TR())
    # ---- junto com corridas, os totais não se misturam
    g=abre([corrida(0,0,5),corrida(0,1,4),corrida(0,2,3)]);t('#abre');troca('c');t('#salva');t('#salva');W(300);ok('completa o bloco','Bloco 1 completo' in T('#done'),T('#done'));ok('só os km de corrida','18' in T('#done') and '3\n' in T('#done'),T('#done'));fecha();J("location.hash='progresso'");W(300);ok('totais separados','18' in T('#fz') and '1 caminhada,' in T('#fz') and '3 corridas' in T('#ps'),T('#fz')+T('#ps'))
    # ---- caminhar no dia da prova não bate a meta
    TUDO=[corrida(w,r,60-w*4-r) for w in range(12) for r in range(4) if (w,r)!=(11,3)]
    g=abre(TUDO);t('#abre');troca('c');t('[data-aba=reg]');g.locator('#kg-tp').fill('55:00');t('#salva');W(300);ok('sem meta batida','Meta batida' not in T('#done') and 'Bloco 12 completo' in T('#done'),T('#done'))
    # ---- inglês e milhas; celular pequeno
    g=abre(lg='en',ud='mi');t('#abre');troca('c');ok('em inglês','mi walk' in T('.tit h1') and T('#salva')=='Log walk' and cabe(),T());t('#salva');t('#salva');W(300);ok('salva em inglês','Walk saved' in T('#done'),T('#done'));fecha();ok('histórico em inglês','mi walk' in T('#hist'),T('#hist'))
    print('ERROS',er)
