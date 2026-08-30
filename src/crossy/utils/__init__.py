"""Utility helpers for geometric drawing and UI."""

import pygame


def draw_bubble(
    surface: pygame.Surface,
    text: str,
    font: pygame.font.Font,
    x: int,
    y: int,
    text_color: tuple[int, int, int] = (255, 255, 255),
    bg_color: tuple[int, int, int] = (30, 30, 40),
    border_color: tuple[int, int, int] = (255, 215, 0),
) -> None:
    """Draws an arcade-style dialog or notification bubble."""
    rendered_text = font.render(text, True, text_color)
    text_rect = rendered_text.get_rect()
    bubble_rect = pygame.Rect(
        x - text_rect.width // 2 - 10,
        y - text_rect.height - 16,
        text_rect.width + 20,
        text_rect.height + 12,
    )

    pygame.draw.rect(surface, bg_color, bubble_rect, border_radius=6)
    pygame.draw.rect(surface, border_color, bubble_rect, 2, border_radius=6)

    # Little pointer arrow
    arrow_pts = [
        (x - 6, bubble_rect.bottom),
        (x + 6, bubble_rect.bottom),
        (x, bubble_rect.bottom + 6),
    ]
    pygame.draw.polygon(surface, bg_color, arrow_pts)
    pygame.draw.polygon(surface, border_color, arrow_pts, 1)

    surface.blit(rendered_text, (bubble_rect.left + 10, bubble_rect.top + 6))
