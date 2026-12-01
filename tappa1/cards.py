from pathlib import Path


class Card:

 
    def __init__(self, rank: int, suit: str,  face_up: bool = True):
        self.suit = suit
        self.rank = rank
        self.face_up = face_up

    def flip(self) -> None:
        self.face_up = not self.face_up



    def __str__(self) -> str:
        return f"{self.rank} of {self.suit}"



