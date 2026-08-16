import csv
import tempfile
import os

from resumo_pedidos import resumir


def test_resumir_soma_quantidade_e_valor():
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".csv", delete=False, newline="", encoding="utf-8"
    ) as f:
        escritor = csv.DictWriter(f, fieldnames=["produto", "quantidade", "valor"])
        escritor.writeheader()
        escritor.writerow({"produto": "Caneta", "quantidade": "10", "valor": "20.00"})
        escritor.writerow({"produto": "Caderno", "quantidade": "5", "valor": "50.00"})
        caminho = f.name

    try:
        resumo = resumir(caminho)
        assert resumo["total_itens"] == 2
        assert resumo["quantidade_total"] == 15.0
        assert resumo["valor_total"] == 70.0
    finally:
        os.remove(caminho)
