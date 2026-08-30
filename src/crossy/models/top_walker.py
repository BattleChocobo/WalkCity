"""Top-down walker model for Level Mode with rotating open legs and foot collisions."""

import math
from dataclasses import dataclass


@dataclass
class TopDownWalkerState:
    """State for top-down rotating character with spread legs in Level Mode."""

    x: float = 100.0
    y: float = 300.0
    angle: float = 0.0  # Radians, 0 points East/Right
    leg_length: float = 22.0
    base_spread: float = math.pi / 4.0  # 45 degrees
    left_flipped: bool = False
    right_flipped: bool = False
    left_spin_anim: float = 0.0
    right_spin_anim: float = 0.0
    current_foot: str = "left"  # "left" or "right"
    is_flopped: bool = False
    step_anim: float = 0.0
    total_steps: int = 0

    def rotate(self, delta_angle: float) -> None:
        """Rotates the character facing angle."""
        self.angle = (self.angle + delta_angle) % (2.0 * math.pi)

    def set_facing_direction(self, dx: float, dy: float) -> None:
        """Sets facing angle directly from movement vector."""
        if dx != 0.0 or dy != 0.0:
            self.angle = math.atan2(dy, dx)

    def get_left_leg_angle(self) -> float:
        """Computes current angle of left leg relative to world."""
        offset = self.base_spread if not self.left_flipped else -self.base_spread
        return self.angle - offset

    def get_right_leg_angle(self) -> float:
        """Computes current angle of right leg relative to world."""
        offset = self.base_spread if not self.right_flipped else -self.base_spread
        return self.angle + offset

    def get_left_foot_pos(self) -> tuple[float, float]:
        """Returns world coordinate of left foot."""
        leg_ang = self.get_left_leg_angle()
        return (
            self.x + math.cos(leg_ang) * self.leg_length,
            self.y + math.sin(leg_ang) * self.leg_length,
        )

    def get_right_foot_pos(self) -> tuple[float, float]:
        """Returns world coordinate of right foot."""
        leg_ang = self.get_right_leg_angle()
        return (
            self.x + math.cos(leg_ang) * self.leg_length,
            self.y + math.sin(leg_ang) * self.leg_length,
        )

    def flip_left_foot(self) -> None:
        """Spins left leg to the other side upon wall hit."""
        self.left_flipped = not self.left_flipped
        self.left_spin_anim = 1.0

    def flip_right_foot(self) -> None:
        """Spins right leg to the other side upon wall hit."""
        self.right_flipped = not self.right_flipped
        self.right_spin_anim = 1.0

    def press_space(self, step_dist: float = 22.0) -> tuple[str, float, float]:
        """Takes an alternating step forward along the facing angle.

        Returns (step_type, intended_dx, intended_dy).
        """
        if self.is_flopped:
            self.is_flopped = False
            return ("stood_up", 0.0, 0.0)

        self.step_anim = 1.0
        self.total_steps += 1
        stepped = "stepped_left" if self.current_foot == "left" else "stepped_right"
        self.current_foot = "right" if self.current_foot == "left" else "left"

        idx = math.cos(self.angle) * step_dist
        idy = math.sin(self.angle) * step_dist
        return (stepped, idx, idy)

    def press_flop(self) -> str:
        """Flops down."""
        self.is_flopped = True
        return "flopped"

    def update(self, dt: float) -> None:
        """Updates animation timers."""
        if self.step_anim > 0.0:
            self.step_anim = max(0.0, self.step_anim - dt * 4.0)
        if self.left_spin_anim > 0.0:
            self.left_spin_anim = max(0.0, self.left_spin_anim - dt * 5.0)
        if self.right_spin_anim > 0.0:
            self.right_spin_anim = max(0.0, self.right_spin_anim - dt * 5.0)
