"""Pipeline simples de ETL de cotações de moedas.

Etapas:
1. Extração: busca cotações atuais em uma API pública.
2. Transformação: valida os campos e converte os valores numéricos.
3. Carga: salva o histórico em um banco SQLite.
"""

import sqlite3
from datetime import datetime
from pathlib import Path

import requests


URL_API = "https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL,BTC-BRL"
CAMINHO_BANCO = Path(__file__).resolve().parent.parent / "cotacoes.db"


def extrair_cotacoes():
    """Busca as cotações atuais na API e devolve o JSON bruto."""
    print("=" * 55)
    print("---- [ ETAPA 1: EXTRAÇÃO ] ----")
    print("=" * 55)
    print("Acessando a API para obter as cotações atuais...")

    try:
        resposta = requests.get(URL_API, timeout=10)
        resposta.raise_for_status()
        dados_brutos = resposta.json()
    except requests.exceptions.RequestException as erro:
        raise SystemExit(f"Não foi possível acessar a API de cotações: {erro}")

    print(f"Cotações recebidas: {len(dados_brutos)}")
    return dados_brutos


def transformar_cotacoes(dados_brutos):
    """Valida o JSON da API e monta registros prontos para o banco."""
    print("=" * 55)
    print("---- [ ETAPA 2: TRANSFORMAÇÃO ] ----")
    print("=" * 55)
    print("Validando os campos e convertendo os valores...")

    registros = []
    chaves = list(dados_brutos.keys())
    indice = 0

    # Uso while aqui porque o passo a passo fica mais fácil de acompanhar.
    while indice < len(chaves):
        chave = chaves[indice]
        item = dados_brutos[chave]

        try:
            registro = {
                "par": chave,
                "moeda": item["code"],
                "moeda_destino": item["codein"],
                "nome": item["name"],
                "compra": float(item["bid"]),
                "venda": float(item["ask"]),
                "maxima": float(item["high"]),
                "minima": float(item["low"]),
                "variacao_percentual": float(item["pctChange"]),
                "data_hora_api": item["create_date"],
                "coletado_em": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            }
        except (KeyError, TypeError, ValueError) as erro:
            raise SystemExit(f"Formato inesperado nos dados de {chave}: {erro}")

        if registro["compra"] <= 0 or registro["venda"] <= 0:
            raise SystemExit(f"Cotação inválida recebida para {chave}: {registro}")

        registros.append(registro)
        indice += 1

    print(f"Registros válidos: {len(registros)}")
    return registros


def carregar_cotacoes(registros, caminho_banco=CAMINHO_BANCO):
    """Cria a tabela, se necessário, e salva os registros no SQLite."""
    print("=" * 55)
    print("---- [ ETAPA 3: CARGA ] ----")
    print("=" * 55)
    print(f"Salvando os dados em {caminho_banco}...")

    conexao = sqlite3.connect(caminho_banco)
    try:
        conexao.execute(
            """
            CREATE TABLE IF NOT EXISTS cotacoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                par TEXT NOT NULL,
                moeda TEXT NOT NULL,
                moeda_destino TEXT NOT NULL,
                nome TEXT NOT NULL,
                compra REAL NOT NULL,
                venda REAL NOT NULL,
                maxima REAL NOT NULL,
                minima REAL NOT NULL,
                variacao_percentual REAL NOT NULL,
                data_hora_api TEXT NOT NULL,
                coletado_em TEXT NOT NULL
            )
            """
        )

        conexao.executemany(
            """
            INSERT INTO cotacoes (
                par, moeda, moeda_destino, nome, compra, venda,
                maxima, minima, variacao_percentual, data_hora_api, coletado_em
            ) VALUES (
                :par, :moeda, :moeda_destino, :nome, :compra, :venda,
                :maxima, :minima, :variacao_percentual, :data_hora_api,
                :coletado_em
            )
            """,
            registros,
        )
        conexao.commit()
    finally:
        conexao.close()

    print(f"Registros salvos: {len(registros)}")


def executar_pipeline():
    dados_brutos = extrair_cotacoes()
    registros = transformar_cotacoes(dados_brutos)
    carregar_cotacoes(registros)
    print("=" * 55)
    print("Processo finalizado com sucesso!")
    print("=" * 55)


if __name__ == "__main__":
    executar_pipeline()
