# gera os ícones de assets/icones
import os;os.chdir(os.path.dirname(os.path.abspath(__file__)))
M='''<g fill="#fff"><rect x="8" y="7" width="7" height="18" rx="2.800"/><rect x="33" y="7" width="7" height="18" rx="2.800"/><rect x="3" y="11" width="6" height="10" rx="2.400"/><rect x="39" y="11" width="6" height="10" rx="2.400"/><rect x="14" y="13" width="20" height="6"/></g><path d="M20.500 18V28.500A12 12 0 0 0 32.500 40.500H37" fill="none" stroke="#fff" stroke-width="5.200" stroke-linecap="round"/><path d="M28.800 25.200V27.500A4.700 4.700 0 0 0 33.500 32.200H37" fill="none" stroke="#a9ecff" stroke-width="5.200" stroke-linecap="round"/>'''
def svg(bg,rx,sc=.88,extra=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"{extra}><rect width="48" height="48" rx="{rx}" fill="{bg}"/><g transform="translate(24 24) scale({sc}) translate(-24 -24.600)">{M}</g></svg>'
if __name__=='__main__':
    open('../../assets/icones/favicon.svg','w').write(svg('#d93f1d',12));open('quad.svg','w').write(svg('#d93f1d',0,.74))
    from playwright.sync_api import sync_playwright as P
    with P() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':900,'height':330});f=lambda s,w:s.replace('<svg ',f'<svg width="{w}" height="{w}" ',1)
        g.set_content('<body style="margin:20px;display:flex;gap:26px;align-items:center">'+f(svg('#d93f1d',12),240)+f(svg('#d93f1d',0,.74),140)+f(svg('#2548d4',12),96)+f(svg('#d93f1d',12),48)+f(svg('#d93f1d',12),32)+f(svg('#d93f1d',12),16));g.screenshot(path='logo.png')
        for n,w,s in(('icon-180',180,svg('#d93f1d',0,.8)),('icon-192',192,svg('#d93f1d',12)),('icon-512',512,svg('#d93f1d',12)),('icon-maskable-512',512,svg('#d93f1d',0,.68)),('favicon-32',32,svg('#d93f1d',12,.94))):
            q=b.new_page(viewport={'width':w,'height':w});q.set_content(f'<body style="margin:0">{f(s,w)}');q.screenshot(path=f'../../assets/icones/{n}.png',omit_background=True)
