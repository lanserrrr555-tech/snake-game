from snake_game.board import Board
from snake_game.session import GameSession, GameStatus
from snake_game.snake import Direction, Position, Snake


def test_tick_eats_food_grows_and_increases_score() -> None:
    session = GameSession(
        board=Board(columns=5, rows=3),
        snake=Snake(
            body=[Position(2, 1), Position(1, 1)],
            direction=Direction.RIGHT,
        ),
        food=Position(3, 1),
        food_chooser=lambda cells: cells[0],
    )

    session.tick()

    assert session.score == 1
    assert session.snake.body == [
        Position(3, 1),
        Position(2, 1),
        Position(1, 1),
    ]
    assert session.food not in session.snake.body


def test_tick_ends_game_after_wall_collision() -> None:
    session = GameSession(
        board=Board(columns=3, rows=3),
        snake=Snake(
            body=[Position(2, 1), Position(1, 1)],
            direction=Direction.RIGHT,
        ),
        food=Position(0, 0),
    )

    session.tick()

    assert session.status is GameStatus.GAME_OVER


def test_tick_wins_when_no_free_cell_remains() -> None:
    session = GameSession(
        board=Board(columns=3, rows=1),
        snake=Snake(
            body=[Position(1, 0), Position(0, 0)],
            direction=Direction.RIGHT,
        ),
        food=Position(2, 0),
    )

    session.tick()

    assert session.status is GameStatus.WON
    assert session.food is None

