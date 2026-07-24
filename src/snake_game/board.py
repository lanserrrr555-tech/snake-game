"""Board boundaries and food placement."""

from __future__ import annotations

import random
from collections.abc import Callable, Collection, Sequence

from snake_game.snake import Position

CellChooser = Callable[[Sequence[Position]], Position]


class Board:
    """A rectangular grid that can locate unoccupied cells."""

    def __init__(self, columns: int, rows: int) -> None:
        if columns <= 0 or rows <= 0:
            raise ValueError("Board dimensions must be positive")
        self.columns = columns
        self.rows = rows

    def contains(self, position: Position) -> bool:
        return (
            0 <= position.x < self.columns and 0 <= position.y < self.rows
        )

    def place_food(
        self,
        occupied: Collection[Position],
        chooser: CellChooser = random.choice,
    ) -> Position | None:
        free_cells = [
            Position(x, y)
            for y in range(self.rows)
            for x in range(self.columns)
            if Position(x, y) not in occupied
        ]
        return chooser(free_cells) if free_cells else None

