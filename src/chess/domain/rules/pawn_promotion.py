from chess.domain.game_state import GameState
from chess.domain.pieces.pawn import Pawn
from chess.domain.square import Square


def is_pawn_promotion(game_state: GameState, square: Square) -> bool:
    piece = game_state.get_piece(square)
    if not isinstance(piece, Pawn):
        return False

    if square.rank == 7 and piece.is_light:
        return True

    if square.rank == 0 and piece.is_dark:
        return True

    return False