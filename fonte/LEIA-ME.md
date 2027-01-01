# Código-fonte e publicação

O `index.html` da raiz do repositório é gerado a partir desta pasta. Não edite direto nele: o pipeline recusa um site que não seja o que a fonte gera.

## Preparar
Precisa de Python 3 e Node 22. Para os testes, veja [`testes/LEIA-ME.md`](../testes/LEIA-ME.md). Uma vez por computador, ligue a verificação que recusa segredos e dados pessoais no commit:

```bash
git config core.hooksPath .githooks
```

## Onde mexer
- `src/app.js`: telas, regras, exercícios, dieta, corrida e boneco 3D
- `src/app.css`: aparência
- `src/base.html`: estrutura da página
- `src/conta.js` e `src/nuvem.mjs`: conta e sincronização
- `src/medalhas/`: regras, desenho, 3D, telas e aparência das medalhas
- `src/en.json`: a tradução para o inglês
- `ferramentas/`: fotos e capa do README, logo e página de teste do login
- `terceiros/`: o acorn, que lê o JavaScript na montagem e na cobertura

## Publicar
1. `python3 fonte/monta.py`: junta os arquivos de `src/` em `fonte/index.html`.
2. `python3 testes/navegador/roda.py` e `node --test testes/unitarios/*.test.mjs`: os mesmos testes do pipeline.
3. `python3 fonte/publica.py`: sobe o último número da versão e grava na raiz `index.html`, `sw.js`, `manifest.webmanifest` e `versao.json`. Use `--menor` ou `--maior` para subir os outros números. Rode só quando for publicar, sempre logo depois do `monta.py`.
4. `python3 testes/navegador/roda.py sem-internet`: testa o site gerado, sem internet. `python3 fonte/ferramentas/fotos.py`: refaz as fotos do README, se a aparência mudou.
5. Pull request para a `main`, com Leandro Andrade como único autor dos commits. O site sai da `main`.
6. Artefato: atualizar com `fonte/index.html`, e não com o da raiz.

O `versao.json` guarda a última versão. O `sw.js` muda sozinho e é o que faz os aparelhos receberem a versão nova.

## Pastas do repositório
- Raiz: só `index.html`, `sw.js`, `manifest.webmanifest`, `versao.json` e o README. Não mover: o endereço do app, o uso sem internet e a atualização de quem já instalou dependem disso.
- `assets/icones`, `assets/fontes` e `assets/js`: o que o app usa. Os caminhos ficam no começo do `publica.py`.
- `docs/`: imagens do README. As fotos (`fotos.py`) vão para `docs/telas`; a capa sai do `capa.py`, depois das fotos.
- Aqui na fonte, `nuvem.js` e `medida.js` ficam em `fonte/`; o `publica.py` copia para `assets/js` e ajusta o caminho.
- O `sw.js` ainda atende os nomes antigos de `three.min.js`, `nuvem.js` e `medida.js`, para quem estiver com a página aberta durante a atualização.
- Nomes de arquivo: minúsculas, sem acento, com hífen.

## Cuidados
- Os dados ficam no aparelho, em chaves `trainsmart1...`. Não mude os nomes: quem já usa perderia o histórico.
- O artifact também guarda os dados no banco dele (`state/main`).
- Vídeos incorporados só tocam no site; no artifact, abrem no YouTube.
- O repositório é público. Exemplos e testes usam só os perfis fictícios de `testes/vazamento/verifica.py`.

## Ar livre e esteira
A escolha (`S.es`) vale para a Corrida e para o cardio do Treino e entra no backup. Cada registro guarda `es` e, se anotada, a inclinação `inc` em %. A conta de calorias fica em `extE` e `cKg`, em `src/app.js`: correndo, 1% de inclinação iguala o ar livre (Jones e Doust, 1996); cada 1% soma o que dão as equações do ACSM. Teste: `esteira`.

## Idioma e unidades
- O código continua em português. Na montagem, `traduz.js` troca cada texto por uma chamada `$t(...)` com as duas línguas. Texto novo sem tradução em `src/en.json` faz o `monta.py` parar e dizer a linha.
- Em `en.json`: `textos` (com `{0}` no lugar dos valores; `"Etapas@h2"` vale só dentro de um h2), `palavras` (palavras soltas em minúsculas, que também podem ser código), `tela` (textos de `base.html`) e `fora` (o que não se traduz). Para listar o que falta: `node traduz.js src/en.json --falta < arquivo.js`.
- `traduz.js` não vê uma palavra solta em minúsculas que não esteja em `palavras`. Ao criar uma, prefira um texto com `${}`.
- Chaves do aparelho: `trainsmart1lg` (pt, en), `trainsmart1up` (kg, lb) e `trainsmart1ud` (km, mi). São o que a tela usa. O que a pessoa escolhe também vai para o cadastro (`kg._lg`, `kg._up`, `kg._ud`), que segue a conta e o backup; `segueId()`, no começo de `view()`, aplica o que chegou. O padrão dado pelo aparelho não vai para o cadastro. Na primeira abertura, `iniLg()` segue o aparelho; quem já usava o app fica em português, kg e km.
- O que é salvo fica sempre em kg, cm, km e com o nome da corrida em português (`emPt`). A conversão acontece só ao mostrar e ao ler os campos (`CPU`, `kgT`, `kmT`, `pc`).
- Teste: `ingles-e-unidades`. Os outros abrem em pt-BR, porque o navegador de teste vem em inglês.

## Sons
O aviso do fim do descanso e da prancha é gerado pelo próprio app, sem arquivo de áudio, e tocado por `<audio>`; o Web Audio fica de reserva, porque pode ficar mudo no iPhone dentro de outros apps. As escolhas ficam em `trainsmart1som` e `trainsmart1sil` ("tocar no silencioso", que só aparece onde o navegador permite, como no iPhone). `trainsmart1bl` é "tocar com a tela bloqueada", desligada por padrão. São do aparelho e não entram no backup, como o tema. O botão Ouvir, nos Ajustes, toca o mesmo aviso sem mudar as escolhas e, no iPhone, até no silencioso. Teste: `som-do-descanso`.

Com a tela bloqueada, o iPhone congela a página, mas deixa seguir um áudio que já está tocando. Por isso, com `bl` ligada, `faixaBl()` toca, desde o toque que começa o descanso, um único áudio com o descanso inteiro em silêncio e o aviso no fim. O custo é parar a música da pessoa em cada descanso.

## Endereço novo
O navegador guarda o histórico por endereço. O app mudou de `eusouleoandrade.github.io/train-smart` para `trainsmart.com.br` em 30/12/2026, em Settings > Pages > Custom domain; com o Pages em GitHub Actions, um arquivo `CNAME` seria ignorado. O endereço antigo redireciona, mas quem já usava o app continua na cópia guardada pelo `sw.js`, com os dados, mas sem receber versões novas. Por isso `cartaE()`, em `src/conta.js`, avisa no endereço antigo assim que o novo responde, e oferece a conta ou o backup para levar o histórico. O endereço antigo continua autorizado no Firebase, na chave da API e no reCAPTCHA, para a pessoa poder entrar lá e levar o histórico. Testes: `conta-endereco-novo` e `sem-internet`.

## Banner para a tela de início
`cartaI()`, em `src/app.js`, mostra no Início um banner que sugere adicionar o app à tela de início. É o último na fila dos lembretes. No Android, o botão Instalar abre a janela do próprio navegador, que o app recebe em `beforeinstallprompt`; sem esse pedido, não há banner. No iPhone a Apple não oferece um pedido assim, e o botão Adicionar mostra os três passos (`passosI`). Lá o ícone guarda os dados separados do Safari, e por isso os passos avisam quem já tem histórico ou conta. Fechar no X vale por 7 dias; "Já adicionei", para sempre. A data fica em `trainsmart1in`, só no aparelho. Não aparece em quem abriu pelo ícone, no computador, no artefato, no endereço antigo nem dentro de outros apps do iPhone. Teste: `tela-de-inicio`.

## Caminhada
Em Trocar, qualquer corrida da planilha pode virar caminhada. A escolha fica em `S.ela.tr`, com a chave `meta-bloco-corrida` e o valor `c`, e o registro guarda `cam:1`. A caminhada planejada tem o tempo da corrida, entre 30 e 60 minutos, a 5,6 km/h. Ela cumpre a vez da corrida na planilha e entra no histórico, na semana e no mês, com o gasto da caminhada (`cKg`). Fica fora do que mede corrida: quilômetros do bloco, ritmo das leves, sugestão de ritmo leve, totais e meta. Use `corridas()` ou `andadas()` no lugar de `feitas()` quando a diferença importar. Teste: `caminhada`.

## Atividade livre
O botão Atividade livre, no Início dos dois planos, abre `livreV`: a pessoa corre ou caminha sem etapas e só cadastra no fim. O registro guarda `liv:1` em `S.ela.log`. A corrida conta nos quilômetros, na semana, no mês e no histórico. A caminhada leva também `cam:1` e, como a de Trocar, fica fora dos números de corrida.
- O topo mostra distância, ritmo e gasto enquanto a pessoa digita. Hoje ou Ontem só aparece ao criar; outros dias, pelo histórico.
- Na Corrida (`#livre-bloco-corrida`), ocupa a vez da corrida da planilha, com `p`, `w` e `r` dela. Também está em Trocar. Fica fora do ritmo das leves.
- No Treino (`#livre`), é avulsa: vale como a meta do dia, e o próximo treino não muda. `p` leva `L` e a hora, para cada uma ser única na junção com a conta; `w` 0 e `r` 2 só evitam que uma versão antiga a descarte.
- Use `avulsa(l)` para separar as duas. O nome sai de `nmL`. Teste: `atividade-livre`.

## Medalhas
- **Onde aparecem:** na festa ao concluir uma atividade, em Progresso > Conquistas (`#medalhas`) e, uma vez só, em um aviso no Início para quem já tinha histórico (chave `trainsmart1md`).
- **Nada fica gravado:** `regras.js` calcula tudo pelo histórico, sempre que precisa. Por isso valem para o que já foi feito, seguem a conta e o backup, e somem se o registro for apagado. O histórico guarda os últimos 1.000 treinos e 400 corridas: o que passar disso deixa de contar.
- **Sequência de dias:** o descanso marcado não conta como dia nem quebra a sequência. A semana completa pede 7 dias com atividade ou descanso marcado, com 5 de atividade ou mais. O mês completo pede 20 ou mais.
- **Distâncias:** valem com 0,5% de folga, por causa do GPS. Repetir uma distância não é comemorado de novo.
- **Recordes:** só depois de algumas atividades (5 corridas ou 10 dias), para o primeiro registro não virar recorde.
- **Planilha:** o bloco conta com as três corridas principais. A regenerativa é opcional.
- **Edição limitada:** 16 datas mundiais, uma medalha por ano em cada. As datas e as metas ficam em `DATAS`, e a arte e os nomes em `DL`, em `regras.js`. O Dia da Corrida é a primeira quarta de junho.
- **Testes do navegador:** o relógio fica sempre em 25 de novembro de 2026 (`apoio/executa.py`), longe dessas datas, para o resultado não mudar conforme o dia.
- **Medalha nova:** uma linha em `catalogo`, em `regras.js`, com a cena e a forma de `desenho.js`, a tradução em `en.json` e o teste.
- **3D:** `tres-d.js` usa o mesmo Three.js do boneco. Sem ele, a medalha é um desenho plano que também gira.

## Conta e sincronização
- Código: `src/conta.js` (telas e junção dos dados) e `src/nuvem.mjs` (Firebase; `bash nuvem.sh` gera `nuvem.js`).
- O login só aparece quando existe `src/firebase.json`, com o firebaseConfig do projeto. Sem ele, o app fica como na 1.3.0. No artefato publicado o login não aparece: lá os dados já ficam na conta em que a pessoa abriu o app.
- `CONTATO`, em `conta.js`, é o e-mail público do aviso de privacidade, criado só para o app.
- Prévia com servidor simulado: `python3 fonte/monta.py --previa ARQUIVO`. Nunca publicar no site.
- Regras do banco: `firebase/firestore.rules`. Testes no emulador oficial: `testes/conta/roda.sh`.
- O treino em andamento não sincroniza, só o que foi concluído, cargas, cadastro e escolhas.
- Se mudar as chaves principais dos dados, subir `ESQ` em `conta.js`: impede que um app antigo grave por cima.
- Estatísticas de uso (Google Analytics): `src/medida.mjs`, gerado em `medida.js`. Só aparece se o firebaseConfig tiver `measurementId`; vem marcado ao criar a conta e só carrega depois de "Aceito e autorizo"; fora disso, começa desligado em Ajustes. Nunca enviar dados de saúde nem de identificação.
- Cada conta nova passa por "Confira e autorize" antes de qualquer dado subir. A data fica no campo `aceite`.
- Acesso recusado pelo App Check: `testes/conta/acesso-recusado.py` simula o caso.
- Tela de entrada: `porta()` em `conta.js`, antes do app para quem não entrou. "Continuar sem conta" fica guardado em `trainsmart1pl`; sair da conta mostra a tela de novo.

Com o login, depois da tela de entrada (entrar, criar conta ou continuar sem conta) toca a cena que não apareceu na abertura: `passagem`, em `app.js`. Ela cobre a ida dos dados para a conta, por no máximo 5 s de espera, e não mexe na alternância da próxima abertura.

Projeto real: `src/firebase.json` aponta para `app-trainsmart`. Ele tem só o que o Google define como público, porque vai dentro da página: o que protege os dados são as regras do Firestore, o App Check e a chave restrita ao endereço do site. `testes/conta/projeto-real.py` cria duas contas de teste, confere e apaga tudo no fim. No pipeline, ele roda depois de cada publicação, com o segredo `APP_CHECK_DEBUG_TOKEN` (veja `testes/LEIA-ME.md`). `python3 fonte/ferramentas/pagina-teste.py` gera uma página separada para testar o Google no iPhone.

App Check: a chave de site do reCAPTCHA Enterprise fica em `"recaptcha"`, em `src/firebase.json`. Se o reCAPTCHA não responder, o login segue sem ele depois de 5 s.

A chave da API só vale em `trainsmart.com.br` (com ou sem www), em `eusouleoandrade.github.io`, o endereço antigo, e em `app-trainsmart.firebaseapp.com`: em `localhost` o login é recusado. O `projeto-real.py` serve os arquivos daqui nesse endereço, dentro do navegador de teste; `NOAR=1` testa o que está publicado e `RECAPTCHA=bloqueado` ou `lento` simula falhas.
