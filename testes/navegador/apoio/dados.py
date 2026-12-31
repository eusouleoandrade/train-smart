"""Dados fictícios usados pelos testes. Nunca copiar dados de uma pessoa real para cá."""
K="kg:{_peso:'96',_meta:'84',_alt:'180',_id:'33',_fq:3}";E="kg:'62',alt:'165',id:'29',vs:'29',lv:'7:40',gd:'10',gt:{10:'1:00:00'}"
def seed(l,e): return "if(!localStorage.trainsmart1){const D=864e5,n=Date.now();localStorage.trainsmart1=JSON.stringify({%s,log:[%s],ela:{%s,log:[%s]}});localStorage.trainsmart1md='true'}"%(K,l,E,e)
# faz o papel do banco do artefato, que existe quando o app abre como artefato
MOCK="""window.__db=JSON.parse(sessionStorage.getItem('db')||'null');window.claude={use:async n=>n==='db'?{doc:()=>({get:async()=>({exists:!!window.__db,metadata:{fromCache:false},data:()=>window.__db}),set:async v=>{window.__db=v;sessionStorage.setItem('db',JSON.stringify(v))}})}:null}"""
# dados de uma versão antiga do app, com campos que já não existem
ANTIGO="""if(!sessionStorage.getItem('db'))sessionStorage.setItem('db',JSON.stringify({"dias":{"ela":[0,2,4,6]},"ela":{"alt":"165","id":"29","kg":"62","log":[{"at":1790000000000,"r":0,"w":0},{"at":1790100000000,"km":12,"p":"10","r":3,"w":0}],"p":"10"},"hc":{},"kg":{"_peso":"96","_meta":"84"},"log":[],"m":[5,0,0,0],"nt":{},"sw":{"su":"sc"}}));"""
ANTIGO_COMPLETO=ANTIGO.replace('"_peso":"96","_meta":"84"','"_alt":"180","_fq":5,"_id":"33","_meta":"84","_peso":"96"')
# pouco mais de uma semana de uso, com treinos, corridas e cargas
SEMANA="""if(!localStorage.trainsmart1){const D=864e5,n=Date.now();localStorage.trainsmart1=JSON.stringify({kg:{_peso:'96',_meta:'84',_alt:'180',_id:'33',_fq:3},hc:{su:[{at:n-9*D,kg:12},{at:n-2*D,kg:14}],ro:[{at:n-D,kg:9}]},log:[{t:0,at:n-9*D,d:62},{t:1,at:n-6*D},{t:2,at:n-2*D,d:55}],ela:{kg:'62',alt:'165',id:'29',log:[{p:'10',w:0,r:0,km:6,min:46,ef:0,at:n-5*D},{p:'10',w:0,r:1,km:6,at:n-3*D},{p:'10',w:0,r:3,km:11.5,min:91,at:n-D}]}})}"""
import json,time
D=86400000
def ha(dias):return int(time.time()*1000)-int(dias*D)
ELE={'_nome':'Alex','_peso':'96','_meta':'84','_alt':'180','_id':'33','_fq':3,'_sx':'m'};ELA={'kg':'62','alt':'165','id':'29','vs':'29','lv':'7:40','gd':'10','gt':{'10':'1:00:00'}}
def guarda(dados=None,**chaves):
    """Script que grava o estado do app antes de ele abrir, uma vez por página. guarda({'log':[...]},p='ela',lg='en')
    O aviso das medalhas do que já foi feito (md) vem como já visto; md=None deixa aparecer"""
    c={**({'':dados} if dados is not None else {}),'md':True,**chaves};c={k:v for k,v in c.items() if v is not None}
    return 'if(!sessionStorage.g){sessionStorage.g=1;%s}'%''.join(f"localStorage['trainsmart1{k}']={json.dumps(json.dumps(v))};" for k,v in c.items())
