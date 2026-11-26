# Análise de Desempenho no ENEM 2025 — Cachoeira do Sul

Trabalho Final da disciplina de **Programação Avançada (CSCDIA00003 — 2026/2)** da Universidade Federal de Santa Maria (UFSM — Campus Cachoeira do Sul).

O projeto implementa um sistema orientado a objetos em Python para ler os microdados do ENEM 2025 referentes aos participantes de Cachoeira do Sul (`Tema C`), validar os registros linha a linha, calcular indicadores estatísticos com NumPy e gerar um relatório consolidado em texto.

---

## Como executar o programa

### Pré-requisitos
* Python 3.10 ou superior;
* Bibliotecas externas: `pandas`, `numpy` e `openpyxl` (necessária para leitura de arquivos `.xlsx` pelo `pandas`).

### Instalação das dependências
No terminal, instale as bibliotecas necessárias:

```bash
pip install pandas numpy openpyxl
```

### Execução
Certifique-se de que a planilha `enem2025_cachoeira_do_sul.xlsx` está dentro da pasta `dados/` e execute o comando abaixo a partir da pasta raiz do projeto:

```bash
python3 -u main.py
```

Ao finalizar, o programa criará automaticamente a pasta `saida/` (caso ainda não exista) e gravará o relatório em `saida/relatorio.txt` (codificação UTF-8), exibindo no terminal o resumo da quantidade de linhas válidas e inválidas processadas.

---

## Estrutura do projeto e função de cada módulo

```text
trabalho_pa/
├── README.md
├── Trabalho_final_enunciado.pdf
├── main.py
├── modelos.py
├── indicadores.py
├── leitura.py
├── relatorio.py
├── dados/
│   └── enem2025_cachoeira_do_sul.xlsx
└── saida/
    └── relatorio.txt
```

* **`main.py`**: Ponto de entrada do programa (`if __name__ == "__main__":`). Coordena o fluxo principal: define os caminhos relativos de entrada e saída, chama a leitura da planilha tratando `FileNotFoundError` e `ValueError` sem exibir *traceback*, instancia os indicadores em uma lista, executa o laço polimórfico chamando `calcular(validos)` em cada objeto e aciona a gravação do relatório.
* **`modelos.py`**: Define as classes de domínio:
  * **`Participante`**: Representa cada candidato válido. Armazena atributos internos (`_inscricao`, `_escola` e as cinco notas), realiza validação no construtor e nos *setters* das `@property` (lançando `ValueError` para valores ausentes/`NaN`, negativos ou fora do intervalo de `0` a `1000`), além de disponibilizar as propriedades calculadas `media_geral` (via `np.mean`) e `situacao` (`"Apto ao ProUni"` se `media_geral >= 450` e `nota_redacao > 0`; caso contrário, `"Não apto"`).
  * **`RegistroErro`**: Encapsula os dados de uma linha recusada (`linha`, `inscricao` e `motivo`), com validação via `@property` e *setters*, formatando o registro para exibição no relatório.
* **`indicadores.py`**: Implementa a hierarquia de herança e polimorfismo para os cálculos estatísticos com NumPy:
  * **`Indicadores`** *(classe mãe)*: Valida o atributo `titulo` via `@property`/*setter* e define a assinatura do método `calcular(participantes)`.
  * **`IndicadoresMedias`** *(classe filha)*: Calcula média geral, mínimo e máximo das médias dos participantes com NumPy e utiliza máscara booleana (`medias[medias < 450]`) para contar quantos ficaram abaixo de 450 pontos.
  * **`IndicadoresSituacao`** *(classe filha)*: Utiliza máscaras booleanas em NumPy para contabilizar participantes `"Apto ao ProUni"` e `"Não apto"`.
  * **`IndicadoresEscola`** *(classe filha)*: Agrupa os candidatos por tipo de escola (`"pública"`, `"privada"` e `"não informada"`) utilizando máscaras booleanas para calcular a quantidade de participantes e a média geral de cada rede.
* **`leitura.py`**: Responsável por ler a aba `Notas` da planilha Excel usando `pandas.read_excel` e converter as linhas em dicionários (`to_dict(orient="records")`). Percorre cada registro dentro de um bloco `try/except`, tratando notas vazias (`pd.isna`) como ausência/eliminação na prova, convertendo tipos de forma segura (`_converter` e `_inscricao_segura`) e separando os dados em duas listas: `validos` (`Participante`) e `invalidos` (`RegistroErro`).
* **`relatorio.py`**: Contém a função `gravar_relatorio`, que cria o diretório de saída com `os.makedirs(..., exist_ok=True)` e grava `saida/relatorio.txt` em UTF-8 contendo: nome do arquivo lido, resumo quantitativo (total lido, válidas, inválidas separadas entre ausentes/eliminados e outros erros), os resultados de todos os indicadores e a lista completa das linhas recusadas com número da linha e motivo.

---

## Decisões de tratamento de dados

* **Células vazias nas notas:** Conforme a estrutura dos microdados do INEP, células vazias (`NaN`) indicam que o candidato faltou ou foi eliminado naquela prova. O módulo `leitura.py` identifica explicitamente quais provas ficaram sem nota antes de instanciar `Participante`, registrando o motivo detalhado em `RegistroErro`.
* **Campo `escola` vazio:** Caso o campo `escola` esteja vazio na planilha, ele é padronizado como `"não informada"` na leitura para evitar descarte desnecessário de participantes com todas as notas válidas.

---

## Uso de IA

Ferramentas de Inteligência Artificial (Google Gemini) foram utilizadas como apoio ao estudo, planejamento e documentação do projeto, respeitando integralmente a política de uso de IA da disciplina. Todo o código entregue foi compreendido e validado por Gabriel Augusto Camolezi

* **Planejamento arquitetural e documentação (Chat 1):** Utilizado para interpretar os requisitos do enunciado, definir a divisão modular do projeto, planejar quais classes, atributos, propriedades e métodos criar (incluindo a hierarquia de herança/polimorfismo), orientar o passo a passo de implementação após a criação das classes e estruturar este `README.md`.
  * **Link do chat:** `https://share.gemini.google/pthqUgnvze2k`

* **Dúvidas de programação em Python e bibliotecas (Chat 2):** Utilizado para esclarecer dúvidas pontuais sobre a linguagem Python (como sintaxe de `@property`/*setters*, tratamento de exceções e tipagem) e sobre o uso das bibliotecas `pandas` e `numpy` (como leitura de abas Excel, verificação de valores ausentes com `pd.isna` e aplicação de máscaras booleanas).
  * **Link do chat:** `https://share.gemini.google/E8PRTFnLKjNJ`

---

## Link da apresentação
[Apresentação do Trabalho de Programação Avançada](https://youtu.be/nPcWr2FKxQ8)