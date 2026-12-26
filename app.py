import streamlit as st
from pypdf import PdfReader

st.set_page_config(page_title="T-800 NEON BATTLE", layout="wide")

st.markdown("""
<style>
.stApp {
    background: url("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQRkygGBjUF5VUKUgSQ221vA3wh0RSmK-ZsX7ks0KTXDOml9D6MblvZVFQ&s=10");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}
h1 {
    color: #00ffff !important;
    text-shadow: 0 0 15px #00ffff, 0 0 30px #ff00ff;
    font-family: monospace;
    text-align: center;
}
p, label, span {
    color: white !important;
    font-family: monospace;
}
.stButton>button, .stLinkButton>a {
    background: linear-gradient(90deg, #00ffff, #ff00ff) !important;
    color: black !important;
    font-weight: bold !important;
    font-size: 18px !important;
    border: none !important;
    box-shadow: 0 0 20px #00ffff;
    width: 100%;
    text-align: center;
}
div[data-testid="stFileUploader"] {
    background: rgba(0,0,0,0.8);
    border: 2px solid #00ffff;
    padding: 20px;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

st.title("T-800 NEON // MODO BATALLA RAP")
st.markdown("### MODO COMBATE ACTIVADO // BEAT EN CURSO")

archivo = st.file_uploader("SUBE TU PDF DE LETRAS / MUNICIÓN", type=["pdf"])

if archivo:
    reader = PdfReader(archivo)
    texto = ""
    for pagina in reader.pages:
        texto += pagina.extract_text() or ""
    
    st.success(f"ARSENAL CARGADO: {len(reader.pages)} páginas detectadas")
    st.text_area("TEXTO EXTRAÍDO", texto, height=300)

st.link_button("DESBLOQUEAR ARSENAL - $20US", "https://www.paypal.com/invoice/p/#3CZ6B8ZU9Y2E6P5B")