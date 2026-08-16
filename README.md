# Resumo de Pedidos

Script simples em Python para ler um CSV de itens de notas fiscais e gerar um
resumo rápido: quantidade de itens, quantidade total e valor total.

## Como usar

```bash
python resumo_pedidos.py caminho/para/arquivo.csv
```

O CSV deve conter as colunas `quantidade` e `valor`.

## Formato esperado do CSV

| coluna     | descrição                  |
|------------|-----------------------------|
| produto    | nome do produto              |
| quantidade | quantidade vendida           |
| valor      | valor total do item          |

Esse projeto é um exemplo simples para praticar o fluxo de pull request,
então sintam-se a vontade para propor melhorias pequenas.
