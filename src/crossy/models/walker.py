"""Walker state machine for walking mechanics, step alternation, and flopping."""

from dataclasses import dataclass


@dataclass
class WalkerState:
    """State tracking for step alternation, flopping, and body posture."""

    current_foot: str = "left"  # "left" or "right"
    is_flopped: bool = False
    facing_dx: int = 0
    facing_dy: int = 1  # Default facing down
    step_animation: float = 0.0  # 0.0 to 1.0 interpolation for visual stride
    total_steps: int = 0
    stride_distance: float = 24.0

    def press_space(self) -> str:
        """Handles Space key press.

        - If flopped: stands up.
        - If standing: takes a step with current_foot and alternates to other foot.
        """
        if self.is_flopped:
            self.is_flopped = False
            return "stood_up"

        self.step_animation = 1.0
        self.total_steps += 1

        # Alternate foot
        if self.current_foot == "left":
            self.current_foot = "right"
            return "stepped_left"
        else:
            self.current_foot = "left"
            return "stepped_right"

    def press_flop(self) -> str:
        """Handles R key press to flop onto ground."""
        self.is_flopped = True
        self.step_animation = 0.0
        return "flopped"

    def set_facing(self, dx: int, dy: int) -> None:
        """Sets the walking direction."""
        if dx != 0 or dy != 0:
            self.facing_dx = dx
            self.facing_dy = dy

    def update(self, dt: float) -> None:
        """Updates animation decay."""
        if self.step_animation > 0.0:
            self.step_animation = max(0.0, self.step_animation - dt * 4.0)
