"""Pygame application and rendering."""

from __future__ import annotations

import pygame

from snake_game import settings
from snake_game.board import Board
from snake_game.session import GameSession, GameStatus
from snake_game.snake import Direction, Position, Snake

DIRECTION_KEYS = {
    pygame.K_UP: Direction.UP,
    pygame.K_DOWN: Direction.DOWN,
    pygame.K_LEFT: Direction.LEFT,
    pygame.K_RIGHT: Direction.RIGHT,
}


def create_session() -> GameSession:
    board = Board(columns=settings.COLUMNS, rows=settings.ROWS)
    center = Position(settings.COLUMNS // 2, settings.ROWS // 2)
    snake = Snake(
        body=[
            center,
            Position(center.x - 1, center.y),
            Position(center.x - 2, center.y),
        ],
        direction=Direction.RIGHT,
    )
    food = board.place_food(set(snake.body))
    return GameSession(board=board, snake=snake, food=food)


def draw_cell(
    surface: pygame.Surface, position: Position, color: tuple[int, int, int]
) -> None:
    margin = 2
    rect = pygame.Rect(
        position.x * settings.CELL_SIZE + margin,
        position.y * settings.CELL_SIZE + margin,
        settings.CELL_SIZE - margin * 2,
        settings.CELL_SIZE - margin * 2,
    )
    pygame.draw.rect(surface, color, rect, border_radius=4)


def draw_grid(surface: pygame.Surface) -> None:
    for x in range(0, settings.WINDOW_WIDTH, settings.CELL_SIZE):
        pygame.draw.line(surface, settings.GRID, (x, 0), (x, settings.WINDOW_HEIGHT))
    for y in range(0, settings.WINDOW_HEIGHT, settings.CELL_SIZE):
        pygame.draw.line(surface, settings.GRID, (0, y), (settings.WINDOW_WIDTH, y))


def draw_centered_text(
    surface: pygame.Surface,
    font: pygame.font.Font,
    text: str,
    y: int,
) -> None:
    rendered = font.render(text, True, settings.TEXT)
    rect = rendered.get_rect(center=(settings.WINDOW_WIDTH // 2, y))
    surface.blit(rendered, rect)


def render(
    surface: pygame.Surface,
    session: GameSession,
    score_font: pygame.font.Font,
    title_font: pygame.font.Font,
) -> None:
    surface.fill(settings.BACKGROUND)
    draw_grid(surface)

    if session.food is not None:
        draw_cell(surface, session.food, settings.FOOD)
    for segment in session.snake.body[1:]:
        draw_cell(surface, segment, settings.SNAKE_BODY)
    draw_cell(surface, session.snake.head, settings.SNAKE_HEAD)

    score = score_font.render(f"Score: {session.score}", True, settings.TEXT)
    surface.blit(score, (12, 10))

    if session.status is GameStatus.PAUSED:
        overlay = pygame.Surface(
            (settings.WINDOW_WIDTH, settings.WINDOW_HEIGHT), pygame.SRCALPHA
        )
        overlay.fill(settings.OVERLAY)
        surface.blit(overlay, (0, 0))
        draw_centered_text(surface, title_font, "Paused", 220)
        draw_centered_text(surface, score_font, "Press Space to continue", 265)
    elif session.status is not GameStatus.RUNNING:
        overlay = pygame.Surface(
            (settings.WINDOW_WIDTH, settings.WINDOW_HEIGHT), pygame.SRCALPHA
        )
        overlay.fill(settings.OVERLAY)
        surface.blit(overlay, (0, 0))
        message = "You Win!" if session.status is GameStatus.WON else "Game Over"
        draw_centered_text(surface, title_font, message, 205)
        draw_centered_text(surface, score_font, f"Final score: {session.score}", 250)
        draw_centered_text(surface, score_font, "Press R to restart", 285)


def main() -> None:
    pygame.init()
    surface = pygame.display.set_mode(
        (settings.WINDOW_WIDTH, settings.WINDOW_HEIGHT)
    )
    pygame.display.set_caption("Snake")
    clock = pygame.time.Clock()
    score_font = pygame.font.Font(None, 28)
    title_font = pygame.font.Font(None, 52)
    session = create_session()
    move_interval = 1000 / settings.MOVES_PER_SECOND
    elapsed = 0.0
    running = True

    while running:
        elapsed += clock.tick(settings.FRAMES_PER_SECOND)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    session.toggle_pause()
                    elapsed = 0.0
                elif event.key == pygame.K_r and session.status is not GameStatus.RUNNING:
                    session = create_session()
                    elapsed = 0.0
                elif event.key in DIRECTION_KEYS:
                    session.snake.request_direction(DIRECTION_KEYS[event.key])

        while elapsed >= move_interval and session.status is GameStatus.RUNNING:
            session.tick()
            elapsed -= move_interval

        render(surface, session, score_font, title_font)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
