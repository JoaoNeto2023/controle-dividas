def prioridade_pagamento(df):
    df = df.copy()

    prioridade_map = {"Alta": 3, "Média": 2, "Baixa": 1}
    df["Score"] = df["Prioridade"].map(prioridade_map)

    # Peso maior para valor alto + prioridade
    df["Score_Final"] = df["Score"] * df["Valor"]

    df = df.sort_values(
        by="Score_Final",
        ascending=False
    )

    return df[["Nome", "Credor", "Valor", "Prioridade"]]