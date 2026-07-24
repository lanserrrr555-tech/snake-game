# Snake Game Design

## Goal

Build a beginner-friendly Snake game as a structured Python package while keeping the repository suitable for learning a complete Git and GitHub workflow.

## Gameplay

- Use a 640 x 480 window and a 20-pixel grid.
- Control the snake with the arrow keys; direct reversal is rejected.
- Eating food grows the snake and adds one point.
- Hitting a wall or the snake ends the game.
- Press R to restart and Escape to quit.
- Filling every board cell wins the game.

## Architecture

- `snake.py` owns snake movement, growth, and self-collision.
- `board.py` owns boundaries and food placement.
- `game.py` owns the Pygame loop, rendering, input, and game states.
- `settings.py` contains display and timing constants.
- Pure game rules are tested without opening a window.

## Tooling

Use Python 3.11+, Pygame Community Edition, pytest, Ruff, a `src/` package layout, and `pyproject.toml`.
