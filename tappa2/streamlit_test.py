import streamlit as st
from cards import Card

if "card" not in st.session_state:
    st.session_state.card = Card(1, "H")

if st.button("Flip Card"):
    st.session_state.card.flip()

st.image(st.session_state.card.image_path, width=150)

