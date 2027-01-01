# atividade livre, corrida ou caminhada, no lugar do treino ou da corrida do dia: registrar, corrigir, desmarcar, na rua e na esteira, sem mexer na sequência dos treinos
from apoio.app import app
from apoio.dados import ELE,ELA,guarda,ha
CEL=dict(has_touch=True,is_mobile=True)
def corrida(w,r,dias,**x):return {'p':'10','w':w,'r':r,'km':6,'min':46,'at':ha(dias),'nm':'Leve de 6 km',**x}
with app(8233,boneco=False) as (b,pg,ok,er):
    J=lambda x:g.evaluate(x);T=lambda q='#app':g.locator(q).first.inner_text();W=lambda n=200:g.wait_for_timeout(n);C=lambda q:g.locator(q).count();S=lambda:J('JSON.parse(localStorage.trainsmart1)');L=lambda:S()['ela']['log']
    def t(q):g.locator(q).first.tap();W(150)
    def poe(q,v):g.locator(q).fill(v);W(50)
    def abre(log=(),treinos=(),p='ele',lg='pt',ud='km',tam=(390,664),es=False,**ela):
        return pg(*tam,semente=False,init=guarda({'log':list(treinos),'kg':{**ELE,'_w':[{'at':ha(1),'kg':96}],'_lg':lg,'_ud':ud},'bk':{'at':ha(0)},**({'es':True} if es else {}),'ela':{**ELA,'log':list(log),**ela}},p=p,lg=lg,ud=ud),locale='pt-BR',**CEL)
    def fecha():t('#dc');W()
    cabe=lambda:J('document.documentElement.scrollWidth<=innerWidth')
    livre=lambda:[x for x in L() if x.get('liv')]
    # ---- modo Treino: conta como a meta de hoje, e o próximo treino não muda. Duas vezes seguidas
    g=abre();nome=T('.hero h1');ok('os dois botões',T('#start')=='Abrir treino' and T('#livre')=='Atividade livre' and cabe());ok('ainda sem meta cumprida',C('.mh')==0);g.screenshot(path='inicio.png')
    t('#livre');ok('explica o que conta','O Treino A continua' in T('.hero') and 'Meta de hoje' in T('#topo'),T('.hero'));ok('sem teclado e sem erro ao abrir',J("document.activeElement.tagName")!='INPUT' and 'opcional' in T('#rit') and C('#rit.err')==0);g.screenshot(path='registrar.png')
    t('#salva');ok('sem distância não salva',L()==[] and 'Coloque a distância' in T('#rit') and C('#rit.err')==1)
    poe('#kg-km','5');ok('só a distância já dá a conta',T('#lvs').startswith('5\n') and '–\nmin por km' in T('#lvs').replace('\n\n','\n') and '480' in T('#lvs') and C('#rit.err')==0,T('#lvs'));poe('#kg-tp','500');ok('tempo impossível','Isso daria' in T('#rit'),T('#rit'));t('#salva');ok('não salva com erro',L()==[]);poe('#kg-tp','2700');ok('ritmo','5:24' in T('#lvs') and not g.locator('#rit').is_visible(),T('#lvs'))
    t('[data-ef="1"]');t('[data-ef="1"]');t('[data-ef="2"]');poe('#kg-nc','orla');g.screenshot(path='preenchida.png');t('#salva');W(300)
    ok('comemora','Meta do dia cumprida' in T('#done') and '5 km em corrida livre. Em 27:00, a 5:24 por km. O Treino A continua' in T('#done'),T('#done'));g.screenshot(path='salva.png');fecha()
    l=L()[0];ok('registro',len(L())==1 and l['km']==5 and l['min']==27 and l['ef']==2 and l['nt']=='orla' and l['nm']=='Corrida livre' and l['p']==f"L{l['at']}" and (l['w'],l['r'])==(0,2) and 'es' not in l,l)
    ok('a sequência não anda',T('.hero h1')==nome and S()['log']==[]);ok('meta de hoje no Início','Meta de hoje cumprida com 5 km' in T('.mh'));ok('no histórico do Treino','Corrida livre' in T('#hist') and '5:24/km' in T('#hist'),T('#hist'));g.screenshot(path='inicio-cumprida.png')
    # na esteira, só para esta corrida
    t('#livre');ok('ontem só ao criar',C('[data-qd]')==2);ok('sem inclinação na rua',not g.locator('#kg-ic').is_visible());t('[data-lu="1"]');ok('inclinação na esteira',g.locator('#kg-ic').is_visible());poe('#kg-km','3');poe('#kg-tp','2000');poe('#kg-ic','40');ok('inclinação errada','0 a 15' in T('#rit'),T('#rit'));poe('#kg-ic','2');ok('velocidade','9\nkm/h' in T('#lvs').replace('\n\n','\n'),T('#lvs'));g.screenshot(path='esteira.png');t('#salva');W(300);ok('na velocidade','a 9 km/h' in T('#done'),T('#done'));fecha()
    l=L()[-1];ok('segunda, na esteira',len(livre())==2 and l['es']==1 and l['inc']==2 and 'es' not in S(),l);ok('soma do dia','8 km' in T('.mh'),T('.mh'))
    # voltar não registra nada; inclinação escondida não entra
    t('#livre');t('[data-lu="1"]');poe('#kg-ic','3');t('[data-lu="0"]');poe('#kg-km','2');t('#salva');fecha();ok('voltou para a rua','inc' not in L()[-1] and 'es' not in L()[-1] and 'min' not in L()[-1],L()[-1]);t('#livre');poe('#kg-km','9');t('#back');W(300);ok('voltar não salva',len(L())==3 and C('#livre')==1)
    # caminhada: mesmas telas, conta própria, fora dos números de corrida
    n=len(L());t('#livre');ok('abre em Corrida',J("document.querySelector('[data-at=\"0\"]').ariaPressed")=='true');t('[data-at="1"]');ok('vira caminhada',T('#salva')=='Salvar caminhada' and g.locator('#stage').get_attribute('aria-label')=='Caminhada');poe('#kg-km','4');poe('#kg-tp','2000');ok('ritmo de corrida não vale','Isso daria' in T('#rit'),T('#rit'));t('#salva');ok('e não salva',len(L())==n);poe('#kg-tp','4800');kc=T('#lvs').split('\n')[-2];ok('ritmo da caminhada','12:00' in T('#lvs'),T('#lvs'));g.screenshot(path='caminhada.png');t('#salva');W(300);ok('festa da caminhada','4 km em caminhada livre. Em 48:00' in T('#done') and 'de caminhada' in T('#done') and 'Primeira caminhada' in T('#done'),T('#done'));g.screenshot(path='caminhada-salva.png');fecha()
    l=L()[-1];ok('registro da caminhada',l['cam']==1 and l['liv']==1 and l['nm']=='Caminhada livre' and l['p']==f"L{l['at']}",l);ok('o treino não muda',T('.hero h1')==nome);ok('no histórico','Caminhada livre' in T('#hist') and '12:00/km' in T('#hist'),T('#hist'));g.locator('#hist [data-h]').first.tap();W();ok('corrigir caminhada',T('#callh')=='Corrigir caminhada' and 'sai do histórico' in T('#call'));t('#h-x');t('#h-x');W();ok('apagou a caminhada',len(L())==n)
    # a de ontem: entra no dia certo e não conta como a meta de hoje
    n=len(L());meta=T('.mh');t('#livre');t('[data-qd="1"]');ok('avisa que é a de ontem','Meta de ontem' in T('#topo'));t('[data-qd="0"]');ok('volta para hoje','Meta de hoje' in T('#topo'));t('[data-qd="1"]');poe('#kg-km','4');t('#salva');fecha();ok('fica no dia de ontem, antes das de hoje',len(L())==n+1 and J('new Date(JSON.parse(localStorage.trainsmart1).ela.log[0].at).toDateString()===new Date(new Date().setDate(new Date().getDate()-1)).toDateString()') and L()[0]['km']==4 and 'ontem' in T('#hist'),L());ok('meta de hoje igual',T('.mh')==meta)
    J("(()=>{const s=JSON.parse(localStorage.trainsmart1);s.ela.log.shift();localStorage.trainsmart1=JSON.stringify(s)})()");g.reload();W(700)
    # corrigir e apagar pelo histórico
    g.locator('#hist [data-h]').first.tap();W();ok('texto de apagar','sai do histórico' in T('#call') and 'Corrigir corrida' in T('#call'),T('#call'));poe('#h-k','2,5');t('#jok');W();ok('corrigiu',L()[-1]['km']==2.5 and len(L())==3,L());g.locator('#hist [data-h]').first.tap();W();t('#h-x');t('#h-x');W();ok('apagou',len(L())==2)
    # progresso: entra na semana, no mês e no histórico
    J("location.hash='progresso'");W(300);ok('semana','8' in T('#sem') and '2' in T('#sem'),T('#sem'));ok('mês','2 corridas' in T('#diaT'),T('#diaT'));ok('histórico completo','Corrida livre' in T());g.screenshot(path='progresso.png',full_page=True)
    # treino feito de verdade depois: a sequência segue normal
    J("location.hash=''");W();t('[data-m1="0"]');W(300);fecha();ok('o treino anda quando é marcado',T('.hero h1')!=nome and [x['t'] for x in S()['log']]==[0]);ok('as avulsas continuam',len(livre())==2)
    # ---- modo Corrida: ocupa a vez da corrida
    g=abre(p='ela');nome=T('.hero h1');vol=T('#app .rows >> xpath=preceding-sibling::h3');t('#livre');ok('diz o que substitui',f'No lugar de “{nome}”' in T('.hero') and 'Bloco 1 de 12' in T('#topo'),T('.hero'));g.reload();W(700);ok('recarregar mantém a tela',T('#salva')=='Salvar corrida');poe('#kg-km','4');poe('#kg-tp','3000');t('#salva');W(300);ok('comemora com a corrida que valeu','Meta do dia cumprida' in T('#done') and f'No lugar de “{nome}”' in T('#done'),T('#done'));fecha()
    l=L()[0];ok('ocupa a vez',(l['p'],l['w'],l['r'],l['liv'],l['km'],l['nm'])==('10',0,0,1,4,'Corrida livre'),l);ok('a próxima é a seguinte',T('.hero h1')!=nome);ok('meta de hoje','4 km' in T('.mh'));ok('na lista','Corrida livre' in T('.row.ok') and '4 km' in T('.row.ok .mn'),T('.row.ok'));ok('o volume do bloco é o planejado',T('#app .rows >> xpath=preceding-sibling::h3')==vol);g.screenshot(path='corrida-inicio.png')
    # abrir o registro, mudar e desmarcar
    t('[data-o="0"]');ok('abre preenchida',g.locator('#kg-km').input_value()=='4' and g.locator('#kg-tp').input_value()=='30:00' and T('#salva')=='Salvar mudanças' and 'Feita hoje' in T('#topo'));t('[data-lu="1"]');poe('#kg-ic','1,5');poe('#kg-nc','academia');t('#salva');W();l=L()[0];ok('mudou sem duplicar',len(L())==1 and l['es']==1 and l['inc']==1.5 and l['liv']==1 and l['nt']=='academia',l)
    t('[data-o="0"]');ok('volta preenchida na esteira',g.locator('#kg-ic').input_value()=='1,5' and g.locator('#kg-nc').input_value()=='academia');t('#tira');t('#jx');ok('cancelar mantém',len(L())==1);t('#tira');t('#jok');W();ok('desmarcou',L()==[] and T('.hero h1')==nome)
    # caminhada livre no lugar da corrida: cumpre a vez, aparece com o nome certo e pode virar corrida ao editar
    t('#livre');t('[data-at="1"]');poe('#kg-km','3');t('#salva');W(300);fecha();l=L()[0];ok('caminhada na vez da corrida',(l['p'],l['w'],l['r'],l.get('cam'),l['nm'])==('10',0,0,1,'Caminhada livre') and 'tr' not in S()['ela'] or '10-0-0' not in S()['ela']['tr'],l);ok('na lista com o nome',T('.row.ok h3')=='Caminhada livre' and T('.hero h1')!=nome);J("location.hash='progresso'");W(300);ok('fora dos quilômetros de corrida','1 caminhada' in T('#fz'),T('#fz'));J("location.hash=''");W()
    t('[data-o="0"]');ok('abre como caminhada',J("document.querySelector('[data-at=\"1\"]').ariaPressed")=='true');t('[data-at="0"]');t('#salva');W();ok('virou corrida',len(L())==1 and 'cam' not in L()[0] and L()[0]['nm']=='Corrida livre',L());t('[data-o="0"]');t('[data-at="1"]');t('#salva');W();t('[data-o="0"]');t('#tira');ok('pergunta certa','esta caminhada' in T('#call'));t('#jok');W();ok('voltou para a fila',L()==[])
    # a corrida já trocada por caminhada abre em Caminhada
    t('#abre');t('#trc');t('#swt [data-k="c"]');t('#swu');t('#back');W(300);t('#livre');ok('segue a troca',T('#salva')=='Salvar caminhada');t('#back');W(300);t('#abre');t('#trc');t('#swt [data-k=""]');t('#swu');t('#back');W(300)
    # pelo Trocar, com a troca de lugar; voltar mantém a planilha
    t('#abre');t('#trc');t('#swt [data-k="v"]');ok('prévia da opção','Atividade livre' in T('#swi h3') and 'No lugar de' in T('#swi') and cabe());g.screenshot(path='trocar.png');t('#swu');ok('abre o registro',T('#salva')=='Salvar corrida');t('#back');W(300);ok('a planilha não mudou',T('.hero h1')==nome and T('#abre')=='Abrir corrida')
    t('#abre');t('#trc');t('#swt [data-k="v"]');t('#swi [data-on="1"]');t('#swu');ok('na esteira',J("document.querySelector('[data-lu=\"1\"]').ariaPressed")=='true');poe('#kg-km','6');t('#salva');fecha();ok('salva na esteira',L()[0]['es']==1 and L()[0]['liv']==1,L())
    t('#abre');t('#trc');ok('cinco opções no treino forte',C('#swt [data-k]')==5 and cabe());g.screenshot(path='trocar-forte.png');t('#swu')
    J("location.hash='corrida-1-0'");W();ok('o endereço da corrida abre o registro livre',T('#salva')=='Salvar mudanças' and 'Atividade livre' in T('.hero h1'))
    # troca de plano no meio do registro
    J("location.hash='livre'");W();ok('avulsa por endereço','Meta de hoje' in T('#topo'));J("location.hash='livre-99-0'");W();ok('endereço errado vira avulsa','Meta de hoje' in T('#topo'))
    # endereço de uma corrida abre no plano certo, e um registro comum não vira livre
    g=abre([corrida(0,0,3)]);J("location.hash='livre-1-1'");W();ok('muda para a Corrida',J("localStorage.trainsmart1p")=='"ela"' and 'Bloco 1' in T('#topo'));J("location.hash='livre-1-0'");W();ok('registro comum continua comum',C('.abas')==1 and 'Feita' in T('#topo'));t('#trc');ok('sem a livre em um registro salvo',C('#swt [data-k="v"]')==0)
    J("location.hash='livre'");W();J("document.querySelector('[data-who=ele]').click()");W(300);ok('trocar de plano sai do registro',C('#start')==1)
    # sem nome no cadastro
    g=pg(semente=False,init=guarda({'log':[],'kg':{k:v for k,v in ELE.items() if k!='_nome'},'ela':ELA},p='ele'),locale='pt-BR',**CEL);t('#livre');poe('#kg-km','5');t('#salva');W(300);ok('sem nome',T('#palt')=='Meta do dia cumprida!',T('#palt'));fecha()
    # ---- não mexe no ritmo das leves
    g=abre([corrida(0,0,9,liv=1,min=30,ef=0),corrida(1,0,5,liv=1,min=30,ef=0),corrida(0,1,3,liv=1),corrida(0,3,1,liv=1)],p='ela');ok('sem dica de ritmo','O seu corpo' not in T());ok('ontem não foi treino forte nem longa',C('#sugd')==0);J("location.hash='progresso'");W(300);ok('fora do ritmo das leves','pelo menos 2 corridas' in T('#rtm'));ok('dentro dos quilômetros','24' in T('#fz'),T('#fz'))
    # ---- no dia da prova: a meta só é batida com a distância toda
    TUDO=[corrida(w,r,60-w*4-r) for w in range(12) for r in range(4) if (w,r)!=(11,3)]
    g=abre(TUDO,p='ela');t('#livre');poe('#kg-km','3');poe('#kg-tp','1500');t('#salva');W(300);ok('sem a distância, não bate a meta','Meta batida' not in T('#done') and 'Bloco 12 completo' in T('#done'),T('#done'));fecha()
    ok('planilha completa ainda aceita corrida livre','Planilha completa' in T('.hero') and T('#livre')=='Atividade livre');g.screenshot(path='planilha-completa.png');t('#livre');ok('avulsa depois da planilha','Meta de hoje' in T('#topo'));poe('#kg-km','7');t('#salva');fecha();ok('guardou avulsa',livre()[-1]['p'].startswith('L'),livre())
    g=abre(TUDO,p='ela');t('#livre');poe('#kg-km','10');poe('#kg-tp','5500');t('#salva');W(300);ok('com a distância e o tempo, bate','Meta batida' in T('#done'),T('#done'))
    # ---- inglês e milhas; celular pequeno; treino em andamento
    g=abre(lg='en',ud='mi',tam=(320,568),es=True);ok('cabe no celular pequeno',cabe() and T('#livre')=='Free activity');g.screenshot(path='pequeno-inicio.png');t('#livre');ok('em inglês',T('#salva')=='Save run' and 'Workout A is still next' in T('.hero') and cabe(),T());poe('#kg-km','3');poe('#kg-tp','3000');g.screenshot(path='pequeno.png');t('#salva');W(300);ok('salva em inglês','Daily goal met' in T('#done') and '3 mi free run' in g.locator('#dx').text_content(),T('#done'));fecha();ok('nome guardado em português',L()[0]['nm']=='Corrida livre' and abs(L()[0]['km']-4.83)<.01,L());ok('histórico em inglês','Free run' in T('#hist') and "Today's goal met with 3 mi" in T('.mh'),T('#hist'))
    g=abre(tam=(320,568));t('#start');t('#start');t('#pula');J("location.hash=''");W(300);ok('treino em andamento também cabe',T('#start')=='Continuar treino' and cabe());g.screenshot(path='andamento.png')
    print('ERROS',er)
