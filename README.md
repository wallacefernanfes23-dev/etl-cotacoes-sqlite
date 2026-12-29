# ETL de Cotações com Python e SQLite

Projeto de estudo em Engenharia de Dados que coleta cotações atuais de moedas em uma API pública, valida e transforma os dados e salva o histórico em um banco SQLite.

Pares coletados:

- Dólar americano / Real brasileiro (`USD-BRL`)
- Euro / Real brasileiro (`EUR-BRL`)
- Bitcoin / Real brasileiro (`BTC-BRL`)

## Como o pipeline funciona

1. **Extração:** o programa acessa a API pública de cotações com a biblioteca Requests e trata erros de conexão.
2. **Transformação:** os campos recebidos são validados, os preços são convertidos de texto para número e cada registro recebe a data e a hora da coleta.
3. **Carga:** os registros são inseridos na tabela `cotacoes` de um banco SQLite, formando um histórico a cada execução.

## Estrutura do repositório

```text
├── src/
│   └── etl_cotacoes.py      # Pipeline de extração, transformação e carga
├── sql/
│   └── consultas.sql        # Consultas de análise sobre o histórico
├── tests/
│   └── test_etl_cotacoes.py # Testes da transformação e da carga
└── requirements.txt
```

## Tecnologias

- Python
- Requests
- SQLite
- SQL
- unittest

## Como executar

1. Instale a dependência:

```bash
pip install -r requirements.txt
```

2. Execute o pipeline:

```bash
python src/etl_cotacoes.py
```

Na primeira execução, o arquivo `cotacoes.db` é criado na raiz do projeto. Nas execuções seguintes, as novas cotações são acrescentadas ao histórico.

## Como executar os testes

```bash
python -m unittest discover -s tests
```

## Consultas SQL

O arquivo `sql/consultas.sql` traz exemplos para:

- Ver a última cotação coletada de cada par
- Calcular total de coletas, média, mínimo e máximo por moeda
- Consultar o histórico de um par específico

## Aprendizados do projeto

- Consumo de API pública com tratamento de erros
- Validação de dados antes da carga
- Conversão e organização de registros
- Criação de tabela e inserção em banco relacional
- Consultas SQL de agregação e histórico
- Testes automatizados das etapas principais
