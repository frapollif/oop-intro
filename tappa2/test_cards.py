from cards import Card, Deck

if __name__ == "__main__":

 
    card = Card(1,"H")

    # Print the card's details
    print(f"Card: {card}")
    print(f"Code: {card.code}")
    print(f"Image Path: {card.image_path}")

    deck= Deck()

    print(f"Drawn Card: {deck.draw()}")

    deck.shuffle()
    print(f"Drawn Card: {deck.draw()}")
    print(f"Drawn Card: {deck.draw()}")
