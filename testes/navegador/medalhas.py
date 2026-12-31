# medalhas: a festa ao concluir, o giro com o dedo, o verso, a tela Conquistas, a imagem compartilhada e o que já tinha sido feito antes
import datetime,time
from io import BytesIO
from PIL import Image
from apoio.app import app
from apoio.dados import ELE,ELA,guarda,ha
CEL=dict(has_touch=True,is_mobile=True)
def treino(dias,t=0,**x):return {'t':t,'at':ha(dias),'d':50,**x}
def corrida(w,r,dias,km=6,min=46,**x):return {'p':'10','w':w,'r':r,'km':km,'min':min,'at':ha(dias),'nm':f'Leve de {km} km',**x}
# guarda o que a página manda compartilhar, no lugar da janela do celular
PARTILHA="window.partilha=[];navigator.canShare=()=>true;navigator.share=async d=>{if(window.recusa)throw new Error('AbortError');partilha.push({n:d.files[0].name,t:d.files[0].type,b:[...new Uint8Array(await d.files[0].arrayBuffer())]})};"
with app(8233) as (b,pg,ok,er):
    J=lambda x:g.evaluate(x);T=lambda q='#app':g.locator(q).first.inner_text();W=lambda n=200:g.wait_for_timeout(n);C=lambda q:g.locator(q).count();V=lambda q:g.locator(q).first.is_visible()
    def t(q):g.locator(q).first.tap();W(150)
    def abre(log=(),cor=(),ds=(),md=True,modo='ele',lg='pt',ud='km',init='',**k):
        x={} if md else {'md':None}
        return pg(semente=False,init=guarda({'log':list(log),'kg':{**ELE,'_w':[{'at':ha(1),'kg':96}],'_lg':lg,'_ud':ud},'bk':{'at':ha(0)},'ds':{'ele':list(ds),'ela':[],'no':{}},'ela':{**ELA,'log':list(cor)}},p=modo,lg=lg,ud=ud,**x)+PARTILHA+init,locale='pt-BR',**{**CEL,**k})
    CABE="document.documentElement.scrollWidth<=innerWidth&&['dc','dz'].every(i=>{const e=document.getElementById(i),r=e.getBoundingClientRect();return e.hidden||r.top>=0&&r.bottom<=innerHeight+1})"
    # espera a subida da folha terminar, que em máquina lenta demora
    def cabe():
        g.wait_for_function("!document.querySelector('#done .sheet').getAnimations().length");return J(CABE)
    # quantos pontos do desenho têm cor viva: serve para saber se a medalha apareceu e se virou
    quadro=lambda:Image.open(BytesIO(g.locator('#palb').screenshot())).convert('RGB').resize((40,40)).tobytes()
    dif=lambda a,b:sum(abs(x-y) for x,y in zip(a,b))/len(a)
    # ---- o quinto dia seguido: marcar o treino abre a festa com a medalha, e tudo cabe na tela
    g=abre([treino(4-i,i) for i in range(4)]);t('[data-m1="4"]');W(900);ok('a festa traz a medalha',V('#done.med.festa') and T('#dt')=='5 dias seguidos',T('#done'));ok('com o título da atividade','Volta completa, Alex!' in T('#palt'));ok('e os números dela','kcal' in T('#ds') and 'próxima volta' in T('#dx'))
    ok('duas medalhas de uma vez',C('#dlm button')==2);ok('os botões cabem sem rolar',cabe());g.screenshot(path='festa.png');frente=quadro()
    t('#palb');W(300);verso=quadro();ok('um toque mostra o verso',J("document.querySelector('#palb').getAttribute('aria-pressed')")=='true' and dif(frente,verso)>12,dif(frente,verso));g.screenshot(path='verso.png');t('#palb');W(200);ok('outro toque volta para a frente',dif(frente,quadro())<3)
    t('#dlm button:nth-child(2)');ok('a outra medalha','Volta completa'==T('#dt') and J("document.querySelector('#dlm button:nth-child(2)').getAttribute('aria-pressed')")=='true')
    t('#dz');g.wait_for_function('partilha.length',timeout=9000);p=J('partilha[0]');im=Image.open(BytesIO(bytes(p['b'])));im.save('imagem.png');ok('compartilha a imagem',p['n']=='trainsmart-volta-completa.png' and p['t']=='image/png' and im.size==(1080,1350),p['n'])
    J('window.recusa=1');t('#dz');W(1500);ok('desistir avisa, e dá para tentar de novo','não foi compartilhada' in T('#de') and g.locator('#dz').is_enabled())
    J("document.querySelector('#done').click()");ok('tocar fora não fecha a medalha',V('#done'));t('#dc');ok('fechar',not V('#done') and T('#abre' if C('#abre') else '#start')=='Abrir treino')
    # a festa comum continua igual, sem medalha
    t('[data-m1="0"]');W(300);ok('sem medalha nova, a festa de sempre',V('#done') and not V('#pal') and not V('#dz') and 'Treino concluído' in T('#dt'),T('#done'));J("document.querySelector('#done').click()");ok('tocar fora fecha',not V('#done'))
    # ---- corrida registrada pela tela: 10 km de uma vez valem três medalhas
    g=abre(modo='ela');ok('sem histórico, sem aviso',not C('#lemm'));t('#abre');t('[data-aba=reg]');g.locator('#kg-km').fill('10,2');g.locator('#kg-tp').fill('70:00');t('#salva');W(700);ok('10 km é a principal',T('#dt')=='10 km' and C('#dlm button')==3,T('#done'));ok('a festa da corrida','Corrida salva' in T('#palt') and '10 km em uma corrida só' in T('#dp'));g.screenshot(path='corrida.png');g.keyboard.press('Escape');ok('Escape fecha',not V('#done'))
    # marcar direto na lista: a festa só aparece quando há medalha
    g=abre(cor=[corrida(0,0,1)],modo='ela');t('[data-r="1"]');W(500);ok('marcar outra corrida não comemora',not V('#done'));g=abre(modo='ela');t('[data-r="0"]');W(500);ok('a primeira, sim',V('#done.med') and 'Corrida registrada' in T('#palt') and not V('#dx') and not V('#ds'),T('#done'))
    # ---- quem já usava o app: o aviso no Início e as medalhas do que já foi feito
    P=[corrida(w,r,100-w*7-r*2,[6,6,5,11][r],[46,40,38,80][r]-w*.4) for w in range(12) for r in range(4)]
    g=abre([treino(4)],P,md=False);ok('aviso no Início','medalhas' in T('#lemm'),T());n=int(''.join(c for c in T('#lemm h3') if c.isdigit()));g.screenshot(path='aviso.png');t('#mda');W(700);ok('começa pela planilha completa',T('#dt')=='Planilha completa' and C('#dlm button')==n,T('#done'));J("document.querySelector('#dlm').scrollLeft=200");t('#dlm button:nth-child(6)');ok('a fila não volta ao começo',J("document.querySelector('#dlm').scrollLeft")>50);t('#dc');ok('o aviso não volta',not C('#lemm'));g.reload();W(700);ok('nem ao abrir de novo',not C('#lemm'))
    t('[data-tab=progresso]');W(300);ok('destaque no Progresso',f'{n} medalhas de' in T('#mql') and C('#mql canvas')==3,T('#mql'));g.locator('#mql').scroll_into_view_if_needed();g.screenshot(path='progresso.png');t('#mql');W(400);ok('abre a tela Conquistas',T('#app h1')=='Conquistas' and C('.mdx button')==J("+document.querySelector('.mdh p').textContent.match(/de (\\d+)/)[1]"));ok('as que faltam mostram quanto falta',C('.mdx .falta')>10 and T('.mdp .bar + small') and C('.mdp .mdc canvas')==1,T('.mdp'));ok('cabe na largura',J('document.documentElement.scrollWidth<=innerWidth'));g.screenshot(path='conquistas.png',full_page=True)
    t('[data-md=km10]');W(500);ok('distância repetida não mostra quantas vezes','vezes' not in T('#dp') and not V('#dlm'));t('#dc');t('[data-md="rap5"]');W(400);ok('recorde mostra o tempo e as vezes','Já são' in T('#dp'),T('#dp'));t('#dc');t('[data-md="km42.2"]');W(400);ok('a que falta explica como conquistar',V('#done.falta') and 'Corra 42,2 km' in T('#dp') and '11 km de 42,2 km' in T('#ds') and not V('#dz'));g.screenshot(path='falta.png');t('#dc');t('[data-md="km42.2"]');t('#dc')
    t('#mdv');W(500);ok('voltar leva ao Progresso',J('location.hash')=='#progresso')
    # apagar o registro tira a medalha
    g=abre([treino(1)]);J("location.hash='medalhas'");W(400);ok('uma medalha','1 medalha de' in T('.mdh'));J("location.hash=''");W(300);t('[data-m1="0"]');t('#jok');J("location.hash='medalhas'");W(400);ok('apagou, saiu','um treino de distância' in T('.mdh') and not C('.mdp'),T('.mdh'));J("location.hash='progresso'");W(300);ok('Progresso convida','começam aqui' in T('#mql') and 'o que dá para conquistar' in T('#mql'))
    g=abre([treino(1)],md=False);ok('aviso de uma só','1 medalha' in T('#lemm'));t('#mdn');ok('fechar o aviso',not C('#lemm'));g=abre(ds=[ha(1)],md=False);ok('só descanso ainda não tem medalha',not C('#lemm'))
    # duas metas da planilha e a edição limitada do dia mundial da corrida, 3 de junho de 2026
    dias=lambda a,m,d:(time.time()-datetime.datetime(a,m,d,12).timestamp())/86400;jun=dias(2026,6,3);g=abre([treino(dias(2025,11,13))]+[treino(dias(2026,1,d)) for d in range(2,9)],cor=[{**corrida(0,r,200+r),'p':p} for p in('5','10') for r in(0,1,3)]+[corrida(1,2,jun,5.2)]);J("location.hash='medalhas'");W(400);ok('edição limitada e o primeiro bloco',C('[data-md="cor-2026"]:not(.falta)')==1 and C('[data-md=bl1]:not(.falta)')==C('[data-md="ano-2026"]:not(.falta)')==C('[data-md="gen-2025"]:not(.falta)')==1,T())
    # pausa: escolher o tempo, ver no Início, retomar com confirmação. Quem já treinou hoje pausa a partir de amanhã
    PA=lambda:J("JSON.parse(localStorage.trainsmart1).ds.pa||{}");HJ=J("Math.floor((Date.now()-new Date().getTimezoneOffset()*6e4)/864e5)")
    g=abre([treino(2),treino(1)]);J("location.hash='medalhas'");W(400);ok('convida a pausar','adoeceu' in T('.mdq'));t('#mpa');ok('começa em 1 semana',J("document.querySelector('[data-pn=\"7\"]').getAttribute('aria-pressed')")=='true' and T('#jok').startswith('Pausar até'));t('#jx');ok('cancelar não pausa',PA()=={});t('#mpa');t('[data-pn="14"]');W(500);g.screenshot(path='pausa.png');t('#jok');W(300);ok('pausou por duas semanas',PA()=={str(HJ):HJ+13} and 'Sequência pausada' in T('.mdq'),PA());g.screenshot(path='pausada.png')
    J("location.hash=''");W(300);ok('o Início avisa','Sequência pausada até' in T());J("location.hash='medalhas'");W(300);t('#mpa');ok('retomar pede confirmação','Retomar a sequência' in T('#callh'));t('#jok');W(300);ok('retomou',PA()=={} and 'adoeceu' in T('.mdq'))
    J(f"(()=>{{const s=JSON.parse(localStorage.trainsmart1);s.ds.pa={{{HJ-1}:{HJ+5}}};s.log.pop();localStorage.trainsmart1=JSON.stringify(s)}})()");g.reload();W(700);t('#mpa');t('#jok');W(300);ok('os dias que já passaram continuam pausados',PA()=={str(HJ-1):HJ-1},PA())
    J(f"(()=>{{const s=JSON.parse(localStorage.trainsmart1);s.ds.pa={{{HJ-1}:{HJ+5}}};localStorage.trainsmart1=JSON.stringify(s)}})()");g.reload();W(700)
    J("location.hash=''");W(300);t('[data-m1="2"]');W(400);t('#dc') if V('#done') else None;J("location.hash='medalhas'");W(300);ok('treinar encerra a pausa','adoeceu' in T('.mdq'))
    g=abre([treino(0)]);J("location.hash='medalhas'");W(400);t('#mpa');t('[data-pn="3"]');t('#jok');W(300);ok('a partir de amanhã',PA()=={str(HJ+1):HJ+3},PA())
    # ---- com animação: entra girando, gira com o dedo e para em uma das faces
    for tres in(True,False):
        g=abre([treino(4-i,i) for i in range(4)],anima=True,w=320,h=568,init='' if tres else "addEventListener('load',()=>{const z=setInterval(()=>{if(window.THREE){THREE.PMREMGenerator=null;clearInterval(z)}},5)});");g.wait_for_function("!document.querySelector('#abertura')?.isConnected",timeout=25000);J("document.querySelector('[data-m1=\"4\"]').click()");W(600);g.screenshot(path=f'confete-{tres}.png');ok('confete por cima',J("(()=>{const c=document.querySelector('#conf');return c.getContext('2d').getImageData(0,0,c.width,c.height).data.some(v=>v)})()"));ok('cabe na tela pequena',cabe())
        pr=lambda:J("document.querySelector('#palb').getAttribute('aria-pressed')");c=g.locator('#palb').bounding_box();x,y=c['x']+c['width']/2,c['y']+c['height']/2;g.mouse.move(x-60,y);ok('passar por cima não gira',pr()=='false');g.mouse.down()
        for i in range(12):g.mouse.move(x-60+i*20,y);W(16)
        W(120);g.mouse.up();W(200);ok('arrastar vira a medalha',pr()=='true',pr());a=pr();t('#palb');W(300);ok('tocar também',pr()!=a);g.mouse.move(x,y);g.mouse.down();g.mouse.up();ok('um toque curto conta uma vez',pr()==a);t('#dlm button:nth-child(2)');W(300);t('#dc');W(200)
    # arrastar também funciona com "reduzir movimento"
    g=abre([treino(1)]);J("location.hash='medalhas'");W(300);t('[data-md=pri-t]');W(400);c=g.locator('#palb').bounding_box();x,y=c['x']+c['width']/2,c['y']+c['height']/2;g.mouse.move(x-90,y);g.mouse.down();[g.mouse.move(x-90+i*30,y) for i in range(8)];W(150);g.mouse.up();ok('arrastar sem animação',J("document.querySelector('#palb').getAttribute('aria-pressed')")=='true')
    # ---- inglês, milhas e tema escuro
    g=abre([treino(1)],[corrida(0,0,2,5.1)],lg='en',ud='mi',init="localStorage.trainsmart1th='\"dark\"';");J("location.hash='medalhas'");W(400);ok('Conquistas em inglês','Awards' in T('#app h1') and 'Limited edition' in T() and '3.2 mi of 6.2 mi' in T() and 'medalha' not in T(),T()[:300]);t('[data-md=km5]');W(300);ok('medalha em inglês',T('#dt')=='5K' and 'in a single run' in T('#dp') and T('#dz')=='Share' and T('#pal small')=='Tap to spin');g.screenshot(path='ingles.png')
print('ERROS',er)
