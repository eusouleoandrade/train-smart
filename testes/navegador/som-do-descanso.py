# som do descanso: toca no fim, respeita os Ajustes, sobrevive a recarregar e ao áudio interrompido
from playwright.sync_api import sync_playwright as P
import subprocess,time
sv=subprocess.Popen(['python3','-m','http.server','8187'],stdout=-3,stderr=-3);time.sleep(1)
ESP="""window.N=[];window.VB=[];window.OS=0;const o0=AudioContext.prototype.createOscillator;AudioContext.prototype.createOscillator=function(){OS++;return o0.call(this)};
const A0=AudioContext;window.AudioContext=class extends A0{constructor(){super();window.AC=this}};
const p0=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){window.AU=this;if(window.NEGA)return Promise.reject(new DOMException('x','NotAllowedError'));if(this.src.length>20000)this.addEventListener('playing',()=>N.push(navigator.audioSession?.type||''),{once:true});return p0.call(this)};
Navigator.prototype.vibrate=function(p){VB.push(p);return true};
window.PULO=0;const dn=Date.now.bind(Date);Date.now=()=>dn()+window.PULO;
if(!sessionStorage.z){sessionStorage.z=1;const n=dn(),D=864e5;localStorage.trainsmart1=JSON.stringify({bk:{at:n},log:[],sw:{ab:'pr'},kg:{_nome:'Teste',_peso:'80',_alt:'170',_id:'30',_meta:'75',_fq:3,_sx:'m',_w:[{at:n,kg:80}]}})}"""
IOS="Object.defineProperty(navigator,'audioSession',{value:{type:'auto'}});"
try:
  with P() as p:
    b=p.chromium.launch();er=[];ok=lambda n,c,x='':print('ok ' if c else 'FALHOU',n,x if not c else '')
    def pg(extra='',w=390,tema='light'):
        g=b.new_context(viewport={'width':w,'height':760},has_touch=True,is_mobile=True,reduced_motion='reduce').new_page();g.set_default_timeout(6000);g.on('pageerror',lambda e:er.append(str(e)))
        g.route('**/three.min.js',lambda r:r.fulfill(path='three.min.js',content_type='text/javascript'));g.add_init_script(ESP+f"localStorage.trainsmart1th=JSON.stringify('{tema}');"+extra);g.goto('http://localhost:8187/index.html');g.wait_for_timeout(600);return g
    def serie(g):
        g.evaluate("location.hash='treino-1'");g.wait_for_timeout(400);g.locator('#menu').click();g.locator('.mnu [data-s="1"]').click();g.wait_for_timeout(300);g.locator('#nx').click();g.wait_for_timeout(200)
    J=lambda g,x:g.evaluate(x)
    def fim(g):J(g,'PULO+=61000');g.wait_for_timeout(700)
    g=pg();serie(g);ok('nada antes de escolher',J(g,'N.length')==0);g.locator('[data-rm="1"]').click();g.wait_for_timeout(500);ok('nada durante',J(g,'N.length')==0);fim(g)
    ok('toca no fim',J(g,'N.length')==1,J(g,'N'));ok('vibra uma vez',J(g,'VB.length')==1);ok('tela pronta','Pronto' in g.locator('#what').inner_text())
    g.wait_for_timeout(2700);ok('solta o áudio',J(g,'AC.state')=='suspended');ok('não repete',J(g,'N.length')==1)
    g.locator('[data-rm="1"]').click();g.wait_for_timeout(200);J(g,'AC.suspend()');fim(g);ok('volta depois de interrompido',J(g,'N.length')==2,J(g,'N'))
    g.locator('[data-rm="2"]').click();g.wait_for_timeout(200);g.reload();g.wait_for_timeout(700);ok('contagem segue após recarregar','Descanse' in g.locator('#what').inner_text());g.locator('[data-rp="12"]').click();J(g,'PULO+=300000');g.wait_for_timeout(700);ok('toca após recarregar',J(g,'N.length')==1,J(g,'N'))
    g=pg();g.evaluate("location.hash='ajustes'");g.wait_for_timeout(300);ok('sem opção de silencioso fora do iPhone',g.locator('[data-sil]').count()==0);g.locator('[data-som="0"]').click();ok('desligar não toca',J(g,'N.length')==0);g.reload();g.wait_for_timeout(500);ok('fica desligado',g.locator('[data-som="0"]').get_attribute('aria-pressed')=='true')
    serie(g);g.locator('[data-rm="1"]').click();g.wait_for_timeout(200);fim(g);ok('desligado: sem som, com vibração',J(g,'N.length')==0 and J(g,'VB.length')==1)
    g.evaluate("location.hash='ajustes'");g.wait_for_timeout(300);g.locator('[data-som="1"]').click();g.wait_for_timeout(300);ok('ligar toca amostra',J(g,'N.length')==1);g.locator('#who-ela').click();g.wait_for_timeout(300);ok('vale na Corrida',g.locator('[data-som="1"]').get_attribute('aria-pressed')=='true')
    for w,t in((390,'light'),(320,'dark')):
        g=pg(IOS,w,t);g.evaluate("location.hash='ajustes'");g.wait_for_timeout(300);g.locator('[data-som="1"]').click();ok('iPhone: mistura com a música',J(g,'navigator.audioSession.type')=='ambient');g.locator('[data-sil="1"]').click();ok('iPhone: silencioso',J(g,'navigator.audioSession.type')=='playback')
        ok('sem rolagem lateral',J(g,'document.documentElement.scrollWidth-innerWidth')<=0);g.locator('section:has([data-som])').screenshot(path=f'som{w}.png');g.locator('[data-som="0"]').click();ok('esconde silencioso',not g.locator('#silf').is_visible())
    # Ouvir: toca sem mudar as escolhas, com som ligado ou desligado
    g=pg(IOS);g.evaluate("location.hash='ajustes'");g.wait_for_timeout(300);g.locator('#ouvir').click();g.locator('#ouvir').click();g.wait_for_timeout(300);ok('Ouvir toca uma vez',J(g,'N.length')==1,J(g,'N'));ok('mostra que está tocando',g.locator('#ouvir').inner_text()=='Tocando')
    g.wait_for_timeout(1500);ok('volta a Ouvir',g.locator('#ouvir').inner_text()=='Ouvir');g.locator('[data-som="0"]').click();g.wait_for_timeout(200);g.locator('#ouvir').click();g.wait_for_timeout(300);ok('Ouvir com sons desligados',J(g,'N.length')==2,J(g,'N'))
    ok('não muda a escolha',g.locator('[data-som="0"]').get_attribute('aria-pressed')=='true' and J(g,"localStorage.trainsmart1som")=='false');g.wait_for_timeout(4000);ok('solta o áudio após Ouvir',J(g,'AC.state')=='suspended')
    # a música da pessoa volta a poder tocar; o Ouvir fura o silencioso, o aviso do treino só com a opção ligada
    ok('Ouvir fura o silencioso',J(g,'N.at(-1)')=='playback');ok('depois volta a misturar',J(g,'navigator.audioSession.type')=='ambient')
    g.locator('[data-som="1"]').click();g.wait_for_timeout(300);ok('amostra segue a opção',J(g,'N.at(-1)')=='ambient',J(g,'N'))
    ok('som tem volume',J(g,"(async()=>{const b=await AC.decodeAudioData(await (await fetch(AU.src)).arrayBuffer());return Math.max(...b.getChannelData(0))})()")>.5)
    serie(g);g.locator('[data-rm="1"]').click();g.wait_for_timeout(300);g.evaluate("location.hash='ajustes'");g.wait_for_timeout(300);g.locator('#ouvir').click();g.wait_for_timeout(200);ok('Ouvir com descanso contando',J(g,'navigator.audioSession.type')=='playback')
    # se o celular negar o <audio>, o Web Audio toca no lugar
    g=pg('window.NEGA=1;');serie(g);g.locator('[data-rm="1"]').click();g.wait_for_timeout(300);fim(g);ok('reserva toca',J(g,'OS')==6 and J(g,'AC.state')=='running',J(g,'OS'))
    # prancha: o aviso não pode ser cortado quando abre o descanso
    g=pg();achou=False
    for t in range(1,6):
        g.evaluate(f"location.hash='treino-{t}'");g.wait_for_timeout(250);g.locator('#menu').click();q=g.locator('.mnu [data-s]').count();g.locator('.mnu [data-s="1"]').click()
        for i in range(2,q+1):
            g.wait_for_timeout(80)
            if g.locator('#nx').count() and g.locator('#nx').inner_text().startswith('Começar série 1'):achou=True;break
            if i==q:break
            g.locator('#menu').click();g.locator(f'.mnu [data-s="{i}"]').click()
        if achou:break
    ok('achou a prancha',achou)
    if achou:g.locator('#nx').click();g.wait_for_timeout(200);J(g,'PULO+=31000');g.wait_for_timeout(1500);ok('prancha toca inteira',J(g,'N.length')==1 and J(g,'!AU.paused||AU.ended'))
    # tela bloqueada: uma faixa só, do começo do descanso ao aviso, sem tocar duas vezes
    LG="(async()=>{const i=new Image();i.src=navigator.mediaSession.metadata.artwork[0].src;await i.decode();return i.naturalWidth})()"
    FX="[AU.src.startsWith('blob:'),!AU.paused,Math.round(AU.duration)]"
    g=pg(IOS);g.evaluate("location.hash='ajustes'");g.wait_for_timeout(300);ok('tela bloqueada começa desligada',g.locator('[data-bl="0"]').get_attribute('aria-pressed')=='true')
    g.locator('[data-bl="1"]').click();g.wait_for_timeout(300);ok('ligar toca amostra em playback',J(g,'N.at(-1)')=='playback');J(g,'navigator.mediaSession.metadata=null');g.locator('#ouvir').click();ok('logo no Ouvir',J(g,LG)==512);g.wait_for_timeout(1800);g.locator('[data-som="0"]').click();ok('esconde com sons desligados',not g.locator('#blf').is_visible());g.locator('[data-som="1"]').click();g.wait_for_timeout(200);g.reload();g.wait_for_timeout(600)
    serie(g);g.locator('[data-rm="1"]').click();g.wait_for_timeout(500);ok('faixa toca o descanso todo',J(g,FX) in([True,True,61],[True,True,62]),J(g,FX));ok('título na tela bloqueada',J(g,'navigator.mediaSession.metadata?.title')=='Descanse');ok('logo na tela bloqueada',J(g,LG)==512)
    ok('silêncio antes, aviso no tempo certo',J(g,"(async()=>{const b=await new OfflineAudioContext(1,1,22050).decodeAudioData(await (await fetch(AU.src)).arrayBuffer()),d=b.getChannelData(0),i=d.findIndex(v=>Math.abs(v)>.01)/b.sampleRate,m=d.reduce((a,v)=>Math.max(a,Math.abs(v)),0);return Math.abs(i-60)<.1&&m>.5})()"))
    a=J(g,'AU.src');g.locator('[data-rp="12"]').click();g.wait_for_timeout(200);ok('outro toque não recomeça',J(g,'AU.src')==a);g.locator('#more').click();g.wait_for_timeout(400);ok('+15 s refaz a faixa',J(g,'AU.src')!=a and J(g,'AU.duration')>74,J(g,FX))
    J(g,'AU.pause()');g.locator('[data-rp="11"]').click();g.wait_for_timeout(300);ok('pausada volta no toque',J(g,'!AU.paused'))
    J(g,'AU.currentTime=AU.duration-1.5;PULO+=74600');a=J(g,'AU.src');g.wait_for_timeout(700);ok('fim: não toca outro por cima',J(g,'AU.src')==a and 'Pronto' in g.locator('#what').inner_text());g.wait_for_timeout(3000);ok('solta a faixa no fim',not J(g,"AU.hasAttribute('src')") and J(g,'navigator.mediaSession.metadata')is None)
    n=J(g,'N.length');g.locator('[data-rm="1"]').click();g.wait_for_timeout(300);J(g,'AU.pause()');fim(g);ok('faixa interrompida: o aviso comum toca',J(g,"AU.src.startsWith('data:')")and J(g,'N.length')==n+1)
    g.locator('[data-rm="1"]').click();g.wait_for_timeout(300);g.locator('#nx').click();g.wait_for_timeout(300);ok('pular o descanso cala a faixa',J(g,"AU.paused&&!AU.hasAttribute('src')"))
    print('ERROS',er)
finally: sv.kill()
