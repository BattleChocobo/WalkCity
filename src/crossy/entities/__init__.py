"""Game entities module."""

import pygame

from crossy.config import (
    COLOR_ENEMY_BOSS,
    COLOR_PLAYER,
    COLOR_PLAYER_ALT,
    COLOR_PROJECTILE,
)
from crossy.utils import draw_chicken_shape, draw_monster_shape


class Player(pygame.sprite.Sprite):
    """Chicken player entity."""

    def __init__(self, x: float, y: float) -> None:
        super().__init__()
        self.image = draw_chicken_shape(COLOR_PLAYER, COLOR_PLAYER_ALT)
        self.rect = self.image.get_rect(center=(round(x), round(y)))
        self.pos = pygame.math.Vector2(x, y)

    def move(self, dx: float, dy: float) -> None:
        """Move player by offset."""
        self.pos.x += dx
        self.pos.y += dy
        self.rect.center = (round(self.pos.x), round(self.pos.y))


class Monster(pygame.sprite.Sprite):
    """Monster entity following player."""

    def __init__(self, x: float, y: float) -> None:
        super().__init__()
        self.image = draw_monster_shape(COLOR_ENEMY_BOSS, COLOR_PROJECTILE)
        self.rect = self.image.get_rect(center=(round(x), round(y)))
        self.pos = pygame.math.Vector2(x, y)

    def update(self, dt: float, speed: float) -> None:
        """Update monster upward position."""
        self.pos.y -= speed * dt
        self.rect.center = (round(self.pos.x), round(self.pos.y))
