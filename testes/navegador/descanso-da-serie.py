# descanso da série: escolher, recarregar e corrigir repetições
from apoio.app import app
from apoio.dados import seed
from apoio.fotos import sheet
import json,re,time
with app(8177) as (b,pg,ok,er):
    T=lambda q:g.locator(q).first.inner_text().replace('\n',' ');W=lambda n=250:g.wait_for_timeout(n);V=lambda q:g.locator(q).first.is_visible();U=lambda:json.loads(g.evaluate('localStorage.trainsmart1u'));C=lambda q:g.locator(q).count()
    et=lambda i:(g.locator('#menu').click(),g.locator(f'.mnu [data-s="{i}"]').click(),W(400))
    g=pg();g.evaluate("location.hash='treino-1'");W();et(1);g.locator('#nx').click();W();print(T('#rst'),'|',T('.prn'));ok('sem contar',not V('#clock') and T('#nx')=='Pular descanso');g.screenshot(path='d1.png')
    g.locator('[data-rp="12"]').click();W();ok('rep nao conta',not V('#clock') and '12' in str(U()['rp']));g.locator('[data-rm="2"]').click();W(400);ok('conta 2 min',T('#clock') in('2:00','1:59') and T('#nx')=='Começar série 2',T('#clock'));g.screenshot(path='d2.png');g.locator('#more').click();W();ok('+15',T('#clock').startswith('2:1'),T('#clock'))
    g.reload();W(900);ok('recarrega e segue',V('#clock') and T('#clock').startswith('2:1'),T('#clock'));g.locator('[data-rm="1"]').click();W();ok('troca tempo',T('#clock') in('1:00','0:59'));g.locator('#nx').click();W();ok('serie 2',T('#nx')=='Fiz a série 2 de 4' and not V('#rst') and V('.abas'))
    g.locator('[data-aba=peso]').click();g.locator('[data-ri="0"]').click();W();ok('editar nao conta',V('#jx') and not V('#clock') and 'de' not in U());g.screenshot(path='d3.png');g.locator('#jx').click();W();ok('fechar sem mudar',T('.rps')[:10].count('12')==1 and T('#nx')=='Fiz a série 2 de 4');g.locator('[data-ri="0"]').click();g.locator('#callb [data-rp="10"]').click();W();ok('editou',U()['rp']['1']['0']==10 and not V('#clock'));g.locator('[data-ri="0"]').click();g.locator('#jlp').click();W();ok('apagou','0' not in U()['rp']['1'])
    g.locator('#nx').click();W();g.locator('#ant').click();W();ok('voltar desfaz',T('#nx')=='Fiz a série 2 de 4');
    for i in range(2):g.locator('#nx').click();W();g.locator('#nx').click();W()
    g.locator('#nx').click();W();ok('ultima',T('#rst').find('Remada')>0,T('#rst'));g.locator('[data-rm="1"]').click();W();print(T('#nx'));g.go_back();W(500);ok('sai',not V('#clock'));g.locator('#start').click();W(500);ok('volta descansando',V('#clock'));g.locator('#nx').click();W(400);ok('proximo exercicio',T('h1')=='Remada unilateral',T('h1'))
    g.locator('#nx').click();W();g.evaluate("(()=>{const u=JSON.parse(localStorage.trainsmart1u);u.de.m=1;u.de.e=Date.now()-5;localStorage.trainsmart1u=JSON.stringify(u)})()");g.reload();W(900);ok('acabou',T('#what')=='Pronto, pode começar' and not V('#more'),T('#what'));g.locator('#nx').click();W();ok('segue',T('#nx')=='Fiz a série 2 de 4')
    et(4);C('#x');
    for i in range(3):g.locator('#nx').click();W();g.locator('#nx').click();W()
    g.locator('#nx').click();W();print(T('#rst')[:200],T('#nx'));
    g=pg();g.evaluate("location.hash='treino-1'");W();et(4);g.locator('#swp').click();W();g.locator('[data-x="pr"]').click();g.locator('#swu').click();W();g.locator('#nx').click();W();ok('prancha segura',V('#clock') and not V('#rst'));g.locator('#nx').click();W();print(T('#rst'));ok('prancha descansa',V('.rms') and C('#rst [data-rp]')==0);g.screenshot(path='d4.png')
    for w,h in((320,560),(375,553),(390,664)):
        g=pg(w,h);g.evaluate("location.hash='treino-1'");W();et(1);g.locator('#nx').click();W();g.locator('[data-rm="1"]').click();W();print(w,h,g.evaluate("[Math.round(document.querySelector('.act').getBoundingClientRect().top-document.querySelector('#rst').getBoundingClientRect().bottom),document.documentElement.scrollWidth-innerWidth]"));g.screenshot(path=f'e{w}.png')
    print('ERROS',er);sheet(['d1.png','d2.png','d3.png','d4.png','e320.png','e375.png'],'s40.png',664,1)
