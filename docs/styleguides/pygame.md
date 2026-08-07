# Pygame Specific Style Guide & Best Practices

This document outlines Pygame-specific coding standards, optimization techniques, and patterns.

---

## 1. Imports and Namespace Management

### ❌ Anti-pattern: Wildcard Imports
Never import constants directly into the global namespace.
```python
from pygame.locals import *  # DO NOT DO THIS
```
*Why:* Pollutes module namespace, obscures origin of constants like `QUIT` or `K_SPACE`, and risks naming collisions.

### ✅ Correct Pattern
Import `pygame` explicitly.
```python
import pygame

if event.type == pygame.QUIT:
    ...
elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
    ...
```

---

## 2. Image Optimization (`convert` / `convert_alpha`)

Always call `.convert()` or `.convert_alpha()` immediately after loading surfaces from disk.

```python
# ❌ Unoptimized surface conversion during render
image = pygame.image.load("assets/images/player.png")

# ✅ Optimized surface initialization
image = pygame.image.load("assets/images/player.png").convert_alpha()
background = pygame.image.load("assets/images/bg.png").convert()
```
*Why:* Raw loaded surfaces maintain their original pixel format. Converting them to match the display surface format shifts pixel format matching to load time, dramatically speeding up `blit` operations per frame.

---

## 3. Framerate Independence & Delta Time

Always multiply velocities, movements, and counters by delta time (`dt`) rather than assuming a constant frame rate.

```python
# ❌ Frame-rate dependent position updates (runs faster on 144Hz displays)
def update(self) -> None:
    self.rect.x += 5


# ✅ Framerate independent position updates
def update(self, dt: float) -> None:
    self.pos_x += self.speed * dt
    self.rect.x = round(self.pos_x)
```

---

## 4. Centralized Asset Loading (Cache Pattern)

Do not call `pygame.image.load` or `pygame.mixer.Sound` inside entity constructor methods or frame loops. Maintain an Asset Manager cache.

```python
from pathlib import Path
import pygame


class AssetManager:
    _images: dict[str, pygame.Surface] = {}

    @classmethod
    def get_image(cls, path: str | Path) -> pygame.Surface:
        key = str(path)
        if key not in cls._images:
            cls._images[key] = pygame.image.load(key).convert_alpha()
        return cls._images[key]
```

---

## 5. Event Handling & Input Decoupling

Do not read `pygame.key.get_pressed()` inside entity logic if you plan to unit test the entity. Pass input vectors or handle key events in controllers.

```python
class Player(pygame.sprite.Sprite):
    def handle_input(self, direction_vector: pygame.math.Vector2) -> None:
        self.velocity = direction_vector * self.speed
```
