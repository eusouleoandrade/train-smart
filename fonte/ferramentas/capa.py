# gera docs/capa.png, a imagem do topo do README, com as fotos de docs/telas. Rodar depois do fotos.py
import os;os.chdir(os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright as P
R='file://'+os.path.abspath('../..')+'/';T=lambda n,c='':f'<div class="t {c}"><img src="{R}docs/telas/{n}.jpg"></div>'
F=''.join(f"@font-face{{font-family:'{n}';font-weight:{w};src:url({R}assets/fontes/{f}-latin-{w}-normal.woff2)}}" for n,f,w in(('BC','barlow-condensed',700),('B','barlow',500)))
H=f'''<style>{F}*{{margin:0;box-sizing:border-box}}body{{width:1280px;height:600px;background:transparent}}
.c{{position:relative;width:1280px;height:600px;border-radius:40px;overflow:hidden;background:#d93f1d;color:#fff}}
.c:before{{content:"";position:absolute;right:-160px;top:-220px;width:980px;height:980px;border-radius:50%;background:#a92a10;opacity:.55}}
.x{{position:absolute;left:72px;top:0;height:600px;width:500px;display:flex;flex-direction:column;justify-content:center}}
.l{{width:104px;height:104px;border-radius:26px;box-shadow:0 0 0 4px #fff}}
h1{{font:700 112px/1 BC;margin:30px 0 14px;letter-spacing:-1px}}p{{font:500 31px/1.35 B}}
.t{{position:absolute;width:232px;height:448px;top:100px;border-radius:34px;border:8px solid #1b1412;overflow:hidden;background:#fff;box-shadow:0 24px 50px #0006}}.t img{{width:100%;display:block}}
.a{{left:596px;transform:rotate(-5deg)}}.b{{left:976px;transform:rotate(5deg)}}.m{{left:770px;top:58px;width:256px;height:496px;z-index:2}}
</style><div class="c"><div class="x"><img class="l" src="{R}assets/icones/favicon.svg"><h1>TrainSmart</h1><p>Treino com halteres, corrida,<br>dieta e progresso no seu bolso.</p></div>{T('corrida','a')}{T('progresso','b')}{T('exercicio','m')}</div>'''
open('/tmp/capa.html','w').write(H)
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1280,'height':600},device_scale_factor=2);g.goto('file:///tmp/capa.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(500)
    g.screenshot(path='../../docs/capa.png',omit_background=True);b.close()
