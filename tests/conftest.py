"""Pytest configuration and headless Pygame setup."""

import os
from collections.abc import Generator

import pygame
import pytest

os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"


@pytest.fixture(scope="session", autouse=True)
def dummy_pygame_display() -> Generator[pygame.Surface, None, None]:
    """Initializes dummy pygame display for unit testing."""
    pygame.init()
    surface = pygame.display.set_mode((1, 1))
    yield surface
    pygame.quit()
