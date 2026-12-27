from chess.application.errors.application_errors import GameRequiredError
from chess.domain.color import Color
from chess.domain.game import Game
from chess.domain.piece_factory import PieceFactory
from chess.domain.square import Square
from chess.application.input.input_validator import validate_input

class GameService:

    def __init__(self) -> None:
        self._game: Game | None = None

    def new_game(self) -> None:
        self._game = Game()

    def print_game_state(self) -> None:
        self._game.print_game_state()

    def make_move(self, input: str) -> None:
        game = self._require_game()
        validate_input(input)
        source = input[0:2]
        target = input[2:4]
        game.make_move(Square.from_string(source), Square.from_string(target))

    def promote_pawn(self, input_square: str, input_promotion: str) -> None:
        PieceFactory.create_piece()
        pass

    def undo(self) -> None:
        # TODO
        pass

    def redo(self) -> None:
        # TODO
        pass

    def turn(self) -> Color:
        game = self._require_game()
        return game.turn

    def _require_game(self) -> Game:
        if self._game is None:
            raise GameRequiredError('No active game')

        return self._game