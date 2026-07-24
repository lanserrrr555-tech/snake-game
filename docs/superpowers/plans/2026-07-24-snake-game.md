# Snake Game Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a tested, playable Snake game as an installable Python package.

**Architecture:** Keep grid rules independent of Pygame. `Snake` models movement and growth, `Board` validates positions and places food, and `Game` translates keyboard input into state updates and rendering.

**Tech Stack:** Python 3.11+, Pygame Community Edition, pytest, Ruff

---

### Task 1: Project tooling

**Files:** `pyproject.toml`, `.gitignore`, `README.md`, `src/snake_game/__init__.py`, `src/snake_game/settings.py`

- [ ] Define package metadata, runtime and development dependencies, pytest options, and Ruff rules.
- [ ] Ignore virtual environments, Python caches, test caches, build output, editor files, and visual-companion state.
- [ ] Document setup, tests, controls, and launch commands.

### Task 2: Snake rules

**Files:** `tests/test_snake.py`, `src/snake_game/snake.py`

- [ ] Write failing tests for movement, rejected reversal, growth, and self-collision.
- [ ] Run `python -m pytest tests/test_snake.py -q` and confirm failure because `snake_game.snake` is missing.
- [ ] Implement immutable grid positions plus the minimal `Snake` API required by the tests.
- [ ] Re-run the focused tests and confirm they pass.

### Task 3: Board rules

**Files:** `tests/test_board.py`, `src/snake_game/board.py`

- [ ] Write failing tests for bounds, deterministic free-cell food placement, and a full board.
- [ ] Run `python -m pytest tests/test_board.py -q` and confirm failure because `snake_game.board` is missing.
- [ ] Implement `Board.contains()` and `Board.place_food()` with injected randomness.
- [ ] Re-run the focused tests and confirm they pass.

### Task 4: Pygame application

**Files:** `src/snake_game/game.py`, `src/snake_game/__main__.py`

- [ ] Implement RUNNING, GAME_OVER, and WON states around the tested rule objects.
- [ ] Handle arrow keys, R, Escape, and window close events.
- [ ] Render the grid, food, snake, score, and end-state message.
- [ ] Add `python -m snake_game` as the package entry point.

### Task 5: Verification

**Files:** all project files

- [ ] Run `python -m pytest -q` and require zero failures.
- [ ] Run `python -m ruff check .` and require zero errors.
- [ ] Run a headless Pygame startup smoke check using the SDL dummy video driver.
- [ ] Review the resulting file tree before beginning Git initialization.
