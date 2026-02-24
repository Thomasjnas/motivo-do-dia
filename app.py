import streamlit as st
import random

FRASES = [
    "Sinto sua falta. Queria te dar um abraço agora 💞",
    "Te amo daqui até onde você estiver 💖",
    "Meu dia fica melhor só de pensar em você ☁️💕",
    "Quando a saudade aperta, lembro do seu sorriso 😌",
    "Você é meu lugar favorito, mesmo de longe 🌎❤️",
    "Tô contando os dias pra te ver de novo ⏳💘",
    "Se eu pudesse, te levava comigo pra todo lugar 🥰",
    "Você mora longe, mas mora no meu coração 💓",
    "Te amo mais que tudo nesse mundo 💗",
    "A distância só prova o quanto a gente é forte 💞",
    "Te amo muito, minha lindona.",
    "Quero te dar um beijão ^^",
    "Nem preciso te ver pra saber que vc tá linda ^^"
]

st.set_page_config(page_title="Motivo do Dia 💖", page_icon="💖", layout="centered")

st.markdown("""
<style>
.block-container {max-width: 540px;}
.big-card {
  background: #fff0f6;
  border: 2px solid #ff99c2;
  border-radius: 18px;
  padding: 18px;
  text-align: center;
  font-size: 22px;
  color: #660033;
}
</style>
""", unsafe_allow_html=True)

st.title("💖 Motivo do Dia 💖")
st.write("❤  💕  💗  💞  💓  💖")

if "frase" not in st.session_state:
    st.session_state.frase = random.choice(FRASES)

st.markdown(f"<div class='big-card'>{st.session_state.frase}</div>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    if st.button("Gerar frase 💌", use_container_width=True):
        st.session_state.frase = random.choice(FRASES)

with col2:
    st.caption("📋 Para copiar no celular: segure e copie abaixo")
    st.code(st.session_state.frase, language=None)

st.divider()

st.subheader("🎵 Música")
st.caption("Se você colocar um arquivo 'musica.wav' nesta pasta, aparece um player aqui.")

try:
    with open("musica.wav", "rb") as f:
        st.audio(f.read(), format="audio/wav", loop=True)
except FileNotFoundError:
    st.info("Ainda não achei 'musica.wav'. Se quiser música, coloque um arquivo com esse nome na pasta.")