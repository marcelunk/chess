import re

from chess.application.errors.application_errors import InvalidInputError


input_pattern_move = re.compile('^(?:O-O|O-O-O|[KQRBN]?(?:[a-h]?x?)[a-h][1-8][+]?){1}$')

def validate_input(input: str) -> bool:
    stripped = input.strip()
    if input_pattern_move.match(stripped) is None:
        raise InvalidInputError(f"Invalid input: {stripped}")