import streamlit as st
import base64

st.set_page_config(page_title="Mundo Mágico de Harry Potter", page_icon="🧙‍♂️", layout="wide")

# ---------------- ESTILO ----------------
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background: url('https://i.pinimg.com/736x/da/d6/de/dad6dee829d411b94da82ba019ad3f80.jpg') no-repeat center center;
    background-size: cover;
    color: #fff8dc;
}
h1 {
    color: #ffd700;
    font-family: 'Cinzel', serif;
    font-size: 60px;
    text-align: center;
    text-shadow: 4px 4px 10px #000000;
}
div.description-box {
    background-color: rgba(0, 0, 0, 0.6);
    padding: 25px;
    border-radius: 20px;
    margin-bottom: 20px;
    font-family: 'Garamond', serif;
    font-size: 20px;
    color: #fff8dc;
    text-align: justify;
    line-height: 1.7;
}
.floating {
    animation: float 4s infinite alternate;
}
.floating-reverse {
    animation: float 5s infinite alternate-reverse;
}
@keyframes float {
    0% { transform: translateY(0px) rotate(0deg);}
    100% { transform: translateY(-20px) rotate(10deg);}
}

/* Estrellas mágicas */
.magic-star {
    display: inline-block;
    font-size: 30px;
    animation: spin 4s linear infinite;
}
@keyframes spin {
    0% { transform: rotate(0deg);}
    100% { transform: rotate(360deg);}
}

/* Caja de curiosidades */
.magic-box {
    background-color: rgba(0,0,0,0.5);
    padding: 15px;
    border-radius: 15px;
    margin-top: 20px;
    font-family: 'Garamond', serif;
    color: #ffd700;
    text-align: center;
}

/* Estilo línea del tiempo mejorada */
.timeline-event {
    background-color: rgba(0,0,0,0.6);
    padding: 15px;
    border-radius: 20px;
    text-align:center;
    font-family: 'Garamond', serif;
    color: #ffd700;
    margin-bottom: 10px;
    box-shadow: 0 0 15px #ffd700;
    border: 2px solid #ffd700;
    transition: transform 0.3s;
}
.timeline-event:hover {
    transform: scale(1.1);
}
/* Ocultar header de Streamlit */
header[data-testid="stHeader"] {
display: none;
}
</style>
""", unsafe_allow_html=True)

# ---------------- FUNCIONES ----------------
def img_to_base64(img_path):
    """Convierte una imagen local a base64 para poder usarla en HTML con animación."""
    with open(img_path, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

# Convertimos las imágenes locales a base64
img_left_base64 = img_to_base64("img/es-removebg-preview.png")
img_right_base64 = img_to_base64("img/v-removebg-preview.png")

# ---------------- CONTENIDO ----------------
st.title("✨ Bienvenidos al Mundo Mágico de Harry Potter ✨")

# Layout de columnas: imagen izquierda, texto central, imagen derecha
col1, col2, col3 = st.columns([1, 3, 1])

# Imagen izquierda flotante (local)
with col1:
    st.markdown(f'''
        <img src="data:image/png;base64,{img_left_base64}" class="floating" style="width:100%;">
    ''', unsafe_allow_html=True)

# Texto central
with col2:
    st.markdown(
        '<div class="description-box">Adéntrate en un universo lleno de hechizos, criaturas mágicas y aventuras sin fin. '
        'Descubre Hogwarts, la escuela donde los jóvenes magos aprenden a dominar la magia, '
        'explora sus míticas casas y conoce a los personajes que marcaron la historia del mundo mágico. '
        'Siente la emoción de cada duelo, la magia de cada poción y la fuerza de la amistad que une a Harry, '
        'Hermione y Ron en cada desafío. Prepárate para vivir una experiencia mágica única, '
        'como si caminaras por los pasillos de Hogwarts mismo.</div>',
        unsafe_allow_html=True
    )

# Imagen derecha flotante (local)
with col3:
    st.markdown(f'''
        <img src="data:image/png;base64,{img_right_base64}" class="floating-reverse" style="width:100%;">
    ''', unsafe_allow_html=True)

# Imagen central principal
st.image("https://i.pinimg.com/736x/6d/4b/f6/6d4bf6b64cdd84e5f7756be9f19aee28.jpg", use_container_width=True)

# ---------------- DECORACIONES FLOTANTES ----------------
st.markdown('<div style="text-align:center;">✨<span class="magic-star">⭐</span>✨<span class="magic-star">🌟</span>✨</div>', unsafe_allow_html=True)

# ---------------- LÍNEA DEL TIEMPO MEJORADA ----------------
st.markdown("---")
st.markdown("### 🪄 Línea del Tiempo de Harry Potter 🪄", unsafe_allow_html=True)

timeline_events = [
    ("1991", "Harry llega a Hogwarts 🏰"),
    ("1992", "Primer año de aventuras 🧙‍♂️"),
    ("1993", "Descubrimiento de secretos 🔑"),
    ("1994", "El Torneo de los Tres Magos 🏆"),
    ("1995", "Formación del Ejército de Dumbledore ⚔️"),
    ("1996", "Oscuras profecías 🌙"),
    ("1997", "La batalla final ⚡")
]

cols = st.columns(len(timeline_events))

for col, (year, event) in zip(cols, timeline_events):
    col.markdown(f'''
        <div class="timeline-event">
            <strong>{year}</strong><br>{event}
        </div>
    ''', unsafe_allow_html=True)

# ---------------- CAJA DE CURIOSIDADES ----------------
st.markdown('<div class="magic-box">'
            '💫 Curiosidad: J.K. Rowling inventó a Hogwarts antes de crear a Harry. 💫<br>'
            '💫 Curiosidad: Cada casa tiene un animal y colores simbólicos. 💫'
            '</div>', unsafe_allow_html=True)
