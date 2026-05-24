Pipeline ETL com Python e Pandas

Esse projeto foi desenvolvido com foco em praticar conceitos básicos de Engenharia de Dados utilizando Python e Pandas.

A proposta foi criar um pipeline ETL simples trabalhando com arquivos CSV de clientes, produtos e vendas, simulando 
problemas reais de dados que normalmente aparecem no dia a dia, como:

valores nulos
dados duplicados
valores inválidos
datas incorretas
inconsistência de texto

O pipeline foi dividido em etapas:

Extract

Leitura dos arquivos CSV utilizando Pandas.

Transform

Tratamento e limpeza dos dados:

verificação de nulos
preenchimento de valores faltantes
remoção de duplicados
remoção de valores inválidos
padronização de texto
conversão de datas
merge entre tabelas
criação de colunas calculadas
geração de relatórios

Também foi realizada a organização do pipeline utilizando funções separadas para:

extração
transformação
carregamento

Além da automação da pipeline através do main.py, executando todo o fluxo automaticamente.

Load

Exportação da base tratada e relatórios finais em CSV.

Estrutura do Projeto
pipeline/
│
├── clientes.csv
├── produtos.csv
├── vendas.csv
├── extract.py
├── transform.py
├── load.py
├── main.py
└── README.md

Tecnologias Utilizadas:

Python
Pandas
Relatórios Gerados
Relatório de clientes
Relatório de produtos
Relatório de vendas
Base final tratada
Objetivo

O principal objetivo desse projeto foi praticar:

ETL
manipulação de dados com Pandas
tratamento de dados inconsistentes
organização de pipeline
automação de processos