"""Shape drawing utilities."""

import pygame


def draw_chicken_shape(
    color: tuple[int, int, int], alt_color: tuple[int, int, int]
) -> pygame.Surface:
    """Draws a geometric chicken surface."""
    surface = pygame.Surface((32, 32), pygame.SRCALPHA)
    surface.fill((0, 0, 0, 0))

    # Outer polygon
    points = [(16, 0), (32, 32), (22, 24), (10, 24), (0, 32)]
    pygame.draw.polygon(surface, color, points)

    # Core rect
    pygame.draw.rect(surface, alt_color, pygame.Rect(12, 12, 8, 12))

    return surface


def draw_monster_shape(
    color: tuple[int, int, int], eye_color: tuple[int, int, int]
) -> pygame.Surface:
    """Draws a geometric monster surface."""
    surface = pygame.Surface((40, 40), pygame.SRCALPHA)
    surface.fill((0, 0, 0, 0))

    # Outer diamond
    points = [(20, 0), (40, 20), (20, 40), (0, 20)]
    pygame.draw.polygon(surface, color, points)

    # Glowing center eye
    pygame.draw.circle(surface, eye_color, (20, 20), 6)

    return surface
