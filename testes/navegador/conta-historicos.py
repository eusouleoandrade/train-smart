# conta: Google, históricos de mais de uma pessoa no mesmo aparelho, juntar ou trocar, aparelho sem espaço e nuvem que recusa
from apoio.app import app
from apoio.conta import nuvem,falha
import json
D="const D=864e5,n=Date.now();";PL="localStorage.trainsmart1pl='true';"
def perfil(nome,logs,cor='[]'):return "if(!localStorage.trainsmart1){%slocalStorage.trainsmart1=JSON.stringify({log:[%s],kg:{_nome:%s,_peso:'80',_alt:'170',_id:'30',_meta:'75',_fq:3,_sx:'m'},ela:{log:%s}});localStorage.trainsmart1md='true'}"%(D,','.join(f'{{t:{t},at:n-{d}*D}}' for d,t in logs),json.dumps(nome),cor)
def contas(**x):return "if(!localStorage.nv)localStorage.nv=JSON.stringify({contas:{%s},docs:{%s},eu:null});"%(','.join(f"'{m}@example.com':{{uid:'{m}',email:'{m}@example.com'}}" for m in x),','.join(f"{m}:{{v:{v if isinstance(v,int) else 1},rev:1,dados:{json.dumps(v) if isinstance(v,str) else 'null'}}}" for m,v in x.items() if v))
doc=lambda logs,nome='Bia':json.dumps({'log':[{'t':t,'at':1700000000000+d*86400000} for d,t in logs],'kg':{'_nome':nome,'_peso':'62'}})
with app(8212,boneco=False) as (b,pg,ok,er):
    t=lambda q:g.locator(q).click();J=lambda x:g.evaluate(x);tit=lambda:g.locator('#callh').inner_text();N=lambda:J("JSON.parse(localStorage.trainsmart1).log.length")
    def espera(x):g.locator(f'#callh:has-text("{x}")').wait_for()
    def erro(x):g.locator(f'#callm:has-text("{x}")').wait_for()
    def entrar(m,porta=True):
        t('#pja' if porta else '#eja');g.locator('#cem').fill(m+'@example.com');g.locator('#cse').fill('senha1234');t('#ce')
    def sai(apaga=False):
        t('[data-tab=ajustes]');t('#csa')
        if apaga:t('[data-fc="0"]')
        t('#jok');g.locator('#porta').wait_for()
    def pronto():g.locator('#callh:has-text("Pronto"),#callh:has-text("Você entrou")').wait_for();x=g.locator('#callb').inner_text();t('#jx');return x
    # ---- os dois têm histórico: cancelar, juntar
    g=pg(semente=False,antes=nuvem(),init=perfil('Alex',[(3,0),(2,1)])+contas(bia=doc([(1,0),(2,1),(3,2)])))
    ok('entrada cita o histórico','2 treinos e 0 corridas' in g.locator('#porta').inner_text());entrar('bia');espera('Juntar os históricos');ok('conta os dois','3 treinos' in g.locator('#callb').inner_text());falha(g,sair='codigo-novo');t('#jx');g.wait_for_timeout(200);ok('cancelar não mexe em nada',N()==2 and J("!localStorage.trainsmart1c"));falha(g)
    entrar('bia');espera('Juntar');t('#jok');pronto();ok('juntou',N()==5 and J("JSON.parse(localStorage.trainsmart1).kg._nome")=='Bia')
    # ---- usar só o da conta, com backup antes
    g=pg(semente=False,antes=nuvem(),init=perfil('Alex',[(3,0),(2,1)])+contas(bia=doc([(1,0)])))
    entrar('bia');espera('Juntar');t('#jso');espera('Trocar pelo histórico');t('#jx');entrar('bia');espera('Juntar');t('#jso')
    with g.expect_download() as d:t('#jb')
    ok('backup antes de trocar',d.value.suggested_filename.endswith('.json') and 'feito' in g.locator('#jb').inner_text());t('#jok');pronto();ok('ficou só o da conta',N()==1)
    # ---- outra pessoa entra no mesmo aparelho: o histórico da primeira fica guardado e volta com ela
    sai();ok('cópia fica no aparelho',N()==1)
    J("localStorage.removeItem('trainsmart1cb')");t('#pnova');g.locator('#cem').fill('gil@example.com');g.locator('#cse').fill('senha1234');t('#ce');espera('autorize');ok('não sugere o nome de outra pessoa',g.locator('#cno').input_value()=='');g.locator('#cno').fill('Gil');t('#ce');pronto();ok('conta nova começa vazia',N()==0)
    J("JSON.parse(localStorage.trainsmart1cg_bia)");t('[data-tab=""]');t('.mk[data-m1="0"]');t('#dc') if g.locator('#dc').is_visible() else None;g.wait_for_timeout(200);sai()
    entrar('bia');pronto();ok('quem voltou acha o seu, sem misturar',N()==1 and J("!localStorage.trainsmart1cg_bia&&!!localStorage.trainsmart1cg_u3||!!localStorage.trainsmart1cg_u2"))
    # ---- histórico guardado e marcas novas feitas depois, sem conta: junta tudo
    J("(()=>{localStorage.trainsmart1cg_bia=JSON.stringify({S:{log:[{t:3,at:1600000000000}],kg:{}},U:null,UA:{1:{t:1,s:2}},b:{log:[]}});localStorage.removeItem('trainsmart1cd')})()");sai();J("localStorage.removeItem('trainsmart1cd')")
    entrar('bia');espera('Juntar');t('#jok');pronto();ok('o guardado entra na soma',N()==2 and J("!localStorage.trainsmart1cg_bia"))
    sai(True);J("localStorage.trainsmart1cg_bia=JSON.stringify({S:{log:[{t:3,at:1600000000000}],kg:{_nome:'Bia'}},U:{t:1,s:1},UA:{0:{t:0,s:2},9:{}},b:{log:[],kg:{}}})");entrar('bia');pronto();ok('aparelho vazio recebe o guardado e o da conta',N()==2)
    # ---- sem espaço para guardar o da outra pessoa
    J("(()=>{localStorage.trainsmart1cd=JSON.stringify('outra');const s=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(/cg_outra/.test(k))throw new Error('cheio');return s.call(this,k,v)}})()")
    sai();J("localStorage.trainsmart1cd=JSON.stringify('outra')");entrar('bia');erro('sem espaço');t('#jx');g.reload();g.wait_for_timeout(500)

    # ---- Google: nome longo, sem e-mail, cancelar, criar, excluir
    g=pg(semente=False,antes=nuvem(measurementId=None,recaptcha=None));J("window.GOOGLE={email:'g@example.com',nome:'Maria Fernanda de Souza Lima'}");t('#pgo');espera('autorize')
    ok('nome longo vira o primeiro',g.locator('#cno').input_value()=='Maria');ok('sem estatísticas, sem a pergunta',g.locator('[data-an]').count()==0);t('#ce');pronto()
    t('[data-tab=ajustes]');t('#cpr');ok('aviso só com o que existe','reCAPTCHA' not in g.locator('#callb').inner_text() and 'Analytics' not in g.locator('#callb').inner_text());t('#jx')
    t('#cex');ok('Google confirma pela janela','o Google vai pedir' in g.locator('#callb').inner_text());falha(g,confirma='auth/user-mismatch');t('#jok');erro('mesma conta do Google');falha(g);t('#jok');espera('Conta excluída');t('#jx')
    g=pg(semente=False,antes=nuvem());J("window.GOOGLE={email:'',nome:''}");t('#pgo');espera('autorize');g.locator('#cno').fill('Kim');t('#ce');pronto()
    J("window.FALHA0=1");g.reload();g.wait_for_timeout(500);ok('segue na conta sem e-mail',J("JSON.parse(localStorage.trainsmart1c).email")=='')
    # excluir antes de a biblioteca carregar
    g=pg(semente=False,antes=nuvem(),init="window.DEMORA={abre:900};"+perfil('Kim',[(1,0)])+PL+"localStorage.nv??=JSON.stringify({contas:{x:{uid:'k',email:'x',google:true,ok:true}},docs:{},eu:'x'});localStorage.trainsmart1c??=JSON.stringify({uid:'k',email:'x',g:true,ok:true})")
    t('[data-tab=ajustes]');t('#cex');t('#jok');espera('Conta excluída');t('#jx')

    # ---- respostas da nuvem ao entrar
    def fim(c,x,nome='Alex',**k):
        global g
        g=pg(semente=False,antes=nuvem(),init=perfil(nome,[(1,0)])+contas(bia=None if c!='versao' else 99));falha(g,**k);entrar('bia')
        if c=='versao':erro(x)
        else:espera('autorize');g.locator('#cno').fill('Alex');t('#ce');ok('ao entrar: '+c,x in pronto())
    fim('robo','não confirmou este acesso',troca='robo');t('[data-tab=ajustes]');ok('Ajustes explica','não confirmou' in g.locator('#cst').inner_text())
    fim('sem internet','assim que a internet voltar',troca='unavailable')
    J("window.FALHA={troca:'auth/user-token-expired'}");J("dispatchEvent(new Event('online'))");g.wait_for_timeout(300);t('[data-tab=ajustes]');ok('login vencido pede para entrar de novo','Entre de novo' in g.locator('#cst').inner_text());falha(g);t('#cen');ok('abre a janela de entrar',tit()=='Sua conta');t('#cpv');t('#jx');t('#eja');t('#jx');ok('voltar cai nela de novo',tit()=='Sua conta');t('#jx')
    g=pg(semente=False,antes=nuvem(),init=perfil('Bia',[(1,0)])+PL+contas(bia=99)+"localStorage.nv=localStorage.nv.replace('\"eu\":null','\"eu\":\"bia@example.com\"');localStorage.trainsmart1c??=JSON.stringify({uid:'bia',email:'bia@example.com',ok:true,rev:1})")
    t('[data-tab=ajustes]');ok('app antigo não grava por cima','Atualize o app' in g.locator('#cst').inner_text())
    # conta excluída em outro aparelho
    J("(()=>{const n=JSON.parse(localStorage.nv);n.docs={};localStorage.nv=JSON.stringify(n);window.FALHA={sair:'x'};dispatchEvent(new Event('online'))})()");g.wait_for_timeout(400);ok('excluída em outro aparelho: sai e guarda a cópia',J("!localStorage.trainsmart1c") and N()==1)

    # ---- sem conta: convite, "já tenho conta", Sobre
    g=pg(semente=False,antes=nuvem(),init=perfil('Alex',[(2,0),(1,1)])+PL)
    t('#lemc #cen');ok('convite abre a conta',tit()=='Sua conta');t('#jx');t('#cna');ok('agora não',g.locator('#lemc').count()==0)
    J("location.hash='sobre'");g.wait_for_timeout(300);ok('Sobre, sem conta','Se você criar uma conta' in J("document.querySelector('#app').textContent"))
    g=pg(semente=False,antes=nuvem(),init=PL+"window.FALHA={abre:'x'}");t('#cja');ok('já tenho conta',tit()=='Entrar');t('#jx');erro('Sem internet')
    print('ERROS',er)
