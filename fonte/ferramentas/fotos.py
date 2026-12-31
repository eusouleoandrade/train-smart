# refaz as fotos do README, em docs/telas, com dados fictícios
import os;os.chdir(os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright as P
ARGS=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
import subprocess,time
sv=subprocess.Popen(['python3','-m','http.server','8151','-d','../..'],stdout=-3,stderr=-3);time.sleep(1);U='http://localhost:8151/'
S="""if(!localStorage.trainsmart1){localStorage.trainsmart1pl='true';localStorage.trainsmart1md='true';localStorage.trainsmart1cn=String(Date.now());const D=864e5,n=Date.now();localStorage.trainsmart1=JSON.stringify({bk:{at:n},kg:{_nome:'Alex',_peso:'88',_meta:'80',_alt:'178',_id:'35',_fq:4,su:'12',_w:[{at:n-21*D,kg:90.5},{at:n-14*D,kg:89.6},{at:n-7*D,kg:88.7},{at:n-D,kg:88}]},log:[{t:0,at:n-6*D,d:58},{t:1,at:n-4*D,d:61,c:{q:'lev',km:4.2,min:31}},{t:2,at:n-2*D,d:54,c:{q:'int',km:4.4,min:32}}],ela:{vs:'25',lv:'7:20',gd:'10',gt:{10:'58:00'},log:[{p:'10',w:0,r:0,km:6,min:44,ef:0,at:n-6*D},{p:'10',w:0,r:1,km:6,min:41,ef:2,at:n-4*D},{p:'10',w:0,r:2,km:5,min:39,ef:0,at:n-3*D}]}})}"""
try:
  with P() as p:
    b=p.chromium.launch(args=ARGS);er=[]
    c=b.new_context(locale='pt-BR',viewport={'width':390,'height':780},device_scale_factor=2,reduced_motion='reduce');g=c.new_page();g.add_init_script(S);g.on('pageerror',lambda e:er.append(str(e)));g.goto(U);g.wait_for_timeout(1800);D='../../docs/telas/'
    def foto(h,n,q=None,y=0,f=None):
        g.evaluate("location.hash=''");g.wait_for_timeout(200)
        if q:g.locator('#who-'+q).click()
        g.evaluate(f"location.hash='{h}'");g.wait_for_timeout(500)
        if f:f()
        g.evaluate(f'scrollTo(0,{y})');g.wait_for_timeout(900);g.screenshot(path=D+n+'.jpg',type='jpeg',quality=82)
    def ex():
        g.locator('#menu').click();g.locator('.mnu [data-s="1"]').click();g.wait_for_timeout(500);g.evaluate("clk=0.9") if 0 else None
    foto('','inicio','ele');foto('treino-4','exercicio','ele',0,ex);foto('','corrida','ela');foto('dieta','dieta','ele');foto('progresso','progresso','ele',300,lambda:g.locator('[aria-label="Semana anterior"]').click())
    for w in(320,360,375,390,430):
        g.set_viewport_size({'width':w,'height':700});g.evaluate("location.hash=''");g.wait_for_timeout(200);print(w,g.evaluate("[document.documentElement.scrollWidth-innerWidth,document.querySelector('.wb').scrollWidth-document.querySelector('.wb').clientWidth,...[...document.querySelectorAll('.who button,.logo,.par button,#tabs button')].map(b=>b.scrollWidth-b.clientWidth)]"))
        if w==320:g.screenshot(path='/tmp/p320.png')
    print(er)
finally: sv.kill()
