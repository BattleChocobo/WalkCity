# Pygame Testing Guide

Testing a graphical application written in Pygame can be challenging because games depend on hardware displays, timers, audio devices, and real-time input. 

This document details best practices for decoupling game logic from rendering, running automated tests in **headless mode**, and using `pytest` with mocking strategies.

---

## 1. Golden Rules of Game Testing

1. **Test Logic, Not Graphics:** Do not test if a pixel rendered correctly on screen. Test position updates, state transitions, mathematical calculations, and collision boundaries.
2. **Decouple Input from Execution:** Game entities should respond to vector/state parameters rather than directly querying `pygame.key.get_pressed()`.
3. **Headless Execution in CI/CD:** Ensure all tests pass in environments without an attached monitor or audio device (such as GitHub Actions or Docker).

---

## 2. Setting Up Headless Pygame Environment

Use `os.environ` inside your `conftest.py` file to force Pygame into dummy/headless mode before initializing modules.

### `tests/conftest.py`
```python
import os
import pytest
import pygame

# Set dummy drivers BEFORE initializing Pygame
os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"


@pytest.fixture(scope="session", autouse=True)
def dummy_pygame_display():
    """Initializes Pygame with a dummy display surface for unit testing."""
    pygame.init()
    surface = pygame.display.set_mode((1, 1))
    yield surface
    pygame.quit()
```

---

## 3. Decoupling Logic (Testing Pure Functions)

### ❌ Hard-to-Test Pattern
```python
class Car(pygame.sprite.Sprite):
    def update(self) -> None:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.x -= 5
```
*Problem:* You cannot unit test `Car.update()` without simulating actual keyboard events or monkeypatching Pygame's global key state.

### ✅ Easily Testable Pattern
```python
class Car(pygame.sprite.Sprite):
    def __init__(self, x: float, y: float, speed: float = 100.0) -> None:
        super().__init__()
        self.rect = pygame.Rect(x, y, 32, 32)
        self.pos_x = float(x)
        self.speed = speed

    def move_horizontal(self, direction: float, dt: float) -> None:
        """Moves car horizontally based on direction scalar (-1.0 to 1.0)."""
        self.pos_x += direction * self.speed * dt
        self.rect.x = round(self.pos_x)
```

### Unit Test (`tests/unit/test_car.py`)
```python
def test_car_move_right():
    car = Car(x=10.0, y=0.0, speed=100.0)
    
    # Simulate moving right (+1.0 direction) for 0.5 seconds
    car.move_horizontal(direction=1.0, dt=0.5)
    
    assert car.pos_x == 60.0
    assert car.rect.x == 60
```

---

## 4. Mocking Pygame Calls with `pytest-mock`

When testing methods that invoke display updates or audio playback, use `pytest-mock` (`mocker`) to stub out Pygame calls.

```python
def test_sound_effect_trigger(mocker):
    # Mock pygame.mixer.Sound to avoid loading real audio files
    mock_sound = mocker.patch("pygame.mixer.Sound")
    
    player_score = ScoreManager()
    player_score.add_points(100)
    
    # Verify sound played
    mock_sound.return_value.play.assert_called_once()
```

---

## 5. Testing Collisions & Physics

Pygame `Rect` objects are pure math constructs and do not require rendering to test.

```python
import pytest
import pygame


def test_player_obstacle_collision():
    player_rect = pygame.Rect(10, 10, 20, 20)
    obstacle_rect = pygame.Rect(25, 10, 20, 20)

    # Assert initial collision check returns True (rects overlap from x=25 to x=30)
    assert player_rect.colliderect(obstacle_rect) is True

    # Move player left away from obstacle
    player_rect.x = 0
    assert player_rect.colliderect(obstacle_rect) is False
```

---

## 6. Running Tests with `uv`

Execute the test suite with verbose output:

```bash
uv run pytest -v
```

Generate coverage reports:
```bash
uv add --dev pytest-cov
uv run pytest --cov=src/crossy tests/
```
