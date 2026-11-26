# Roteiro de Fala — Processamento ENEM 2025 em Python

**Duração total estimada:** 5 minutos (300 segundos)  
**Estrutura:** 8 slides (Abertura, 6 slides técnicos com Diagrama de Sequência e Agradecimento)

---

## Slide 1 — Abertura: Processamento ENEM 2025
**Tempo:** `0:00 – 0:25` *(25 segundos)*

> "Olá a todos! Hoje vou apresentar nosso sistema em Python desenvolvido para processar, validar e analisar os dados do ENEM 2025 de Cachoeira do Sul. O objetivo do projeto é transformar uma planilha bruta em um relatório confiável com indicadores estatísticos e auditoria de erros, aplicando boas práticas de Programação Orientada a Objetos."

---

## Slide 2 — Arquitetura em Cinco Módulos
**Tempo:** `0:25 – 1:05` *(40 segundos)*

> "Para manter o código organizado e fácil de manter, dividimos a solução em cinco módulos com responsabilidades bem definidas:
> - O `main.py` atua como o maestro que coordena o fluxo de execução;
> - O `leitura.py` cuida de importar a planilha Excel;
> - O `modelos.py` concentra as regras de negócio e validações;
> - O `indicadores.py` realiza os cálculos estatísticos com NumPy;
> - E o `relatorio.py` formata e grava o arquivo final em UTF-8."

---

## Slide 3 — Diagrama de Sequência: Uso e Retorno
**Tempo:** `1:05 – 2:00` *(55 segundos)*

> "Neste diagrama de sequência vemos exatamente como o usuário interage com o código e o que chega de volta para ele:
> 1. Tudo começa quando o usuário executa `python main.py` no terminal;
> 2. O `main.py` aciona o `leitura.py` passando a planilha `enem2025_cachoeira_do_sul.xlsx`, que devolve duas listas separadas: os registros `validos` e os `invalidos`;
> 3. Em seguida, o `main.py` envia os participantes válidos ao `indicadores.py` para calcular as métricas com NumPy;
> 4. Depois, repassa tudo ao `relatorio.py` para gerar o arquivo `saida/relatorio.txt`;
> 5. Por fim, o usuário recebe duas entregas: uma mensagem imediata no terminal confirmando a contagem de linhas válidas e inválidas, e o relatório completo salvo em disco."

---

## Slide 4 — Ingestão Resiliente da Planilha (`leitura.py`)
**Tempo:** `2:00 – 2:45` *(45 segundos)*

> "Olhando o módulo `leitura.py`, usamos o Pandas para ler a aba `Notas` e convertê-la em dicionários. Cada campo passa pela função `_converter`, que verifica se a coluna existe, se não está vazia e se o tipo é válido. O grande diferencial aqui é a resiliência: se uma linha tiver um dado corrompido, ela não derruba o programa. Ela é capturada pelo bloco `try/except` e isolada como um `RegistroErro`, mantendo o processamento normal de todos os demais participantes."

---

## Slide 5 — Encapsulamento e Regras de Domínio (`modelos.py`)
**Tempo:** `2:45 – 3:35` *(50 segundos)*

> "No `modelos.py`, temos duas classes principais:
> - A classe `Participante` usa encapsulamento com `@property` e setters, além de validação automática no construtor. Ela garante que a inscrição seja um inteiro positivo, que a escola pertença às categorias permitidas e que todas as cinco notas estejam entre 0 e 1000. Ela também já calcula a `media_geral` via NumPy e define a `situacao` para o ProUni: o participante só é considerado apto com média maior ou igual a 450 e redação acima de zero;
> - Já a classe `RegistroErro` guarda o número da linha, a inscrição segura e o motivo exato da falha para auditoria."

---

## Slide 6 — Polimorfismo e Máscaras NumPy (`indicadores.py`)
**Tempo:** `3:35 – 4:15` *(40 segundos)*

> "No módulo `indicadores.py`, aplicamos herança e polimorfismo. Criamos a classe base `Indicadores` com o método `calcular()`, sobrescrito por três classes filhas:
> - `IndicadoresMedias`, que calcula média, mínimo, máximo e quantos ficaram abaixo de 450;
> - `IndicadoresSituacao`, que contabiliza aptos e não aptos ao ProUni;
> - `IndicadoresEscola`, que agrupa contagem e média por rede escolar.
> 
> Todas utilizam arrays e máscaras booleanas do NumPy para máxima eficiência, e no `main.py` são chamadas de forma uniforme em um único laço."

---

## Slide 7 — Resultado Entregue ao Usuário (`relatorio.py`)
**Tempo:** `4:15 – 4:45` *(30 segundos)*

> "Por último, o `relatorio.py` cria automaticamente a pasta `saida/` caso não exista e grava o `relatorio.txt` em UTF-8. Como vemos à esquerda, o arquivo chega organizado em três blocos claros: o resumo quantitativo de linhas, todos os indicadores calculados e a lista detalhada de registros inválidos. Assim, o usuário tem tanto a visão gerencial quanto a rastreabilidade de cada erro."

---

## Slide 8 — Encerramento
**Tempo:** `4:45 – 5:00` *(15 segundos)*

> "Com isso, encerramos a apresentação da arquitetura e do funcionamento do nosso sistema. Muito obrigado pela atenção, e fico à disposição para responder qualquer dúvida sobre o código!"