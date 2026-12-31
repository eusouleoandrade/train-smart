# treino: navegação, gesto de voltar e recarregar
from playwright.sync_api import sync_playwright as P
from apoio.app import ARGS
from apoio.dados import seed
import json,subprocess,time
sv=subprocess.Popen(['python3','-m','http.server','8171'],stdout=-3,stderr=-3);time.sleep(1)
try:
  with P() as p:
    b=p.chromium.launch(args=ARGS);er=[];ok=lambda n,c,x='':print('ok ' if c else 'FALHOU',n,x if not c else '')
    g=b.new_context(viewport={'width':390,'height':664},reduced_motion='reduce').new_page();g.set_default_timeout(7000);g.on('pageerror',lambda x:er.append(str(x)));g.route('**/three.min.js',lambda r:r.abort());g.add_init_script("if(location.protocol!=='about:'&&!sessionStorage.z){sessionStorage.z=1;"+seed('{t:4,at:n-9*D,d:60}',"{p:'10',w:0,r:0,km:6,at:n-D}")+"}");g.goto('http://localhost:8171/index.html');g.wait_for_timeout(400)
    T=lambda q:g.locator(q).first.inner_text().replace('\n',' ');W=lambda n=250:g.wait_for_timeout(n);S=lambda:json.loads(g.evaluate('localStorage.trainsmart1'));H=lambda:(W(),g.evaluate('[location.hash,history.state?.n||0,Math.round(scrollY)]'))[1]
    g.evaluate('scrollTo(0,300)');W();g.locator('[data-t="0"]').click();ok('abre pagina',H()==['#ver-1',1,0],H());g.locator('#start').click();ok('entra',H()[:2]==['#treino-1',2])
    g.locator('#nx').click();W();g.locator('#jx').click();W();ok('nao anotar segue',T('h1')=='Supino com halteres');g.locator('#kg-su').fill('10');g.locator('#kg-su').press('Tab');g.reload();W(400);ok('recarrega na etapa e mostra o peso','10 kg' in T('.tit p'),T('.tit p'))
    for i in range(4):
        g.locator('#nx').click();W();g.locator('[data-rp="12"]').click();W()
        if i<3:g.locator('#nx').click();W()
    ok('4 series',T('.rps').count('12')==4,T('.rps'));g.go_back();ok('gesto sai do treino',H()[0]=='#ver-1',H());ok('descanso some ao sair',not g.locator('#rest').is_visible());g.locator('#start').click();W();ok('continua onde parou',T('h1')=='Supino com halteres',T('h1'));g.locator('#nx').click();W();g.locator('#nx').click();W();ok('descansando',g.locator('.rms').is_visible());g.locator('#nx').click();g.locator('#pula').click();W();ok('pular encerra descanso',not g.locator('#rest').is_visible() and T('h1')=='Suba 13 andares',T('h1'));g.locator('#nx').click();W();g.locator('#cx').click();W();ok('resumo',T('h1')=='Resumo do treino')
    # etapa pulada: a mesma aparência da feita, sem estilo de outra tela, no resumo, no menu e na página do treino
    igual=lambda q,qp:g.evaluate("([q,qp])=>{const e=x=>{const c=getComputedStyle(x);return[c.display,c.justifyContent,c.textDecorationLine,Math.round(x.getBoundingClientRect().width)].join()},A=[...document.querySelectorAll(q)],B=[...document.querySelectorAll(qp)];return A.length&&B.length&&new Set([...A,...B].map(e)).size===1?'':[A.map(e),B.map(e)].join(' | ')}",[q,qp])
    for q in('.op','.seg','.seg button'):x=igual(f'.rsm:not(.pl) {q}',f'.rsm.pl {q}');ok(f'pulada igual a feita no resumo: {q}',x=='',x)
    g.locator('#menu').click();W();x=igual('.mnu button.ok','.mnu button.pl');ok('pulada igual a feita no menu',x=='',x);g.locator('#jx').click();W()
    P2=lambda:[g.locator(f'[data-{k}="2"]').get_attribute('aria-pressed') for k in('fz','pu')];g.locator('[data-fz="2"]').click();W();ok('Fiz em etapa pulada',P2()==['true','false'],P2());g.locator('[data-pu="2"]').click();W();ok('Pulei de novo',P2()==['false','true'],P2())
    g.evaluate("location.hash='ver-1'");W();x=igual('.row.ok','.row.pl');ok('pulada igual a feita na lista de etapas',x=='',x);g.locator('#start').click();W();ok('volta ao resumo',T('h1')=='Resumo do treino')
    g.locator('#fin').click();W(400);l=S()['log'][-1];ok('registro',l['pu']==[2] and l['ex']['su']=={'r':[12]*4,'kg':10} and l['m']==49,l);ok('inicio sem pilha',H()[:2]==['',0],H());g.locator('#dc').click();ok('proximo treino',T('.hero h1')=='Ombro e Bíceps')
    g.evaluate("location.hash='ver-1'");W();g.locator('#start').click();W();ok('treino novo comeca limpo',T('.ptop').startswith('Etapa 1 de 5') and T('#nx')=='Concluir cardio');g.locator('#swp').click();g.locator('[data-k="cam"]').click();g.locator('#swu').click();W();ok('troca cardio',T('h1').startswith('Caminhe'));g.locator('#menu').click();g.locator('.mnu [data-s="1"]').click();W();ok('sugestao de peso','Hora de subir' in T('.sg'));g.locator('#usaP').click();ok('usa peso',g.input_value('#kg-su')=='12');g.locator('#swp').click();W();g.locator('[data-x="sc"]').click();g.locator('#swu').click();W();ok('troca exercicio',T('h1')=='Supino no chão')
    g.locator('#menu').click();g.locator('.mnu [data-s="5"]').click();W();ok('menu leva ao resumo',T('h1')=='Resumo do treino');g.locator('#fin').click();ok('cobra o que falta','Falta dizer' in T('#rse'));g.locator('#menu').click();g.locator('#mzer').click();g.locator('#jx').click();ok('cancelar zerar',T('h1')=='Resumo do treino');g.locator('#menu').click();g.locator('#mzer').click();g.locator('#jok').click();W();ok('zerou',T('.ptop')=='Treino A Feito nesta volta',T('.ptop'));ok('historico intacto',len(S()['log'])==2);g.locator('#back').click();ok('volta ao inicio',H()[0]=='',H())
    g.locator('.mk[data-m1="1"]').click();W();ok('circulo registra direto',S()['log'][-1]['t']==1);g.locator('#dc').click();g.locator('.mk[data-m1="1"]').click();W();print(T('#callb'));g.screenshot(path='o2.png');g.locator('#jx').click();ok('cancelar mantem',len(S()['log'])==3);g.locator('.mk[data-m1="1"]').click();g.locator('#jok').click();W();ok('desmarca',len(S()['log'])==2)
    g.goto('about:blank');g.goto('http://localhost:8171/index.html#treino-3');W(400);g.locator('#ant').click();ok('link direto volta para a pagina',H()[0]=='#ver-3',H());g.locator('#back').click();ok('e depois ao inicio',H()[0]=='')
    g.locator('#who-ela').click();g.locator('#abre').click();W();g.locator('#kg-tp').fill('4300');g.locator('#salva').click();W(400);ok('corrida salva e lista atualizada',T('.rows').count('Fez')==2 and H()[0]=='',T('.rows'));g.locator('#dc').click();g.locator('[data-o="0"]').click();W();g.locator('#tira').click();g.locator('#jok').click();W(400);ok('desmarca corrida',T('.rows').count('Fez')==1)
    print('ERROS',er)
finally: sv.kill()
