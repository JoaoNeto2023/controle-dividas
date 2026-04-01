import streamlit as st
import pandas as pd
import os
import plotly.express as px

from loader import carregar_dados

# =========================
# CONFIG
# =========================
st.set_page_config(page_title="Dashboard Financeiro", layout="wide")

# =========================
# ESTILO
# =========================
st.markdown("""
<style>
body {
    background-color: #0e1117;
    color: white;
}
.metric-card {
    background: linear-gradient(135deg, #6a11cb, #2575fc);
    padding: 20px;
    border-radius: 15px;
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.title("💳 Dashboard Financeiro")

# =========================
# BASE DIR
# =========================
BASE_DIR = os.path.dirname(os.path.dirname(__file__))

# =========================
# UPLOAD + MODELO
# =========================
st.subheader("Carregar Dados")

col1, col2 = st.columns(2)

with col1:
    uploaded_file = st.file_uploader(
        "Envie sua planilha (.xlsx)",
        type=["xlsx"]
    )

with col2:
    caminho_modelo = os.path.join(BASE_DIR, "data", "exemplo.xlsx")

    if os.path.exists(caminho_modelo):
        with open(caminho_modelo, "rb") as f:
            st.download_button(
                label="Baixar modelo de planilha",
                data=f,
                file_name="modelo_dividas.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )
    else:
        st.error("Arquivo modelo não encontrado na pasta data/")

# =========================
# CARREGAR DADOS
# =========================
if uploaded_file is not None:
    try:
        df = carregar_dados(uploaded_file)
    except Exception as e:
        st.error(f"Erro ao carregar dados: {e}")
        st.stop()
else:
    st.info("👆 Faça upload da sua planilha para começar")
    st.stop()

# =========================
# FILTROS
# =========================
st.sidebar.header("Filtros")

nomes = df["Nome"].dropna().unique()
selecionados = st.sidebar.multiselect("Pessoa", nomes, default=nomes)

df = df[df["Nome"].isin(selecionados)]

# Estratégia
metodo = st.sidebar.selectbox(
    "Estratégia de pagamento",
    ["Maior dívida", "Menor dívida"]
)

# =========================
# MÉTRICAS
# =========================
total = df["Valor"].sum()
qtd = len(df)

col1, col2 = st.columns(2)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <h3>Total</h3>
        <h1>R$ {total:,.2f}</h1>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card">
        <h3>Quantidade</h3>
        <h1>{qtd}</h1>
    </div>
    """, unsafe_allow_html=True)

# =========================
# TABS
# =========================
tab1, tab2, tab3 = st.tabs(["Visão Geral", "Gráficos", "Estratégia"])

# =========================
# TAB 1
# =========================
with tab1:
    st.subheader("Distribuição por Pessoa")

    grafico = df.groupby("Nome")["Valor"].sum().reset_index()

    fig = px.bar(
        grafico,
        x="Nome",
        y="Valor",
        color="Nome",
        text="Valor",
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Por Credor")

    fig2 = px.pie(
        df,
        names="Credor",
        values="Valor",
        template="plotly_dark"
    )

    st.plotly_chart(fig2, use_container_width=True)

# =========================
# TAB 2
# =========================
with tab2:
    st.subheader("Evolução das Dívidas")

    try:
        df["Data"] = pd.to_datetime(df["Data"])

        evolucao = df.groupby("Data")["Valor"].sum().reset_index()

        fig3 = px.line(
            evolucao,
            x="Data",
            y="Valor",
            template="plotly_dark"
        )

        st.plotly_chart(fig3, use_container_width=True)

    except:
        st.warning("Coluna 'Data' não está disponível ou inválida")

# =========================
# TAB 3
# =========================
with tab3:
    st.subheader("Ordem de Pagamento")

    if metodo == "Maior dívida":
        estrategia = df.sort_values(by="Valor", ascending=False)
    else:
        estrategia = df.sort_values(by="Valor", ascending=True)

    st.dataframe(
        estrategia[["Nome", "Credor", "Valor"]],
        use_container_width=True
    )

    # =========================
    # SIMULAÇÃO
    # =========================
    st.subheader("Simulação de Quitação")

    renda = st.number_input("Valor mensal disponível", value=1000.0)

    if renda > 0:
        divida_restante = total
        meses = 0

        while divida_restante > 0:
            divida_restante -= renda
            meses += 1

        st.info(f"Você quitará em {meses} meses")

    # =========================
    # META
    # =========================
    st.subheader("Meta")

    meta = st.number_input("Meta de meses", value=12)

    if meta > 0:
        valor_necessario = total / meta
        st.success(f"Você precisa pagar R$ {valor_necessario:,.2f}/mês")

    # =========================
    # INSIGHTS
    # =========================
    st.subheader("Insights")

    if not df.empty:
        maior = df.loc[df["Valor"].idxmax()]
        menor = df.loc[df["Valor"].idxmin()]

        st.write(f"🔴 Maior dívida: {maior['Credor']} (R$ {maior['Valor']:,.2f})")
        st.write(f"🟢 Menor dívida: {menor['Credor']} (R$ {menor['Valor']:,.2f})")

# =========================
# ALERTAS
# =========================
if total > 20000:
    st.error("Dívida total alta! Priorize pagamento")

# =========================
# RODAPÉ
# =========================
st.markdown("---")
st.caption("Sistema financeiro pessoal")