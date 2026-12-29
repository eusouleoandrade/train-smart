# treino: abas Movimento, Vídeo, Como fazer e Peso
from playwright.sync_api import sync_playwright as P
from apoio.app import ARGS
from apoio.dados import seed
from apoio.fotos import sheet
import json,subprocess,time
sv=subprocess.Popen(['python3','-m','http.server','8175'],stdout=-3,stderr=-3);time.sleep(1)
try:
  with P() as p:
    b=p.chromium.launch(args=ARGS);er=[];ok=lambda n,c,x='':print('ok ' if c else 'FALHOU',n,x if not c else '')
    def pg(w=390,h=664,l='',init=''):
        [c.close() for c in b.contexts]
        g=b.new_context(viewport={'width':w,'height':h},reduced_motion='reduce').new_page();g.set_default_timeout(6000);g.on('pageerror',lambda x:er.append(str(x)));g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript'));g.route('**youtube-nocookie.com/**',lambda r:r.fulfill(body='<body style="background:#222;color:#fff">video</body>',content_type='text/html'));g.add_init_script("if(location.hostname==='localhost'&&!sessionStorage.z){sessionStorage.z=1;"+seed(l,'')+"}"+init);g.goto('http://localhost:8175/index.html');g.wait_for_timeout(900);return g
    g=pg();T=lambda q:g.locator(q).first.inner_text().replace('\n',' ');W=lambda n=250:g.wait_for_timeout(n);C=lambda q:g.locator(q).count();V=lambda q:g.locator(q).first.is_visible()
    et=lambda i:(g.locator('#menu').click(),g.locator(f'.mnu [data-s="{i}"]').click(),W(400))
    g.locator('#start').click();W();g.screenshot(path='o1.png');ok('sem recolher',C('details')==0);g.locator('[data-aba=dicas]').click();W();ok('dicas',T('.blc h3')=='Quanto descansar entre os treinos' and not V('.rows'));g.screenshot(path='o2.png');g.locator('#start').click();W()
    print(T('.abas'),'|',T('.prn'),'|',T('.tb'));g.locator('#avan').click();W(400);ok('avancar nao marca',T('h1')=='Supino com halteres' and g.evaluate("Object.keys(JSON.parse(localStorage.trainsmart1u).ok).length")==0);print(T('.abas'));g.screenshot(path='o3.png')
    c0=T('#cue');g.locator('#cuD').click();W();c1=T('#cue');g.locator('#cuA').click();W();ok('pontos',c1.startswith('Ombros:') and c1!=c0 and T('#cue')==c0,(c0,c1));g.locator('#vst').click();g.locator('#slow').click();ok('lento',g.locator('#slow').get_attribute('aria-pressed')=='true');g.locator('#play').click();W();ok('angulo','de lado' in g.locator('#vst').get_attribute('aria-label'));g.locator('#vsA').click();ok('angulo volta','de frente' in g.locator('#vst').get_attribute('aria-label'));ok('play',g.locator('#play').get_attribute('aria-label') in('Pausar','Rodar'))
    g.locator('[data-aba=vid]').click();W(400);ok('video',C('.yte iframe')==1 and '49Ax5_mDsvM' in g.locator('.yte iframe').get_attribute('src'));g.screenshot(path='o4.png');g.locator('[data-aba=como]').click();W();ok('sai do video para',C('iframe')==0);g.screenshot(path='o5.png');g.locator('[data-aba=peso]').click();W();g.locator('#kg-su').fill('10');g.locator('#kg-su').press('Tab');ok('evolucao',V('#evo .ev'));g.screenshot(path='o6.png')
    g.locator('#nx').click();W();ok('descanso esconde abas',not V('.abas') and V('.rms'));g.screenshot(path='o7.png');g.locator('[data-rp="12"]').click();g.locator('#nx').click();W();ok('abas voltam',V('.abas') and T('.rps').count('12')==1)
    for i in range(3):g.locator('#avan').click();W()
    ok('chega na ultima',T('h1')=='Abdominal curto');g.locator('#avan').click();W();ok('e no resumo',T('h1')=='Resumo do treino');print(T('.prn'));g.locator('#ant').click();W();ok('volta',T('h1')=='Abdominal curto')
    # todos os exercicios: video certo e tela inteira
    et(0);g.locator('[data-aba=anota]').click();W();g.locator('#kg-cdk').fill('4');g.locator('#kg-cdt').fill('700');g.locator('[data-aba=mov]').click();g.locator('#nx').click();W();ok('erro leva para anotar',V('#cdr') and 'Isso daria' in T('#cdr'));g.screenshot(path='o8.png')
    r=g.evaluate("""async()=>{return 1}""")
    g.goto('http://localhost:8175/index.html');W(400);g.locator('#who-ela').click();g.locator('[data-o="1"]').click();W();print('corrida',T('.abas'),T('.prn'),T('.tb'));ok('como',T('[data-p=como]').startswith('Como fazer') and T('#salva')=='Registrar corrida');g.screenshot(path='o1.png');g.locator('#salva').click();W();ok('abre registro',V('#kg-km') and T('#salva')=='Salvar corrida');g.locator('[data-aba=dicas]').click();W();g.locator('#kg-km').evaluate("e=>{e.value='';e.oninput()}");g.locator('#salva').click();W();g.locator('#salva').click();W();ok('erro volta ao registro',V('#kg-km'));g.screenshot(path='o9.png')
    g=pg(init="window.claude={use:()=>Promise.resolve(null)};");g.evaluate("location.hash='treino-1'");W();g.locator('#avan').click();W();g.locator('[data-aba=vid]').click();W();ok('no artefato vira link','Abrir no YouTube' in T('#vid') and C('iframe')==0)
    g=pg();g.locator('#who-ela').click();[(g.locator(f'.mk[data-r="{z}"]').click(),W(400),g.locator('#dc').is_visible() and g.locator('#dc').click()) for z in range(4)];g.reload();W(800);R=[x.split('\n')[0]+'|'+x.split('\n')[1] for x in g.locator('.rows .row').all_inner_texts()];ok('descanso no topo',R[0]=='Descanso|Depois da longa do bloco 1',R);g.locator('[data-ds].mk').click();W();ok('registra',g.locator('.rows .row').first.inner_text().count('Registrado hoje'));g.locator('[data-ds].mk').click();W();ok('pergunta descanso','descanso de hoje' in T('#callh'));g.locator('#jok').click();W();g.locator('.mk[data-r="0"]').click();W();ok('volta ao fim',g.locator('.rows .row').last.inner_text().startswith('Descanso'))
    for w,h in((320,560),(375,553),(375,667),(390,664),(430,770)):
        g=pg(w,h);o=[]
        g.evaluate("location.hash='treino-1'");W()
        for i in range(5):
            W(350);o.append(g.evaluate("(()=>{const e=document.querySelector('.hero').getBoundingClientRect(),d=document.querySelector('.act').getBoundingClientRect();return[Math.round(d.top-e.bottom),Math.round(document.querySelector('.stage').offsetHeight),Math.max(document.documentElement.scrollWidth-innerWidth,...[...document.querySelectorAll('button')].filter(b=>b.offsetWidth).map(b=>b.scrollWidth-b.clientWidth))]})()"));g.locator('#avan').click()
        print(w,h,o)
        if h<600:
            g.evaluate("goS&&0") if 0 else None;g.goto('http://localhost:8175/index.html#treino-1');W(900);g.locator('#ant').click();W();g.screenshot(path=f'q{w}.png');[g.locator('#ant').click() or W() for _ in range(2)];g.screenshot(path=f'r{w}.png')
    print('ERROS',er);sheet([f'o{i}.png' for i in range(1,10)],'s38.png',664,1)
finally: sv.kill()
