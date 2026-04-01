import pandas as pd
import os

def gerar_relatorio(df, ranking, estrategia):
    os.makedirs("../output", exist_ok=True)

    caminho = "../output/relatorio.xlsx"

    with pd.ExcelWriter(caminho, engine="xlsxwriter") as writer:
        df.to_excel(writer, sheet_name="Dados", index=False)

        resumo = df.groupby("Nome")["Valor"].sum().reset_index()
        resumo.to_excel(writer, sheet_name="Resumo", index=False)

        ranking.to_excel(writer, sheet_name="Ranking", index=False)

        estrategia.to_excel(writer, sheet_name="Ordem de Pagamento", index=False)

    print(f"Relatório gerado em: {caminho}")