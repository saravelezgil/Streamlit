import streamlit as st

st.set_page_config(page_title="Casas de Hogwarts", page_icon="🏰", layout="wide")

# ---------------- DICCIONARIO DE CASAS ----------------
casas = {
    "Gryffindor": {
        "escudo": "https://i.pinimg.com/1200x/99/09/3c/99093c0e1cf4ba5b207e03b4babdf3f7.jpg",
        "lema": "¡Su valor, audacia y caballerosidad distinguen a los de Gryffindor!",
        "cualidades": "🦁 Valentía, coraje, determinación.",
        "descripcion": "La casa de los valientes y audaces, fundada por Godric Gryffindor. Sus miembros son conocidos por su coraje ante la adversidad y su disposición para defender lo que es justo, sin importar el costo personal.",
        "colores": "🔴 Rojo y 🟡 Dorado",
        "elemento": "🔥 Fuego",
        "fantasma": "👻 Sir Nicholas de Mimsy-Porpington (Nick Casi Decapitado)"
    },
    "Slytherin": {
        "escudo": "https://i.pinimg.com/736x/5e/c3/94/5ec3949eb8cbe638ed3f888a820e5cd3.jpg",
        "lema": "¡Utilizan cualquier medio para lograr sus fines!",
        "cualidades": "🐍 Astucia, ambición, liderazgo.",
        "descripcion": "La casa de los astutos y ambiciosos, fundada por Salazar Slytherin. Sus miembros son conocidos por su determinación, ingenio y la habilidad de lograr sus objetivos usando cualquier medio necesario.",
        "colores": "🟢 Verde y 🤍 Plata",
        "elemento": "🌊 Agua",
        "fantasma": "👻 El Barón Sanguinario"
    },
    "Hufflepuff": {
        "escudo": "https://i.pinimg.com/736x/c4/f2/b0/c4f2b0ef08653c0a60eee11de8a2069b.jpg",
        "lema": "¡Son justos y leales, sin temor al trabajo duro!",
        "cualidades": "🦡 Lealtad, paciencia, justicia.",
        "descripcion": "La casa de los leales y trabajadores, fundada por Helga Hufflepuff. Sus miembros valoran la justicia, la lealtad y el trabajo duro, y son conocidos por su naturaleza inclusiva y amigable.",
        "colores": "🟡 Amarillo y ⚫ Negro",
        "elemento": "🌱 Tierra",
        "fantasma": "👻 El Fraile Gordo"
    },
    "Ravenclaw": {
        "escudo": "https://i.pinimg.com/736x/c2/c6/d8/c2c6d88d05d48228cce0a653f2f3e078.jpg",
        "lema": "¡El ingenio y la sabiduría siempre encontrarán su camino!",
        "cualidades": "🦅 Sabiduría, inteligencia, creatividad.",
        "descripcion": "La casa de los sabios y creativos, fundada por Rowena Ravenclaw. Sus miembros son conocidos por su amor al aprendizaje, su ingenio y su búsqueda constante del conocimiento y la sabiduría.",
        "colores": "🔵 Azul y 🤎 Bronce",
        "elemento": "💨 Aire", 
        "fantasma": "👻 La Dama Gris (Helena Ravenclaw)"
    }
}

# ---------------- ESTILO MÁGICO MEJORADO ----------------
st.markdown("""
<style>
/* Fondo */
[data-testid="stAppViewContainer"] {
    background-color: #0d0d0d;
    background-image: url('https://i.pinimg.com/736x/da/d6/de/dad6dee829d411b94da82ba019ad3f80.jpg');
    background-size: cover;
    color: #f8f8f2;
}

/* Títulos */
h1, h2, h3 {
    color: #ffd700;
    font-family: 'Cinzel', serif;
    text-shadow: 2px 2px 6px #000;
    text-align: center;
}

/* Texto */
p, li, .stMarkdown {
    font-family: 'Georgia', serif;
    font-size: 18px;
}

/* Escudos */
.center-img {
    display: flex;
    justify-content: center;
    align-items: center;
    margin: 20px 0;
}
.center-img img {
    width: 250px;
    border-radius: 15px;
    box-shadow: 0 0 20px #ffd700;
    transition: transform 0.3s ease;
}
.center-img img:hover {
    transform: scale(1.05);
}

/* Estilo para pestañas */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background-color: rgba(0,0,0,0.5);
    border-radius: 10px;
    padding: 5px;
}

.stTabs [data-baseweb="tab"] {
    height: 50px;
    background-color: rgba(255,215,0,0.1);
    border-radius: 8px;
    color: #ffd700;
    font-weight: bold;
    font-size: 16px;
    border: 2px solid #ffd700;
}

.stTabs [aria-selected="true"] {
    background-color: #ffd700 !important;
    color: #000 !important;
}

/* Tarjetas de información */
.info-card {
    background: rgba(0,0,0,0.7);
    border: 2px solid #ffd700;
    border-radius: 15px;
    padding: 20px;
    margin: 15px 0;
    box-shadow: 0 0 15px rgba(255,215,0,0.3);
}

/* Estilo dinámico para lema y cualidades */
.destacado {
    font-family: 'Cinzel', serif;
    font-size: 20px;
    color: #ffdd55;
    text-shadow: 1px 1px 3px black;
    text-align: center;
    margin: 10px 0;
}

.descripcion {
    font-family: 'Georgia', serif;
    font-size: 16px;
    color: #e6e6e6;
    text-align: justify;
    line-height: 1.6;
}

/* Ocultar header de Streamlit */
header[data-testid="stHeader"] {
display: none;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TÍTULO PRINCIPAL ----------------
st.title("🏰 Las Cuatro Casas de Hogwarts 🏰")
st.markdown("<p class='destacado'>✨ Explora cada casa y descubre dónde perteneces ✨</p>", unsafe_allow_html=True)

# ---------------- MENÚ DE PESTAÑAS ----------------
tab1, tab2, tab3, tab4 = st.tabs(["🦁 Gryffindor", "🐍 Slytherin", "🦡 Hufflepuff", "🦅 Ravenclaw"])

# ---------------- PESTAÑA GRYFFINDOR ----------------
with tab1:
    info = casas["Gryffindor"]
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown(
            f"""
            <div class="center-img">
                <img src="{info['escudo']}" alt="Gryffindor">
            </div>
            """,
            unsafe_allow_html=True
        )
    
    with col2:
        st.markdown(f"<div class='info-card'><p class='destacado'>📜 <b>Lema:</b> {info['lema']}</p></div>", unsafe_allow_html=True)
        st.markdown(f"<div class='info-card'><p class='destacado'>🔮 <b>Cualidades:</b> {info['cualidades']}</p></div>", unsafe_allow_html=True)
        st.markdown(f"<div class='info-card'><p class='destacado'>🎨 <b>Colores:</b> {info['colores']}</p></div>", unsafe_allow_html=True)
        st.markdown(f"<div class='info-card'><p class='destacado'>⚡ <b>Elemento:</b> {info['elemento']}</p></div>", unsafe_allow_html=True)
    
    st.markdown(f"<div class='info-card'><p class='descripcion'><b>📖 Descripción:</b><br>{info['descripcion']}</p></div>", unsafe_allow_html=True)
    st.markdown(f"<div class='info-card'><p class='destacado'>👻 <b>Fantasma de la Casa:</b> {info['fantasma']}</p></div>", unsafe_allow_html=True)

# ---------------- PESTAÑA SLYTHERIN ----------------
with tab2:
    info = casas["Slytherin"]
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown(
            f"""
            <div class="center-img">
                <img src="{info['escudo']}" alt="Slytherin">
            </div>
            """,
            unsafe_allow_html=True
        )
    
    with col2:
        st.markdown(f"<div class='info-card'><p class='destacado'>📜 <b>Lema:</b> {info['lema']}</p></div>", unsafe_allow_html=True)
        st.markdown(f"<div class='info-card'><p class='destacado'>🔮 <b>Cualidades:</b> {info['cualidades']}</p></div>", unsafe_allow_html=True)
        st.markdown(f"<div class='info-card'><p class='destacado'>🎨 <b>Colores:</b> {info['colores']}</p></div>", unsafe_allow_html=True)
        st.markdown(f"<div class='info-card'><p class='destacado'>⚡ <b>Elemento:</b> {info['elemento']}</p></div>", unsafe_allow_html=True)
    
    st.markdown(f"<div class='info-card'><p class='descripcion'><b>📖 Descripción:</b><br>{info['descripcion']}</p></div>", unsafe_allow_html=True)
    st.markdown(f"<div class='info-card'><p class='destacado'>👻 <b>Fantasma de la Casa:</b> {info['fantasma']}</p></div>", unsafe_allow_html=True)

# ---------------- PESTAÑA HUFFLEPUFF ----------------
with tab3:
    info = casas["Hufflepuff"]
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown(
            f"""
            <div class="center-img">
                <img src="{info['escudo']}" alt="Hufflepuff">
            </div>
            """,
            unsafe_allow_html=True
        )
    
    with col2:
        st.markdown(f"<div class='info-card'><p class='destacado'>📜 <b>Lema:</b> {info['lema']}</p></div>", unsafe_allow_html=True)
        st.markdown(f"<div class='info-card'><p class='destacado'>🔮 <b>Cualidades:</b> {info['cualidades']}</p></div>", unsafe_allow_html=True)
        st.markdown(f"<div class='info-card'><p class='destacado'>🎨 <b>Colores:</b> {info['colores']}</p></div>", unsafe_allow_html=True)
        st.markdown(f"<div class='info-card'><p class='destacado'>⚡ <b>Elemento:</b> {info['elemento']}</p></div>", unsafe_allow_html=True)
    
    st.markdown(f"<div class='info-card'><p class='descripcion'><b>📖 Descripción:</b><br>{info['descripcion']}</p></div>", unsafe_allow_html=True)
    st.markdown(f"<div class='info-card'><p class='destacado'>👻 <b>Fantasma de la Casa:</b> {info['fantasma']}</p></div>", unsafe_allow_html=True)

# ---------------- PESTAÑA RAVENCLAW ----------------
with tab4:
    info = casas["Ravenclaw"]
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown(
            f"""
            <div class="center-img">
                <img src="{info['escudo']}" alt="Ravenclaw">
            </div>
            """,
            unsafe_allow_html=True
        )
    
    with col2:
        st.markdown(f"<div class='info-card'><p class='destacado'>📜 <b>Lema:</b> {info['lema']}</p></div>", unsafe_allow_html=True)
        st.markdown(f"<div class='info-card'><p class='destacado'>🔮 <b>Cualidades:</b> {info['cualidades']}</p></div>", unsafe_allow_html=True)
        st.markdown(f"<div class='info-card'><p class='destacado'>🎨 <b>Colores:</b> {info['colores']}</p></div>", unsafe_allow_html=True)
        st.markdown(f"<div class='info-card'><p class='destacado'>⚡ <b>Elemento:</b> {info['elemento']}</p></div>", unsafe_allow_html=True)
    
    st.markdown(f"<div class='info-card'><p class='descripcion'><b>📖 Descripción:</b><br>{info['descripcion']}</p></div>", unsafe_allow_html=True)
    st.markdown(f"<div class='info-card'><p class='destacado'>👻 <b>Fantasma de la Casa:</b> {info['fantasma']}</p></div>", unsafe_allow_html=True)

# ---------------- INFORMACIÓN ADICIONAL ----------------
st.markdown("---")
st.markdown("<p class='destacado'>🎓 ¡Cada casa tiene su propia personalidad y características únicas que hacen especial a Hogwarts! 🎓</p>", unsafe_allow_html=True)