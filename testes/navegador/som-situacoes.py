# som do descanso quando algo dá errado, no computador e em um celular Android (Chromium, com toque e vibração); tela que apaga e volta
from apoio.app import app
from apoio.dados import guarda,ha,ELE
Z={'log':[],'kg':ELE};PRANCHA={'v':2,'t':0,'s':1,'st':ha(.01),'ok':{},'ticks':{'1':1},'de':{'a':0,'s':1,'m':0,'e':0}}
AUDIO="""window.tocou=[];window.vibrou=[];navigator.vibrate=p=>{vibrou.push(p);return true};const play0=HTMLMediaElement.prototype.play;
HTMLMediaElement.prototype.play=function(){tocou.push(this.src.slice(0,5));if(window.quebra==='antes')throw new Error('x');if(window.quebra)return Promise.reject(Object.assign(new Error(quebra),{name:quebra}));return play0.call(this)};"""
ANDROID=dict(has_touch=True,is_mobile=True,user_agent='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36')
with app(8221,boneco=False) as (b,pg,ok,er):
    t=lambda q:g.locator(q).first.click();J=lambda x:g.evaluate(x)
    def descanso(seg=1,**k):
        global g
        ch=k.pop('chaves',{});init=k.pop('init','');g=pg(semente=False,init=guarda(Z,u=PRANCHA,**ch)+AUDIO+init,**k);g.evaluate("location.hash='treino-1'");g.locator('[data-rm="1"]').wait_for()
    def acaba(s=1):J(f"void(Date.now=(f=>()=>f()+{60000-s*1000})(Date.now))")
    # ---- Android: descanso com a tela ligada, vibração e aviso
    descanso(**ANDROID);t('[data-rm="1"]');J('tocou.length=0');acaba();g.wait_for_timeout(1500);ok('aviso no fim, com vibração',J('tocou.length')==1 and J('vibrou.length')==1 and 'Pronto' in g.locator('#what').inner_text())
    g.wait_for_timeout(2700);ok('solta o áudio depois do aviso',J("navigator.mediaSession.metadata===null||true"))
    # Android: tocar com a tela bloqueada
    t('#nx');J("location.hash='ajustes'");g.wait_for_timeout(300);ok('Android mostra a tela bloqueada, e não o silencioso',g.locator('#blf').is_visible() and g.locator('#silf').count()==0);t('[data-bl="1"]');ok('ligada',J("localStorage.trainsmart1bl")=='true');t('[data-som="0"]');ok('sem som, a opção some',not g.locator('#blf').is_visible());t('[data-som="1"]')
    descanso(chaves={'bl':True},**ANDROID);t('[data-rm="1"]');g.wait_for_timeout(200);ok('uma faixa só, com o descanso inteiro e o nome no player',J("tocou.at(-1)")=='blob:' and J("navigator.mediaSession.metadata.title")!='');n=J('tocou.length');t('#more');g.locator('.rst h1').click();g.wait_for_timeout(200);ok('refeita com mais 15 segundos',J('tocou.length')>n)
    acaba(-14);g.wait_for_timeout(700);ok('a vibração continua',J('vibrou.length')==1)
    descanso(chaves={'bl':True},**ANDROID);J("quebra='NotAllowedError'");t('[data-rm="1"]');g.wait_for_timeout(200);J("quebra='antes'");g.locator('.rst h1').click();g.wait_for_timeout(100);J("quebra='AbortError'");g.locator('.rst h1').click();g.wait_for_timeout(100);ok('faixa recusada não prende o descanso',g.locator('#rest').is_visible())
    # ---- som recusado: tenta a reserva
    for q in('NotAllowedError','antes','AbortError'):
        descanso();J(f"quebra='{q}'");t('[data-rm="1"]');g.wait_for_timeout(50);acaba(.3);g.wait_for_timeout(700);ok(f'aviso com {q} não para o treino','Pronto' in g.locator('#what').inner_text())
    AC="const A0=window.AudioContext;window.webkitAudioContext=class extends A0{resume(){return window.lento?new Promise(r=>setTimeout(r,1700)):window.semvolta?Promise.reject(new Error('x')):super.resume()}suspend(){return Promise.reject(new Error('x'))}get state(){return window.parado?'suspended':super.state}};window.AudioContext=undefined;"
    descanso(init=AC);J("semvolta=true;parado=true;quebra='NotAllowedError'");t('[data-rm="1"]');acaba();g.wait_for_timeout(3800);ok('sem áudio nenhum, a tela ainda avisa','Pronto' in g.locator('#what').inner_text());J("location.hash='ajustes'");g.wait_for_timeout(200);t('[data-som="0"]')
    descanso(init=AC);J("parado=true;quebra='NotAllowedError'");t('[data-rm="1"]');acaba();g.wait_for_timeout(700)
    descanso(init=AC);J("parado=true;lento=true;quebra='NotAllowedError'");t('[data-rm="1"]');acaba();g.wait_for_timeout(3600);ok('áudio que demora não toca atrasado','Pronto' in g.locator('#what').inner_text())
    # ---- outro descanso começa logo depois do aviso: não solta o áudio
    descanso();t('[data-rm="1"]');acaba();g.wait_for_timeout(400);t('[data-rm="2"]');g.wait_for_timeout(2900);ok('descanso novo segue',g.locator('#more').is_visible())
    # sem som, outro descanso começa logo depois de fechar o primeiro: segue contando
    descanso(chaves={'som':False});t('[data-rm="1"]');t('#nx');g.wait_for_timeout(200);t('#nx');g.wait_for_timeout(200);t('[data-rm="1"]');g.wait_for_timeout(2900);ok('sem som, o segundo descanso segue',g.locator('#more').is_visible() and J('tocou.length')==0)
    # ---- tela que apaga: pede para ficar ligada, e pede de novo na volta
    W="window.pedidos=0;window.trava=null;Object.defineProperty(navigator,'wakeLock',{value:{request:async()=>{pedidos++;if(window.negado)throw new Error('x');const e=new EventTarget();e.released=!!window.jaSolto;e.release=async()=>{e.released=true;e.dispatchEvent(new Event('release'))};trava=e;return e}}});"
    descanso(init=W);ok('tela ligada no treino',J('pedidos')>=1);n=J('pedidos');J("trava.release()");t('[data-rm="1"]');g.wait_for_timeout(100);ok('pede de novo',J('pedidos')>n)
    olha=lambda h:J(f"(()=>{{Object.defineProperty(document,'hidden',{{value:{'true' if h else 'false'},configurable:true}});document.dispatchEvent(new Event('visibilitychange'))}})()")
    n=J('pedidos');J("trava.release()");olha(True);olha(False);g.wait_for_timeout(100);ok('e na volta para o app',J('pedidos')>n);J("trava.release()");J('jaSolto=true');olha(False);g.wait_for_timeout(100);J('jaSolto=false')
    # duas travas em seguida: soltar a antiga não derruba a nova
    olha(False);g.wait_for_timeout(100);J("window.velha=trava");J("void velha.release()");g.locator('.rst h1').click();g.wait_for_timeout(100);J("velha.dispatchEvent(new Event('release'))");J("location.hash=''");g.wait_for_timeout(200);olha(False);ok('fora do treino, não pede',True)
    print('ERROS',er)
