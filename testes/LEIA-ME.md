# Testes

O [pipeline](../.github/workflows/pipeline.yml) roda tudo em cada pull request e em cada mudança na `main`. O resumo da execução, na aba Actions, mostra a cobertura.

| Pasta | O que garante | Comando |
| --- | --- | --- |
| `unitarios/` | Cálculos: calorias, ritmos, unidades, sequência, junção dos dados | `node --test testes/unitarios/*.test.mjs` |
| `navegador/` | Telas e fluxos completos, com toques, como uma pessoa usa | `python3 testes/navegador/roda.py` |
| `conta/` | Login, sincronização entre aparelhos e regras de acesso, no emulador | `bash testes/conta/roda.sh` |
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
Conta funções, ramos (cada lado de uma decisão) e instruções. Não conta por linha, porque o app tem linhas com dezenas de instruções, e uma executada contaria a linha inteira. Bibliotecas de terceiros ficam de fora. Os mínimos estão em `cobertura/minimos.json`: abaixo deles, o pipeline falha.

### O que fica fora no navegador
Nada é excluído da conta. O que falta, 50 de 9.284 pontos na versão 1.6.2, é código que nenhum uso alcança:

- **Sobras de versões antigas, que podem sair:** `S.um` é sempre verdadeiro depois de `clean()`, então nunca rodam os outros lados em `feitos`, `pintaS`, `pintaM` e `espelha`. `homeEle` procura um botão `ja` e `setF` procura botões `data-f` que não existem mais.
- **Proteções contra algo que o próprio app já evita:** registro que sumiu da lista em `edita` e `projEle`, janela sem o botão ou o texto esperado em `ocupa`, `erroEntrar`, `ligaB` e `avisa`, gráfico sem dados em `chart` e `pintaR2`, exercício sem vídeo em `videoH`, dieta sem o dia em `dietV`, som depois do fim da faixa em `onda`, boneco antes do primeiro desenho em `make3D`, conta excluída durante a entrada em `entrou`, contato vazio em `privacidade`, e o botão de mais 15 segundos, o som e a prévia quando já não há descanso ou janela (`dorme`, `faixaBl`, `paint`). Em `sairV`, sair sem haver conta aberta.

Ficam fora do percentual, e são testados em outro lugar: `sw.js`, no `sem-internet`, e `nuvem.mjs`, em `testes/conta`. `medida.mjs`, que só repassa eventos ao Google Analytics, não tem teste automático.

## Segredos e dados pessoais
- O app não usa nenhuma credencial secreta. O que está em `fonte/src/firebase.json` é público por definição do Firebase.
- Se um dia for preciso: Settings > Secrets and variables > Actions > New repository secret. No pipeline, o segredo entra só no `env` do passo que o usa, nunca no topo do arquivo, e nunca em `pull_request_target`. Pull request de fork não recebe segredos.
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
