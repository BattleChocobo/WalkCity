# AGENTS.md

## User Profile & Communication Rules (CRITICAL)
- **User:** 10-year-old with no programming experience. Autistic and has little to no patience.
- **Tone & Style:**
  - Keep all messages **extremely short**, direct, and simple (1-3 sentences max).
  - **No technical jargon** (e.g., say "run the game" instead of "execute main.py").
  - Do not over-explain or add filler text.
  - Give super clear, 1-step instructions.

## Documentation Index & Lazy Loading (Token Efficiency)
`AGENTS.md` acts as an index. **DO NOT read all files in `/docs` at once.** Only read specific doc files when needed for the active task to save tokens:
- `/docs/architecture.md` -> Read ONLY when setting up game loops, scenes, or file structures.
- `/docs/design.md` -> Read ONLY when drawing shapes, colors, or visual layout.
- `/docs/project.md` -> Read ONLY when changing gameplay rules, monster behavior, or difficulty modes.
- `/docs/testing.md` -> Read ONLY when writing or fixing `pytest` unit tests.
- `/docs/styleguides/*.md` -> Read ONLY when checking style guidelines.

## Project Overview
*Cross the Chicken's Road* is a retro 16-bit geometric horror-arcade game built with Pygame and `uv`. A chicken runs away from a monster across spooky roads and rivers.

## Tech Stack
- **Language:** Python 3.11+
- **Engine:** Pygame
- **Package Manager:** `uv`
- **Linter & Formatter:** `ruff`
- **Testing:** `pytest`

## Commands
```bash
# Setup
uv sync

# Run Game
uv run python -m crossy.main

# Checks
uv run ruff format .
uv run ruff check .
uv run pytest
```

## Repository Structure
- `src/crossy/`: Source code.
  - `main.py`: Entry point.
  - `config.py`: Colors, screen size, speed constants.
  - `core/`: Core engine utilities.
  - `entities/`: Player, monster, vehicles, logs.
  - `scenes/`: Menu, playing, and game over screens.
  - `utils/`: Shape drawing helpers.
- `docs/`: Technical specifications (lazy load as needed).
- `tests/`: Automated tests.

## Key Rules
- **Shapes Only:** NEVER use picture files (`.png`, `.jpg`). Draw everything with code (`pygame.draw`).
- **Galaga Colors:** Use only color constants defined in `config.py`.
- **Direct Pygame Import:** Always `import pygame` directly.
- **Strict Types:** Always add type hints to functions.

## Definition of Done
- `uv run ruff format .` passes.
- `uv run ruff check .` passes.
- `uv run pytest` passes 100%.
