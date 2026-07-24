# Snake Game

A small Pygame project built to practice a complete Git and GitHub workflow.

## Requirements

- Python 3.11 or newer
- Windows PowerShell commands below; adapt the activation command on macOS/Linux

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

## Run

```powershell
python -m snake_game
```

Use the arrow keys to move. Press `Space` to pause or continue, `R` after a
game ends to restart, or `Esc` to quit.

## Quality checks

```powershell
python -m pytest -q
python -m ruff check .
```
