# sem o boneco 3D (aparelho sem suporte ou biblioteca que não chegou): os desenhos em 2D entram no lugar, em todos os exercícios
from apoio.app import app
from apoio.dados import guarda,ha,ELE
with app(8219,boneco=False) as (b,pg,ok,er):
    t=lambda q:g.locator(q).first.click()
    def desenho(q):h=g.locator(q).inner_html();return h.count('<')>5 or 'só em 3D' in h # o abdômen não tem desenho, e a tela avisa
    g=pg(semente=False,init=guarda({'log':[],'kg':ELE},u={'v':2,'t':0,'s':1}))
    for w in(1,2,3,4,5):
        g.evaluate(f"location.hash='treino-{w}'");g.wait_for_timeout(150)
        for e in range(1,5):
            g.evaluate(f"[...document.querySelectorAll('#menu')][0].click()");g.locator(f'#callb [data-s="{e}"]').click();g.wait_for_timeout(500)
            ok(f'desenho do treino {w}, etapa {e+1}',desenho('svg#stage'))
            if g.locator('#cuD').count():t('#cuD');g.wait_for_timeout(60)
            if g.locator('#swp').count():
                t('#swp');n=g.locator('#swt [data-x]').count();ok('trocas',n>1)
                for i in range(n):g.locator('#swt [data-x]').nth(i).click();g.wait_for_timeout(250)
                n and ok('prévia da troca em 2D',desenho('svg#pvs'));t('#swc') if g.locator('#swc').is_visible() else g.keyboard.press('Escape')
    # com animação, a câmera do desenho desliza até o ponto de atenção
    g=pg(semente=False,anima=True,init=guarda({'log':[],'kg':ELE},u={'v':2,'t':0,'s':1}));g.evaluate("location.hash='treino-1'");g.wait_for_timeout(300);a=g.locator('svg.stage').first.get_attribute('viewBox');t('#cuD');g.wait_for_timeout(300);ok('a vista se aproxima',g.locator('svg.stage').first.get_attribute('viewBox')!=a)
    print('ERROS',er)
