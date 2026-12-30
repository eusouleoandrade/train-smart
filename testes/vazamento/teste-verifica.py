"""Confere a própria verificação: o que ela recusa e o que ela deixa passar. Uso: python3 testes/vazamento/teste-verifica.py"""
import pathlib,re,sys,unittest
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from verifica import confere
# montados em pedaços, para este arquivo não ser recusado
RUINS={
 'chave privada':'-----BEGIN '+'PRIVATE KEY-----','token do GitHub':'gh'+'p_'+'a1B2'*9,'token de API':'sk'+'-ant-'+'x9Y8'*8,'chave da AWS':'AK'+'IA'+'ABCD1234EFGH5678',
 'segredo do Google':'GOC'+'SPX-'+'a'*28,'token de sessão':'.'.join(('ey'+'J'+'a'*20,'ey'+'J'+'b'*20,'c'*20)),'chave do Google':'AI'+'za'+'Z'*35,
 'token de depuração do App Check':'-'.join(('0A1B2C3D','4E5F','4A6B','8C7D','0'*12)),
 'e-mail':'pessoa'+'@'+'provedor.com.br','telefone':'(11) 9'+'8765-4321','CPF':'123.456'+'.789-09','pasta de computador':'/Us'+'ers/fulano/projeto',
}
mot=lambda n,t,pub=(),part=():[m for _,m in confere(n,t.encode() if isinstance(t,str) else t,set(pub),part)]
class Verifica(unittest.TestCase):
    def test_recusa_cada_formato(self):
        for motivo,texto in RUINS.items():
            with self.subTest(motivo):self.assertIn(motivo,mot('fonte/src/app.js','const x="'+texto+'";'))
    def test_diz_a_linha(self):self.assertEqual(confere('a.md',('a\nb\n'+RUINS['CPF']).encode(),set(),[]),[(3,'CPF')])
    def test_aceita_a_configuracao_publica(self):self.assertEqual(mot('index.html',RUINS['chave do Google'],pub=[RUINS['chave do Google']]),[])
    def test_aceita_email_de_exemplo(self):self.assertEqual(mot('testes/a.py','ana@example.com'),[])
    def test_perfil_fora_da_lista(self):
        for t,m in(("kg:{_nome:'Fulano'}",'nome'),("{\"_peso\":\"73,5\"}",'peso'),("_alt:'191'",'altura'),("ela:{id:'41'}",'idade')):
            with self.subTest(m):self.assertEqual(mot('testes/navegador/x.py',t),[m+' fora da lista de dados fictícios'])
    def test_perfil_ficticio_passa(self):self.assertEqual(mot('testes/navegador/x.py',"kg:{_nome:'Alex',_peso:'96',_alt:'180',_id:'33',_meta:'84'}"),[])
    def test_perfil_so_vale_nos_testes(self):self.assertEqual(mot('fonte/src/app.js',"{nome:'Fulano'}"),[])
    def test_data_exata(self):
        self.assertEqual(len(mot('testes/x.py','at:17'+'90000123456')),1);self.assertEqual(mot('testes/x.py','at:1790000000000'),[])
    def test_lista_particular_sem_mostrar_o_termo(self):
        r=mot('a.md','moro na Rua Tal, 10',part=[re.compile('rua tal',re.I)]);self.assertEqual(r,['termo da lista particular'])
    def test_foto_com_exif(self):
        self.assertTrue(mot('docs/a.jpg',b'\xff\xd8\0\0Exif\0\0abc'));self.assertEqual(mot('docs/a.jpg',b'\xff\xd8\0\0abc'),[])
    def test_biblioteca_so_segredos(self):self.assertEqual(mot('assets/js/x.js',RUINS['e-mail']),[]);self.assertTrue(mot('assets/js/x.js',RUINS['chave da AWS']))
if __name__=='__main__':unittest.main()
