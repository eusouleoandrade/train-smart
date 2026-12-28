# aba Sobre
from playwright.sync_api import sync_playwright as P
from apoio.dados import seed
from apoio.fotos import sheet
with P() as p:
    b=p.chromium.launch();er=[];f=[]
    for w,q,d in((390,'ele',0),(390,'ela',1),(320,'ele',0)):
        g=b.new_context(viewport={'width':w,'height':664},reduced_motion='reduce').new_page();g.on('pageerror',lambda x:er.append(str(x)));g.route('**/three.min.js',lambda r:r.abort());g.add_init_script(seed('',''));g.goto('file://'+__import__('os').getcwd()+'/index.html');g.wait_for_timeout(300);g.locator('#who-'+q).click()
        if d:g.locator('#mode').click()
        g.locator('[data-tab=sobre]').click();g.wait_for_timeout(600);print(w,g.locator('.hero').inner_text().replace('\n',' '),[a.get_attribute('href') for a in g.locator('.lks').all()],'aba',g.locator('#tabs [aria-current]').inner_text(),g.evaluate("[document.documentElement.scrollWidth-innerWidth,...[...document.querySelectorAll('#tabs button')].map(b=>b.scrollWidth-b.clientWidth)]"));n=f's{w}{q}.png';g.screenshot(path=n);f.append(n)
    g.locator('[data-tab=dieta]').click();g.wait_for_timeout(200);print(g.locator('h1').first.inner_text());g.goto('file://'+__import__('os').getcwd()+'/index.html#sobre');g.reload();g.wait_for_timeout(300);print('link direto',g.locator('h1').first.inner_text());print('ERROS',er);sheet(f,'s37.png',664,1)
