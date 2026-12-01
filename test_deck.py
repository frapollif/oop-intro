from modules.deck import Mazzo

if __name__ == "__main__":
    mazzo = Mazzo()
    print(f"Mazzo generato con {len(mazzo.carte)} carte.")
    for carta in mazzo.carte:
        print(carta)