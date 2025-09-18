import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- CONFIGURACIÓN GENERAL ----------------
st.set_page_config(page_title="Análisis de Datos", page_icon="📊")

# ---------------- ESTILO MÁGICO HARRY POTTER ----------------
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background-image: url('https://i.pinimg.com/736x/da/d6/de/dad6dee829d411b94da82ba019ad3f80.jpg'); /* fondo pergamino */
    background-size: cover;
    color: #f5deb3; /* trigo claro */
}
h1, h2, h3 {
    color: #ffd700; /* dorado */
    font-family: 'Cinzel', serif;
    text-shadow: 2px 2px 4px #000;
}
p, li {
    font-family: 'Georgia', serif;
    color: #f5deb3;
}
table {
    background-color: rgba(47, 23, 8, 0.8) !important; /* marrón oscuro Hogwarts */
    border: 2px solid #ffd700 !important;
    border-radius: 10px;
}
thead tr th {
    color: #ffd700 !important;
    background-color: rgba(30, 15, 5, 0.9) !important;
    font-family: 'Cinzel', serif;
    font-size: 16px !important;
}
tbody tr td {
    color: #f5deb3 !important;
    font-size: 15px !important;
}
            
/* Ocultar header de Streamlit */
header[data-testid="stHeader"] {
display: none;
}
</style>
""", unsafe_allow_html=True)

st.title("📊 Análisis de Datos del Mundo de Harry Potter")

# ---------------- DATOS ----------------
data = {
    "Película": ["P1","P2","P3","P4","P5","P6","P7a","P7b","P8"],
    "Duración (min)": [152,161,142,157,138,153,146,130,130],
    "Recaudación (millones $)": [974,879,796,896,938,934,977,1342,1346],
    "Personajes": [20,25,30,28,35,32,38,40,42]
}
df = pd.DataFrame(data)

st.subheader("📜 Tabla de Datos Mágicos")
st.table(df)  # tabla con estilo CSS aplicado arriba

# ---------------- GRÁFICO 1: Duración ----------------
st.subheader("⏳ Duración de las Películas")
fig1 = px.bar(
    df, x="Película", y="Duración (min)",
    color="Película",
    color_discrete_sequence=["#7f0000","#0d3b66","#155724","#c49b00","#7f0000",
                             "#0d3b66","#155724","#c49b00","#7f0000"],  # colores casas Hogwarts
    text="Duración (min)",
    title="Duración de las Películas en Minutos"
)
fig1.update_traces(textposition="outside")
fig1.update_layout(
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Cinzel", size=15, color="#ffd700"),
    title_font=dict(size=22, color="#ffd700")
)
st.plotly_chart(fig1, use_container_width=True)

# ---------------- GRÁFICO 2: Personajes ----------------
st.subheader("🧙 Distribución de Personajes")
fig2 = px.pie(
    df, names="Película", values="Personajes",
    color="Película",
    title="Personajes por Película"
)
fig2.update_traces(
    textinfo='percent+label',
    pull=[0.08]*len(df),
    textfont=dict(color="white", size=14)
)
fig2.update_layout(
    plot_bgcolor="rgba(0,0,0,0)",   # fondo transparente
    paper_bgcolor="rgba(0,0,0,0)",  # fondo transparente
    font=dict(family="Cinzel", size=15, color="#ffd700"),
    title_font=dict(size=22, color="#ffd700"),
    legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#ffd700"))
)
st.plotly_chart(fig2, use_container_width=True)

# ---------------- GRÁFICO 3: Recaudación ----------------
st.subheader("💰 Recaudación de Películas")
fig3 = px.line(
    df, x="Película", y="Recaudación (millones $)",
    markers=True,
    line_shape="spline",
    title="Evolución de la Recaudación"
)
fig3.update_traces(
    line=dict(color="#ffd700", width=3),  # línea dorada
    marker=dict(size=12, color="#7f0000", line=dict(width=2, color="#f5deb3")) # marcadores rojo Hogwarts con borde claro
)
fig3.update_layout(
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Cinzel", size=15, color="#ffd700"),
    title_font=dict(size=22, color="#ffd700")
)
st.plotly_chart(fig3, use_container_width=True)
