"""Scene management module."""

from abc import ABC, abstractmethod

import pygame

from crossy.config import COLOR_BACKGROUND, COLOR_HUD_TEXT
from crossy.entities import Monster, Player


class BaseScene(ABC):
    """Abstract base scene."""

    @abstractmethod
    def handle_events(self, events: list[pygame.event.Event]) -> None:
        """Handle input events."""
        pass

    @abstractmethod
    def update(self, dt: float) -> None:
        """Update scene logic."""
        pass

    @abstractmethod
    def render(self, surface: pygame.Surface) -> None:
        """Render scene onto target surface."""
        pass


class PlayScene(BaseScene):
    """Active gameplay scene."""

    def __init__(self) -> None:
        self.player = Player(320, 360)
        self.monster = Monster(320, 460)
        self.all_sprites = pygame.sprite.Group(self.player, self.monster)
        self.font = pygame.font.Font(None, 24)

    def handle_events(self, events: list[pygame.event.Event]) -> None:
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_UP, pygame.K_w):
                    self.player.move(0, -32)
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    self.player.move(0, 32)
                elif event.key in (pygame.K_LEFT, pygame.K_a):
                    self.player.move(-32, 0)
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    self.player.move(32, 0)

    def update(self, dt: float) -> None:
        self.monster.update(dt, speed=20.0)

    def render(self, surface: pygame.Surface) -> None:
        surface.fill(COLOR_BACKGROUND)
        self.all_sprites.draw(surface)

        text = self.font.render("CROSS THE CHICKEN'S ROAD", True, COLOR_HUD_TEXT)
        surface.blit(text, (10, 10))
