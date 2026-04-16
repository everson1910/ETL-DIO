# Santander Dev Week 2023 - ETL com Python

Este projeto foi desenvolvido como solução para o desafio da DIO com foco no processo **ETL (Extração, Transformação e Carregamento)**.

## Objetivo
Demonstrar o funcionamento de um fluxo ETL em Python, mesmo com a API original fora do ar.

## Como o projeto funciona

### 1. Extract
Os dados dos usuários são simulados diretamente no código Python.

### 2. Transform
Para cada usuário, o programa gera uma mensagem de marketing personalizada sobre investimentos.

### 3. Load
O resultado final é salvo localmente no arquivo `saida.json`.

## Estrutura do projeto

```bash
etl-dio/
├── etl.py
├── saida.json
└── README.md
```

## Como executar

1. Baixe ou clone este repositório.
2. Abra o terminal na pasta do projeto.
3. Execute o comando:

```bash
python etl.py
```

## Exemplo de saída
Após executar, será gerado um arquivo chamado `saida.json` com os usuários e suas mensagens personalizadas.

## Tecnologias utilizadas
- Python 3
- Biblioteca padrão `json`

## Observação
A API original do desafio foi descontinuada. Por isso, a etapa de extração foi simulada com dados locais e a etapa de carregamento salva os resultados em arquivo, preservando o aprendizado do fluxo ETL.
