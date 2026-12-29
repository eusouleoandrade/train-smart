# telas da conta: entrada, criar, entrar, Google, recuperar a senha, juntar históricos, sair e excluir, com cada resposta de erro
from apoio.app import app
from apoio.conta import nuvem,falha
import json
EN="localStorage.trainsmart1pl='true'";LS="JSON.parse(localStorage.trainsmart1||'{}')"
with app(8211,boneco=False) as (b,pg,ok,er):
    msg=lambda:g.locator('#callm').inner_text();tit=lambda:g.locator('#callh').inner_text();t=lambda q:g.locator(q).click()
    def espera(x):g.locator(f'#callh:has-text("{x}")').wait_for()
    def erro(x):g.locator(f'#callm:has-text("{x}")').wait_for()
    def criar(m,nome='Alex'):
        g.locator('#cem').fill(m);g.locator('#cse').fill('senha1234');t('#ce');espera('autorize');g.locator('#cno').fill(nome);t('#ce')
    def ajustes():t('[data-tab=ajustes]')
    def pronto():g.locator('#callh:has-text("Pronto"),#callh:has-text("Você entrou")').wait_for();t('#jx')

    # ---- tela de entrada
    g=pg(antes=nuvem(),init="if(!sessionStorage.f){sessionStorage.f=1;window.FALHA={abre:'auth/network-request-failed'}}");ok('a entrada aparece',g.locator('#porta').is_visible())
    t('#ppv');ok('aviso de privacidade',tit()=='Aviso de privacidade' and 'reCAPTCHA' in g.locator('#callb').inner_text());t('#jx');ok('volta à entrada',g.locator('#porta').is_visible() and not g.locator('#call').is_visible())
    t('#plg');ok('entrada em inglês',g.locator('#pnova').inner_text()=='Create account' and g.evaluate('document.activeElement.id')=='plg');t('#plg')
    t('#pgo');erro('Sem internet');t('#ce');erro('Sem internet');falha(g);t('#ce');erro('Tudo pronto');t('#jx')
    falha(g,google='auth/popup-closed-by-user');t('#pgo');erro('foi fechada');t('#jx')
    t('#pja');ok('entrar',tit()=='Entrar');g.locator('#cem').fill('ana');t('#ce');ok('e-mail incompleto','e-mail' in msg());g.locator('#cem').fill('ana@example.com');t('#ce');ok('sem senha',msg()=='Digite a senha.')
    t('#cver');ok('mostra a senha',g.locator('#cse').get_attribute('type')=='text');t('#cver');ok('esconde a senha',g.locator('#cse').get_attribute('type')=='password')
    falha(g,entrar='auth/invalid-credential');g.locator('#cse').fill('errada12');g.locator('#cse').press('Enter');erro('incorretos')
    t('#cesq');ok('recuperar leva o e-mail',g.locator('#cem').input_value()=='ana@example.com');g.locator('#cem').fill('x');t('#ce');ok('recuperar confere o e-mail','e-mail' in msg())
    falha(g,recuperar='codigo-novo');g.locator('#cem').fill('ana@example.com');t('#ce');erro('Não deu certo');falha(g);t('#ce');espera('Confira o seu e-mail');t('#jx');ok('volta para entrar',tit()=='Entrar' and g.locator('#cem').input_value()=='ana@example.com')
    t('#cesq');t('#jx');ok('desiste de recuperar',tit()=='Entrar');t('#jx');ok('volta à entrada, de novo',not g.locator('#call').is_visible())
    # ---- criar conta
    t('#pnova');t('#cpv');t('#jx');ok('do aviso, volta para criar conta',tit()=='Criar conta');g.locator('#cem').fill('ana@example.com');g.locator('#cse').fill('curta');g.locator('#cem').press('a');g.locator('#cem').press('Backspace');t('#ce');ok('senha curta','8 caracteres' in msg())
    g.locator('#cse').fill('senha1234');t('#ce');espera('autorize');ok('estatística vem marcada',g.locator('[data-an="1"]').get_attribute('aria-pressed')=='true')
    t('#cpv');t('#jx');espera('autorize');g.locator('#cno').fill(' ');t('#ce');ok('nome obrigatório',msg()=='Digite o seu nome.');falha(g,excluir='codigo-novo');t('#jx');erro('Não deu certo');falha(g);t('#jx')
    g.wait_for_function("document.querySelector('#call').hidden");ok('cancelar não deixa conta',g.evaluate("JSON.parse(localStorage.nv).eu===null&&!localStorage.trainsmart1c"))
    t('#pnova');criar('ana@example.com','Ana');pronto();ok('conta criada, estatística ligada',g.evaluate("localStorage.trainsmart1an==='true'&&JSON.stringify(window.MED[0])==='[\"liga\",true]'"))
    CAD="JSON.stringify((window.MED||[]).filter(x=>x[0]==='sign_up'))";ok('estatística registra o cadastro, uma vez',g.evaluate(CAD)=='[["sign_up",{"method":"email"}]]',g.evaluate(CAD))
    t('[data-tab=dieta]');g.wait_for_timeout(200);ok('envia só o nome da tela',g.evaluate("JSON.stringify(MED.at(-1))")=='["screen_view",{"firebase_screen":"dieta","firebase_screen_class":"app"}]')
    ajustes();t('[data-an="1"]');t('[data-an="0"]');ok('estatística desligada',g.evaluate("JSON.stringify(MED.at(-1))")=='["liga",false]' and g.evaluate("localStorage.trainsmart1an")=='false');t('[data-an="1"]')
    t('#cpr');t('#jx');t('[data-tab=sobre]') if g.locator('[data-tab=sobre]').count() else g.evaluate("location.hash='sobre'");g.wait_for_timeout(300);ok('Sobre cita a conta','na sua conta, no Firebase' in g.locator('#app').inner_text() or 'na sua conta, no Firebase' in g.evaluate("document.body.textContent"))

    # ---- recarregar: a confirmação do e-mail chega, com ou sem resposta
    g.evaluate("(()=>{const n=JSON.parse(localStorage.nv);n.contas['ana@example.com'].ok=true;localStorage.nv=JSON.stringify(n)})()");g.reload();g.wait_for_timeout(700);ok('e-mail confirmado',g.evaluate("JSON.parse(localStorage.trainsmart1c).ok"))
    # ---- nome e configuração com conta
    ajustes();g.locator('#kg-no').fill('');g.locator('#kg-no').press('Tab');ok('nome não fica vazio com conta',g.evaluate(LS+".kg._nome")=='Ana' and g.locator('#kg-no-e').inner_text()!='')
    # ---- sair
    t('#csa');t('#jx');t('#csa');t('[data-fc="0"]');falha(g,troca='unavailable');g.evaluate("window.DEMORA={troca:300}");t('#jok');g.wait_for_timeout(700);ok('sem conferir, não apaga a cópia',tit()=='Sair da conta?')
    falha(g);g.evaluate("window.DEMORA={}");t('#jx');t('#csa');t('[data-fc="0"]');falha(g,sair='codigo-novo');t('#jok');g.locator('#porta').wait_for();ok('saiu e apagou daqui',g.evaluate("!localStorage.trainsmart1cb&&!localStorage.trainsmart1c"));falha(g)
    # ---- entrar de novo, na mesma conta
    t('#pja');g.locator('#cem').fill('ana@example.com');g.locator('#cse').fill('senha1234');t('#ce');pronto();ok('o nome volta',g.evaluate(LS+".kg._nome")=='Ana')
    ajustes();g.evaluate("window.FALHA={troca:'unavailable'}");g.locator('#kg-p').fill('80');g.locator('#kg-p').press('Tab');g.wait_for_timeout(1900);ok('diz que espera a internet','Vai para a conta' in g.locator('#cst').inner_text())
    t('#csa');ok('sair avisa o que falta subir','ainda não foram' in g.locator('#callb').inner_text());t('#jok');g.locator('#porta').wait_for();ok('guarda de quem é a cópia',g.evaluate("!!localStorage.trainsmart1cd&&!!localStorage.trainsmart1cb"));falha(g)
    t('#pja');g.locator('#cem').fill('ana@example.com');g.locator('#cse').fill('senha1234');t('#ce');pronto();ok('o que não tinha subido sobe',g.evaluate("JSON.parse(Object.values(JSON.parse(localStorage.nv).docs)[0].dados).kg._peso")=='80')
    # ---- excluir, com senha
    ajustes();t('#cex');t('#jok');ok('pede a senha',msg()=='Digite a senha.');g.locator('#cse').fill('senha1234');falha(g,confirma='auth/wrong-password');t('#jok');erro('incorretos');falha(g);g.evaluate("window.DEMORA={troca:400}");g.evaluate("dispatchEvent(new Event('online'))");t('#jok');espera('Conta excluída');t('#jx')
    ok('excluída, e a cópia fica',g.evaluate("!localStorage.trainsmart1c&&Object.keys(JSON.parse(localStorage.nv).docs).length===0") and g.evaluate(LS+".kg._nome")=='Ana')
    # ---- cadastro nas estatísticas: com o Google, e só com autorização
    g=pg(semente=False,antes=nuvem());g.locator('#porta .gg').click();espera('autorize');t('#ce');pronto();ok('registra o cadastro com o Google',g.evaluate(CAD)=='[["sign_up",{"method":"google"}]]',g.evaluate(CAD))
    g=pg(semente=False,antes=nuvem());g.locator('#porta .gg').click();espera('autorize');t('[data-an="0"]');t('#ce');pronto();g.wait_for_timeout(300);ok('sem autorização, nada é enviado',not g.evaluate('window.MED'),g.evaluate(CAD))
    print('ERROS',er)
