#!/usr/bin/env python3
"""Recusa chave secreta e dado pessoal. O repositório é público, e o que sobe fica no histórico para sempre.

  python3 testes/vazamento/verifica.py                 todos os arquivos que o Git acompanha, mais os novos
  python3 testes/vazamento/verifica.py --commit        só o que está pronto para o commit (usado por .githooks/pre-commit)
  python3 testes/vazamento/verifica.py --desde COMMIT  cada versão de cada arquivo criada desde aquele commit (usado no pipeline)

Este arquivo também é público, então não contém os dados que protege. Ele funciona de três jeitos:
1. procura o formato de chaves, senhas, documentos, telefones, e-mails e pastas de computador;
2. nos testes, só aceita perfis da lista de dados fictícios abaixo: qualquer outro nome, peso, altura ou idade é recusado;
3. compara com uma lista particular, um termo por linha, que não vai para o repositório: o arquivo .dados-pessoais, na raiz,
   ou o segredo DADOS_PESSOAIS do GitHub. O aviso diz onde está o termo, sem mostrar qual é.

Para ligar no seu computador, uma vez: git config core.hooksPath .githooks"""
import json,os,pathlib,re,subprocess,sys
RAIZ=pathlib.Path(__file__).resolve().parents[2]
# ---- 1. formatos
SEGREDOS={
 'chave privada':r'-----BEGIN (?:[A-Z]+ )*PRIVATE KEY|"private_key(?:_id)?"\s*:\s*"[^"]{8}',
 'token do GitHub':r'\bgh[pousr]_[A-Za-z0-9]{30,}|\bgithub_pat_[A-Za-z0-9_]{30,}',
 'token de API':r'\bsk-(?:ant-|proj-)?[A-Za-z0-9_-]{24,}|\bxox[abprs]-[A-Za-z0-9-]{12,}|\bnpm_[A-Za-z0-9]{30,}',
 'chave da AWS':r'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b',
 'segredo do Google':r'\bGOCSPX-[A-Za-z0-9_-]{20,}|\bya29\.[A-Za-z0-9_-]{20,}|\b1//0[A-Za-z0-9_-]{30,}',
 'chave de servidor do Firebase':r'\bAAAA[A-Za-z0-9_-]{7}:[A-Za-z0-9_-]{100,}',
 'token de sessão':r'\beyJ[A-Za-z0-9_-]{15,}\.eyJ[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{10,}',
 'token de depuração do App Check':r'\b[0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-4[0-9A-Fa-f]{3}-[89ABab][0-9A-Fa-f]{3}-[0-9A-Fa-f]{12}\b', # um UUID
 'chave do Google':r'\bAIza[A-Za-z0-9_-]{35}',
}
PESSOAIS={
 'e-mail':r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\b',
 'telefone':r'(?<![\d.])(?:\+?55\s?)?\(?[1-9]\d\)?\s?9\d{4}-\d{4}\b',
 'CPF':r'\b\d{3}\.\d{3}\.\d{3}-\d{2}\b',
 'pasta de computador':r'(?:/Users/|/home/|C:\\Users\\)(?!user\b|runner\b)[A-Za-z][\w.-]+',
}
EMAIL_OK=re.compile(r'@(?:[\w-]+\.)*example\.com$|^(?:exemplo|exemplo\.google)@email\.com$|^apptrainsmart@gmail\.com$|^noreply@|^git@github\.com$')
# ---- 2. dados fictícios. Perfil novo em um teste entra aqui, nunca copiado de uma pessoa
FICTICIOS={
 'nome':{'','Alex','Ana','Bia','Gil','Kim','Teste','Maria Fernanda','Maria Fernanda de Souza Lima'},
 'peso':{'','60','62','80','88','95','96','100'},'meta':{'75','80','84'},
 'altura':{'160','165','170','178','180'},'idade':{'29','30','33','35'},
}
for c,v in {'peso':'50 84 84,6 89 140 160 170','meta':'50 52 60 78 85 100 110','altura':'150 190 200','idade':'18 20 90 100'}.items():FICTICIOS[c]|=set(v.split()) # extremos, para os limites das contas
CAMPO={'_nome':'nome','nome':'nome','_peso':'peso','_meta':'meta','_alt':'altura','alt':'altura','_id':'idade','id':'idade'}
PERFIL=re.compile(r'''(?<![\w#.$-])["']?(_nome|nome|_peso|_meta|_alt|alt|_id|id)["']?\s*:\s*(["'])([^"'\\{}]*)\2''')
MOMENTO=re.compile(r'\b1[6-9]\d{11}\b') # data exata, em milissegundos: sinal de registro copiado de um aparelho
DE_TESTE=re.compile(r'^(?:testes|fonte/ferramentas)/.*\.(?:py|m?js|json)$')
# bibliotecas prontas: só os segredos valem para elas
BIBLIOTECA=re.compile(r'^(?:assets/js|fonte/terceiros)/|^fonte/(?:nuvem|medida)\.js$|^assets/fontes/')
def publicas(): # o que o próprio Firebase entrega a quem abre o site: a configuração em src/firebase.json
    try:return {str(v) for v in json.loads((RAIZ/'fonte/src/firebase.json').read_text()).values()}
    except OSError:return set()
def particulares():
    f=RAIZ/'.dados-pessoais';t=os.environ.get('DADOS_PESSOAIS','')+'\n'+(f.read_text() if f.exists() else '')
    return [re.compile(r'(?<!\w)'+re.escape(x.strip())+r'(?!\w)',re.I) for x in t.splitlines() if x.strip() and not x.startswith('#')]
def confere(nome,dados,pub,part):
    """Devolve [(linha, motivo)] de um arquivo."""
    achados=[]
    if b'\0' in dados[:8000]:
        if re.search(rb'Exif\0\0|eXIf|GPSLatitude|<x:xmpmeta',dados):achados.append((0,'foto com dados de câmera ou de lugar (Exif)'))
        return achados
    t=dados.decode('utf-8','replace');linha=lambda m:t.count('\n',0,m.start())+1
    for n,r in SEGREDOS.items():
        for m in re.finditer(r,t):
            if m[0] not in pub:achados.append((linha(m),n))
    for r in part:
        for m in r.finditer(t):achados.append((linha(m),'termo da lista particular'))
    if BIBLIOTECA.match(nome):return achados
    for n,r in PESSOAIS.items():
        for m in re.finditer(r,t):
            if n!='e-mail' or not EMAIL_OK.search(m[0]):achados.append((linha(m),n))
    if DE_TESTE.match(nome) and not nome.startswith('testes/vazamento/'): # os exemplos daqui são de propósito
        for m in PERFIL.finditer(t):
            c=CAMPO[m[1]]
            if m[3].strip() not in FICTICIOS[c] and (c=='nome' or re.fullmatch(r'[\d.,]+',m[3])):achados.append((linha(m),f'{c} fora da lista de dados fictícios'))
        for m in MOMENTO.finditer(t):
            if not m[0].endswith('00000'):achados.append((linha(m),'data exata, como as dos registros reais'))
    return achados
def git(*a,**k):return subprocess.run(['git',*a],cwd=RAIZ,check=True,stdout=subprocess.PIPE,**k).stdout
def arquivos(args):
    if '--commit' in args:
        for n in git('diff','--cached','--name-only','--diff-filter=d','-z').decode().split('\0'):
            if n:yield n,n,git('show',':'+n)
    elif '--desde' in args:
        base=args[args.index('--desde')+1]
        for c in git('rev-list','--reverse',f'{base}..HEAD').decode().split():
            for n in git('diff-tree','--root','--no-commit-id','--name-only','--diff-filter=d','-r','-m','-z',c).decode().split('\0'):
                if n:yield n,f'{n} (commit {c[:7]})',git('show',f'{c}:{n}')
            yield 'mensagem',f'mensagem do commit {c[:7]}',git('log','-1','--format=%B',c)
    else:
        for n in git('ls-files','-co','--exclude-standard','-z').decode().split('\0'):
            if n and (RAIZ/n).is_file():yield n,n,(RAIZ/n).read_bytes()
def main(args):
    pub,part=publicas(),particulares();q=0;ruins=[]
    for n,onde,d in arquivos(args):
        q+=1;ruins+=[f'{onde}, linha {l}: {m}' for l,m in confere(n,d,pub,part)]
    if ruins:
        print('RECUSADO. Tire isto antes de enviar:');print('\n'.join('  '+r for r in dict.fromkeys(ruins)));return 1
    print(f'Nenhum segredo nem dado pessoal em {q} arquivos'+('.' if part else ' (sem a lista particular).'));return 0
if __name__=='__main__':sys.exit(main(sys.argv[1:]))
