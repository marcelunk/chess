from chess.domain.color import Color
from chess.domain.game_state import GameStateFactory
from chess.domain.pieces.pawn import Pawn
from chess.domain.pieces.rook import Rook
from chess.domain.rules.pawn_promotion import is_pawn_promotion
from chess.domain.square import Square


def test_is_pawn_but_not_in_promotion():
    game_state = GameStateFactory.create_empty_game_state()
    square = Square.from_string('e5')
    game_state.place_piece(Pawn(Color.WHITE), square, False)
    assert not is_pawn_promotion(game_state, square)

def test_white_pawn_in_promotion():
    game_state = GameStateFactory.create_empty_game_state()
    square = Square.from_string('e8')
    game_state.place_piece(Pawn(Color.WHITE), square, False)
    assert is_pawn_promotion(game_state, square)

def test_black_pawn_in_promotion():
    game_state = GameStateFactory.create_empty_game_state()
    square = Square.from_string('e1')
    game_state.place_piece(Pawn(Color.BLACK), square, False)
    assert is_pawn_promotion(game_state, square)

def test_not_last_rank_and_not_pawn():
    game_state = GameStateFactory.create_empty_game_state()
    square = Square.from_string('e5')
    game_state.place_piece(Rook(Color.BLACK), square, False)
    assert not is_pawn_promotion(game_state, square)

def test_last_rank_and_not_pawn():
    game_state = GameStateFactory.create_empty_game_state()
    square = Square.from_string('e1')
    game_state.place_piece(Rook(Color.BLACK), square, False)
    assert not is_pawn_promotion(game_state, square)