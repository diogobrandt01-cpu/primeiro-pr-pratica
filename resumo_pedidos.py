import csv
import sys


def resumir(caminho_csv):
    total_itens = 0
    quantidade_total = 0.0
    valor_total = 0.0

    with open(caminho_csv, newline="", encoding="utf-8") as f:
        leitor = csv.DictReader(f)
        for linha in leitor:
            total_itens += 1
            quantidade_total += float(linha["quantidade"])
            valor_total += float(linha["valor"])

    return {
        "total_itens": total_itens,
        "quantidade_total": quantidade_total,
        "valor_total": valor_total,
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python resumo_pedidos.py <arquivo.csv>")
        sys.exit(1)

    resumo = resumir(sys.argv[1])
    print(f"Itens: {resumo['total_itens']}")
    print(f"Quantidade total: {resumo['quantidade_total']}")
    print(f"Valor total: {resumo['valor_total']:.2f}")
