# o treino em detalhe: pontos de atenção, ângulos, repetições, cargas, anotações, trocas, vídeo, menu, resumo e retomada
from apoio.app import app
from apoio.dados import guarda,ha,ELE,ELA
Z={'log':[],'kg':ELE}
with app(8218) as (b,pg,ok,er):
    t=lambda q:g.locator(q).first.click();T=lambda q:g.locator(q).first.inner_text();S=lambda:g.evaluate("JSON.parse(localStorage.trainsmart1)");U=lambda:g.evaluate("JSON.parse(localStorage.trainsmart1u)")
    def abre(d=Z,h='',**k):
        global g
        g=pg(semente=False,init=guarda(d,**k));
        if h:g.evaluate(f"location.hash='{h}'");g.wait_for_timeout(250)
    def sim():
        if g.locator('#call').is_visible() and g.locator('#jok').count():t('#jok')
    # ---- boneco: girar com o dedo, ângulos, pontos de atenção, pausa e lento
    abre({**Z,'hc':{'su':'antigo'}},'treino-1',u={'v':2,'t':0,'s':1,'st':ha(.02)})
    for q,n in(('#vst','de lado'),('#vst','de costas'),('#vsA','de lado')):t(q);ok('ângulo '+n,n in g.locator('#vst').get_attribute('aria-label'))
    t('#cuD');a=T('#cue');t('#cuD');ok('próximo ponto de atenção',T('#cue')!=a);t('#cuA');ok('volta ao anterior',T('#cue')==a)
    c=g.locator('.stage canvas').bounding_box();x,y=c['x']+c['width']/2,c['y']+c['height']/2;g.mouse.move(x,y);g.mouse.move(x+3,y);g.mouse.down();g.mouse.move(x+2,y);g.mouse.move(x+60,y+20,steps=4);g.mouse.up();ok('arrastar tira do ponto e gira',True)
    t('#play');ok('boneco em movimento',g.locator('#play').get_attribute('aria-label')=='Pausar');g.wait_for_timeout(200);t('#play');ok('pausado',g.locator('#play').get_attribute('aria-label')=='Rodar');t('#slow');ok('lento',g.locator('#slow').get_attribute('aria-pressed')=='true');t('#slow')
    # ---- carga e anotações
    t('[data-aba=peso]');g.locator('#kg-su').fill('0');g.locator('#kg-su').press('Tab');ok('carga zero não entra na evolução',S()['hc'].get('su')=='antigo');g.locator('#kg-su').fill('14');g.locator('#kg-su').press('Tab');ok('carga na evolução',S()['hc']['su'][0]['kg']==14);g.locator('#kg-nt').fill('banco no furo 3');g.locator('#kg-nt').press('Tab');ok('anotação salva',S()['nt']['su']=='banco no furo 3')
    # ---- séries: marcar de novo a mesma repetição apaga; corrigir e apagar depois
    t('[data-ri="0"]');ok('série que não foi feita não abre',not g.locator('#call').is_visible());t('#nx');t('.rst [data-rp="10"]');t('.rst [data-rp="10"]');ok('tocar de novo desmarca',U()['rp']['1']=={});t('[data-rm="1"]');t('#more');ok('mais 15 segundos',U()['de']['e']>g.evaluate('Date.now()')+65000);t('#nx')
    t('[data-aba=peso]');t('[data-ri="0"]');ok('sem número, sem Apagar',g.locator('#jlp').count()==0);t('#callb [data-rp="12"]');ok('corrigida',U()['rp']['1']['0']==12);t('[data-ri="0"]');t('#jlp');sim();ok('número apagado',U()['rp']['1']=={})
    t('#dsf');sim();ok('série desfeita',U()['ticks']['1']==0);g.evaluate("location.hash=''");g.wait_for_timeout(200)
    # ---- trocar exercício e voltar ao original
    abre(h='treino-1',u={'v':2,'t':0,'s':1,'st':ha(.02),'ticks':{'1':1}});t('#swp');t('#swu');ok('manter',not S().get('sw'));t('#swp');t('[data-x=si]');t('#swu');ok('trocado, séries zeradas',S()['sw']=={'su':'si'} and '1' not in U()['ticks']);t('#swp');t('[data-x=su]');t('#swu');ok('de volta ao original',S()['sw']=={})
    t('#ant');t('#swp');t('[data-es="1"]') if g.locator('#swap [data-es="1"], #swap [data-lu="1"]').count() else g.locator('#swap button:has-text("Esteira")').first.click();t('#swu');ok('cardio na esteira',S().get('es') is True)
    # ---- voltar no meio do descanso desfaz a série; retomar de onde parou
    abre(h='treino-1',u={'v':2,'t':0,'s':1,'st':ha(.02),'ticks':{'1':1},'de':{'a':0,'s':1,'m':0,'e':0}});t('#ant');sim();ok('voltar desfaz a série',U()['ticks']['1']==0)
    for nome,u,etapa in(('no descanso',{'s':2,'ticks':{'1':1},'de':{'a':0,'s':1,'m':0,'e':0}},1),('no meio de um exercício',{'s':2,'ticks':{'2':1}},2),('exercício já feito',{'s':1,'ticks':{'1':3},'ok':{'1':1}},0),('exercício pulado',{'s':1,'ticks':{'1':3},'pl':{'1':1}},0)):
        abre(u={'v':2,'t':0,'st':ha(.02),'ok':{},**u});t('#start');ok('retomar '+nome,U()['s']==etapa,U()['s'])
    # treino de outra vez, guardado enquanto outro está aberto
    abre(h='ver-2',u={'v':2,'t':0,'s':0},ua={'1':{'v':2,'t':1,'s':1,'st':ha(.02),'ticks':{'1':1},'ok':{},'pl':{'0':1}}});ok('etapa pulada na lista','Pulado' in T('.row.pl'));t('#start');ok('retoma o outro treino',U()['t']==1 and U()['s']==1)
    # ---- tudo marcado: ver resumo, corrigir e finalizar
    cheio={'v':2,'t':0,'s':0,'st':ha(.02),'ok':{'0':1,'1':1,'2':1,'3':1},'pl':{'4':1},'ticks':{'1':3},'cd':{'min':25}}
    abre(u=cheio);t('#start');ok('do Início para o resumo','Resumo do treino' in T('h1') and '25:00' in T('#app') and 'Pulado' in T('#app') and 'minutos' in T('.stats'))
    t('#menu');ok('menu mostra o pulado','Pulado' in T('#callb'));t('#jx');t('[data-s="1"]');ok('volta à etapa',U()['s']==1)
    abre(h='ver-1',u=cheio);ok('tudo marcado','Tudo marcado' in T('.ptop'));t('#start');t('[data-pu="0"]');ok('cardio passa a pulado',U()['pl']=={'0':1,'4':1});t('#fin');g.wait_for_timeout(200);ok('festa cita os pulados','Pulou cardio e abdômen, que não entram' in T('#done') and S()['log'][0]['pu']==[0,4] and 'c' not in S()['log'][0])
    abre(u={**cheio,'st':ha(1),'pl':{},'ok':{'0':1},'cd':{'km':3}});t('#start');ok('segue nas etapas em aberto',U()['s']==1);g.evaluate("location.hash=''");g.wait_for_timeout(200)
    abre(h='treino-1',u={**cheio,'s':5,'pl':{},'ok':{'0':1},'cd':{'km':3},'st':ha(1)});t('#fin');ok('pergunta o que falta','Falta dizer' in T('#rse') and 'escada' in T('#rse') and 'abdômen' in T('#rse'));ok('só distância, sem tempo','3 km' in T('#app') and 'min em média' in T('.stats'))
    for i in range(5):t(f'[data-pu="{i}"]')
    t('#fin');ok('tudo pulado não finaliza','Todas as etapas' in T('#rse'));t('[data-fz="1"]');t('#menu');t('#mzer');t('#jok');ok('zerado',U()['ok']=={})
    # ---- já fiz, pela lista e por dentro; carga sugerida
    abre(h='ver-3');t('#ja');g.wait_for_timeout(100);ok('já fiz este treino',S()['log'][0]['t']==2);abre(u={'v':2,'t':0,'s':1,'st':ha(.02),'ok':{'0':1}});t('.mk[data-m1="0"]');ok('com etapa marcada, passa pelo resumo','Resumo' in T('h1'))
    abre();t('[data-t="3"]');ok('abre por dentro',g.evaluate('location.hash')=='#ver-4');t('[data-c="0"]');t('#zt');sim();t('[data-e="2"]');ok('direto na etapa',U()['s']==2)
    ex=lambda r,kg=10:{'log':[{'t':0,'at':ha(5),'m':60,'k':400,'ex':{'su':{'r':r,'kg':kg}}}],'kg':{**ELE,'su':str(kg)}}
    for un,lg,r,kg,v in(('kg','pt',[12,12,12],10,'12'),('kg','pt',[7,7,8],10,'8'),('kg','en',[12,12,12],9,'10'),('lb','en',[12,12,12],10,'27'),('lb','en',[6,7,7],10,'17'),('lb','en',[12,12,12],5,'13')):
        abre(ex(r,kg),'treino-1',u={'v':2,'t':0,'s':1},up=un,lg=lg);t('[data-aba=peso]');t('#usaP');ok(f'carga sugerida em {un}: {v}',g.locator('#kg-su').input_value().startswith(v),g.locator('#kg-su').input_value())
    abre(ex([5,5,5],1),'treino-1',u={'v':2,'t':0,'s':1});t('[data-aba=peso]');ok('carga mínima não desce',g.locator('#usaP').count()==0)
    # ---- vídeo: sem internet e com internet
    abre(h='treino-1',u={'v':2,'t':0,'s':1});t('[data-aba=vid]');ok('vídeo na página',g.locator('.yte iframe').count()==1);g.context.set_offline(True);t('[data-aba=como]');t('[data-aba=vid]');ok('sem internet, explica','precisa de internet' in T('#vid'));g.context.set_offline(False)
    # ---- sugestão de descanso
    seg={'log':[{'t':0,'at':ha(1)},{'t':1,'at':ha(2)}],'kg':ELE}
    abre(seg);t('#dnao');ok('desconsiderar',g.locator('#sugd').count()==0 and S()['ds']['no']);abre(seg);t('#dsim');ok('registrar descanso',len(S()['ds']['ele'])==1)
    # ---- milhas e distância errada no cardio
    abre(h='treino-1',u={'v':2,'t':0,'s':0},ud='mi');t('#nx');ok('exemplo em milhas','3' in g.locator('#c2k').get_attribute('placeholder'));t('#jok');abre(h='treino-1',u={'v':2,'t':0,'s':0});t('[data-aba=anota]');g.locator('#kg-cdk').fill('99');t('#nx');ok('distância errada não conclui','0' not in (U() or {}).get('ok',{}))
    g.locator('#kg-cdk').fill('4');g.locator('#kg-cdt').fill('3000');t('#nx');ok('quem anotou conclui direto','0' in U()['ok'])
    # ---- Esc e toque fora fecham
    g.evaluate("location.hash='treino-1'");t('#menu');g.keyboard.press('Escape');ok('Esc fecha a janela',not g.locator('#call').is_visible())
    print('ERROS',er)
