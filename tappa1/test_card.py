from cards import Card

if __name__ == "__main__":
    card = Card(rank=10, suit="H")
    print(card)  # Output: 10 of Hearts
    card.flip()
    print(card.face_up)  # Output: False