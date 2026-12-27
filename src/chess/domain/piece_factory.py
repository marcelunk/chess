from chess.domain.color import Color
from chess.domain.piece import Piece
from chess.domain.pieces.bishop import Bishop
from chess.domain.pieces.king import King
from chess.domain.pieces.knight import Knight
from chess.domain.pieces.pawn import Pawn
from chess.domain.pieces.queen import Queen
from chess.domain.pieces.rook import Rook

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
