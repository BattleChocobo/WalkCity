"""Main entry point for Walking Privileges Granted."""

import sys

import pygame

from crossy.config import FPS, SCREEN_HEIGHT, SCREEN_WIDTH
from crossy.entities import PlayerEntity
from crossy.scenes import BaseScene, CustomizationScene, LevelScene, TownPlayScene


def main() -> None:
    """Main game loop and scene state manager."""
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Walking Privileges Granted")
    clock = pygame.time.Clock()

    player = PlayerEntity(400.0, 300.0)
    current_scene: BaseScene = TownPlayScene(player)
    last_game_scene: str = "town"

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0
        events = pygame.event.get()

        for event in events:
            if event.type == pygame.QUIT:
                running = False

        # Scene management
        current_scene.handle_events(events)
        current_scene.update(dt)

        # Transition checks
        if isinstance(current_scene, TownPlayScene):
            if current_scene.switch_to_customization:
                current_scene.switch_to_customization = False
                last_game_scene = "town"
                current_scene = CustomizationScene(player)
            elif current_scene.switch_to_level_mode:
                current_scene.switch_to_level_mode = False
                current_scene = LevelScene(player.profile, level_index=0)

        elif isinstance(current_scene, LevelScene):
            if current_scene.switch_to_customization:
                current_scene.switch_to_customization = False
                last_game_scene = "level"
                current_scene = CustomizationScene(player)
            elif current_scene.switch_to_town:
                current_scene.switch_to_town = False
                current_scene = TownPlayScene(player)

        elif isinstance(current_scene, CustomizationScene):
            if current_scene.exit_to_town:
                current_scene.exit_to_town = False
                if last_game_scene == "level":
                    current_scene = LevelScene(player.profile, level_index=0)
                else:
                    current_scene = TownPlayScene(player)

        current_scene.render(screen)
        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
