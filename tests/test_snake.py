from snake_game.snake import Direction, Position, Snake


def test_step_moves_head_and_drops_tail() -> None:
    snake = Snake(
        body=[Position(3, 2), Position(2, 2), Position(1, 2)],
        direction=Direction.RIGHT,
    )

    snake.step()

    assert snake.body == [Position(4, 2), Position(3, 2), Position(2, 2)]


def test_request_direction_rejects_direct_reversal() -> None:
    snake = Snake(
        body=[Position(3, 2), Position(2, 2), Position(1, 2)],
        direction=Direction.RIGHT,
    )

    snake.request_direction(Direction.LEFT)
    snake.step()

    assert snake.head == Position(4, 2)


def test_growth_keeps_tail_for_one_step() -> None:
    snake = Snake(
        body=[Position(3, 2), Position(2, 2), Position(1, 2)],
        direction=Direction.RIGHT,
    )

    snake.grow()
    snake.step()

    assert snake.body == [
        Position(4, 2),
        Position(3, 2),
        Position(2, 2),
        Position(1, 2),
    ]


def test_hit_self_detects_head_on_body() -> None:
    snake = Snake(
        body=[Position(2, 2), Position(2, 3), Position(2, 2)],
        direction=Direction.UP,
    )

    assert snake.hit_self()

