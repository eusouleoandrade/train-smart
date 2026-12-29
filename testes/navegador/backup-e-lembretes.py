# backup e lembretes que dão errado: arquivo grande, vazio ou antigo, compartilhar negado, navegador sem espaço
from apoio.app import app
from apoio.dados import guarda,ha,ELE,ELA
import json
CEL="navigator.canShare=()=>true;navigator.share=async d=>{window.enviou=d.title;if(window.nega)throw new Error('x')};"
with app(8216,boneco=False) as (b,pg,ok,er):
    S=lambda:g.evaluate("JSON.parse(localStorage.trainsmart1)");t=lambda q:g.locator(q).click();T=lambda q:g.locator(q).inner_text()
    arq=lambda x,n='b.json':g.locator('#bkr').set_input_files({'name':n,'mimeType':'application/json','buffer':x if isinstance(x,bytes) else json.dumps(x).encode()})
    # ---- lembrete de peso
    LOG=[{'t':0,'at':ha(9),'m':60,'k':400}]
    g=pg(semente=False,init=guarda({'log':LOG,'kg':ELE}));g.locator('#kg-lp').fill('9');t('#lps');ok('peso inválido',T('#lpe')!='' );g.locator('#kg-lp').fill('95');ok('o aviso some ao digitar',T('#lpe')=='');g.locator('#kg-lp').press('Enter');ok('Enter salva',S()['kg']['_peso']=='95')
    # ---- lembrete de backup: salvar, falhar, deixar para depois
    peso={**ELE,'_w':[{'at':ha(1),'kg':96}]}
    g=pg(semente=False,init=guarda({'log':LOG,'kg':peso})+CEL,has_touch=True,is_mobile=True);g.evaluate('nega=1');t('#bks');ok('compartilhar negado','não foi salvo' in T('#bke'));t('#bkn');ok('lembra amanhã',S()['bk']['no']>ha(.1) and g.locator('#bks').count()==0)
    t('[data-tab=ajustes]');t('#bks');ok('nos Ajustes também avisa','não foi salvo' in T('#bke'));g.evaluate('nega=0');t('#bks');g.wait_for_timeout(200);ok('backup pelo compartilhar do celular',g.evaluate("enviou").startswith('trainsmart-backup') and 'Backup feito' in T('#salvo') and 'Último backup' in T('#bku'))
    # ---- apagar tudo, com backup antes
    t('#zera');g.evaluate('nega=1');t('#jb');g.wait_for_timeout(100);ok('falhou o backup antes de apagar','não foi salvo' in T('#callm'));g.evaluate('nega=0');t('#jb');g.wait_for_timeout(100);ok('agora foi',T('#jb')=='Backup feito');t('#jok');ok('apagou',S()['log']==[] and S()['kg']=={})
    g.locator('[data-tab=ajustes]').click();t('#zera');ok('sem histórico, só os ajustes','Todos os ajustes' in T('#callb'));t('#jx')
    # ---- restaurar
    arq(b'x'*5_100_000);g.wait_for_timeout(200);ok('arquivo grande demais','não é um backup' in T('#bke'));arq(b'{');g.wait_for_timeout(100);ok('arquivo quebrado','não é um backup' in T('#bke'))
    g.evaluate("document.querySelector('#bkr').dispatchEvent(new Event('change'))");ok('fechar sem escolher não faz nada',not g.locator('#call').is_visible())
    arq({'app':'TrainSmart','S':{'log':[{'t':1,'at':ha(3),'es':1,'c':{'q':'cam','km':3,'min':30,'inc':4}}],'kg':ELE,'es':True,'ela':{**ELA,'log':[{'p':'10','w':0,'r':0,'km':6,'min':46,'es':1,'inc':1.5,'at':ha(2)}]}},'UA':{'1':{'s':1,'ok':{'0':1},'st':ha(.01)},'9':{}}});g.locator('#jok').click();g.wait_for_timeout(200)
    s=S();ok('backup sem data, e com esteira e inclinação',s['bk']['at']>ha(.1) and s['es'] is True and s['log'][0]['c']['inc']==4 and s['log'][0]['es']==1 and s['ela']['log'][0]['inc']==1.5);ok('treino em andamento volta',g.evaluate("JSON.parse(localStorage.trainsmart1ua)[1].ok[0]")==1)
    # ---- navegador que não deixa gravar
    g=pg(semente=False,init=guarda({'log':[],'kg':ELE}));g.evaluate("void(Storage.prototype.setItem=()=>{throw new Error('cheio')})");t('[data-tab=ajustes]');g.locator('#kg-i').fill('34');g.locator('#kg-i').press('Tab');ok('avisa que não salvou','não deixou salvar' in T('#salvo'))
    t('[data-tab=progresso]');ok('e no Progresso também','não deixou salvar' in T('#app'))
    # ---- dados de versões muito antigas: escolhas da dieta com 3 ou 4 refeições
    for d in([1,2,3],[1,2,0,3]):g=pg(semente=False,init=guarda({'log':[],'kg':ELE},d=d));t('[data-tab=dieta]');ok(f'dieta antiga com {len(d)}',g.locator('[data-m="0-4"]').get_attribute('aria-pressed')=='true')
    g=pg(semente=False,init=guarda({'log':[],'kg':ELE},u={'t':2,'s':3},ua={'2':{'t':2,'s':3}}));ok('treino antigo em andamento','Em andamento' in T('#app'))
    print('ERROS',er)
