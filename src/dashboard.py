import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

# =========================
# CONFIGURACIÓN GENERAL
# =========================

st.set_page_config(
    page_title="Dashboard IA Ferretería",
    page_icon="📊",
    layout="wide"
)

# =========================
# ESTILOS CSS
# =========================

st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

h1, h2, h3 {
    color: white;
}

[data-testid="metric-container"] {
    background-color: #1E1E1E;
    border: 1px solid #333;
    padding: 15px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)

# =========================
# CARGAR DATOS
# =========================

ruta = os.path.join(
    os.path.dirname(__file__),
    "..",
    "data",
    "ventas.xlsx"
)

df = pd.read_excel(ruta)

# =========================
# PROCESAMIENTO
# =========================

df["Total"] = df["Cantidad"] * df["Precio_Unitario"]

df["Fecha"] = pd.to_datetime(df["Fecha"])

df["Mes"] = df["Fecha"].dt.month

# =========================
# TÍTULO
# =========================

st.title("📊 Dashboard Inteligente Ferretería")

st.markdown("""
Sistema de análisis inteligente de ventas, clientes y productos
con Machine Learning y visualización avanzada.
""")

# =========================
# MÉTRICAS PRINCIPALES
# =========================

ventas_totales = df["Total"].sum()

clientes_unicos = df["Cliente"].nunique()

productos_unicos = df["Producto"].nunique()

venta_promedio = df["Total"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "💰 Ventas Totales",
    f"S/ {ventas_totales:,.2f}"
)

col2.metric(
    "👥 Clientes",
    clientes_unicos
)

col3.metric(
    "📦 Productos",
    productos_unicos
)

col4.metric(
    "📈 Venta Promedio",
    f"S/ {venta_promedio:,.2f}"
)

st.divider()

# =========================
# TABLA DE DATOS
# =========================

st.subheader("📄 Vista General de Datos")

st.dataframe(
    df.head(20),
    use_container_width=True
)

st.divider()

# =========================
# GRÁFICAS
# =========================

col1, col2 = st.columns(2)

# =========================
# VENTAS POR PRODUCTO
# =========================

with col1:

    ventas_producto = (
        df.groupby("Producto")["Total"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )

    fig = px.bar(
        ventas_producto,
        x="Producto",
        y="Total",
        color="Total",
        title="💰 Ventas por Producto",
        text_auto=True
    )

    fig.update_layout(
        template="plotly_dark",
        xaxis_title="Producto",
        yaxis_title="Ventas"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =========================
# CLIENTES TOP
# =========================

with col2:

    clientes = (
        df.groupby("Cliente")["Total"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig2 = px.pie(
        clientes,
        values="Total",
        names="Cliente",
        title="🏆 Top Clientes",
        hole=0.4
    )

    fig2.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

st.divider()

# =========================
# VENTAS POR MES
# =========================

ventas_mes = (
    df.groupby("Mes")["Total"]
    .sum()
    .reset_index()
)

fig3 = px.line(
    ventas_mes,
    x="Mes",
    y="Total",
    markers=True,
    title="📈 Evolución de Ventas Mensuales"
)

fig3.update_layout(
    template="plotly_dark",
    xaxis_title="Mes",
    yaxis_title="Ventas"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# =========================
# PRODUCTOS MÁS VENDIDOS
# =========================

st.subheader("🔥 Productos Más Vendidos")

top_productos = (
    df.groupby("Producto")["Cantidad"]
    .sum()
    .sort_values(ascending=False)
)

st.dataframe(
    top_productos.reset_index(),
    use_container_width=True
)

# =========================
# FOOTER
# =========================

st.markdown("---")

st.markdown(
    "🚀 Dashboard IA desarrollado con Streamlit + Plotly + Machine Learning"
)