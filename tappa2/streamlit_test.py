import streamlit as st
from cards import Card

# Ask the user for card rank and suit
card_rank = int(
    st.number_input("Enter card rank (1-13):", min_value=1, max_value=13, step=1)
)
card_suit = st.selectbox("Select card suit:", options=list(Card.SUIT_NAMES.keys()))



if "card" not in st.session_state: # Card not yet created
    st.session_state.card = Card(card_rank, card_suit, face_up=False)
elif ( # Check if the card rank or suit has changed
    st.session_state.card.rank != card_rank
    or st.session_state.card.suit != card_suit
):
    st.session_state.card = Card(card_rank, card_suit, face_up=st.session_state.card.face_up)

# Retrieve the card from session state
card = st.session_state.card


# Display the card's image and details if the button is clicked
if st.button("Flip Card"):
    card.flip()


# Display the card's image and details
st.image(card.image_path, width=150)

if card.face_up:
    st.caption(str(card))
