"""Town environment rendering with procedural retro geometric buildings and zones."""

import pygame

from crossy.config import (
    COLOR_BLACK,
    COLOR_BUILDING_WALL,
    COLOR_COURT_BENCH,
    COLOR_COURT_WALL,
    COLOR_DOOR,
    COLOR_FENCE,
    COLOR_FLOWER_RED,
    COLOR_FLOWER_YELLOW,
    COLOR_GRASS,
    COLOR_GRASS_DARK,
    COLOR_HOMESLAND_ROOF,
    COLOR_KITCHEN_COUNTER,
    COLOR_KITCHEN_WALL,
    COLOR_MAFIA_FLOOR,
    COLOR_PAVEMENT,
    COLOR_POLICE_WALL,
    COLOR_PRISON_BARS,
    COLOR_RED,
    COLOR_SIDEWALK,
    COLOR_SIDEWALK_EDGE,
    COLOR_UI_ACCENT,
    COLOR_UI_HIGHLIGHT,
    COLOR_UI_WARNING,
    COLOR_WHITE,
    COLOR_YELLOW,
    SCREEN_WIDTH,
)


def draw_town_environment(surface: pygame.Surface) -> None:
    """Draws the entire expanded free-roam town map procedurally."""
    # 1. Base pavement
    surface.fill(COLOR_PAVEMENT)

    # 2. Main street grids
    pygame.draw.rect(surface, (55, 60, 70), (0, 240, SCREEN_WIDTH, 70))
    for x in range(20, SCREEN_WIDTH, 40):
        pygame.draw.rect(surface, COLOR_UI_HIGHLIGHT, (x, 273, 20, 4))

    # Crosswalks
    for y in range(245, 305, 12):
        pygame.draw.rect(surface, COLOR_WHITE, (260, y, 30, 6))
        pygame.draw.rect(surface, COLOR_WHITE, (510, y, 30, 6))

    # Sidewalks
    pygame.draw.rect(surface, COLOR_SIDEWALK, (0, 220, SCREEN_WIDTH, 20))
    pygame.draw.rect(surface, COLOR_SIDEWALK_EDGE, (0, 238, SCREEN_WIDTH, 2))
    pygame.draw.rect(surface, COLOR_SIDEWALK, (0, 310, SCREEN_WIDTH, 20))
    pygame.draw.rect(surface, COLOR_SIDEWALK_EDGE, (0, 310, SCREEN_WIDTH, 2))

    # 3. NORTH-WEST: MASTERINOS MAFIA BASE
    _draw_masterinos_headquarters(surface, 20, 20, 210, 180)

    # 4. NORTH-CENTER: POLICE HUB & PRISON JAIL
    _draw_police_hub_and_prison(surface, 260, 20, 250, 140)

    # 5. NORTH-EAST: GARDEN PARK & FLOWERBEDS
    _draw_garden_park(surface, 540, 20, 240, 170)

    # 6. CENTER-EAST: COURTHOUSE & JUSTICE BENCH
    _draw_courthouse(surface, 540, 210, 240, 110)

    # 7. SOUTH-EAST: JAPANESE KITCHEN & RESTAURANT
    _draw_japanese_kitchen(surface, 540, 340, 240, 240)

    # 8. SOUTH-CENTER: HOMESLAND RESIDENTIAL NEIGHBORHOOD
    _draw_homesland(surface, 270, 430, 240, 150)

    # 9. SOUTH-WEST: WARDROBE & BOUTIQUE
    _draw_wardrobe_boutique(surface, 20, 360, 220, 220)

    # 10. TOWN PLAZA & FOUNTAIN
    _draw_town_plaza(surface, 280, 280, 220, 130)


def _draw_masterinos_headquarters(
    surface: pygame.Surface, x: int, y: int, w: int, h: int
) -> None:
    """Draws the Masterinos Mafia headquarters with back lair."""
    pygame.draw.rect(surface, COLOR_MAFIA_FLOOR, (x, y, w, h), border_radius=4)
    pygame.draw.rect(surface, (130, 30, 30), (x, y, w, h), 2, border_radius=4)

    # Inner VIP Secret Room (behind Don where Viper & Shapeshifter stand)
    pygame.draw.rect(
        surface, (30, 15, 20), (x + 10, y + 10, w - 20, 95), border_radius=3
    )
    pygame.draw.rect(
        surface, (180, 30, 60), (x + 10, y + 10, w - 20, 95), 1, border_radius=3
    )

    # Lair Neon Sign
    pygame.draw.rect(surface, COLOR_BLACK, (x + 25, y + 15, 160, 18), border_radius=2)
    font = pygame.font.Font(None, 18)
    sign = font.render("MASTERINOS LAIR", True, COLOR_RED)
    surface.blit(sign, sign.get_rect(center=(x + 105, y + 24)))

    # Crates and Red Carpet
    pygame.draw.rect(surface, (140, 90, 40), (x + 20, y + 130, 26, 26))
    pygame.draw.rect(surface, (100, 60, 20), (x + 20, y + 130, 26, 26), 2)
    pygame.draw.rect(surface, COLOR_RED, (x + 85, y + 110, 35, 70))


def _draw_police_hub_and_prison(
    surface: pygame.Surface, x: int, y: int, w: int, h: int
) -> None:
    """Draws the Police Station Hub and Iron-barred Prison Cell."""
    pygame.draw.rect(surface, COLOR_POLICE_WALL, (x, y, w, h), border_radius=6)
    pygame.draw.rect(surface, COLOR_UI_ACCENT, (x, y, w, h), 2, border_radius=6)

    # Police Hub Sign
    pygame.draw.rect(surface, COLOR_BLACK, (x + 10, y + 10, 105, 20), border_radius=2)
    font = pygame.font.Font(None, 18)
    sign = font.render("POLICE DESK", True, COLOR_UI_ACCENT)
    surface.blit(sign, sign.get_rect(center=(x + 62, y + 20)))

    # Police Desk
    pygame.draw.rect(surface, (60, 80, 110), (x + 20, y + 65, 85, 30), border_radius=2)

    # Prison Cell Section
    cell_rect = pygame.Rect(x + 130, y + 15, 105, 110)
    pygame.draw.rect(surface, (30, 35, 45), cell_rect, border_radius=4)
    pygame.draw.rect(surface, (80, 85, 100), cell_rect, 2, border_radius=4)

    # Prison Bars
    for bx in range(cell_rect.left + 12, cell_rect.right - 5, 16):
        pygame.draw.line(
            surface,
            COLOR_PRISON_BARS,
            (bx, cell_rect.top),
            (bx, cell_rect.bottom),
            3,
        )

    prison_sign = font.render("PRISON JAIL", True, COLOR_UI_WARNING)
    surface.blit(prison_sign, (cell_rect.left + 15, cell_rect.top + 5))


def _draw_garden_park(surface: pygame.Surface, x: int, y: int, w: int, h: int) -> None:
    """Draws the Garden Park guarded by the Garden Guard."""
    pygame.draw.rect(surface, COLOR_GRASS, (x, y, w, h), border_radius=6)
    pygame.draw.rect(surface, COLOR_GRASS_DARK, (x + 8, y + 8, w - 16, h - 16))

    # Path
    pygame.draw.rect(surface, (200, 190, 160), (x + 80, y + h - 45, 50, 45))

    # Flowers
    for fx in range(x + 20, x + 80, 20):
        pygame.draw.circle(surface, COLOR_FLOWER_RED, (fx, y + 35), 5)
        pygame.draw.circle(surface, COLOR_FLOWER_YELLOW, (fx, y + 35), 2)
    for fx in range(x + 150, x + 220, 20):
        pygame.draw.circle(surface, COLOR_FLOWER_YELLOW, (fx, y + 35), 5)
        pygame.draw.circle(surface, COLOR_FLOWER_RED, (fx, y + 35), 2)

    # Fence
    pygame.draw.rect(surface, COLOR_FENCE, (x, y, w, 5))
    pygame.draw.rect(surface, COLOR_FENCE, (x, y, 5, h))
    pygame.draw.rect(surface, COLOR_FENCE, (x + w - 5, y, 5, h))
    pygame.draw.rect(surface, COLOR_FENCE, (x, y + h - 5, 80, 5))
    pygame.draw.rect(surface, COLOR_FENCE, (x + 130, y + h - 5, 110, 5))


def _draw_courthouse(surface: pygame.Surface, x: int, y: int, w: int, h: int) -> None:
    """Draws the Courthouse Hall of Justice."""
    pygame.draw.rect(surface, COLOR_COURT_WALL, (x, y, w, h), border_radius=4)
    pygame.draw.rect(surface, COLOR_UI_HIGHLIGHT, (x, y, w, h), 2, border_radius=4)

    # Courthouse Sign
    pygame.draw.rect(surface, COLOR_BLACK, (x + 30, y + 10, 180, 20), border_radius=2)
    font = pygame.font.Font(None, 18)
    sign = font.render("COURT OF JUSTICE", True, COLOR_UI_HIGHLIGHT)
    surface.blit(sign, sign.get_rect(center=(x + 120, y + 20)))

    # Judge's Bench
    pygame.draw.rect(
        surface, COLOR_COURT_BENCH, (x + 40, y + 55, 160, 35), border_radius=3
    )
    # Gavel symbol
    pygame.draw.rect(surface, COLOR_UI_HIGHLIGHT, (x + 115, y + 65, 12, 6))
    pygame.draw.line(surface, COLOR_WHITE, (x + 121, y + 71), (x + 121, y + 82), 2)


def _draw_japanese_kitchen(
    surface: pygame.Surface, x: int, y: int, w: int, h: int
) -> None:
    """Draws the Japanese Kitchen & Restaurant."""
    pygame.draw.rect(surface, COLOR_KITCHEN_WALL, (x, y, w, h), border_radius=4)
    pygame.draw.rect(surface, (240, 140, 60), (x, y, w, h), 2, border_radius=4)

    # Restaurant Neon Sign
    pygame.draw.rect(surface, COLOR_BLACK, (x + 20, y + 15, 200, 22), border_radius=3)
    font = pygame.font.Font(None, 18)
    sign = font.render("JAPANESE KITCHEN & SANDO", True, COLOR_YELLOW)
    surface.blit(sign, sign.get_rect(center=(x + 120, y + 26)))

    # Cooking Counter
    pygame.draw.rect(
        surface, COLOR_KITCHEN_COUNTER, (x + 30, y + 60, 180, 50), border_radius=3
    )
    # Stove burners
    pygame.draw.circle(surface, (60, 60, 70), (x + 60, y + 85), 12)
    pygame.draw.circle(surface, COLOR_RED, (x + 60, y + 85), 5)
    # Fruit Sandwich Prep Area
    pygame.draw.rect(surface, COLOR_WHITE, (x + 130, y + 75, 24, 20), border_radius=2)
    pygame.draw.circle(surface, COLOR_FLOWER_RED, (x + 137, y + 85), 3)
    pygame.draw.circle(surface, (80, 200, 80), (x + 147, y + 85), 3)

    # Dining Tatami Mats / Tables
    pygame.draw.rect(
        surface, (210, 190, 130), (x + 30, y + 140, 70, 70), border_radius=3
    )
    pygame.draw.rect(
        surface, (210, 190, 130), (x + 140, y + 140, 70, 70), border_radius=3
    )


def _draw_homesland(surface: pygame.Surface, x: int, y: int, w: int, h: int) -> None:
    """Draws the Homesland Residential District."""
    pygame.draw.rect(surface, (80, 95, 80), (x, y, w, h), border_radius=6)
    pygame.draw.rect(surface, (120, 140, 120), (x, y, w, h), 2, border_radius=6)

    # Homesland Welcome Arch
    pygame.draw.rect(surface, COLOR_BLACK, (x + 30, y + 10, 180, 20), border_radius=2)
    font = pygame.font.Font(None, 18)
    sign = font.render("HOMESLAND (CITIZENS)", True, COLOR_WHITE)
    surface.blit(sign, sign.get_rect(center=(x + 120, y + 20)))

    # Cottages
    pygame.draw.rect(surface, COLOR_BUILDING_WALL, (x + 20, y + 55, 55, 50))
    pygame.draw.polygon(
        surface,
        COLOR_HOMESLAND_ROOF,
        [(x + 15, y + 55), (x + 47, y + 35), (x + 80, y + 55)],
    )
    pygame.draw.rect(surface, COLOR_DOOR, (x + 38, y + 75, 18, 30))

    pygame.draw.rect(surface, COLOR_BUILDING_WALL, (x + 95, y + 55, 55, 50))
    pygame.draw.polygon(
        surface,
        COLOR_HOMESLAND_ROOF,
        [(x + 90, y + 55), (x + 122, y + 35), (x + 155, y + 55)],
    )
    pygame.draw.rect(surface, COLOR_DOOR, (x + 113, y + 75, 18, 30))

    pygame.draw.rect(surface, COLOR_BUILDING_WALL, (x + 170, y + 55, 55, 50))
    pygame.draw.polygon(
        surface,
        COLOR_HOMESLAND_ROOF,
        [(x + 165, y + 55), (x + 197, y + 35), (x + 230, y + 55)],
    )
    pygame.draw.rect(surface, COLOR_DOOR, (x + 188, y + 75, 18, 30))


def _draw_wardrobe_boutique(
    surface: pygame.Surface, x: int, y: int, w: int, h: int
) -> None:
    """Draws the Customization Boutique and Mirror station."""
    pygame.draw.rect(surface, (60, 50, 70), (x, y, w, h), border_radius=4)
    pygame.draw.rect(surface, COLOR_BUILDING_WALL, (x + 10, y + 20, w - 20, 120))
    pygame.draw.rect(surface, (30, 32, 40), (x + 5, y + 10, w - 10, 16))

    pygame.draw.rect(surface, COLOR_BLACK, (x + 20, y + 35, 180, 24), border_radius=3)
    pygame.draw.rect(
        surface, COLOR_UI_ACCENT, (x + 20, y + 35, 180, 24), 2, border_radius=3
    )

    font = pygame.font.Font(None, 18)
    sign = font.render("WARDROBE & MIRROR", True, COLOR_UI_ACCENT)
    surface.blit(sign, sign.get_rect(center=(x + 110, y + 47)))

    pygame.draw.rect(surface, COLOR_DOOR, (x + 30, y + 75, 45, 65))
    pygame.draw.circle(surface, COLOR_UI_HIGHLIGHT, (x + 65, y + 105), 3)

    pygame.draw.rect(
        surface, (180, 220, 240), (x + 95, y + 75, 100, 55), border_radius=3
    )
    pygame.draw.rect(
        surface, COLOR_WHITE, (x + 95, y + 75, 100, 55), 2, border_radius=3
    )


def _draw_town_plaza(surface: pygame.Surface, x: int, y: int, w: int, h: int) -> None:
    """Draws the Town Plaza with central fountain and benches."""
    pygame.draw.rect(surface, (90, 85, 95), (x, y, w, h), border_radius=6)

    cx, cy = x + w // 2, y + h // 2
    pygame.draw.circle(surface, (140, 145, 160), (cx, cy), 36)
    pygame.draw.circle(surface, (40, 120, 220), (cx, cy), 30)
    pygame.draw.circle(surface, (180, 230, 255), (cx, cy), 15)
    pygame.draw.circle(surface, COLOR_WHITE, (cx, cy), 5)
