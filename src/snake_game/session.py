"""Game state transitions independent of Pygame."""

from __future__ import annotations

import random
from enum import Enum, auto

from snake_game.board import Board, CellChooser
from snake_game.snake import Position, Snake


class GameStatus(Enum):
    RUNNING = auto()
    PAUSED = auto()
    GAME_OVER = auto()
    WON = auto()


class GameSession:
    """Coordinates the board and snake for one round."""

    def __init__(
        self,
        board: Board,
        snake: Snake,
        food: Position | None,
        food_chooser: CellChooser = random.choice,
    ) -> None:
        self.board = board
        self.snake = snake
        self.food = food
        self.food_chooser = food_chooser
        self.score = 0
        self.status = GameStatus.RUNNING

    def toggle_pause(self) -> None:
        if self.status is GameStatus.RUNNING:
            self.status = GameStatus.PAUSED
        elif self.status is GameStatus.PAUSED:
            self.status = GameStatus.RUNNING

    def tick(self) -> None:
        if self.status is not GameStatus.RUNNING:
            return

        will_eat = self.snake.next_head == self.food
        if will_eat:
            self.snake.grow()

        self.snake.step()
        if not self.board.contains(self.snake.head) or self.snake.hit_self():
            self.status = GameStatus.GAME_OVER
            return

        if will_eat:
            self.score += 1
            self.food = self.board.place_food(
                set(self.snake.body), chooser=self.food_chooser
            )
            if self.food is None:
                self.status = GameStatus.WON
