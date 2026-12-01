from pathlib import Path


class Carta:
    def __init__(self, seme, rango):  # Costruttore
        self.seme = seme              # Attributo
        self.rango = rango          # Attributo
        

    # def descrivi(self):               # Metodo
    #     return f"{self.valore} di {self.seme}"


    # def __repr__(self):  # Metodo speciale per la rappresentazione della carta
    #     return f"Carta({self.seme}, {self.rango})"