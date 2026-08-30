"""Level definitions, geometry, and obstacle layouts for all 20 levels."""

import math
from dataclasses import dataclass, field

import pygame

from crossy.config import SCREEN_HEIGHT, SCREEN_WIDTH


@dataclass
class LevelDefinition:
    """Stores full geometry and configuration for a Level Mode stage."""

    number: int
    title: str
    spawn_x: float
    spawn_y: float
    spawn_angle: float
    walls: list[pygame.Rect] = field(default_factory=list)
    grass_zones: list[pygame.Rect] = field(default_factory=list)
    has_plant_officer: bool = False
    plant_officer_pos: tuple[float, float] = (0.0, 0.0)
    goal_rect: pygame.Rect = field(
        default_factory=lambda: pygame.Rect(720, 260, 50, 80)
    )
    hint: str = "Space: Step | WASD: Turn | Wall hits spin feet!"


def create_all_levels() -> list[LevelDefinition]:
    """Generates all 20 Level Mode definitions with authentic retro geometry."""
    levels: list[LevelDefinition] = []

    def _border_walls() -> list[pygame.Rect]:
        return [
            pygame.Rect(0, 0, SCREEN_WIDTH, 20),
            pygame.Rect(0, SCREEN_HEIGHT - 20, SCREEN_WIDTH, 20),
            pygame.Rect(0, 0, 20, SCREEN_HEIGHT),
            pygame.Rect(SCREEN_WIDTH - 20, 0, 20, SCREEN_HEIGHT),
        ]

    # LEVEL 1: Straight Hallway
    w1 = _border_walls() + [
        pygame.Rect(180, 20, 40, 200),
        pygame.Rect(180, 360, 40, 220),
        pygame.Rect(420, 20, 40, 220),
        pygame.Rect(420, 360, 40, 220),
    ]
    levels.append(
        LevelDefinition(
            number=1,
            title="Level 1: Straight Pathway",
            spawn_x=80.0,
            spawn_y=300.0,
            spawn_angle=0.0,
            walls=w1,
            goal_rect=pygame.Rect(700, 260, 60, 80),
            hint="Press SPACE to walk. Your open legs rotate with WASD!",
        )
    )

    # LEVEL 2: The L-Turn
    w2 = _border_walls() + [
        pygame.Rect(150, 150, 300, 30),
        pygame.Rect(150, 150, 30, 300),
        pygame.Rect(280, 280, 250, 30),
        pygame.Rect(500, 150, 30, 160),
    ]
    levels.append(
        LevelDefinition(
            number=2,
            title="Level 2: The L-Turn Corner",
            spawn_x=80.0,
            spawn_y=80.0,
            spawn_angle=0.0,
            walls=w2,
            goal_rect=pygame.Rect(680, 450, 80, 80),
            hint="Careful around corners! If a foot hits a wall, it flips sides.",
        )
    )

    # LEVEL 3: Zig-Zag Alley
    w3 = _border_walls() + [
        pygame.Rect(180, 20, 30, 380),
        pygame.Rect(360, 180, 30, 400),
        pygame.Rect(540, 20, 30, 380),
    ]
    levels.append(
        LevelDefinition(
            number=3,
            title="Level 3: Zig-Zag Alley",
            spawn_x=90.0,
            spawn_y=90.0,
            spawn_angle=math.pi / 2.0,
            walls=w3,
            goal_rect=pygame.Rect(680, 90, 80, 80),
            hint="Turn before stepping to guide your feet through the gaps!",
        )
    )

    # LEVEL 4: Narrow Slit
    w4 = _border_walls() + [
        pygame.Rect(240, 20, 60, 240),
        pygame.Rect(240, 340, 60, 240),
        pygame.Rect(480, 20, 60, 220),
        pygame.Rect(480, 360, 60, 220),
    ]
    levels.append(
        LevelDefinition(
            number=4,
            title="Level 4: Narrow Slit",
            spawn_x=90.0,
            spawn_y=300.0,
            spawn_angle=0.0,
            walls=w4,
            goal_rect=pygame.Rect(680, 260, 70, 80),
            hint="Squeeze through the middle! Feet bounce and spin on walls.",
        )
    )

    # LEVEL 5: Pillar Hall
    w5 = _border_walls() + [
        pygame.Rect(200, 120, 60, 60),
        pygame.Rect(200, 380, 60, 60),
        pygame.Rect(380, 250, 60, 60),
        pygame.Rect(540, 120, 60, 60),
        pygame.Rect(540, 380, 60, 60),
    ]
    levels.append(
        LevelDefinition(
            number=5,
            title="Level 5: Pillar Hall",
            spawn_x=80.0,
            spawn_y=300.0,
            spawn_angle=0.0,
            walls=w5,
            goal_rect=pygame.Rect(700, 260, 60, 80),
            hint="Weave between the square pillars without bumping your feet.",
        )
    )

    # LEVEL 6: Winding Corridor
    w6 = _border_walls() + [
        pygame.Rect(140, 120, 500, 30),
        pygame.Rect(140, 260, 500, 30),
        pygame.Rect(140, 400, 500, 30),
    ]
    levels.append(
        LevelDefinition(
            number=6,
            title="Level 6: Winding Corridor",
            spawn_x=70.0,
            spawn_y=70.0,
            spawn_angle=0.0,
            walls=w6,
            goal_rect=pygame.Rect(700, 480, 60, 80),
            hint="Follow the long corridors across the stage.",
        )
    )

    # LEVEL 7: Split Fork
    w7 = _border_walls() + [
        pygame.Rect(200, 240, 240, 120),
        pygame.Rect(520, 100, 40, 400),
    ]
    levels.append(
        LevelDefinition(
            number=7,
            title="Level 7: The Split Fork",
            spawn_x=80.0,
            spawn_y=300.0,
            spawn_angle=0.0,
            walls=w7,
            goal_rect=pygame.Rect(680, 260, 70, 80),
            hint="Choose upper or lower path around the central block.",
        )
    )

    # LEVEL 8: Double Chicanes
    w8 = _border_walls() + [
        pygame.Rect(160, 20, 40, 280),
        pygame.Rect(280, 280, 40, 300),
        pygame.Rect(420, 20, 40, 280),
        pygame.Rect(540, 280, 40, 300),
    ]
    levels.append(
        LevelDefinition(
            number=8,
            title="Level 8: Double Chicanes",
            spawn_x=80.0,
            spawn_y=100.0,
            spawn_angle=0.0,
            walls=w8,
            goal_rect=pygame.Rect(690, 100, 70, 80),
            hint="Slalom through each gate cleanly!",
        )
    )

    # LEVEL 9: Slalom Course
    w9 = _border_walls() + [
        pygame.Rect(180, 100, 50, 180),
        pygame.Rect(180, 380, 50, 180),
        pygame.Rect(360, 20, 50, 180),
        pygame.Rect(360, 300, 50, 180),
        pygame.Rect(540, 100, 50, 180),
        pygame.Rect(540, 380, 50, 180),
    ]
    levels.append(
        LevelDefinition(
            number=9,
            title="Level 9: The Slalom Course",
            spawn_x=80.0,
            spawn_y=300.0,
            spawn_angle=0.0,
            walls=w9,
            goal_rect=pygame.Rect(700, 260, 60, 80),
            hint="Final training before the Plant Officer garden!",
        )
    )

    # LEVEL 10: THE FORBIDDEN PLANT GARDEN (PLANT OFFICER BOSS)
    w10 = _border_walls() + [
        pygame.Rect(160, 20, 20, 180),
        pygame.Rect(160, 400, 20, 180),
        pygame.Rect(600, 20, 20, 180),
        pygame.Rect(600, 400, 20, 180),
    ]
    grass10 = [
        pygame.Rect(180, 20, 420, 560),
    ]
    levels.append(
        LevelDefinition(
            number=10,
            title="Level 10: The Plant Officer's Forbidden Garden",
            spawn_x=80.0,
            spawn_y=300.0,
            spawn_angle=0.0,
            walls=w10,
            grass_zones=grass10,
            has_plant_officer=True,
            plant_officer_pos=(390.0, 300.0),
            goal_rect=pygame.Rect(700, 260, 60, 80),
            hint="RULE: NO SHOES ON GRASS! Barefoot players can walk across freely!",
        )
    )

    # LEVEL 11: The Spiral Maze
    w11 = _border_walls() + [
        pygame.Rect(120, 100, 540, 30),
        pygame.Rect(630, 100, 30, 380),
        pygame.Rect(200, 450, 460, 30),
        pygame.Rect(200, 200, 30, 280),
        pygame.Rect(200, 200, 360, 30),
        pygame.Rect(530, 200, 30, 180),
        pygame.Rect(290, 350, 270, 30),
    ]
    levels.append(
        LevelDefinition(
            number=11,
            title="Level 11: The Spiral Maze",
            spawn_x=60.0,
            spawn_y=60.0,
            spawn_angle=0.0,
            walls=w11,
            goal_rect=pygame.Rect(380, 270, 80, 50),
            hint="Follow the inward spiral right into the central chamber!",
        )
    )

    # LEVEL 12: Precision Gateways
    w12 = _border_walls() + [
        pygame.Rect(160, 20, 30, 230),
        pygame.Rect(160, 350, 30, 230),
        pygame.Rect(320, 100, 30, 380),
        pygame.Rect(480, 20, 30, 230),
        pygame.Rect(480, 350, 30, 230),
        pygame.Rect(620, 100, 30, 380),
    ]
    levels.append(
        LevelDefinition(
            number=12,
            title="Level 12: Precision Gateways",
            spawn_x=70.0,
            spawn_y=290.0,
            spawn_angle=0.0,
            walls=w12,
            goal_rect=pygame.Rect(710, 260, 60, 80),
            hint="Tight clearances! Spin your feet strategically to slip through.",
        )
    )

    # LEVEL 13: Staggered Teeth
    w13 = _border_walls() + [
        pygame.Rect(180, 20, 40, 180),
        pygame.Rect(280, 380, 40, 200),
        pygame.Rect(380, 20, 40, 180),
        pygame.Rect(480, 380, 40, 200),
        pygame.Rect(580, 20, 40, 180),
    ]
    levels.append(
        LevelDefinition(
            number=13,
            title="Level 13: Staggered Teeth",
            spawn_x=80.0,
            spawn_y=300.0,
            spawn_angle=0.0,
            walls=w13,
            goal_rect=pygame.Rect(700, 300, 60, 80),
            hint="Teeth block alternating top and bottom paths.",
        )
    )

    # LEVEL 14: Pinball Alley
    w14 = _border_walls() + [
        pygame.Rect(160, 150, 60, 60),
        pygame.Rect(160, 380, 60, 60),
        pygame.Rect(300, 260, 60, 60),
        pygame.Rect(440, 150, 60, 60),
        pygame.Rect(440, 380, 60, 60),
        pygame.Rect(580, 260, 60, 60),
    ]
    levels.append(
        LevelDefinition(
            number=14,
            title="Level 14: Pinball Alley",
            spawn_x=70.0,
            spawn_y=300.0,
            spawn_angle=0.0,
            walls=w14,
            goal_rect=pygame.Rect(700, 260, 60, 80),
            hint="Bounce your rotating feet off obstacles like pinball paddles!",
        )
    )

    # LEVEL 15: Crossroad Labyrinth
    w15 = _border_walls() + [
        pygame.Rect(180, 120, 180, 30),
        pygame.Rect(180, 120, 30, 240),
        pygame.Rect(420, 120, 180, 30),
        pygame.Rect(570, 120, 30, 240),
        pygame.Rect(180, 440, 420, 30),
    ]
    levels.append(
        LevelDefinition(
            number=15,
            title="Level 15: Crossroad Labyrinth",
            spawn_x=80.0,
            spawn_y=280.0,
            spawn_angle=0.0,
            walls=w15,
            goal_rect=pygame.Rect(690, 260, 70, 80),
            hint="Cross the central hub to reach the eastern portal.",
        )
    )

    # LEVEL 16: Diamond Chambers
    w16 = _border_walls() + [
        pygame.Rect(200, 100, 40, 140),
        pygame.Rect(200, 360, 40, 140),
        pygame.Rect(360, 220, 80, 160),
        pygame.Rect(520, 100, 40, 140),
        pygame.Rect(520, 360, 40, 140),
    ]
    levels.append(
        LevelDefinition(
            number=16,
            title="Level 16: Diamond Chambers",
            spawn_x=70.0,
            spawn_y=300.0,
            spawn_angle=0.0,
            walls=w16,
            goal_rect=pygame.Rect(700, 260, 60, 80),
            hint="Navigate around the diamond center block.",
        )
    )

    # LEVEL 17: Serpentine Gauntlet
    w17 = _border_walls() + [
        pygame.Rect(150, 20, 30, 440),
        pygame.Rect(280, 140, 30, 440),
        pygame.Rect(410, 20, 30, 440),
        pygame.Rect(540, 140, 30, 440),
    ]
    levels.append(
        LevelDefinition(
            number=17,
            title="Level 17: Serpentine Gauntlet",
            spawn_x=70.0,
            spawn_y=80.0,
            spawn_angle=math.pi / 2.0,
            walls=w17,
            goal_rect=pygame.Rect(680, 80, 80, 70),
            hint="Deep serpent bends test your foot rotation stamina.",
        )
    )

    # LEVEL 18: Twin Corridors
    w18 = _border_walls() + [
        pygame.Rect(120, 270, 540, 40),
        pygame.Rect(240, 100, 40, 170),
        pygame.Rect(480, 310, 40, 170),
    ]
    levels.append(
        LevelDefinition(
            number=18,
            title="Level 18: Twin Corridors",
            spawn_x=60.0,
            spawn_y=160.0,
            spawn_angle=0.0,
            walls=w18,
            goal_rect=pygame.Rect(700, 420, 60, 80),
            hint="Choose your corridor carefully and switch at the gap.",
        )
    )

    # LEVEL 19: Grand S-Bend
    w19 = _border_walls() + [
        pygame.Rect(160, 140, 460, 30),
        pygame.Rect(160, 140, 30, 220),
        pygame.Rect(160, 360, 460, 30),
        pygame.Rect(590, 360, 30, 160),
    ]
    levels.append(
        LevelDefinition(
            number=19,
            title="Level 19: The Grand S-Bend",
            spawn_x=70.0,
            spawn_y=70.0,
            spawn_angle=0.0,
            walls=w19,
            goal_rect=pygame.Rect(700, 480, 60, 80),
            hint="One long unbroken curve. Keep your footing aligned!",
        )
    )

    # LEVEL 20: Citadel of Walking
    w20 = _border_walls() + [
        pygame.Rect(140, 80, 30, 440),
        pygame.Rect(240, 80, 320, 30),
        pygame.Rect(240, 490, 320, 30),
        pygame.Rect(340, 180, 30, 240),
        pygame.Rect(440, 180, 120, 30),
        pygame.Rect(440, 390, 120, 30),
        pygame.Rect(620, 80, 30, 440),
    ]
    levels.append(
        LevelDefinition(
            number=20,
            title="Level 20: The Master Walker Citadel",
            spawn_x=60.0,
            spawn_y=300.0,
            spawn_angle=0.0,
            walls=w20,
            goal_rect=pygame.Rect(700, 260, 60, 80),
            hint="Complete the Citadel to earn the Walking Crown!",
        )
    )

    return levels
