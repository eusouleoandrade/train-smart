# ao concluir o cardio, a janela de tempo, distância e inclinação abre sempre, já com o que foi anotado
from apoio.app import app
from apoio.dados import seed
from apoio.fotos import sheet
import json,re,time
def confere(lingua,porta):
    with app(porta) as (b,pg,ok,er):
        W=lambda n=300:g.wait_for_timeout(n);C=lambda q:g.locator(q).count();U=lambda:json.loads(g.evaluate('localStorage.trainsmart1u'));S=lambda:json.loads(g.evaluate('localStorage.trainsmart1'))
        AB=lambda:g.locator('#call').is_visible() and C('#c2k')==1
        val=lambda:[g.locator(q).input_value() for q in('#c2k','#c2t','#c2i') if C(q)]
        def poe(k,t,i=None):
            g.locator('#c2k').fill(k);g.locator('#c2t').fill(t)
            if i is not None:g.locator('#c2i').fill(i)
            g.locator('#jok').click();W()
        vai=lambda h:(g.evaluate(f"location.hash='{h}'"),W(500))
        def desf():
            g.locator('#ant').click();W();g.locator('#pula').click();W()
            if g.locator('#call').is_visible():g.locator('#jok').click();W()
        for lg in(lingua,):
            for es in(0,1):
                n=f'{lg} {"esteira" if es else "rua"}: ';g=pg(init=f"localStorage.trainsmart1lg=JSON.stringify('{lg}');")
                g.evaluate(f"(()=>{{const s=JSON.parse(localStorage.trainsmart1);s.es=!!{es};localStorage.trainsmart1=JSON.stringify(s)}})()");g.reload();W(700)
                vai('treino-1');ok(n+'lingua',g.locator('#nx').inner_text()==('Finish cardio' if lg=='en' else 'Concluir cardio'),g.locator('#nx').inner_text());g.locator('#nx').click();W();ok(n+'abre na primeira vez',AB())
                poe('4','3000','1' if es else None);ok(n+'grava',U()['cd']=={'km':4,'min':30,**({'inc':1} if es else {})},U().get('cd'));ok(n+'marca',U()['ok'].get('0')==1)
                desf();ok(n+'desfez','0' not in U()['ok'],U()['ok']);g.locator('#nx').click();W();a=AB();ok(n+'abre de novo depois de desfazer',a)
                if a:
                    ok(n+'vem preenchida',val()==['4','30:00']+(['1'] if es else []),val());g.screenshot(path=f'r-{lg}{es}.png');poe('5','4000','2' if es else None);ok(n+'corrige',U()['cd']['km']==5 and U()['cd']['min']==40,U()['cd'])
                    desf();g.locator('#nx').click();W();g.locator('#jx').click();W();ok(n+'cancelar nao conclui nem apaga',not U()['ok'].get('0') and U()['cd']['km']==5,U())
                # digitado antes na aba Anotar
                vai('treino-2');g.locator('#nx').click();W();ok(n+'abre em outro treino',AB() and val()[:2]==['',''])
                g.locator('#jx').click();W();ok(n+'nao anotar em branco',U()['ok'].get('0')==1 and not U().get('cd'),U())
                vai('treino-3');g.locator('#kg-cdk').fill('3');g.locator('#kg-cdt').fill('2500');g.locator('#kg-cdt').press('Tab');W();g.locator('#nx').click();W();ok(n+'quem preencheu a aba Anotar conclui direto',not AB() and U()['ok'].get('0')==1 and U()['cd']=={'km':3,'min':25},U())
                # mesmo treino, de novo, depois de finalizado
                vai('treino-1');g.evaluate("(()=>{const u=JSON.parse(localStorage.trainsmart1u);u.s=5;u.ok={0:1,1:1,2:1,3:1,4:1};localStorage.trainsmart1u=JSON.stringify(u)})()");g.reload();W(800);g.locator('#fin').click();W(500);g.reload();W(800);vai('treino-1');g.locator('#nx').click();W();ok(n+'abre no mesmo treino depois de finalizar',AB() and val()[:2]==['',''],(AB(),U().get('cd')))
                if AB():g.locator('#jx').click();W()
                # corrida: salvar, desmarcar e salvar de novo sempre passa pelos campos
                for v in(1,2):
                    vai('corrida-1-0');g.locator('#salva').click();W();ok(n+f'corrida {v}: campos',g.locator('#kg-km').is_visible() and g.locator('#kg-tp').is_visible() and C('#kg-ic')==es);g.locator('#kg-tp').fill('4000');g.locator('#salva').click();W(500);ok(n+f'corrida {v}: grava',len(S()['ela']['log'])==1,S()['ela']['log'])
                    g.reload();W(700)
                    if v==1:vai('corrida-1-0');g.locator('#tira').click();W();g.locator('#jok').click();W(500);ok(n+'corrida desmarcada',not S()['ela']['log'])
        print('ERROS',er)
if __name__=='__main__':confere('pt',8185)
