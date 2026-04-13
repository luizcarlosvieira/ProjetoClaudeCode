import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import date, timedelta

# --- Configuração da página ---
st.set_page_config(
    page_title="Dashboard de Ações B3",
    page_icon="📈",
    layout="wide",
)

# --- Período e tickers ---
END_DATE = date(2026, 4, 12)  # ontem
START_DATE = END_DATE - timedelta(days=365)

TICKERS = {
    "BBAS3": "BBAS3.SA",
    "IRBR3": "IRBR3.SA",
    "VALE3": "VALE3.SA",
}

COLORS = {
    "BBAS3": "#1f77b4",
    "IRBR3": "#ff7f0e",
    "VALE3": "#2ca02c",
}

# --- Sidebar ---
st.sidebar.title("Configurações")
st.sidebar.markdown("**Ações exibidas:**")
acoes_selecionadas = []
for nome in TICKERS:
    if st.sidebar.checkbox(nome, value=True):
        acoes_selecionadas.append(nome)

st.sidebar.markdown("---")
st.sidebar.markdown(f"**Período:**  \n{START_DATE.strftime('%d/%m/%Y')} → {END_DATE.strftime('%d/%m/%Y')}")

# --- Cabeçalho ---
st.title("Dashboard de Ações B3")
st.markdown(f"Análise de **BBAS3**, **IRBR3** e **VALE3** — {START_DATE.strftime('%d/%m/%Y')} a {END_DATE.strftime('%d/%m/%Y')}")

if not acoes_selecionadas:
    st.warning("Selecione ao menos uma ação no menu lateral.")
    st.stop()

# --- Busca de dados ---
@st.cache_data(show_spinner="Buscando dados...")
def carregar_dados(tickers_sa: dict, start: str, end: str) -> dict:
    dados = {}
    for nome, ticker in tickers_sa.items():
        df = yf.download(ticker, start=start, end=end, progress=False, auto_adjust=True)
        if not df.empty:
            df.index = pd.to_datetime(df.index)
            dados[nome] = df
    return dados

tickers_filtrados = {n: TICKERS[n] for n in acoes_selecionadas}
dados = carregar_dados(tickers_filtrados, str(START_DATE), str(END_DATE))

if not dados:
    st.error("Não foi possível carregar os dados. Verifique sua conexão com a internet.")
    st.stop()

# --- Cards de métricas ---
colunas = st.columns(len(acoes_selecionadas))
for i, nome in enumerate(acoes_selecionadas):
    if nome not in dados:
        continue
    df = dados[nome]
    close = df["Close"].squeeze()
    preco_atual = close.iloc[-1]
    preco_inicial = close.iloc[0]
    retorno = ((preco_atual - preco_inicial) / preco_inicial) * 100
    maximo = close.max()
    minimo = close.min()

    sinal = "+" if retorno >= 0 else ""
    cor = "normal" if retorno >= 0 else "inverse"

    with colunas[i]:
        st.metric(
            label=f"**{nome}**",
            value=f"R$ {preco_atual:.2f}",
            delta=f"{sinal}{retorno:.2f}% no período",
            delta_color=cor,
        )
        st.caption(f"Máx: R$ {maximo:.2f} | Mín: R$ {minimo:.2f}")

st.markdown("---")

# --- Abas de gráficos ---
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Performance", "🕯️ Candlestick", "📈 Retorno Acumulado", "📦 Volume", "🌊 Volatilidade"
])

# Tab 1: Performance normalizada (base 100)
with tab1:
    st.subheader("Performance Comparativa (base 100)")
    fig = go.Figure()
    for nome in acoes_selecionadas:
        if nome not in dados:
            continue
        close = dados[nome]["Close"].squeeze()
        normalizado = (close / close.iloc[0]) * 100
        fig.add_trace(go.Scatter(
            x=normalizado.index,
            y=normalizado.values,
            name=nome,
            line=dict(color=COLORS[nome], width=2),
            hovertemplate=f"{nome}<br>Data: %{{x|%d/%m/%Y}}<br>Base 100: %{{y:.2f}}<extra></extra>",
        ))
    fig.add_hline(y=100, line_dash="dash", line_color="gray", opacity=0.5)
    fig.update_layout(
        xaxis_title="Data",
        yaxis_title="Valor (base 100)",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        height=450,
    )
    st.plotly_chart(fig, use_container_width=True)
    st.caption("Todas as ações normalizadas para 100 no início do período. Facilita a comparação relativa de performance.")

# Tab 2: Candlestick individual
with tab2:
    st.subheader("Candlestick por Ação")
    acao_candle = st.selectbox("Selecione a ação:", acoes_selecionadas, key="candle")
    if acao_candle in dados:
        df = dados[acao_candle]
        fig = go.Figure(data=[go.Candlestick(
            x=df.index,
            open=df["Open"].squeeze(),
            high=df["High"].squeeze(),
            low=df["Low"].squeeze(),
            close=df["Close"].squeeze(),
            name=acao_candle,
            increasing_line_color="#2ca02c",
            decreasing_line_color="#d62728",
        )])
        fig.update_layout(
            xaxis_title="Data",
            yaxis_title="Preço (R$)",
            xaxis_rangeslider_visible=True,
            height=500,
        )
        st.plotly_chart(fig, use_container_width=True)

# Tab 3: Retorno acumulado (%)
with tab3:
    st.subheader("Retorno Acumulado no Período (%)")
    fig = go.Figure()
    for nome in acoes_selecionadas:
        if nome not in dados:
            continue
        close = dados[nome]["Close"].squeeze()
        retorno_acum = ((close / close.iloc[0]) - 1) * 100
        fig.add_trace(go.Scatter(
            x=retorno_acum.index,
            y=retorno_acum.values,
            name=nome,
            line=dict(color=COLORS[nome], width=2),
            fill="tozeroy",
            fillcolor=COLORS[nome].replace(")", ", 0.1)").replace("rgb", "rgba") if "rgb" in COLORS[nome] else None,
            hovertemplate=f"{nome}<br>Data: %{{x|%d/%m/%Y}}<br>Retorno: %{{y:.2f}}%<extra></extra>",
        ))
    fig.add_hline(y=0, line_dash="dash", line_color="gray", opacity=0.5)
    fig.update_layout(
        xaxis_title="Data",
        yaxis_title="Retorno (%)",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        height=450,
    )
    st.plotly_chart(fig, use_container_width=True)

    # Barras de retorno total
    retornos = {}
    for nome in acoes_selecionadas:
        if nome in dados:
            close = dados[nome]["Close"].squeeze()
            retornos[nome] = round(((close.iloc[-1] / close.iloc[0]) - 1) * 100, 2)

    fig_bar = go.Figure([go.Bar(
        x=list(retornos.keys()),
        y=list(retornos.values()),
        marker_color=[COLORS[n] for n in retornos],
        text=[f"{v:+.2f}%" for v in retornos.values()],
        textposition="outside",
    )])
    fig_bar.update_layout(
        title="Retorno Total no Período",
        yaxis_title="Retorno (%)",
        height=350,
        yaxis=dict(zeroline=True),
    )
    st.plotly_chart(fig_bar, use_container_width=True)

# Tab 4: Volume
with tab4:
    st.subheader("Volume Diário Negociado")
    acao_vol = st.selectbox("Selecione a ação:", acoes_selecionadas, key="volume")
    if acao_vol in dados:
        df = dados[acao_vol]
        vol = df["Volume"].squeeze()
        fig = go.Figure([go.Bar(
            x=vol.index,
            y=vol.values,
            marker_color=COLORS[acao_vol],
            name="Volume",
            hovertemplate="Data: %{x|%d/%m/%Y}<br>Volume: %{y:,.0f}<extra></extra>",
        )])
        media_vol = vol.mean()
        fig.add_hline(y=media_vol, line_dash="dash", line_color="red",
                      annotation_text=f"Média: {media_vol:,.0f}", annotation_position="top right")
        fig.update_layout(
            xaxis_title="Data",
            yaxis_title="Volume",
            height=450,
        )
        st.plotly_chart(fig, use_container_width=True)

# Tab 5: Volatilidade (desvio padrão 21 dias)
with tab5:
    st.subheader("Volatilidade Histórica (desvio padrão 21 dias)")
    fig = go.Figure()
    for nome in acoes_selecionadas:
        if nome not in dados:
            continue
        close = dados[nome]["Close"].squeeze()
        retornos_diarios = close.pct_change()
        volatilidade = retornos_diarios.rolling(window=21).std() * (252 ** 0.5) * 100
        fig.add_trace(go.Scatter(
            x=volatilidade.index,
            y=volatilidade.values,
            name=nome,
            line=dict(color=COLORS[nome], width=2),
            hovertemplate=f"{nome}<br>Data: %{{x|%d/%m/%Y}}<br>Volatilidade: %{{y:.2f}}%<extra></extra>",
        ))
    fig.update_layout(
        xaxis_title="Data",
        yaxis_title="Volatilidade Anualizada (%)",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        height=450,
    )
    st.plotly_chart(fig, use_container_width=True)
    st.caption("Volatilidade anualizada calculada como desvio padrão dos retornos diários em janela de 21 dias × √252.")
