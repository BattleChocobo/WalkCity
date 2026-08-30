"""Level Mode game physics, foot wall collision, and Plant Officer capture logic."""

import pygame

from crossy.levels.definitions import LevelDefinition
from crossy.models.profile import CharacterProfile, Shoes
from crossy.models.top_walker import TopDownWalkerState


class LevelEngine:
    """Simulates top-down walking, foot spin physics, and stage rules."""

    def __init__(self, definition: LevelDefinition, profile: CharacterProfile) -> None:
        self.definition = definition
        self.profile = profile
        self.walker = TopDownWalkerState(
            x=definition.spawn_x,
            y=definition.spawn_y,
            angle=definition.spawn_angle,
        )
        self.is_caught: bool = False
        self.caught_message: str = ""
        self.is_cleared: bool = False
        self.status_message: str = definition.hint
        self.message_timer: float = 3.0

    def turn(self, delta_angle: float) -> None:
        """Rotates the character if not caught."""
        if not self.is_caught:
            self.walker.rotate(delta_angle)

    def set_facing(self, dx: float, dy: float) -> None:
        """Sets direction vector."""
        if not self.is_caught:
            self.walker.set_facing_direction(dx, dy)

    def press_space(self) -> str:
        """Handles space step forward with wall and foot collision checks."""
        if self.is_caught:
            return "locked"

        step_type, idx, idy = self.walker.press_space(step_dist=22.0)
        if step_type == "stood_up":
            self.status_message = "Stood back up! Ready to walk."
            self.message_timer = 2.0
            return step_type

        # Intended target position
        target_x = self.walker.x + idx
        target_y = self.walker.y + idy

        # Check body collision against walls
        body_rect = pygame.Rect(target_x - 12, target_y - 12, 24, 24)
        wall_hit = any(body_rect.colliderect(w) for w in self.definition.walls)

        if not wall_hit:
            self.walker.x = target_x
            self.walker.y = target_y
        else:
            self.status_message = "Body bumped wall! Step blocked."
            self.message_timer = 1.5

        # Check left foot collision against walls
        lx, ly = self.walker.get_left_foot_pos()
        left_foot_rect = pygame.Rect(lx - 5, ly - 5, 10, 10)
        if any(left_foot_rect.colliderect(w) for w in self.definition.walls):
            self.walker.flip_left_foot()
            self.status_message = "Left foot hit wall and spun to other side!"
            self.message_timer = 2.0

        # Check right foot collision against walls
        rx, ry = self.walker.get_right_foot_pos()
        right_foot_rect = pygame.Rect(rx - 5, ry - 5, 10, 10)
        if any(right_foot_rect.colliderect(w) for w in self.definition.walls):
            self.walker.flip_right_foot()
            self.status_message = "Right foot hit wall and spun to other side!"
            self.message_timer = 2.0

        # Check grass & Plant Officer capture on Level 10
        self._check_grass_rules()

        # Check level completion goal
        curr_body_rect = pygame.Rect(self.walker.x - 12, self.walker.y - 12, 24, 24)
        if curr_body_rect.colliderect(self.definition.goal_rect):
            self.is_cleared = True
            self.status_message = (
                f"LEVEL {self.definition.number} CLEARED! "
                "Press SPACE/ENTER to continue!"
            )
            self.message_timer = 999.0

        return step_type

    def _check_grass_rules(self) -> None:
        """Enforces Level 10 Plant Officer grass rules for footwear."""
        if not self.definition.has_plant_officer or self.is_caught:
            return

        lx, ly = self.walker.get_left_foot_pos()
        rx, ry = self.walker.get_right_foot_pos()
        left_foot_rect = pygame.Rect(lx - 4, ly - 4, 8, 8)
        right_foot_rect = pygame.Rect(rx - 4, ry - 4, 8, 8)
        body_rect = pygame.Rect(self.walker.x - 10, self.walker.y - 10, 20, 20)

        left_on_grass = any(
            left_foot_rect.colliderect(g) for g in self.definition.grass_zones
        )
        right_on_grass = any(
            right_foot_rect.colliderect(g) for g in self.definition.grass_zones
        )
        body_on_grass = any(
            body_rect.colliderect(g) for g in self.definition.grass_zones
        )

        if left_on_grass or right_on_grass or body_on_grass:
            if self.profile.shoes == Shoes.SHOES:
                # Caught by Plant Officer!
                self.is_caught = True
                self.caught_message = (
                    "CAUGHT BY PLANT OFFICER!\n"
                    "Shoes are strictly forbidden on grass!\n"
                    "Press [K] to remove shoes and restart level barefoot!"
                )

    def press_k_remove_shoes_and_restart(self) -> bool:
        """Removes shoes to become barefoot and restarts the level."""
        if self.is_caught or self.definition.has_plant_officer:
            self.profile.shoes = Shoes.BAREFOOT
            self.restart_level()
            self.status_message = (
                "Removed shoes! You are now BAREFOOT. Safe to walk on grass!"
            )
            self.message_timer = 4.0
            return True
        return False

    def restart_level(self) -> None:
        """Resets character position, posture, and capture state."""
        self.walker.x = self.definition.spawn_x
        self.walker.y = self.definition.spawn_y
        self.walker.angle = self.definition.spawn_angle
        self.walker.left_flipped = False
        self.walker.right_flipped = False
        self.walker.is_flopped = False
        self.walker.current_foot = "left"
        self.is_caught = False
        self.is_cleared = False
        self.caught_message = ""

    def update(self, dt: float) -> None:
        """Updates animation and message timers."""
        self.walker.update(dt)
        if self.message_timer > 0.0:
            self.message_timer = max(0.0, self.message_timer - dt)
