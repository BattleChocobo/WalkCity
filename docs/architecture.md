# Pygame Project Architecture Guide

This document outlines the standard architecture for modern Pygame projects, designed for maintainability, scalability, and clean separation of concerns.

---

## 1. Directory Structure

A production-ready Pygame repository should decouple assets, core engine logic, game states, and testing.

```text
.
├── assets/                  # Raw and processed static resources
│   ├── images/
│   ├── audio/
│   └── fonts/
├── docs/                    # Architecture, styleguides, and testing documentation
├── src/                     # Application source code
│   └── crossy/              # Package root
│       ├── __init__.py
│       ├── main.py          # Entry point (initialization & main execution)
│       ├── config.py        # Constants, window dimensions, FPS, colors
│       ├── core/            # Low-level engine utilities (inputs, asset manager)
│       ├── entities/        # Game entities inheriting from pygame.sprite.Sprite
│       ├── scenes/          # Scene state implementations
│       └── utils/           # Math helpers, collision detectors, logging
├── tests/                   # Pytest suite
│   ├── conftest.py
│   ├── unit/
│   └── integration/
├── pyproject.toml           # Project dependencies & tool configs (uv)
└── README.md
```

---

## 2. Core Architectural Patterns

### Model-View-Controller (MVC) Separation
- **Model:** Internal state, positions, velocity, score, and game mechanics. Keep free of graphics rendering logic.
- **View:** Responsible for drawing entities onto `pygame.Surface` instances and updating the display.
- **Controller:** Translates hardware input events (`pygame.event.Event`) into game actions or state changes.

### Finite State Machine (FSM) Scene Manager
Instead of handling menus, options, and gameplay via nested flags inside a single loop, use a **Scene Manager**.

```
                   ┌─────────────┐
                   │  MainMenu   │
                   └──────┬──────┘
                          │ Start Game
                          ▼
                   ┌─────────────┐
        Pause      │  PlayScene  │     Game Over
      ┌────────────┤             ├────────────┐
      │            └─────────────┘            │
      ▼                                       ▼
┌──────────┐                            ┌──────────┐
│  Pause   │                            │ GameOver │
└──────────┘                            └──────────┘
```

#### Abstract Base Scene Interface
```python
from abc import ABC, abstractmethod
import pygame


class BaseScene(ABC):
    def __init__(self, scene_manager: "SceneManager") -> None:
        self.manager = scene_manager

    @abstractmethod
    def handle_events(self, events: list[pygame.event.Event]) -> None:
        """Process keyboard, mouse, and custom events."""
        pass

    @abstractmethod
    def update(self, dt: float) -> None:
        """Update scene physics and object state."""
        pass

    @abstractmethod
    def render(self, surface: pygame.Surface) -> None:
        """Render scene elements onto the main display surface."""
        pass
```

---

## 3. The Modern Game Loop

The main game loop operates on three deterministic steps per tick:

```python
import sys
import pygame
from crossy.config import FPS, SCREEN_SIZE


def run_game() -> None:
    pygame.init()
    screen = pygame.display.set_mode(SCREEN_SIZE)
    clock = pygame.time.Clock()
    scene_manager = SceneManager()

    running = True
    while running:
        # Delta time in seconds
        dt = clock.tick(FPS) / 1000.0

        # 1. Input / Event Handling
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                running = False

        scene_manager.current_scene.handle_events(events)

        # 2. State & Physics Update
        scene_manager.current_scene.update(dt)

        # 3. Render
        scene_manager.current_scene.render(screen)
        pygame.display.flip()

    pygame.quit()
    sys.exit()
```

---

## 4. Entity Management with `pygame.sprite.Group`

Entity instances should inherit from `pygame.sprite.Sprite` to leverage batch updating, layer ordering (`LayeredUpdates`), and fast collision checks (`pygame.sprite.spritecollide`).

```python
import pygame


class Player(pygame.sprite.Sprite):
    def __init__(self, x: float, y: float) -> None:
        super().__init__()
        self.image = pygame.Surface((32, 32))
        self.image.fill((0, 255, 0))
        self.rect = self.image.get_rect(center=(x, y))
        self.pos = pygame.math.Vector2(x, y)
        self.velocity = pygame.math.Vector2(0, 0)

    def update(self, dt: float) -> None:
        self.pos += self.velocity * dt
        self.rect.center = (round(self.pos.x), round(self.pos.y))
```
