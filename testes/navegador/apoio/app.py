"""Abre o app em um servidor próprio do teste. Uso:
    with app(8181) as (b,pg,ok,er):
        g=pg()              # página nova, com os dados de apoio.dados
        ok('nome',condição) # uma linha com FALHOU reprova o teste
b é o navegador e er junta os erros de JavaScript da página."""
import subprocess,time
from contextlib import contextmanager
from playwright.sync_api import sync_playwright as P
from apoio.dados import seed
ARGS=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
def ok(n,c,x=''):print('ok ' if c else 'FALHOU',n,x if not c else '')
@contextmanager
def app(porta,boneco=True):
    sv=subprocess.Popen(['python3','-m','http.server',str(porta)],stdout=-3,stderr=-3);time.sleep(1)
    try:
        with P() as p:
            b=p.chromium.launch(args=ARGS);er=[]
            def pg(w=390,h=664,l='',init=''):
                [c.close() for c in b.contexts]
                g=b.new_context(viewport={'width':w,'height':h},reduced_motion='reduce').new_page();g.set_default_timeout(6000);g.on('pageerror',lambda x:er.append(str(x)))
                g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript') if boneco else r.abort())
                g.route('**youtube-nocookie.com/**',lambda r:r.fulfill(body='<body style="background:#222;color:#fff">video</body>',content_type='text/html'))
                g.add_init_script("if(location.hostname==='localhost'&&!sessionStorage.z){sessionStorage.z=1;"+seed(l,'')+"}"+init);g.goto(f'http://localhost:{porta}/index.html');g.wait_for_timeout(900);return g
            yield b,pg,ok,er
    finally:sv.kill()
