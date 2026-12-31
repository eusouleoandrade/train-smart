# convite para configurar: quando aparece e quando não trava
from playwright.sync_api import sync_playwright as P
from apoio.app import ARGS
from apoio.fotos import sheet
import subprocess,time
sv=subprocess.Popen(['python3','-m','http.server','8144'],stdout=-3,stderr=-3);time.sleep(1)
try:
  with P() as p:
    b=p.chromium.launch(args=ARGS);er=[]
    def pg(w=390):
        g=b.new_context(viewport={'width':w,'height':664},reduced_motion='reduce').new_page();g.set_default_timeout(8000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript'));g.goto('http://localhost:8144/index.html');g.wait_for_timeout(900);return g
    g=pg();T=lambda q:g.locator(q).first.inner_text().replace('\n',' ');V=lambda:g.locator('#call').is_visible();W=lambda:g.wait_for_timeout(300)
    print('abre sozinho? ele',V());g.screenshot(path='w1.png');g.locator('#who-ela').click();W();print('ela',V(),T('.cta'),'|',T('h1'));g.screenshot(path='w2.png')
    for a in('dieta','progresso','ajustes',''): g.locator(f'[data-tab="{a}"]').click();W();print(' ela',a or 'treino',V(),T('h1'),end=';')
    g.reload();g.wait_for_timeout(700);print('\nrecarregou',V());g.locator('#pre').click();W();print('pelo convite:',T('.wzt'),g.locator('#wzs').count());g.screenshot(path='w3.png');g.locator('#wzn').click();g.locator('#wzn').click();g.locator('#calln').click();W();print('cancelou',V(),T('.cta p'))
    g.locator('#abre').click();W();print('ao abrir corrida pede:',V(),T('#wzs'));g.screenshot(path='w4.png');g.locator('#calln').click();W();print('cancelar fica',g.evaluate('location.hash')=='' );g.locator('#abre').click();g.locator('#wzs').click();W();print('sem preencher ->',T('h1'));g.evaluate("location.hash=''");W();g.locator('#abre').click();W();print('pede de novo:',V());g.mouse.click(195,6);W();print('toque fora',V())
    g.locator('.mk[data-r][aria-pressed=false]').first.click();W();print('marcar nao trava:',V(),T('#hist li'));g.locator('#dc').click()
    g.locator('#who-ele').click();g.locator('#start').click();W();print('ver treino livre:',V(),T('h1'));g.locator('#start').click();W();print('comecar pede:',V(),T('#callh'))
    for v in('Ana D\'Ávila <b>','180','96',None,'33','84'):v and g.locator('#kg-wz').fill(v);g.locator('#wzn').click()
    g.locator('[data-v="5"]').click();g.locator('#wzn').click();g.locator('#wzn').click();print(T('#wzf'));g.locator('#wzf').click();W();print('->',T('h1'),g.evaluate('location.hash'));g.evaluate("location.hash='ver-1'");W();g.locator('#start').click();W();print('completo nao pede:',V(),T('h1'))
    g=pg(320);g.locator('#start').click();W();g.locator('#start').click();W();print('320',g.evaluate("[document.documentElement.scrollWidth-innerWidth,document.querySelector('#call').scrollHeight-innerHeight]"))
    print('ERROS',er);sheet(['w1.png','w2.png','w3.png','w4.png'],'s24.png',664,1)
finally: sv.kill()
