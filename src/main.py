from loader import carregar_dados
from analysis import total_dividas, por_pessoa, ranking_dividas
from strategy import prioridade_pagamento
from charts import grafico_por_pessoa
from report import gerar_relatorio

CAMINHO = "../data/dividas_familia_oliveira.xlsx"

def main():
    df = carregar_dados(CAMINHO)

    ranking = ranking_dividas(df)
    estrategia = prioridade_pagamento(df)

    print("\n=== TOTAL ===")
    print(f"R$ {total_dividas(df):,.2f}")

    print("\n=== POR PESSOA ===")
    print(por_pessoa(df))

    print("\n=== ORDEM DE ATAQUE ===")
    print(estrategia)

    grafico_por_pessoa(df)
    gerar_relatorio(df, ranking, estrategia)

if __name__ == "__main__":
    main()