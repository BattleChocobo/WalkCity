# Python & `uv` Style Guide

This document defines code style, type hinting rules, formatting standards, and package management guidelines using `uv` and `ruff`.

---

## 1. Package & Environment Management with `uv`

Use [`uv`](https://github.com/astral-sh/uv) as the single tool for dependency management, virtual environments, and script execution.

### Essential Commands
- **Install dependencies:** `uv sync`
- **Add package:** `uv add pygame`
- **Add dev dependency:** `uv add --dev pytest ruff`
- **Run commands:** `uv run python -m crossy.main`
- **Run tests:** `uv run pytest`

---

## 2. Code Formatting & Linting (`ruff`)

We use `ruff` for ultra-fast linting and code formatting. Add configuration to `pyproject.toml`:

```toml
[tool.ruff]
target-version = "py311"
line-length = 88

[tool.ruff.lint]
select = [
    "E",   # pycodestyle errors
    "W",   # pycodestyle warnings
    "F",   # Pyflakes
    "I",   # isort (import order)
    "UP",  # pyupgrade rules
    "B",   # flake8-bugbear
]

[tool.ruff.format]
quote-style = "double"
indent-style = "space"
```

To run formatting and linting:
```bash
uv run ruff format .
uv run ruff check . --fix
```

---

## 3. Strict Type Hinting

All function definitions, methods, and module attributes must include explicit type annotations.

### Rules
1. Never leave return types implicit (`-> None` must be specified).
2. Use standard collection generics available in Python 3.9+ (`list[int]`, `dict[str, Any]`, `tuple[float, float]`).
3. Prefer `Sequence` or `Iterable` for read-only function parameters.

```python
from collections.abc import Sequence
import pygame


def Calculate_total_score(scores: Sequence[int]) -> int:  # ❌ Bad naming + signature
    return sum(scores)


def calculate_total_score(scores: Sequence[int]) -> int:  # ✅ PEP 8 naming & typed
    return sum(scores)
```

---

## 4. PEP 8 Conventions & Code Hygiene

- **Naming Conventions:**
  - Modules & Packages: `lowercase` or `snake_case`.
  - Classes: `PascalCase`.
  - Functions & Variables: `snake_case`.
  - Constants: `UPPER_SNAKE_CASE`.
- **Docstrings:** Use Google-style docstrings for public classes and module-level functions where complexity warrants explanation.
- **Explicit Imports:** Avoid wildcard imports (`from module import *`).
