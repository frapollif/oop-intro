from pathlib import Path


class Carta:

    SEMI = {"Cuori" :"H", "Quadri" :"D", "Fiori" :"C", "Picche" :"S"}

    def __init__(self, seme, valore):  # Costruttore
        self.seme = seme              # Attributo
        self.valore = valore          # Attributo
        

    # def descrivi(self):               # Metodo
    #     return f"{self.valore} di {self.seme}"


    # def __repr__(self):  # Metodo speciale per la rappresentazione della carta
    #     return f"Carta({self.seme}, {self.valore})"

    # def nome_file_immagine(self):

    #     valore_str = ""
    #     if self.valore == 1:
    #         valore_str = "A"
    #     elif self.valore == 11:
    #         valore_str = "J"
    #     elif self.valore == 12:
    #         valore_str = "Q"
    #     elif self.valore == 13:
    #         valore_str = "K"
    #     else:
    #         valore_str = str(self.valore)
    #     return f"{valore_str}{self.SEMI[self.seme]}.png"



