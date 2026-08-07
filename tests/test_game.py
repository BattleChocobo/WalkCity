"""Unit tests for player, monster entities, and input handling."""

import pygame

from crossy.entities import Monster, Player
from crossy.scenes import PlayScene


def test_player_initialization_and_movement() -> None:
    """Test player starting position and grid movement."""
    player = Player(100.0, 100.0)
    assert player.rect.center == (100, 100)

    player.move(32.0, -32.0)
    assert player.rect.center == (132, 68)


def test_monster_upward_movement() -> None:
    """Test monster upward position updates."""
    monster = Monster(100.0, 200.0)
    monster.update(dt=1.0, speed=20.0)
    assert monster.rect.center == (100, 180)


def test_wasd_movement_events() -> None:
    """Test scene handles WASD movement keys."""
    scene = PlayScene()
    start_center = scene.player.rect.center

    # Press W key (move up)
    w_event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_w)
    scene.handle_events([w_event])
    assert scene.player.rect.center == (start_center[0], start_center[1] - 32)
