"""Abstract base scene."""

from abc import ABC, abstractmethod

import pygame


class BaseScene(ABC):
    """Abstract base class for game scenes."""

    @abstractmethod
    def handle_events(self, events: list[pygame.event.Event]) -> None:
        pass

    @abstractmethod
    def update(self, dt: float) -> None:
        pass

    @abstractmethod
    def render(self, surface: pygame.Surface) -> None:
        pass
