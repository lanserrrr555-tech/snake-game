from snake_game.board import Board
from snake_game.snake import Position


def test_contains_accepts_only_positions_inside_grid() -> None:
    board = Board(columns=3, rows=2)

    assert board.contains(Position(0, 0))
    assert board.contains(Position(2, 1))
    assert not board.contains(Position(-1, 0))
    assert not board.contains(Position(3, 1))


def test_place_food_uses_only_free_cells() -> None:
    board = Board(columns=2, rows=2)
    occupied = {Position(0, 0), Position(1, 0), Position(0, 1)}

    food = board.place_food(occupied, chooser=lambda cells: cells[0])

    assert food == Position(1, 1)


def test_place_food_returns_none_when_board_is_full() -> None:
    board = Board(columns=1, rows=1)

    assert board.place_food({Position(0, 0)}) is None

