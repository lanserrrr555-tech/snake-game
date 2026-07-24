"""Pure grid-based snake rules."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


@dataclass(frozen=True, slots=True)
class Position:
    """A cell on the game grid."""

    x: int
    y: int

    def moved(self, direction: Direction) -> Position:
        dx, dy = direction.value
        return Position(self.x + dx, self.y + dy)


class Direction(Enum):
    """Cardinal movement directions represented as grid offsets."""

    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)

    def is_opposite(self, other: Direction) -> bool:
        dx, dy = self.value
        other_dx, other_dy = other.value
        return dx + other_dx == 0 and dy + other_dy == 0


class Snake:
    """The ordered body and pending movement of a snake."""

    def __init__(self, body: list[Position], direction: Direction) -> None:
        if not body:
            raise ValueError("A snake must contain at least one cell")
        self.body = list(body)
        self.direction = direction
        self._next_direction = direction
        self._growth_pending = 0

    @property
    def head(self) -> Position:
        return self.body[0]

    @property
    def next_head(self) -> Position:
        return self.head.moved(self._next_direction)

    def request_direction(self, direction: Direction) -> None:
        if not direction.is_opposite(self.direction):
            self._next_direction = direction

    def grow(self) -> None:
        self._growth_pending += 1

    def step(self) -> None:
        self.direction = self._next_direction
        self.body.insert(0, self.next_head)
        if self._growth_pending:
            self._growth_pending -= 1
        else:
            self.body.pop()

    def hit_self(self) -> bool:
        return self.head in self.body[1:]
