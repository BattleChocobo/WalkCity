# Visual & Game Design Specification (`design.md`)

This document defines the visual identity, art direction, geometry, and design constraints for our Pygame project.

---

## 1. Design Philosophy: 16-Bit Geometric Minimalism

Unlike modern titles using high-resolution textures or traditional pixel art sprites, this game adheres to a strict **vector/form-only constraint**.

### Core Constraints
- **Zero Image Assets:** No `.png`, `.jpg`, or bitmap sprite files will be loaded for entities or visual elements.
- **Pure Form Rendering:** All visuals must be procedurally drawn using `pygame.draw` functions (`polygon`, `rect`, `circle`, `line`).
- **High-Contrast Arcade Aesthetic:** Dark space backgrounds paired with vibrant, saturated primary/secondary colors mimicking classic 1980s Namco hardware (such as *Galaga*).

---

## 2. Galaga Color Palette Specification

The color system is locked to an authentic 16-color palette derived from classic Namco hardware voltage limits.

```python
# crossy/config.py Color Constants

COLOR_BACKGROUND = (0, 0, 0)  # #000000 - Pitch Black
COLOR_PLAYER = (0, 255, 255)  # #00FFFF - Electric Cyan
COLOR_PLAYER_ALT = (255, 255, 255)  # #FFFFFF - Pure White
COLOR_ENEMY_MINION = (255, 0, 0)  # #FF0000 - Vibrant Red
COLOR_ENEMY_BOSS = (170, 0, 170)  # #AA00AA - Magenta / Purple
COLOR_PROJECTILE = (255, 255, 0)  # #FFFF00 - Bright Yellow
COLOR_HUD_TEXT = (255, 255, 255)  # #FFFFFF - Pure White
COLOR_STAR_DIM = (85, 85, 85)  # #555555 - Dark Gray
COLOR_STAR_BRIGHT = (170, 170, 170)  # #AAAAAA - Light Gray
```

---

## 3. Entity Geometry Definitions

Because entities use primitive shapes, their appearance is defined programmatically via relative coordinate sets.

### Player Ship (Cyan / White Polygon)
```
          (16, 0)          <- Nose
          /     \
         /   |   \
   (4, 24)---|---(28, 24)  <- Main Body
  /   |             |   \
(0, 32) (10, 32) (22, 32) (32, 32) <- Wings & Thrusters
```
- **Base Dimensions:** 32x32 Surface.
- **Primary Shape:** `pygame.draw.polygon(surface, COLOR_PLAYER, [(16,0), (32,32), (22,24), (10,24), (0,32)])`
- **Center Core:** `pygame.draw.rect(surface, COLOR_PLAYER_ALT, pygame.Rect(12, 12, 8, 12))`

### Minion Enemy (Red Box & Cross)
- **Base Dimensions:** 24x24 Surface.
- **Outer Frame:** `pygame.draw.rect(surface, COLOR_ENEMY_MINION, (0, 0, 24, 24))`
- **Inner Cutout:** `pygame.draw.rect(surface, COLOR_BACKGROUND, (4, 4, 16, 16))`
- **Center Core:** `pygame.draw.rect(surface, COLOR_ENEMY_MINION, (8, 8, 8, 8))`

### Boss Enemy (Magenta Diamond & Yellow Eye)
- **Base Dimensions:** 40x40 Surface.
- **Outer Diamond:** `pygame.draw.polygon(surface, COLOR_ENEMY_BOSS, [(20,0), (40,20), (20,40), (0,20)])`
- **Inner Core:** `pygame.draw.circle(surface, COLOR_PROJECTILE, (20, 20), 6)`

### Projectiles
- **Player Laser:** Vertical yellow line `pygame.draw.line(surface, COLOR_PROJECTILE, (2, 0), (2, 12), width=3)`.
- **Enemy Bullet:** Small red square `pygame.draw.rect(surface, COLOR_ENEMY_MINION, (0, 0, 4, 4))`.

---

## 4. UI / HUD Layout

The interface is minimal and clean, styled after vertical arcade cabinets.

```text
+----------------------------------------+
| HIGH SCORE       SCORE         LIVES   |
|   020000        004500         ▲ ▲ ▲   |
|                                        |
|                                        |
|               [GAMEPLAY]               |
|                                        |
|                                        |
+----------------------------------------+
```

- **Font rendering:** Disable anti-aliasing (`render(text, False, color)`) to preserve crisp pixel edges.
- **Lives Indicator:** Draw miniature player triangles (`▲`) in the top right.

---

## 5. Technical Implementation Pattern in Pygame

To avoid redrawing shapes every frame (which reduces performance), entities generate their shape onto an internal surface during initialization.

```python
import pygame
from crossy.config import COLOR_PLAYER, COLOR_PLAYER_ALT


class Player(pygame.sprite.Sprite):
    def __init__(self, x: float, y: float) -> None:
        super().__init__()
        # 1. Create a transparent surface for the entity shape
        self.image = pygame.Surface((32, 32), pygame.SRCALPHA)
        self.image.fill((0, 0, 0, 0))  # Transparent background

        # 2. Draw procedural geometric shapes onto the surface
        points = [(16, 0), (32, 32), (22, 24), (10, 24), (0, 32)]
        pygame.draw.polygon(self.image, COLOR_PLAYER, points)
        pygame.draw.rect(self.image, COLOR_PLAYER_ALT, pygame.Rect(12, 12, 8, 12))

        # 3. Setup positioning rect
        self.rect = self.image.get_rect(center=(x, y))
```
