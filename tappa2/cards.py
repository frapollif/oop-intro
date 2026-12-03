from pathlib import Path


class Card:
    SUIT_NAMES = {"H": "Hearts", "D": "Diamonds", "C": "Clubs", "S": "Spades"}
    FACE_CODES = {11: "J", 12: "Q", 13: "K", 1: "A"}

    # Resolves the "images" folder relative to this Python file
    IMAGE_DIR: Path = Path(__file__).resolve().parents[1] / "images"
    BACK_IMAGE: Path = IMAGE_DIR / "back.png"

    def __init__(self, rank: int, suit: str, face_up: bool = True):
        self.suit = suit
        self.rank = rank
        self.face_up = face_up

    def flip(self) -> None:
        self.face_up = not self.face_up

    @property
    def code(self) -> str:
        if self.rank in self.FACE_CODES:
            rank_code = self.FACE_CODES[self.rank]
        else:
            rank_code = str(self.rank)
        return f"{rank_code}{self.suit}"

    @property
    def image_path(self) -> Path:
        if not self.face_up:
            return self.BACK_IMAGE
        return self.IMAGE_DIR / f"{self.code}.png"

    def __str__(self) -> str:
        rank_name = self.FACE_CODES.get(self.rank, str(self.rank))
        suit_name = self.SUIT_NAMES[self.suit]
        return f"{rank_name} of {suit_name}"


class Deck:
    def __init__(self):
        self.cards = [
            Card(rank, suit) for suit in Card.SUIT_NAMES for rank in range(1, 14)
        ]

    def shuffle(self):
        import random

        random.shuffle(self.cards)

    def draw(self) -> Card | None:
        return self.cards.pop() if self.cards else None
