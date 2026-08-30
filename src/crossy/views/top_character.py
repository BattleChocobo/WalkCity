"""Top-down character rendering with spread rotating legs and matching cosmetics."""

import math

import pygame

from crossy.config import (
    COLOR_BLACK,
    COLOR_BLUE,
    COLOR_ORANGE,
    COLOR_TOROMINO_GLOW,
    COLOR_WHITE,
)
from crossy.models.profile import (
    CharacterProfile,
    Equipment,
    Lowerwear,
    Shoes,
    Upperwear,
)
from crossy.models.top_walker import TopDownWalkerState


def draw_top_character(
    profile: CharacterProfile,
    walker: TopDownWalkerState,
    surface: pygame.Surface,
    scale: float = 1.0,
) -> None:
    """Draws top-down character with open spread rotating legs and feet."""
    cx, cy = round(walker.x), round(walker.y)
    skin = profile.skin_color
    shirt_col = profile.shirt_color
    jacket_col = profile.jacket_color
    pants_col = profile.pants_color
    shoe_col = profile.shoe_color

    # 1. SHADOW UNDER BODY & FEET
    pygame.draw.circle(surface, (0, 0, 0, 80), (cx, cy), 16)

    # 2. LEGS & FEET (Spread and rotating with angle)
    left_ang = walker.get_left_leg_angle()
    right_ang = walker.get_right_leg_angle()
    leg_len = walker.leg_length * scale

    lx = cx + math.cos(left_ang) * leg_len
    ly = cy + math.sin(left_ang) * leg_len
    rx = cx + math.cos(right_ang) * leg_len
    ry = cy + math.sin(right_ang) * leg_len

    leg_color = pants_col if profile.lowerwear == Lowerwear.JEANS else skin
    pygame.draw.line(surface, leg_color, (cx, cy), (lx, ly), int(6 * scale))
    pygame.draw.line(surface, leg_color, (cx, cy), (rx, ry), int(6 * scale))

    if profile.lowerwear == Lowerwear.BOXERS:
        pygame.draw.circle(surface, pants_col, (cx, cy), int(10 * scale))

    # Footwear
    foot_color = shoe_col if profile.shoes == Shoes.SHOES else skin
    foot_radius = int(5 * scale)

    pygame.draw.circle(surface, foot_color, (round(lx), round(ly)), foot_radius)
    if profile.shoes == Shoes.SHOES:
        pygame.draw.circle(surface, COLOR_WHITE, (round(lx), round(ly)), int(2 * scale))

    pygame.draw.circle(surface, foot_color, (round(rx), round(ry)), foot_radius)
    if profile.shoes == Shoes.SHOES:
        pygame.draw.circle(surface, COLOR_WHITE, (round(rx), round(ry)), int(2 * scale))

    # 3. TORSO / SHOULDERS
    shoulder_ang = walker.angle + math.pi / 2.0
    s_len = 12.0 * scale
    sx1 = cx + math.cos(shoulder_ang) * s_len
    sy1 = cy + math.sin(shoulder_ang) * s_len
    sx2 = cx - math.cos(shoulder_ang) * s_len
    sy2 = cy - math.sin(shoulder_ang) * s_len

    torso_color = (
        jacket_col
        if profile.upperwear == Upperwear.JACKET_SHIRT
        else (shirt_col if profile.upperwear == Upperwear.SHIRT_ONLY else skin)
    )
    pygame.draw.line(surface, torso_color, (sx1, sy1), (sx2, sy2), int(10 * scale))

    # 4. HEAD
    pygame.draw.circle(surface, skin, (cx, cy), int(9 * scale))

    nose_x = cx + math.cos(walker.angle) * (11 * scale)
    nose_y = cy + math.sin(walker.angle) * (11 * scale)
    pygame.draw.circle(surface, skin, (round(nose_x), round(nose_y)), int(3 * scale))

    if profile.has_red_eyes():
        eye_left_ang = walker.angle - 0.4
        eye_right_ang = walker.angle + 0.4
        e1x = cx + math.cos(eye_left_ang) * (7 * scale)
        e1y = cy + math.sin(eye_left_ang) * (7 * scale)
        e2x = cx + math.cos(eye_right_ang) * (7 * scale)
        e2y = cy + math.sin(eye_right_ang) * (7 * scale)
        pygame.draw.circle(
            surface,
            COLOR_TOROMINO_GLOW,
            (round(e1x), round(e1y)),
            int(2 * scale),
        )
        pygame.draw.circle(
            surface,
            COLOR_TOROMINO_GLOW,
            (round(e2x), round(e2y)),
            int(2 * scale),
        )

    # 5. EQUIPPED ITEM IN HAND
    if profile.equipment != Equipment.NONE:
        hx = sx2 + math.cos(walker.angle) * (8 * scale)
        hy = sy2 + math.sin(walker.angle) * (8 * scale)
        if profile.equipment == Equipment.TOROMINOS_FINGER:
            pygame.draw.circle(
                surface,
                COLOR_TOROMINO_GLOW,
                (round(hx), round(hy)),
                int(5 * scale),
            )
        elif profile.equipment == Equipment.MERF_GUN:
            pygame.draw.circle(
                surface, COLOR_ORANGE, (round(hx), round(hy)), int(4 * scale)
            )
            pygame.draw.circle(
                surface, COLOR_BLUE, (round(hx), round(hy)), int(2 * scale)
            )
        elif profile.equipment == Equipment.BATON:
            pygame.draw.line(
                surface,
                COLOR_BLACK,
                (round(hx), round(hy)),
                (
                    round(hx + math.cos(walker.angle) * 10),
                    round(hy + math.sin(walker.angle) * 10),
                ),
                int(3 * scale),
            )
