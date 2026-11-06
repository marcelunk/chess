from chess.domain.color import Color
from chess.domain.errors.domain_errors import InvalidMoveError
from chess.domain.game_state import GameStateFactory
from chess.domain.moves.move_validator import validate_move
from chess.domain.pieces.pawn import Pawn
from chess.domain.rules.checkmate_detector import is_checkmate
from chess.domain.rules.pawn_promotion import is_pawn_promotion
from chess.domain.rules.stalemate_detector import is_stalemate
from chess.domain.square import Square

class Game:

    def __init__(self):
        self.history = list()
        self.current_game_state = GameStateFactory.create_initial_game_state()

    def print_game_state(self):
        print(str(self.current_game_state))

    def make_move(self, source_square: Square, target_square: Square):
        valid = validate_move(source_square, target_square, self.current_game_state, self.turn)
        if not valid:
            raise InvalidMoveError('Invalid move in current game state', move=str(source_square) + str(target_square))

        # make move
        self.history.append(self.current_game_state)
        self.current_game_state = self.current_game_state.make_move(source_square, target_square)
        
        if is_checkmate(self.current_game_state, self.turn) or is_stalemate(self.current_game_state, self.turn):
            self.end_game()

        if is_pawn_promotion(self.current_game_state, target_square):
            # request command from client, use command pattern?
            pass 

    def undo_last_move(self):
        self.current_game_state = self.history.pop()

    def end_game(self):
        # TODO
        # Stop game loop
        # print and log game finished
        pass

    @property
    def turn(self) -> Color:
        return Color.WHITE if len(self.history) % 2 == 0 else Color.BLACK