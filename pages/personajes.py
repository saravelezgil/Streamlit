import streamlit as st

st.set_page_config(page_title="Personajes", page_icon="🧙‍♂️", layout="wide")

# ---------------- ESTILO MÁGICO ----------------
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background: url('https://i.pinimg.com/736x/da/d6/de/dad6dee829d411b94da82ba019ad3f80.jpg') no-repeat center center;
    background-size: cover;
    color: #fff8dc;
}

/* Títulos brillantes */
h1 {
    color: #ffd700;
    font-family: 'Cinzel Decorative', serif;
    text-align: center;
    text-shadow: 2px 2px 8px #000000, 0 0 12px #ffd700;
    margin-bottom: 20px;
}

/* Estilo del label del selectbox */
label, .stSelectbox label {
    color: #ffd700 !important;
    font-family: 'Cinzel', serif;
    font-size: 18px !important;
    text-shadow: 1px 1px 5px #000;
}

/* Caja del selectbox */
div[data-baseweb="select"] > div {
    background-color: #2c2c2c !important;
    border: 2px solid #f4a460 !important;
    border-radius: 10px;
    font-family: 'Cinzel', serif;
    color: #f0e68c !important;
    text-shadow: 1px 1px 3px black;
}

/* Texto descriptivo */
.character-desc {
    font-family: 'Garamond', serif;
    font-size: 20px;
    color: #f0e68c;
    text-align: center;
    margin-top: 20px;
    line-height: 1.6;
    padding: 10px 20px;
    background: rgba(0,0,0,0.5);
    border-radius: 12px;
}

/* Imagen centrada */
.character-img {
    display: flex;
    justify-content: center;
    margin-top: 15px;
}

/* Ocultar header de Streamlit */
header[data-testid="stHeader"] {
    display: none;
}
            
</style>
""", unsafe_allow_html=True)

# ---------------- INTERFAZ ----------------
st.title("✨🧙‍♂️ Personajes Principales de Hogwarts ✨")

# Menú de personajes
char_option = st.selectbox(
    "🔮 Elige un personaje:",
    ["Selecciona...", "Harry Potter", "Hermione Granger", "Ron Weasley", "Lord Voldemort"]
)

# Diccionario de personajes
characters = {
    "Harry Potter": {
        "desc": """⚡ El niño que vivió, símbolo de valentía y esperanza.  
        Hijo de James y Lily Potter, marcado por la cicatriz en forma de rayo tras sobrevivir al ataque de Lord Voldemort.  
        A lo largo de su vida en Hogwarts demuestra una lealtad inquebrantable hacia sus amigos, un fuerte sentido de la justicia y un corazón dispuesto a sacrificarse por los demás.  
        Representa la lucha entre el bien y el mal, guiado por el poder del amor y la amistad.""",
        "img": "https://i.pinimg.com/736x/c7/40/e1/c740e1c5e7419ecfb46fd768d02e551a.jpg"
    },
    "Hermione Granger": {
        "desc": """📚 La bruja más brillante de su edad.  
        De origen muggle, Hermione destaca desde sus primeros años en Hogwarts por su inteligencia, disciplina y dedicación al estudio.  
        Más allá de su conocimiento, posee un gran corazón y una profunda empatía hacia los demás.  
        Su valentía, ingenio y determinación fueron esenciales para que Harry y Ron superaran innumerables obstáculos en la lucha contra Voldemort.""",
        "img": "https://i.pinimg.com/1200x/56/59/10/5659107c808831be11215fc76ee52607.jpg"
    },
    "Ron Weasley": {
        "desc": """🦁 Miembro de la gran familia Weasley, amigo inseparable de Harry y Hermione.  
        Aunque muchas veces inseguro por vivir bajo la sombra de sus hermanos, Ron demuestra un corazón noble y un coraje digno de un Gryffindor.  
        Su humor, lealtad y disposición para arriesgarlo todo por quienes ama lo convierten en un aliado invaluable.  
        Representa la importancia de la amistad sincera y del valor en los momentos más oscuros.""",
        "img": "https://i.pinimg.com/736x/d5/75/53/d57553e6eb42eb275bda2872c4cc2704.jpg"
    },
    "Lord Voldemort": {
        "desc": """☠️ Nacido como Tom Marvolo Riddle, es el mago tenebroso más temido de todos los tiempos.  
        Obsesionado con la inmortalidad y el poder absoluto, fundó los Mortífagos y dividió su alma en múltiples horrocruxes para evitar la muerte.  
        Su vida está marcada por el miedo, el odio y la incapacidad de comprender el poder del amor, lo que finalmente lo conduce a su caída.  
        Representa la ambición desmedida y la oscuridad más profunda en el mundo mágico.""",
        "img": "https://i.pinimg.com/736x/fc/9c/f8/fc9cf896a4c5c7c005e9fd9800d35b5f.jpg"
    }
}

# Mostrar resultado solo si se elige un personaje válido
if char_option != "Selecciona...":
    st.markdown(f"<p class='character-desc'>{characters[char_option]['desc']}</p>", unsafe_allow_html=True)
    st.markdown(
        f"<div class='character-img'><img src='{characters[char_option]['img']}' width='300'></div>",
        unsafe_allow_html=True
    )
