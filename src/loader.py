import pandas as pd

def carregar_dados(caminho):
    df = pd.read_excel(caminho)

    def limpar_valor(valor):
        if pd.isna(valor):
            return None

        valor = str(valor)
        valor = valor.replace("R$", "").strip()

        try:
            return float(valor)
        except:
            pass

        valor = valor.replace(".", "").replace(",", ".")

        try:
            return float(valor)
        except:
            return None

    df["Valor"] = df["Valor"].apply(limpar_valor)

    df = df[df["Nome"].notna()]
    df = df.dropna(subset=["Valor"])

    return df