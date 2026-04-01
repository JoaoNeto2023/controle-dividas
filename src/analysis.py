def total_dividas(df):
    return df["Valor"].sum()

def por_pessoa(df):
    return df.groupby("Nome")["Valor"].sum()

def por_credor(df):
    return df.groupby("Credor")["Valor"].sum()

def ranking_dividas(df):
    return df.sort_values(by="Valor", ascending=False)