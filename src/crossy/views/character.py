"""Procedural 2D geometric character drawing with limbs, clothes, tattoos, and items."""

import pygame

from crossy.config import (
    COLOR_BLACK,
    COLOR_BLUE,
    COLOR_DARK_GRAY,
    COLOR_FLOWER_YELLOW,
    COLOR_ORANGE,
    COLOR_RED,
    COLOR_TOROMINO_GLOW,
    COLOR_WHITE,
)
from crossy.models.profile import (
    CharacterProfile,
    Equipment,
    Lowerwear,
    Shoes,
    Tattoo,
    Upperwear,
)
from crossy.models.walker import WalkerState


def draw_character(
    profile: CharacterProfile,
    walker: WalkerState,
    surface: pygame.Surface,
    center_x: int,
    center_y: int,
    scale: float = 1.0,
) -> None:
    """Draws a complete geometric character at a target position."""
    char_surf = pygame.Surface((64, 64), pygame.SRCALPHA)
    char_surf.fill((0, 0, 0, 0))

    facing_down = walker.facing_dy > 0
    facing_up = walker.facing_dy < 0
    facing_left = walker.facing_dx < 0
    facing_right = walker.facing_dx > 0

    if not (facing_up or facing_left or facing_right):
        facing_down = True

    skin = profile.skin_color
    shirt_col = profile.shirt_color
    jacket_col = profile.jacket_color
    pants_col = profile.pants_color
    shoe_col = profile.shoe_color

    if walker.is_flopped:
        _draw_flopped_character(
            char_surf,
            profile,
            skin,
            shirt_col,
            jacket_col,
            pants_col,
            shoe_col,
        )
    else:
        _draw_standing_or_stepping_character(
            char_surf,
            profile,
            walker,
            skin,
            shirt_col,
            jacket_col,
            pants_col,
            shoe_col,
            facing_up,
            facing_down,
            facing_left,
            facing_right,
        )

    if scale != 1.0:
        new_size = (int(64 * scale), int(64 * scale))
        char_surf = pygame.transform.scale(char_surf, new_size)

    rect = char_surf.get_rect(center=(center_x, center_y))
    surface.blit(char_surf, rect)


def _draw_flopped_character(
    surf: pygame.Surface,
    profile: CharacterProfile,
    skin: tuple[int, int, int],
    shirt_col: tuple[int, int, int],
    jacket_col: tuple[int, int, int],
    pants_col: tuple[int, int, int],
    shoe_col: tuple[int, int, int],
) -> None:
    """Draws player in a comical flopped pose flat on the ground."""
    # Shadow
    pygame.draw.ellipse(surf, (0, 0, 0, 80), (8, 28, 48, 24))

    # Torso (horizontal)
    torso_rect = pygame.Rect(20, 30, 24, 14)
    if profile.upperwear == Upperwear.BARE:
        pygame.draw.rect(surf, skin, torso_rect, border_radius=3)
    elif profile.upperwear == Upperwear.SHIRT_ONLY:
        pygame.draw.rect(surf, shirt_col, torso_rect, border_radius=3)
    else:  # JACKET_SHIRT
        pygame.draw.rect(surf, shirt_col, torso_rect, border_radius=3)
        pygame.draw.rect(surf, jacket_col, pygame.Rect(20, 30, 7, 14), border_radius=2)
        pygame.draw.rect(surf, jacket_col, pygame.Rect(37, 30, 7, 14), border_radius=2)

    # Legs & feet splayed out
    if profile.lowerwear == Lowerwear.JEANS:
        pygame.draw.rect(surf, pants_col, pygame.Rect(44, 28, 12, 6), border_radius=2)
        pygame.draw.rect(surf, pants_col, pygame.Rect(44, 38, 12, 6), border_radius=2)
    else:  # BOXERS
        pygame.draw.rect(surf, pants_col, pygame.Rect(44, 30, 6, 12), border_radius=2)
        pygame.draw.rect(surf, skin, pygame.Rect(50, 28, 6, 5), border_radius=1)
        pygame.draw.rect(surf, skin, pygame.Rect(50, 39, 6, 5), border_radius=1)

    # Feet
    foot_color = shoe_col if profile.shoes == Shoes.SHOES else skin
    pygame.draw.rect(surf, foot_color, pygame.Rect(55, 27, 6, 6), border_radius=2)
    pygame.draw.rect(surf, foot_color, pygame.Rect(55, 39, 6, 6), border_radius=2)

    # Hands spread out
    pygame.draw.circle(surf, skin, (14, 25), 4)
    pygame.draw.circle(surf, skin, (14, 47), 4)

    # Head turned sideways
    pygame.draw.circle(surf, skin, (14, 36), 9)

    # Comical knocked-out eyes (X X)
    pygame.draw.line(surf, COLOR_BLACK, (10, 33), (14, 37), 2)
    pygame.draw.line(surf, COLOR_BLACK, (10, 37), (14, 33), 2)


def _draw_standing_or_stepping_character(
    surf: pygame.Surface,
    profile: CharacterProfile,
    walker: WalkerState,
    skin: tuple[int, int, int],
    shirt_col: tuple[int, int, int],
    jacket_col: tuple[int, int, int],
    pants_col: tuple[int, int, int],
    shoe_col: tuple[int, int, int],
    facing_up: bool,
    facing_down: bool,
    facing_left: bool,
    facing_right: bool,
) -> None:
    """Draws upright character with limb animations based on stepping foot."""
    # Shadow under player
    pygame.draw.ellipse(surf, (0, 0, 0, 70), (18, 48, 28, 12))

    anim = walker.step_animation
    left_leg_offset_y = 0
    right_leg_offset_y = 0

    if walker.current_foot == "right":
        # Just stepped left foot forward
        left_leg_offset_y = int(-4 * anim) if not facing_up else int(4 * anim)
        right_leg_offset_y = int(3 * anim) if not facing_up else int(-3 * anim)
    else:
        # Just stepped right foot forward
        right_leg_offset_y = int(-4 * anim) if not facing_up else int(4 * anim)
        left_leg_offset_y = int(3 * anim) if not facing_up else int(-3 * anim)

    # 1. LEGS (leg1 and leg2)
    leg1_x, leg2_x = 24, 34
    leg_y = 36
    leg_w, leg_h = 6, 14

    if profile.lowerwear == Lowerwear.JEANS:
        pygame.draw.rect(
            surf,
            pants_col,
            pygame.Rect(leg1_x, leg_y + left_leg_offset_y, leg_w, leg_h),
            border_radius=2,
        )
        pygame.draw.rect(
            surf,
            pants_col,
            pygame.Rect(leg2_x, leg_y + right_leg_offset_y, leg_w, leg_h),
            border_radius=2,
        )
    else:  # BOXERS
        pygame.draw.rect(
            surf, pants_col, pygame.Rect(23, leg_y, 18, 6), border_radius=2
        )
        pygame.draw.rect(
            surf,
            skin,
            pygame.Rect(leg1_x, leg_y + 5 + left_leg_offset_y, leg_w, leg_h - 5),
            border_radius=1,
        )
        pygame.draw.rect(
            surf,
            skin,
            pygame.Rect(leg2_x, leg_y + 5 + right_leg_offset_y, leg_w, leg_h - 5),
            border_radius=1,
        )

    # 2. FEET (foot1 and foot2)
    foot_color = shoe_col if profile.shoes == Shoes.SHOES else skin
    foot_y = 48
    foot_w, foot_h = 7, 6

    pygame.draw.rect(
        surf,
        foot_color,
        pygame.Rect(leg1_x - 1, foot_y + left_leg_offset_y, foot_w, foot_h),
        border_radius=2,
    )
    pygame.draw.rect(
        surf,
        foot_color,
        pygame.Rect(leg2_x, foot_y + right_leg_offset_y, foot_w, foot_h),
        border_radius=2,
    )
    if profile.shoes == Shoes.SHOES:
        pygame.draw.line(
            surf,
            COLOR_WHITE,
            (leg1_x - 1, foot_y + 5 + left_leg_offset_y),
            (leg1_x + foot_w - 2, foot_y + 5 + left_leg_offset_y),
            1,
        )
        pygame.draw.line(
            surf,
            COLOR_WHITE,
            (leg2_x, foot_y + 5 + right_leg_offset_y),
            (leg2_x + foot_w - 1, foot_y + 5 + right_leg_offset_y),
            1,
        )

    # 3. TORSO
    torso_rect = pygame.Rect(22, 20, 20, 18)
    if profile.upperwear == Upperwear.BARE:
        pygame.draw.rect(surf, skin, torso_rect, border_radius=3)
        if not facing_up:
            shade = (
                max(0, skin[0] - 30),
                max(0, skin[1] - 30),
                max(0, skin[2] - 30),
            )
            pygame.draw.line(surf, shade, (32, 24), (32, 34), 1)
        if profile.has_torominos_markings():
            _draw_torominos_markings(surf, torso_rect)
    elif profile.upperwear == Upperwear.SHIRT_ONLY:
        pygame.draw.rect(surf, shirt_col, torso_rect, border_radius=3)
    else:  # JACKET_SHIRT
        pygame.draw.rect(surf, shirt_col, torso_rect, border_radius=3)
        pygame.draw.rect(surf, jacket_col, pygame.Rect(22, 20, 6, 18), border_radius=2)
        pygame.draw.rect(surf, jacket_col, pygame.Rect(36, 20, 6, 18), border_radius=2)
        if facing_up:
            pygame.draw.rect(surf, jacket_col, torso_rect, border_radius=3)

    # 4. BACK TATTOO
    if facing_up:
        back_tattoo = profile.get_effective_back_tattoo()
        if back_tattoo != Tattoo.NONE:
            _draw_back_tattoo(surf, back_tattoo)

    # 5. ARMS & HANDS
    arm_col = (
        jacket_col
        if profile.upperwear == Upperwear.JACKET_SHIRT
        else (shirt_col if profile.upperwear == Upperwear.SHIRT_ONLY else skin)
    )
    left_hand_pos = (18, 30 + right_leg_offset_y // 2)
    right_hand_pos = (45, 30 + left_leg_offset_y // 2)

    pygame.draw.rect(surf, arm_col, pygame.Rect(18, 21, 4, 10), border_radius=2)
    pygame.draw.circle(surf, skin, left_hand_pos, 3)

    pygame.draw.rect(surf, arm_col, pygame.Rect(42, 21, 4, 10), border_radius=2)
    pygame.draw.circle(surf, skin, right_hand_pos, 3)

    # 6. HEAD
    head_center = (32, 12)
    pygame.draw.circle(surf, skin, head_center, 9)
    pygame.draw.arc(surf, COLOR_DARK_GRAY, pygame.Rect(23, 3, 18, 14), 0.2, 3.0, 3)

    # 7. EYES
    if not facing_up:
        eye_y = 12
        if profile.has_red_eyes():
            pygame.draw.circle(surf, COLOR_TOROMINO_GLOW, (29, eye_y), 2)
            pygame.draw.circle(surf, COLOR_TOROMINO_GLOW, (35, eye_y), 2)
            pygame.draw.circle(surf, COLOR_WHITE, (29, eye_y), 1)
            pygame.draw.circle(surf, COLOR_WHITE, (35, eye_y), 1)
        else:
            pygame.draw.circle(surf, COLOR_BLACK, (29, eye_y), 1)
            pygame.draw.circle(surf, COLOR_BLACK, (35, eye_y), 1)

    # 8. EQUIPPED ITEM IN HAND
    if profile.equipment != Equipment.NONE:
        _draw_equipment(surf, profile.equipment, right_hand_pos)


def _draw_back_tattoo(surf: pygame.Surface, tattoo: Tattoo) -> None:
    """Draws detailed back tattoo design."""
    if tattoo == Tattoo.SCOUT:
        crown_pts = [
            (27, 24),
            (29, 29),
            (32, 23),
            (35, 29),
            (37, 24),
            (36, 31),
            (28, 31),
        ]
        pygame.draw.polygon(surf, COLOR_FLOWER_YELLOW, crown_pts)
        pygame.draw.circle(surf, COLOR_RED, (32, 27), 1)
    elif tattoo == Tattoo.MAFIA:
        m_pts = [(28, 31), (28, 23), (32, 28), (36, 23), (36, 31)]
        pygame.draw.lines(surf, COLOR_RED, False, m_pts, 2)
    elif tattoo == Tattoo.WALKER:
        pygame.draw.ellipse(surf, COLOR_WHITE, (29, 24, 6, 8))
        pygame.draw.circle(surf, COLOR_WHITE, (29, 23), 1)
        pygame.draw.circle(surf, COLOR_WHITE, (31, 22), 1)
        pygame.draw.circle(surf, COLOR_WHITE, (33, 22), 1)
        pygame.draw.circle(surf, COLOR_WHITE, (35, 23), 1)
    elif tattoo == Tattoo.TOROMINOS_CULTIST:
        pygame.draw.ellipse(surf, COLOR_TOROMINO_GLOW, (27, 25, 10, 6), 1)
        pygame.draw.circle(surf, COLOR_TOROMINO_GLOW, (32, 28), 2)


def _draw_torominos_markings(surf: pygame.Surface, rect: pygame.Rect) -> None:
    """Draws mystic Torominos rune markings across torso."""
    pygame.draw.line(
        surf,
        COLOR_TOROMINO_GLOW,
        (rect.left + 3, rect.top + 4),
        (rect.right - 3, rect.top + 8),
        1,
    )
    pygame.draw.line(
        surf,
        COLOR_TOROMINO_GLOW,
        (rect.left + 4, rect.top + 12),
        (rect.right - 4, rect.top + 10),
        1,
    )
    pygame.draw.circle(surf, COLOR_TOROMINO_GLOW, (rect.centerx, rect.centery), 2)


def _draw_equipment(
    surf: pygame.Surface, equipment: Equipment, hand_pos: tuple[int, int]
) -> None:
    """Draws equipped item in hand."""
    hx, hy = hand_pos
    if equipment == Equipment.TOROMINOS_FINGER:
        pygame.draw.circle(surf, COLOR_TOROMINO_GLOW, (hx + 4, hy - 4), 5)
        pygame.draw.rect(
            surf, (150, 40, 50), pygame.Rect(hx + 2, hy - 8, 4, 9), border_radius=2
        )
        pygame.draw.circle(surf, COLOR_WHITE, (hx + 4, hy - 8), 1)
    elif equipment == Equipment.MERF_GUN:
        pygame.draw.rect(
            surf, COLOR_BLUE, pygame.Rect(hx + 1, hy - 3, 10, 5), border_radius=1
        )
        pygame.draw.rect(surf, COLOR_ORANGE, pygame.Rect(hx + 3, hy - 5, 5, 3))
        pygame.draw.rect(surf, COLOR_FLOWER_YELLOW, pygame.Rect(hx + 11, hy - 2, 3, 3))
    elif equipment == Equipment.BATON:
        pygame.draw.line(surf, COLOR_BLACK, (hx, hy), (hx + 8, hy - 10), 3)
        pygame.draw.circle(surf, COLOR_WHITE, (hx + 8, hy - 10), 2)
