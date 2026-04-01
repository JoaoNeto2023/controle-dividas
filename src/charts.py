import matplotlib.pyplot as plt
import os

def grafico_por_pessoa(df):
    dados = df.groupby("Nome")["Valor"].sum()

    os.makedirs("../output/graficos", exist_ok=True)

    plt.figure()
    dados.plot(kind="bar")

    plt.title("Total de Dívidas por Pessoa")
    plt.ylabel("Valor (R$)")
    plt.xlabel("Pessoa")

    caminho = "../output/graficos/dividas_por_pessoa.png"

    plt.tight_layout()
    plt.savefig(caminho)
    plt.close()

    print(f"Gráfico salvo em: {caminho}")