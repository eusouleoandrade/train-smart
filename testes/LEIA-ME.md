# Testes

O [pipeline](../.github/workflows/pipeline.yml) roda tudo em cada pull request e em cada mudança na `main`. O resumo da execução, na aba Actions, mostra a cobertura.

| Pasta | O que garante | Comando |
| --- | --- | --- |
| `unitarios/` | Cálculos: calorias, ritmos, unidades, sequência, junção dos dados | `node --test testes/unitarios/*.test.mjs` |
| `navegador/` | Telas e fluxos completos, com toques, como uma pessoa usa | `python3 testes/navegador/roda.py` |
| `conta/` | Login, sincronização entre aparelhos e regras de acesso, no emulador | `bash testes/conta/roda.sh` |
| `conta/projeto-real.py` | Login, sincronização, regras e App Check no site publicado | só no pipeline, depois de publicar |
| `site/` | O site da raiz é exatamente o que a fonte gera | `python3 testes/site/confere.py` |
| `vazamento/` | Nenhuma chave secreta ou dado pessoal | `python3 testes/vazamento/verifica.py` |

## Preparar
- Python 3, Node 22 e `pip install -r testes/requisitos.txt && playwright install chromium`.
- Motor do Safari: `bash testes/navegador/instala-webkit.sh`.
- Conta: Java 25 e `npm install --global firebase-tools@16.0.1`. Se `unpkg.com` estiver bloqueado, `MDC=` indica a pasta do pacote `material-components-web@10`.

## Testes do navegador
- Só alguns: `python3 testes/navegador/roda.py esteira lembretes`. O texto e as fotos ficam em `navegador/saida/`.
- Teste novo: um arquivo com nome que diz o que ele confere, incluído com o tempo em `TESTES`, no `roda.py`. O começo comum está em `navegador/apoio/`.
- Etapa nova de treino ou corrida entra também nos testes `fluxo-*`, sempre com toques, sem gravar o estado direto no aparelho.
- O WebKit no Linux não é o Safari do iPhone, e o perfil de Android é o Chromium com tela e toque de celular. Silencioso, vibração e tela bloqueada só dão para conferir no aparelho.

## Cobertura
```bash
COBERTURA=/tmp/cob node --test testes/unitarios/*.test.mjs
python3 testes/navegador/roda.py --cobertura /tmp/cob
node testes/cobertura/relatorio.mjs /tmp/cob --faltas
```
Conta funções, ramos (cada lado de uma decisão) e instruções. Não conta por linha, porque o app tem linhas com dezenas de instruções, e uma executada contaria a linha inteira. Bibliotecas de terceiros ficam de fora. Os mínimos estão em `cobertura/minimos.json`: são 100%, e o pipeline falha abaixo disso. Código novo entra com o seu teste.

### O que fica fora no navegador
Ficam fora do percentual, e são testados em outro lugar: `sw.js`, no `sem-internet`, e `nuvem.mjs`, em `testes/conta`. `medida.mjs`, que só repassa eventos ao Google Analytics, não tem teste automático.

## Login no site publicado
O job "Login no site publicado" cria duas contas de teste no endereço de verdade, confere a sincronização entre dois aparelhos, o App Check e as regras, e apaga as contas. Ele roda na `main`, depois de publicar. Uma falha não desfaz a publicação.

O reCAPTCHA recusa navegador automático. Por isso o teste usa um token de depuração do App Check, que é **secreto**: com ele, qualquer programa passa pelo App Check. As regras do Firestore continuam valendo, então ele não dá acesso aos dados de ninguém.

1. Firebase > App Check > Apps > menu do app da web > Gerenciar tokens de depuração: adicione um token gerado e copie.
2. GitHub > Settings > Secrets and variables > Actions > New repository secret: nome `APP_CHECK_DEBUG_TOKEN`, valor do token.
3. Actions > Pipeline > Run workflow, na `main`, para testar sem mudar nada.

Sem o segredo, o job só avisa que o login não foi testado. Se o token vazar, apague-o no mesmo menu do Firebase e crie outro.

## Segredos e dados pessoais
- O app não usa nenhuma credencial secreta. O único segredo é o `APP_CHECK_DEBUG_TOKEN`, dos testes. O que está em `fonte/src/firebase.json` é público por definição do Firebase.
- Outro segredo, se um dia for preciso: Settings > Secrets and variables > Actions > New repository secret. No pipeline, o segredo entra só no `env` do passo que o usa, nunca no topo do arquivo, e nunca em `pull_request_target`. Pull request de fork não recebe segredos.
- Lista particular de termos proibidos, um por linha: arquivo `.dados-pessoais` na raiz, que o Git ignora, ou o segredo `DADOS_PESSOAIS`. É opcional.
- Um segredo que chegou a ser publicado deve ser trocado no serviço de origem: apagar o commit não basta.

## Conferir no iPhone
Cinco minutos, no app instalado na tela de início, a cada versão que mexa em som, conta ou formulários.

1. **Atualização:** abra o app e veja a versão em Ajustes > Sobre.
2. **Som:** em Ajustes, toque em Ouvir. Comece um descanso de 1 minuto com a tela ligada: o aviso toca no fim.
3. **Tela bloqueada:** ligue "Tocar com a tela bloqueada", comece um descanso e bloqueie o celular. O aviso toca, e o player mostra a logo. Repita com a chave no silencioso.
4. **Teclado:** conclua um cardio. A janela abre sem teclado; ao tocar em um campo, vem o numérico, e o botão de concluir continua visível.
5. **Esteira:** troque para Esteira, anote a inclinação e conclua. Desfaça e conclua de novo: a janela abre preenchida.
6. **Conta:** saia e entre com o Google. O histórico volta, e Ajustes mostra "Tudo salvo na conta".
7. **Sem internet:** no modo avião, feche e abra o app. Conclua uma etapa e desligue o modo avião: ela sobe para a conta.
