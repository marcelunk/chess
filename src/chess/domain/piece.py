from abc import ABC
from chess.domain.color import Color
from chess.domain.pieces.bishop import Bishop
from chess.domain.pieces.king import King
from chess.domain.pieces.knight import Knight
from chess.domain.pieces.pawn import Pawn
from chess.domain.pieces.queen import Queen
from chess.domain.pieces.rook import Rook

class Piece(ABC):

    def __init__(self, color: Color):
        self.color = color
        self.in_start_position = True
        self.movement_patterns = list()

    @property
    def is_dark(self) -> bool:
        return self.color is Color.BLACK

    @property
    def is_light(self) -> bool:
        return not self.is_dark


IMPLEMENTATIONS = {
    "Rook": Rook,
    "Knight": Knight,
    "Bishop": Bishop,
    "Queen": Queen,
    "King": King,
    "Pawn": Pawn,
}

class PieceFactory:

    @staticmethod
    def create_piece(cls_name: str, color: Color) -> Piece:
        cls_piece = IMPLEMENTATIONS[cls_name]
        return cls_piece(color)