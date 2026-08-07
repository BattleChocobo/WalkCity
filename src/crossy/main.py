"""Main entry point for Cross the Chicken's Road."""

import sys

import pygame

from crossy.config import FPS, SCREEN_HEIGHT, SCREEN_WIDTH
from crossy.scenes import PlayScene


def main() -> None:
    """Main game initialization and execution loop."""
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Cross the Chicken's Road")
    clock = pygame.time.Clock()

    scene = PlayScene()

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0
        events = pygame.event.get()

        for event in events:
            if event.type == pygame.QUIT:
                running = False

        scene.handle_events(events)
        scene.update(dt)
        scene.render(screen)
        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
