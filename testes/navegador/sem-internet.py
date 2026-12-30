# o site publicado, como está na raiz do repositório: abre sem internet, com o boneco e as fontes, recebe a versão nova quando a conexão volta
# e continua abrindo, com o histórico, quando o endereço passa a redirecionar para outro
from playwright.sync_api import sync_playwright as P
from apoio.app import ARGS
import subprocess,time,shutil,os
shutil.rmtree('/tmp/site',ignore_errors=True);os.makedirs('/tmp/site');shutil.copytree(os.environ['RAIZ'],'/tmp/site/train-smart',ignore=shutil.ignore_patterns('.git','fonte','testes','docs'))
for r,_,fs in os.walk('/tmp/site'):[os.utime(os.path.join(r,f)) for f in fs] # data de agora: sem isso o navegador pode reaproveitar a página antiga
sv=subprocess.Popen(['python3','-m','http.server','8150','-d','/tmp/site'],stdout=-3,stderr=-3);time.sleep(1);U='http://localhost:8150/train-smart/'
try:
  with P() as p:
    b=p.chromium.launch(args=ARGS);er=[];c=b.new_context(locale='pt-BR',viewport={'width':390,'height':664});g=c.new_page();ext=[];g.on('request',lambda r:ext.append(r.url) if 'localhost' not in r.url and not r.url.startswith(('data:','blob:')) else None);g.on('pageerror',lambda e:er.append(str(e)));bad=[];g.on('response',lambda r:bad.append(r.url) if r.status>=400 else None)
    g.goto(U);g.evaluate("navigator.serviceWorker.ready");g.wait_for_timeout(2500);print('pedidos de fora:',ext,'faltando:',bad);print('guardado:',g.evaluate("caches.keys().then(async k=>[k,(await (await caches.open(k[0])).keys()).length])"));g.wait_for_selector('#abertura',state='detached',timeout=20000)
    if g.locator('#porta').is_visible():g.locator('#psem').click();g.wait_for_timeout(300);g.wait_for_selector('#abertura',state='detached',timeout=20000)
    g.locator('.mk[data-m1="0"]').click();g.locator('#dc').click()
    sv.kill();sv.wait();c.set_offline(True)
    t0=time.time();g.reload();g.wait_for_selector('#abertura',state='detached',timeout=20000);g.wait_for_timeout(800);print('sem internet:',g.locator('.hero h1').inner_text(),'| 3D',g.locator('#stage canvas').count(),'| fonte',g.evaluate("document.fonts.check('700 20px \"Barlow Condensed\"')&&[...document.fonts].filter(f=>f.status==='loaded').length"),'| dados',g.locator('#hist li').first.inner_text().replace('\n',' '))
    if not g.locator('#stage canvas').count():er.append('sem o boneco 3D sem internet')
    q=c.new_page();q.on('pageerror',lambda e:er.append(str(e)));q.goto(U+'#ver-2');q.wait_for_timeout(1200);print('aba nova sem internet:',q.locator('h1').first.inner_text())
    q.close();c.set_offline(False)
    # versão nova chega quando volta a conexão
    f='/tmp/site/train-smart/index.html';s=open(f).read().replace('Seus treinos','Seus treinos NOVO');open(f,'w').write(s)
    sv=subprocess.Popen(['python3','-m','http.server','8150','-d','/tmp/site'],stdout=-3,stderr=-3);time.sleep(1);g.goto(U);g.wait_for_timeout(900);print('atualiza ao voltar:',g.locator('h2').first.inner_text())
    if 'NOVO' not in g.locator('h2').first.inner_text():er.append('a versão nova não chegou')
    # o endereço passa a redirecionar, como faz o GitHub Pages com um domínio próprio: quem já usa continua no app guardado, com os dados
    sv.kill();sv.wait();sv=subprocess.Popen(['python3','-c',"import http.server as h\nclass R(h.BaseHTTPRequestHandler):\n  def do_GET(s):s.send_response(301);s.send_header('Location','http://127.0.0.1:8151/');s.end_headers()\nh.ThreadingHTTPServer(('',8150),R).serve_forever()"],stdout=-3,stderr=-3);time.sleep(1)
    n=g.evaluate('localStorage.trainsmart1');g.goto(U);g.wait_for_timeout(1500);g.evaluate("navigator.serviceWorker.getRegistration().then(r=>r.update()).catch(()=>{})");g.reload();g.wait_for_timeout(1500);print('depois do redirecionamento:',g.url,g.locator('.hero h1').inner_text())
    if g.url!=U or g.evaluate('localStorage.trainsmart1')!=n:er.append('o redirecionamento tirou a pessoa do app guardado')
    print('ERROS',er)
finally: sv.kill()
