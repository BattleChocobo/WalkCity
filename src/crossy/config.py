"""Configuration constants for Cross the Chicken's Road."""

# Display settings
SCREEN_WIDTH: int = 640
SCREEN_HEIGHT: int = 480
GRID_SIZE: int = 32
FPS: int = 60

# Color Palette (Galaga / Namco 16-Bit Style)
COLOR_BACKGROUND: tuple[int, int, int] = (0, 0, 0)  # Pitch Black
COLOR_PLAYER: tuple[int, int, int] = (0, 255, 255)  # Electric Cyan
COLOR_PLAYER_ALT: tuple[int, int, int] = (255, 255, 255)  # Pure White
COLOR_ENEMY_MINION: tuple[int, int, int] = (255, 0, 0)  # Vibrant Red
COLOR_ENEMY_BOSS: tuple[int, int, int] = (170, 0, 170)  # Magenta
COLOR_PROJECTILE: tuple[int, int, int] = (255, 255, 0)  # Bright Yellow
COLOR_HUD_TEXT: tuple[int, int, int] = (255, 255, 255)  # Pure White
COLOR_STAR_DIM: tuple[int, int, int] = (85, 85, 85)  # Dark Gray
COLOR_STAR_BRIGHT: tuple[int, int, int] = (170, 170, 170)  # Light Gray
COLOR_ROAD: tuple[int, int, int] = (20, 20, 20)  # Dark Gray Road
COLOR_RIVER: tuple[int, int, int] = (0, 0, 80)  # Deep Blue River
COLOR_LOG: tuple[int, int, int] = (120, 70, 20)  # Brown Log

# Gameplay Constants
PLAYER_SPEED: float = 200.0
MONSTER_SPEED: float = 40.0
