# o app como artefato: dados no banco do artefato, gravação que falha, backup pelo download de lá e vídeo sem incorporar
from apoio.app import app
from apoio.dados import guarda,ha,ELE
import json
C="""window.__db=%s;window.claude={hot:{ready:f=>setTimeout(()=>f({t:1,s:1}),50),snapshot:f=>{window.foto=f}},use:async n=>{if(n==='downloads'){if(%s)throw 0;return{save:async x=>{window.salvou=x.filename}}}
return{doc:()=>({get:async()=>{await new Promise(r=>setTimeout(r,window.demora||400));return{exists:!!window.__db,metadata:{fromCache:%s},data:()=>window.__db}},set:async v=>{if(window.nega)throw 0;window.__db=v}})}}};"""
def artefato(db=None,sem=False,cache=False):return C%(json.dumps(db),json.dumps(sem),json.dumps(cache))
with app(8217,boneco=False) as (b,pg,ok,er):
    t=lambda q:g.locator(q).click();T=lambda q:g.locator(q).inner_text()
    g=pg(semente=False,init=artefato({'log':[{'t':0,'at':ha(1)}],'kg':ELE}));ok('traz os dados do banco',g.evaluate('JSON.parse(localStorage.trainsmart1).kg._nome')=='Alex');ok('guarda o treino em andamento',g.evaluate('foto().t')==1)
    t('[data-tab=ajustes]');g.locator('#kg-i').fill('40');g.locator('#kg-i').press('Tab');g.wait_for_timeout(100);ok('grava no banco',g.evaluate('__db.kg._id')=='40')
    g.evaluate('nega=1');g.locator('#kg-i').fill('41');g.locator('#kg-i').press('Tab');g.wait_for_timeout(100);t('[data-tab=progresso]');ok('avisa quando não grava','Não consegui salvar na sua conta' in T('#app'))
    t('[data-tab=ajustes]');t('#bks');g.wait_for_timeout(100);ok('backup pelo artefato',g.evaluate('salvou').startswith('trainsmart-backup'))
    g.evaluate("location.hash='sobre'");g.wait_for_timeout(200);ok('Sobre diz onde ficam os dados','na conta em que você abriu o app' in g.evaluate("document.querySelector('#app').textContent"))
    # mudança feita antes de o banco responder: vale por cima do que chegou
    g=pg(semente=False,init='window.demora=1500;'+artefato({'log':[],'kg':ELE},sem=True));t('[data-tab=ajustes]');g.locator('#kg-i').fill('50');g.wait_for_timeout(100);g.locator('#kg-i').press('Tab');g.wait_for_timeout(900);ok('não perde o que mudou no meio',g.evaluate("__db.kg._id")=='50' and g.evaluate("__db.kg._nome")=='Alex')
    t('#bks');g.wait_for_timeout(100);ok('sem download, explica','Não consegui gerar' in T('#bke'))
    # banco com cópia sem confirmação do servidor e banco vazio
    g=pg(semente=False,init=artefato(None,cache=True));ok('sem confirmação, não grava',g.evaluate('__db') is None);g=pg(semente=False,init=guarda({'log':[{'t':0,'at':ha(1)}],'kg':ELE})+artefato(None));ok('banco vazio recebe o que há no aparelho',g.evaluate('__db.log.length')==1)
    # vídeo: abre no YouTube
    g=pg(semente=False,init=artefato({'log':[],'kg':ELE}));g.evaluate("location.hash='treino-1'");g.wait_for_timeout(200);t('#avan');t('[data-aba=vid]');ok('vídeo só por link','não abre dentro' in T('#vid') and 'youtube.com' in g.locator('#vid a').get_attribute('href'))
    # janela aberta quando o banco responde: não troca a tela por baixo
    g=pg(semente=False,init='window.demora=1500;'+artefato({'log':[],'kg':ELE}));t('#pre');g.wait_for_timeout(900);ok('a janela aberta continua',g.locator('#call').is_visible())
    print('ERROS',er)
