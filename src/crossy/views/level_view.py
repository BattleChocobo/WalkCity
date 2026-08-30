"""Level Mode environment, walls, grass zones, Plant Officer, and goal rendering."""

import pygame

from crossy.config import (
    COLOR_DARK_GRAY,
    COLOR_FLOWER_RED,
    COLOR_FLOWER_YELLOW,
    COLOR_GRASS,
    COLOR_GRASS_DARK,
    COLOR_MID_GRAY,
    COLOR_PAVEMENT,
    COLOR_SKIN_PEACH,
    COLOR_UI_ACCENT,
    COLOR_UI_HIGHLIGHT,
    COLOR_UI_PANEL,
    COLOR_UI_WARNING,
    COLOR_WHITE,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)
from crossy.levels.engine import LevelEngine


def draw_level_scene(
    surface: pygame.Surface,
    engine: LevelEngine,
    font_main: pygame.font.Font,
    font_bold: pygame.font.Font,
) -> None:
    """Draws the entire Level Mode stage."""
    # 1. Floor grid
    surface.fill(COLOR_PAVEMENT)
    for x in range(0, SCREEN_WIDTH, 40):
        pygame.draw.line(surface, (60, 65, 75), (x, 0), (x, SCREEN_HEIGHT), 1)
    for y in range(0, SCREEN_HEIGHT, 40):
        pygame.draw.line(surface, (60, 65, 75), (0, y), (SCREEN_WIDTH, y), 1)

    # 2. Grass zones (Level 10)
    for g in engine.definition.grass_zones:
        pygame.draw.rect(surface, COLOR_GRASS, g, border_radius=4)
        pygame.draw.rect(
            surface, COLOR_GRASS_DARK, g.inflate(-10, -10), border_radius=3
        )
        # Flower details
        for fx in range(g.left + 25, g.right - 20, 50):
            for fy in range(g.top + 25, g.bottom - 20, 50):
                pygame.draw.circle(surface, COLOR_FLOWER_RED, (fx, fy), 4)
                pygame.draw.circle(surface, COLOR_FLOWER_YELLOW, (fx, fy), 2)

    # 3. Goal Portal
    g_rect = engine.definition.goal_rect
    pygame.draw.rect(surface, (20, 100, 180), g_rect, border_radius=6)
    pygame.draw.rect(surface, COLOR_UI_HIGHLIGHT, g_rect, 3, border_radius=6)
    pygame.draw.circle(surface, COLOR_UI_ACCENT, g_rect.center, 18)
    pygame.draw.circle(surface, COLOR_WHITE, g_rect.center, 8)

    # 4. Solid Walls
    for w in engine.definition.walls:
        pygame.draw.rect(surface, COLOR_MID_GRAY, w, border_radius=3)
        pygame.draw.rect(surface, COLOR_DARK_GRAY, w.inflate(-4, -4), border_radius=2)
        pygame.draw.rect(surface, (120, 125, 140), w, 2, border_radius=3)

    # 5. Plant Officer (Level 10)
    if engine.definition.has_plant_officer:
        _draw_plant_officer(surface, engine.definition.plant_officer_pos)

    # 6. Plant Officer Catch Modal / Banner
    if engine.is_caught:
        _draw_catch_modal(surface, engine.caught_message, font_main, font_bold)

    # 7. Level Victory Banner
    elif engine.is_cleared:
        _draw_victory_modal(surface, engine.definition.number, font_bold)


def _draw_plant_officer(surface: pygame.Surface, pos: tuple[float, float]) -> None:
    """Draws top-down Plant Officer guard."""
    ox, oy = round(pos[0]), round(pos[1])
    pygame.draw.circle(surface, (0, 0, 0, 90), (ox, oy), 20)
    # Green uniform shoulders
    pygame.draw.line(surface, (20, 120, 40), (ox - 14, oy), (ox + 14, oy), 12)
    # Head & Cap
    pygame.draw.circle(surface, COLOR_SKIN_PEACH, (ox, oy), 10)
    pygame.draw.circle(surface, (30, 160, 50), (ox, oy - 2), 8)
    # Gold badge
    pygame.draw.circle(surface, COLOR_FLOWER_YELLOW, (ox, oy - 4), 3)


def _draw_catch_modal(
    surface: pygame.Surface,
    msg: str,
    font_main: pygame.font.Font,
    font_bold: pygame.font.Font,
) -> None:
    """Draws capture overlay when Plant Officer catches shoes on grass."""
    overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 160))
    surface.blit(overlay, (0, 0))

    modal_rect = pygame.Rect(
        SCREEN_WIDTH // 2 - 260, SCREEN_HEIGHT // 2 - 120, 520, 240
    )
    pygame.draw.rect(surface, COLOR_UI_PANEL, modal_rect, border_radius=10)
    pygame.draw.rect(surface, COLOR_UI_WARNING, modal_rect, 4, border_radius=10)

    title_text = font_bold.render("! PLANT OFFICER CAPTURE !", True, COLOR_UI_WARNING)
    surface.blit(
        title_text,
        title_text.get_rect(center=(modal_rect.centerx, modal_rect.top + 35)),
    )

    lines = msg.split("\n")
    for idx, line in enumerate(lines):
        line_surf = font_main.render(line, True, COLOR_WHITE)
        surface.blit(
            line_surf,
            line_surf.get_rect(
                center=(modal_rect.centerx, modal_rect.top + 80 + idx * 30)
            ),
        )

    prompt_box = pygame.Rect(modal_rect.centerx - 180, modal_rect.bottom - 55, 360, 36)
    pygame.draw.rect(surface, COLOR_UI_HIGHLIGHT, prompt_box, border_radius=6)
    prompt_text = font_bold.render(
        "PRESS [ K ] TO GO BAREFOOT & RESTART", True, (20, 20, 30)
    )
    surface.blit(prompt_text, prompt_text.get_rect(center=prompt_box.center))


def _draw_victory_modal(
    surface: pygame.Surface, level_num: int, font_bold: pygame.font.Font
) -> None:
    """Draws stage cleared banner."""
    modal_rect = pygame.Rect(SCREEN_WIDTH // 2 - 220, SCREEN_HEIGHT // 2 - 80, 440, 160)
    pygame.draw.rect(surface, COLOR_UI_PANEL, modal_rect, border_radius=10)
    pygame.draw.rect(surface, COLOR_UI_HIGHLIGHT, modal_rect, 3, border_radius=10)

    t1 = font_bold.render(f"STAGE {level_num} COMPLETED!", True, COLOR_UI_HIGHLIGHT)
    surface.blit(t1, t1.get_rect(center=(modal_rect.centerx, modal_rect.top + 45)))

    next_str = (
        "PRESS [ SPACE ] FOR NEXT STAGE"
        if level_num < 20
        else "ALL 20 LEVELS BEATEN! YOU ARE MASTER WALKER!"
    )
    t2 = font_bold.render(next_str, True, COLOR_WHITE)
    surface.blit(t2, t2.get_rect(center=(modal_rect.centerx, modal_rect.top + 95)))
