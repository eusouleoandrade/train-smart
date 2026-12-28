<p align="center"><img src="favicon.svg" width="112" alt="Logo do TrainSmart: um T formado por um halter e uma pista de corrida"></p>
<h1 align="center">TrainSmart</h1>
<p align="center">Treino com halteres, corrida, dieta e progresso em um app que cabe no bolso e funciona sem internet.</p>
<p align="center"><a href="https://eusouleoandrade.github.io/train-smart/"><b>Abrir o app</b></a></p>

<p align="center">
  <img src="docs/inicio.jpg" width="19%" alt="Tela inicial do plano Treino">
  <img src="docs/exercicio.jpg" width="19%" alt="Exercício com modelo 3D animado">
  <img src="docs/corrida.jpg" width="19%" alt="Tela inicial do plano Corrida">
  <img src="docs/dieta.jpg" width="19%" alt="Dieta com calorias e água">
  <img src="docs/progresso.jpg" width="19%" alt="Resumo da semana e calendário de constância">
</p>

As imagens usam dados fictícios.

## O que ele faz

### Treino
- Cinco treinos com halteres e banco, cada um com cardio, dois exercícios de força, escada e abdômen.
- Uma etapa por vez: o botão do rodapé sempre mostra o próximo passo, ao alcance do polegar. **Voltar** e **Avançar** deixam ver as outras etapas sem concluir nada.
- Movimento, vídeo, passo a passo e peso em abas fixas no rodapé, sem precisar rolar a tela.
- Menu do treino para ir direto a uma etapa, sair e continuar depois ou zerar o treino.
- Concluir ou pular em cada etapa. O que for pulado não entra no tempo nem nas calorias.
- Resumo no fim, para conferir e corrigir antes de finalizar.
- Boneco 3D animado, que gira com o dedo e mostra os músculos trabalhados e os pontos de atenção.
- Troca de exercício por outro com a mesma função, com prévia do movimento. O cardio também pode ser trocado.
- Cardio de 30 minutos, com corrida como padrão e caminhada como opção. Você anota a distância e o tempo, e o app recalcula as calorias.
- Ao ar livre ou na esteira, com a troca no botão Trocar e prévia do movimento. Na esteira, a conta de calorias considera a inclinação.
- Descanso entre as séries como etapa: você escolhe de 1 a 5 minutos e só então a contagem começa. Um som avisa quando o tempo acaba, e o Android também vibra. Em **Ajustes** dá para ouvir o som antes ou desligar.
- Registro das repetições de cada série, que pode ser corrigido depois.
- Vídeos do YouTube tocam dentro do app.
- Sugestão de carga: 12 ou mais em todas as séries sugere subir o peso. Duas séries com 7 ou menos sugerem baixar.

### Corrida
- Planilha de 12 blocos para 5, 10, 15 ou 21 km, com o tempo de meta que você escolher.
- O volume parte dos km que você já corre por semana e sobe aos poucos até o plano completo.
- Todos os ritmos saem do seu ritmo leve.
- Corridas leves, treino forte, regenerativa e longa. O treino forte pode virar corrida direta ou progressiva.
- Qualquer corrida pode ser feita na esteira, com os ritmos em km/h.
- Registro de distância, tempo, esforço e anotações.

### Nos dois
- **Sem dia marcado:** a sequência só avança quando você marca o que fez.
- **Descanso opcional,** com sugestão nos dias em que faz mais sentido.
- **Dieta** com opções simples, porções, calorias, proteína e água.
- **Progresso** com resumo da semana, calendário de constância, ritmo das corridas leves, peso, cargas, etapas e histórico. Dá para corrigir ou apagar qualquer registro.
- **Uma pessoa por aparelho:** nome, peso, altura, idade e descanso valem para os dois planos. Outra pessoa usa o app no aparelho dela.
- **Lembretes semanais** de pesagem e de backup, com a opção de lembrar depois.
- **Abertura animada** com o boneco 3D, que alterna entre a corredora e o treino com halteres. Um toque pula.
- **Conta opcional** para ter o histórico em mais de um aparelho.
- Tema claro e escuro.
- Aba **Sobre**, com a versão, a data e os links do projeto.

## Como instalar no celular

**iPhone:** abra o link no Safari, toque em Compartilhar e em "Adicionar à Tela de Início".

**Android:** abra no Chrome, toque no menu e em "Adicionar à tela inicial" ou "Instalar app".

Abra uma vez com internet. Depois disso, o app funciona sem conexão. Só os vídeos do YouTube precisam dela.

## Seus dados

- **Sem conta,** tudo fica no próprio aparelho, no `localStorage` do navegador, e nada é enviado para um servidor. Outro celular ou outro navegador começa vazio.
- **Com conta,** o histórico também vai para o Firebase, do Google, e aparece em qualquer aparelho em que você entrar. Dá para entrar com e-mail e senha ou com o Google. O app continua funcionando sem internet e envia o que faltou quando ela volta.
- Nada sobe antes de você autorizar. Cada conta só abre os próprios dados, e excluir a conta apaga o login e o que está na nuvem.
- O reCAPTCHA, do Google, protege o login e o banco contra robôs. Ele só é carregado junto com o login.
- As estatísticas de uso (Google Analytics) são opcionais, não incluem peso, treinos, nome nem e-mail, e podem ser desligadas em **Ajustes**.
- Os vídeos são carregados do YouTube só quando você abre a aba Vídeo.
- Limpar os dados do navegador apaga o histórico de quem não tem conta. Por isso, em **Ajustes** há backup em arquivo, restauração e a opção de apagar tudo. O app lembra do backup toda semana.

## De onde vêm as contas

| Conta | Como é feita |
| --- | --- |
| Gasto do corpo | Fórmula de Mifflin-St Jeor, com uma rotina de pouco movimento |
| Calorias do exercício | Valores de MET do Compêndio de Atividades Físicas, pelo peso. No cardio, pela velocidade que você anotar |
| Volume da corrida | Bloco 1 até cerca de 10% acima do que você já corre, e teto 10% maior a cada bloco. Nos volumes muito baixos, vale um mínimo de cerca de 10 km |
| Projeção de peso | 7.700 kcal por quilo e no máximo 1% do peso por semana |
| Tempo por distância | Fórmula de Riegel, a partir do ritmo leve |
| Água | 35 ml por kg até 70 kg e 15 ml por kg acima disso, mais 500 ml por hora de treino |

São estimativas. O corpo de cada pessoa responde de um jeito.

## Para quem vai mexer no código

É um site estático, sem etapa de compilação e sem dependências para instalar.

```
index.html              o app inteiro: telas, estilos e lógica
sw.js                   guarda os arquivos para abrir sem internet
three.min.js            Three.js r128, usado no boneco 3D
nuvem.js                login e sincronização com o Firebase, carregado só quando precisa
medida.js               Google Analytics, carregado só com autorização
fontes/                 Barlow e Barlow Condensed
versao.json             número e data da versão publicada
manifest.webmanifest    nome, cores e ícones do app instalado
favicon.svg, *.png      logo e ícones
docs/                   imagens deste README
```

Para rodar no computador:

```bash
git clone https://github.com/eusouleoandrade/train-smart.git
cd train-smart
python3 -m http.server 8000
```

Depois, abra `http://localhost:8000`.

Ao mudar algum arquivo, troque também o nome em `V`, na segunda linha do `sw.js`. É isso que faz os celulares baixarem a versão nova.

A versão segue o formato `1.0.0`: o último número sobe a cada publicação, o do meio em novidades maiores e o primeiro em mudanças grandes.

## Aviso

As orientações são gerais e não substituem um profissional de educação física, um nutricionista ou um médico. Pare se sentir dor no peito, tontura ou falta de ar fora do normal, e procure atendimento.

## Créditos

- [Three.js](https://threejs.org), licença MIT.
- [Firebase JavaScript SDK](https://github.com/firebase/firebase-js-sdk), licença Apache 2.0.
- [Barlow](https://github.com/jpt/barlow), licença SIL Open Font 1.1, em `fontes/LICENSE.txt`.

Feito por [Leandro Andrade](https://github.com/eusouleoandrade).
