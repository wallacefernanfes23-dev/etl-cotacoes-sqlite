import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from etl_cotacoes import carregar_cotacoes, transformar_cotacoes


DADOS_EXEMPLO = {
    "USDBRL": {
        "code": "USD",
        "codein": "BRL",
        "name": "Dólar Americano/Real Brasileiro",
        "high": "5.50",
        "low": "5.40",
        "pctChange": "0.25",
        "bid": "5.45",
        "ask": "5.46",
        "create_date": "2026-12-29 10:00:00",
    }
}


class TestEtlCotacoes(unittest.TestCase):
    def test_transformacao_converte_valores(self):
        registros = transformar_cotacoes(DADOS_EXEMPLO)

        self.assertEqual(len(registros), 1)
        self.assertEqual(registros[0]["par"], "USDBRL")
        self.assertEqual(registros[0]["compra"], 5.45)
        self.assertEqual(registros[0]["venda"], 5.46)

    def test_carga_salva_no_sqlite(self):
        registros = transformar_cotacoes(DADOS_EXEMPLO)

        with tempfile.TemporaryDirectory() as pasta:
            caminho_banco = Path(pasta) / "teste.db"
            carregar_cotacoes(registros, caminho_banco)

            conexao = sqlite3.connect(caminho_banco)
            try:
                total = conexao.execute(
                    "SELECT COUNT(*) FROM cotacoes"
                ).fetchone()[0]
            finally:
                conexao.close()

        self.assertEqual(total, 1)


if __name__ == "__main__":
    unittest.main()
