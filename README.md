<p align="center">
  <a href="https://eusouleoandrade.github.io/train-smart/"><img src="docs/capa.png" alt="TrainSmart: treino com halteres, corrida, dieta e progresso, com três telas do app"></a>
</p>

<h3 align="center">Treino com halteres, corrida, dieta e progresso em um app que cabe no bolso e funciona sem internet.</h3>

<p align="center">
  <a href="https://eusouleoandrade.github.io/train-smart/"><img src="docs/abrir-o-app.svg" height="48" alt="Abrir o app"></a>
</p>

<p align="center">
  <a href="#o-que-ele-faz">O que ele faz</a> ·
  <a href="#telas">Telas</a> ·
  <a href="#como-instalar-no-celular">Como instalar</a> ·
  <a href="#seus-dados">Seus dados</a> ·
  <a href="#de-onde-vêm-as-contas">Contas</a> ·
  <a href="#para-quem-vai-mexer-no-código">Código</a>
</p>

## O que ele faz

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🏋️ Treino</h3>
      <ul>
        <li>Cinco treinos com halteres e banco, com cardio, força, escada e abdômen</li>
        <li>Boneco 3D que gira com o dedo e mostra os músculos trabalhados</li>
        <li>Vídeo, passo a passo e peso a um toque</li>
        <li>Troca de exercício por outro com a mesma função</li>
        <li>Descanso de 1 a 5 minutos, com som no fim, também com o celular bloqueado (opcional, em Ajustes)</li>
        <li>Sugestão de quando subir ou baixar a carga</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>🏃 Corrida</h3>
      <ul>
        <li>Planilha de 12 blocos para 5, 10, 15 ou 21 km</li>
        <li>Volume que parte do que você já corre e sobe aos poucos</li>
        <li>Ritmos calculados pelo seu ritmo leve</li>
        <li>Corridas leves, treino forte, regenerativa e longa</li>
        <li>Ao ar livre ou na esteira, com os ritmos em km/h</li>
        <li>Registro de distância, tempo, esforço e anotações</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>🥗 Dieta</h3>
      <ul>
        <li>Opções simples para cada refeição, com porções</li>
        <li>Calorias e proteína do dia, para o seu objetivo</li>
        <li>Quanto beber de água, com ajuste no dia de treino</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>📈 Progresso</h3>
      <ul>
        <li>Resumo da semana e calendário de constância</li>
        <li>Projeção de peso, cargas e ritmo das corridas</li>
        <li>Histórico que você pode corrigir ou apagar</li>
      </ul>
    </td>
  </tr>
</table>

**Feito para o dia a dia**

- **Uso com uma mão:** o próximo passo fica sempre no rodapé, ao alcance do polegar.
- **Sem dia marcado:** a sequência só avança quando você marca o que fez.
- **Sem internet:** depois da primeira abertura, só os vídeos e a conta precisam de conexão.
- **Conta opcional:** serve para ter o histórico em mais de um aparelho.
- **Em português ou inglês:** com kg ou lb e km ou milhas, escolhidos à parte em Ajustes.
- **Do seu jeito:** tema claro ou escuro, lembretes semanais de peso e de backup.

## Telas

<p align="center">
  <img src="docs/telas/inicio.jpg" width="19%" alt="Tela inicial do plano Treino">
  <img src="docs/telas/exercicio.jpg" width="19%" alt="Exercício com modelo 3D animado">
  <img src="docs/telas/corrida.jpg" width="19%" alt="Tela inicial do plano Corrida">
  <img src="docs/telas/dieta.jpg" width="19%" alt="Dieta com calorias e água">
  <img src="docs/telas/progresso.jpg" width="19%" alt="Resumo da semana e calendário de constância">
</p>
<p align="center"><sub>As imagens usam dados fictícios.</sub></p>

## Como instalar no celular

| | Passo a passo |
| --- | --- |
| **iPhone** | Abra [o app](https://eusouleoandrade.github.io/train-smart/) no Safari, toque em **Compartilhar** e em **Adicionar à Tela de Início** |
| **Android** | Abra [o app](https://eusouleoandrade.github.io/train-smart/) no Chrome, toque no menu e em **Adicionar à tela inicial** ou **Instalar app** |

Abra uma vez com internet. Depois disso, o app funciona sem conexão.

## Seus dados

- **Sem conta,** seu histórico fica só no aparelho e não é enviado para nenhum servidor.
- **Com conta,** o histórico também fica guardado no Firebase, do Google, e aparece nos aparelhos em que você entrar. Nada sobe antes de você autorizar, cada conta só abre os próprios dados, e excluir a conta apaga o que está na nuvem.
- **Estatísticas de uso** (Google Analytics) são opcionais, não incluem peso, treinos, nome nem e-mail, e podem ser desligadas em **Ajustes**.
- **Serviços de fora:** o reCAPTCHA, do Google, é carregado junto com o login, e os vídeos vêm do YouTube só quando você abre a aba Vídeo.
- **Backup:** sem conta, limpar os dados do navegador apaga o histórico. Em **Ajustes** dá para salvar um arquivo, restaurar ou apagar tudo.

## De onde vêm as contas

| Conta | Como é feita |
| --- | --- |
| Gasto do corpo | Fórmula de Mifflin-St Jeor, com uma rotina de pouco movimento |
| Calorias do exercício | Valores de MET do Compêndio de Atividades Físicas, pelo peso. No cardio, pela velocidade que você anotar e, na esteira, pela inclinação |
| Sugestão de carga | 12 ou mais repetições em todas as séries sugerem subir. Duas séries com 7 ou menos sugerem baixar |
| Volume da corrida | Bloco 1 até cerca de 10% acima do que você já corre, e teto 10% maior a cada bloco. Nos volumes muito baixos, vale um mínimo de cerca de 10 km |
| Projeção de peso | 7.700 kcal por quilo e no máximo 1% do peso por semana |
| Tempo por distância | Fórmula de Riegel, a partir do ritmo leve |
| Água | 35 ml por kg até 70 kg e 15 ml por kg acima disso, mais 500 ml por hora de treino |

São estimativas. O corpo de cada pessoa responde de um jeito.

> [!IMPORTANT]
> As orientações são gerais e não substituem um profissional de educação física, um nutricionista ou um médico. Pare se sentir dor no peito, tontura ou falta de ar fora do normal, e procure atendimento.

## Para quem vai mexer no código

O site é estático e fica na raiz. O `index.html` é gerado a partir de `fonte/`, então as mudanças são feitas lá.

```
train-smart/
├── index.html, sw.js, manifest.webmanifest, versao.json    o site, gerado
├── assets/          fontes, ícones, boneco 3D, conta e estatísticas
├── docs/            imagens deste README
├── fonte/           código do app e os programas que montam e publicam
├── testes/
│   ├── unitarios/   cálculos: calorias, ritmos, unidades, junção dos dados
│   ├── navegador/   telas e fluxos completos, no Chromium e no motor do Safari
│   ├── conta/       login, sincronização e regras, no emulador do Firebase
│   ├── site/        o site publicado é o que a fonte gera
│   ├── cobertura/   quanto do código os testes executam
│   └── vazamento/   recusa chave secreta e dado pessoal
└── .github/         pipeline que roda tudo isso
```

Os quatro arquivos da raiz precisam ficar nela: o endereço do app, o uso sem internet e a atualização de quem já instalou dependem disso.

Para abrir no computador:

```bash
git clone https://github.com/eusouleoandrade/train-smart.git
cd train-smart
git config core.hooksPath .githooks
python3 -m http.server 8000
```

Depois, abra `http://localhost:8000`. O login só funciona no endereço oficial do app.

- **Mudar e publicar:** [`fonte/LEIA-ME.md`](fonte/LEIA-ME.md)
- **Testar:** [`testes/LEIA-ME.md`](testes/LEIA-ME.md)
- **Versão:** segue o formato `1.0.0`. O último número sobe a cada publicação, o do meio em novidades maiores e o primeiro em mudanças grandes.
- **Nomes de arquivos:** minúsculas, sem acento e com hífen no lugar de espaço.

## Créditos

- [Three.js](https://threejs.org), licença MIT.
- [Firebase JavaScript SDK](https://github.com/firebase/firebase-js-sdk), licença Apache 2.0.
- [Barlow](https://github.com/jpt/barlow), licença SIL Open Font 1.1, em [`assets/fontes/LICENSE.txt`](assets/fontes/LICENSE.txt).

<p align="center"><br><img src="assets/icones/favicon.svg" width="40" alt=""><br>Feito por <a href="https://github.com/eusouleoandrade">Leandro Andrade</a></p>
