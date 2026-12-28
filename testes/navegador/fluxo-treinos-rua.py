# o fluxo inteiro, só com toques, como uma pessoa: treinos A a E ou 8 corridas, duas vezes seguidas, desfazendo e refazendo cada etapa na segunda.
# Este arquivo faz os treinos ao ar livre; os outros três fluxo-*.py usam a mesma função
from apoio.app import app
from apoio.dados import seed
from apoio.fotos import sheet
import json,re,time
def fluxo(QUAL,ES,porta):
    with app(porta,boneco=False) as (b,pg,ok,er):
        t0=time.time();T=lambda q:g.locator(q).first.inner_text().replace('\n',' ');W=lambda n=60:g.wait_for_timeout(n);C=lambda q:g.locator(q).count();V=lambda q:C(q)>0 and g.locator(q).first.is_visible()
        J=lambda k:json.loads(g.evaluate(f'localStorage.{k}'));U=lambda:J('trainsmart1u');S=lambda:J('trainsmart1');K=lambda q:(g.locator(q).first.click(),W())
        # o relógio anda na hora: descanso e prancha terminam de verdade, sem esperar
        g=pg(init="{const n=Date.now.bind(Date);window.__o=+(sessionStorage.o||0);Date.now=()=>n()+window.__o}")
        anda=lambda s:(g.evaluate(f"window.__o+={s*1000};sessionStorage.o=window.__o"),W(1100))
        fecha=lambda:K('#dc') if V('#done') else None
        print(g.locator('#app').inner_text()[:200].replace('\n',' '))
        def desfaz(n,i): # volta à etapa i, já marcada, e desfaz
            K('#menu');K(f'.mnu [data-s="{i}"]');ok(n+'volta marcada',V('.opc') and U()['ok'].get(str(i))==1);K('#pula');ok(n+'desfeita',str(i) not in U()['ok'] and not V('.opc'),U()['ok'])
        def cardio(n,km,tp,antes=None):
            ok(n+'botao',T('#nx')=='Concluir cardio',T('#nx'));K('#nx');ok(n+'abre a janela dos campos',V('#c2k') and V('#c2t') and C('#c2i')==ES)
            if antes:ok(n+'campos preenchidos',[g.locator('#c2k').input_value(),g.locator('#c2t').input_value()]==antes,antes)
            g.locator('#c2k').fill(km);g.locator('#c2t').fill(tp)
            if ES:g.locator('#c2i').fill('2')
            K('#jok');ok(n+'concluida',U()['ok'].get('0')==1 and U()['s']==1,U())
        def series(n,i,corre): # faz série por série; corre: descanso contado até o fim
            q=0
            while q<9 and U()['s']==i and not U()['ok'].get(str(i)):
                t=T('#nx')
                if t.startswith('Começar série') and not V('#rst'):K('#nx');anda(31)
                else:K('#nx')
                q+=1;ok(n+f'serie {q} contada',U()['ticks'].get(str(i))==q,U()['ticks'])
                if V('#rst [data-rp]'):K('#rst [data-rp="12"]')
                if corre and q==1:K('#rst [data-rm="1"]');ok(n+'descanso conta',V('#clock'));anda(61);ok(n+'descanso acaba',T('#what')=='Pronto, pode começar',T('#what'))
                K('#nx')
            ok(n+'concluida no fim das series',U()['ok'].get(str(i))==1 and U()['s']==i+1,U());return q
        def treino(v,i):
            n0=f'volta {v}, treino {"ABCDE"[i]}: ';m=len(S()['log']);ok(n0+'e o da vez',V('#start') and T('.hero h1')==['Peito e Costas','Ombro e Bíceps'][i] if i<2 else V('#start'),T('.hero'));K('#start')
            if not V('#nx'):K('#start')
            if ES and v==1 and i==0:K('#swp');K('#swap [data-on="1"]');K('#swu')
            ok(n0+'comeca limpo',U()['ok']=={} and not U().get('cd') and U()['ticks']=={} and U()['s']==0,U());tot=int(T('.pt1').split(' de ')[1])
            for e in range(tot):
                nome=T('h1');n=f'{n0}{nome}: ';ok(n+'etapa certa',T('.pt1')==f'Etapa {e+1} de {tot}',T('.pt1'))
                if e==0:
                    cardio(n,'4','3000')
                    if v==2:desfaz(n,0);cardio(n+'de novo, ','5','4000',['4','30:00'])
                elif T('#nx')=='Concluir escada':
                    K('#nx');ok(n+'concluida',U()['ok'].get(str(e))==1)
                    if v==2:desfaz(n,e);K('#nx');ok(n+'concluida de novo',U()['ok'].get(str(e))==1)
                else:
                    s=series(n,e,v==1 and e==1)
                    if v==2:
                        desfaz(n,e);ok(n+'series continuam',U()['ticks'].get(str(e))==s);K('#nx');ok(n+'concluida de novo',U()['ok'].get(str(e))==1,U())
                        if e<tot-1:ok(n+'segue para a proxima',U()['s']==e+1,U()['s'])
                if v==1 and e==2:g.reload();W(500);ok(n+'recarregar mantem',len(U()['ok'])==3,U())
            ok(n0+'resumo tudo feito',T('h1')=='Resumo do treino' and 'Tudo marcado' in T('.ptop') and C('.rsm.fal')==0,T('.hero'));r=T('.rsm');ok(n0+'resumo tem o cardio',('5 km em 40:00' if v==2 else '4 km em 30:00') in r and ('na esteira' in r)==bool(ES),r)
            K('#fin');L=S()['log'];l=L[-1];c=l.get('c') or {};ok(n0+'um registro novo',len(L)==m+1 and l['t']==i,l);ok(n0+'cardio no historico',c.get('km')==(5 if v==2 else 4) and c.get('min')==(40 if v==2 else 30) and c.get('inc',0)==2*ES and l.get('es',0)==ES,l)
            ok(n0+'repeticoes no historico',len(l.get('ex',{}))>=2 and all(set(x['r'])=={12} for x in l['ex'].values()),l.get('ex'));ok(n0+'nada pulado','pu' not in l,l);ok(n0+'festa',V('#done'));fecha();anda(90000)
        if QUAL=='treinos':
            for v in(1,2):
                for i in range(5):treino(v,i)
            print('treinos',round(time.time()-t0),'s')
        else:
            if ES:g.evaluate("(()=>{const s=JSON.parse(localStorage.trainsmart1);s.es=true;localStorage.trainsmart1=JSON.stringify(s)})()");g.reload();W(500)
            K('#who-ela');fecha()
            for k in range(8):
                n=f'corrida {k+1}: ';fecha();ok(n+'aberta pela pagina',V('#abre'));K('#abre');t=T('h1');K('#salva');ok(n+t+': campos',V('#kg-km') and V('#kg-tp') and C('#kg-ic')==ES)
                if k>=4: # marca, desmarca e refaz
                    g.locator('#kg-tp').fill('5000');K('#salva');fecha();K(f'.bl [data-w="{k//4}"]');K(f'[data-o="{k%4}"]')
                    W();ok(n+'reabre',T('h1')==t,T('h1'));K('#tira');K('#jok');ok(n+'desmarcada',len(S()['ela']['log'])==k,len(S()['ela']['log']));fecha();K('#abre');ok(n+'volta a ser a da vez',T('h1')==t,T('h1'));K('#salva');ok(n+'campos de novo',V('#kg-tp') and g.locator('#kg-tp').input_value()=='' and C('#kg-ic')==ES)
                km=float(g.locator('#kg-km').input_value().replace(',','.'));g.locator('#kg-tp').fill((lambda m:f'{m//60}:{m%60:02d}:00' if m>59 else f'{m}:00')(int(km*8)))
                if ES:g.locator('#kg-ic').fill('1')
                K('[data-ef="1"]');K('#salva');L=S()['ela']['log'];l=L[-1];ok(n+'gravada',len(L)==k+1 and l['w']==k//4 and l['r']==k%4 and l['km']==km and l['min']==int(km*8) and l['ef']==1 and l.get('es',0)==ES and l.get('inc',0)==ES,l);fecha();anda(90000)
        g.locator('[data-tab=progresso]').click();W(300);ok('historico abre','NaN' not in g.inner_text('#app') and 'undefined' not in g.inner_text('#app'))
        print('tudo',round(time.time()-t0),'s');print('ERROS',er)
if __name__=='__main__':fluxo('treinos',0,8195)
