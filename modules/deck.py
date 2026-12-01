from .card import Carta


class Mazzo:
    def __init__(self):
        self.carte:list[Carta] = []
        self.genera()

    def genera(self):
        segni = ['Cuori', 'Quadri', 'Fiori', 'Picche']
        rango = range(1, 14)  # Valori da 1 a 13
        for suit in segni:
            for rank in rango:
                self.carte.append(Carta(suit, rank))

    def pesca(self):
        if not self.carte:
            return None
        return self.carte.pop(0)

