"""Level Mode scene controller for all 20 stages, Plant Officer, and Level Select."""

import math

import pygame

from crossy.config import (
    COLOR_LIGHT_GRAY,
    COLOR_UI_ACCENT,
    COLOR_UI_BG,
    COLOR_UI_BORDER,
    COLOR_UI_HIGHLIGHT,
    COLOR_UI_PANEL,
    COLOR_UI_TEXT,
    COLOR_UI_WARNING,
    COLOR_WHITE,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)
from crossy.levels.definitions import LevelDefinition, create_all_levels
from crossy.levels.engine import LevelEngine
from crossy.models.profile import CharacterProfile, Shoes
from crossy.scenes.base import BaseScene
from crossy.views.level_view import draw_level_scene
from crossy.views.top_character import draw_top_character


class LevelScene(BaseScene):
    """Active Level Mode gameplay scene across 20 stages."""

    def __init__(
        self,
        profile: CharacterProfile,
        level_index: int = 0,
        all_levels: list[LevelDefinition] | None = None,
    ) -> None:
        self.profile = profile
        self.all_levels = all_levels or create_all_levels()
        self.level_index = max(0, min(len(self.all_levels) - 1, level_index))
        self.engine = LevelEngine(self.all_levels[self.level_index], self.profile)
        self.font_main = pygame.font.Font(None, 24)
        self.font_bold = pygame.font.Font(None, 28)
        self.font_small = pygame.font.Font(None, 20)
        self.switch_to_town: bool = False
        self.switch_to_customization: bool = False
        self.level_select_open: bool = False

    def load_level(self, index: int) -> None:
        """Loads a specific stage index (0 to 19)."""
        self.level_index = max(0, min(len(self.all_levels) - 1, index))
        self.engine = LevelEngine(self.all_levels[self.level_index], self.profile)

    def handle_events(self, events: list[pygame.event.Event]) -> None:
        for event in events:
            if event.type == pygame.KEYDOWN:
                # 1. When caught by Plant Officer
                if self.engine.is_caught:
                    if event.key == pygame.K_k:
                        self.engine.press_k_remove_shoes_and_restart()
                    elif event.key == pygame.K_ESCAPE:
                        self.switch_to_town = True
                    return

                # 2. When level is cleared
                if self.engine.is_cleared:
                    if event.key in (pygame.K_SPACE, pygame.K_RETURN):
                        if self.level_index < len(self.all_levels) - 1:
                            self.load_level(self.level_index + 1)
                        else:
                            self.switch_to_town = True
                    elif event.key == pygame.K_ESCAPE:
                        self.switch_to_town = True
                    return

                # 3. Level Select Menu toggle
                if self.level_select_open:
                    if event.key in (pygame.K_ESCAPE, pygame.K_l):
                        self.level_select_open = False
                    elif event.key in (pygame.K_UP, pygame.K_w):
                        self.load_level(self.level_index - 1)
                    elif event.key in (pygame.K_DOWN, pygame.K_s):
                        self.load_level(self.level_index + 1)
                    elif event.key in (pygame.K_LEFT, pygame.K_a):
                        self.load_level(self.level_index - 5)
                    elif event.key in (pygame.K_RIGHT, pygame.K_d):
                        self.load_level(self.level_index + 5)
                    elif event.key in (pygame.K_SPACE, pygame.K_RETURN):
                        self.level_select_open = False
                    return

                # 4. Standard Gameplay Keys
                if event.key in (pygame.K_ESCAPE,):
                    self.switch_to_town = True

                elif event.key in (pygame.K_c, pygame.K_TAB):
                    self.switch_to_customization = True

                elif event.key == pygame.K_l:
                    self.level_select_open = True

                elif event.key == pygame.K_k:
                    self.engine.press_k_remove_shoes_and_restart()

                elif event.key == pygame.K_r:
                    self.engine.restart_level()

                elif event.key == pygame.K_SPACE:
                    self.engine.press_space()

                # Turn / Rotate with WASD / Arrows
                elif event.key in (pygame.K_LEFT, pygame.K_a):
                    self.engine.turn(-math.pi / 8.0)
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    self.engine.turn(math.pi / 8.0)
                elif event.key in (pygame.K_UP, pygame.K_w):
                    self.engine.set_facing(
                        math.cos(self.engine.walker.angle),
                        math.sin(self.engine.walker.angle),
                    )
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    self.engine.turn(math.pi)

    def update(self, dt: float) -> None:
        self.engine.update(dt)

    def render(self, surface: pygame.Surface) -> None:
        draw_level_scene(surface, self.engine, self.font_main, self.font_bold)
        draw_top_character(self.profile, self.engine.walker, surface)
        self._render_hud(surface)
        if self.level_select_open:
            self._render_level_select(surface)

    def _render_hud(self, surface: pygame.Surface) -> None:
        hud_bar = pygame.Rect(0, 0, SCREEN_WIDTH, 36)
        pygame.draw.rect(surface, COLOR_UI_BG, hud_bar)
        pygame.draw.rect(surface, COLOR_UI_BORDER, hud_bar, 1)

        title_render = self.font_bold.render(
            self.engine.definition.title, True, COLOR_UI_HIGHLIGHT
        )
        surface.blit(title_render, (15, 7))

        foot_str = (
            "NEXT: LEFT FOOT"
            if self.engine.walker.current_foot == "left"
            else "NEXT: RIGHT FOOT"
        )
        foot_render = self.font_main.render(foot_str, True, COLOR_UI_ACCENT)
        surface.blit(foot_render, (440, 8))

        if self.profile.shoes == Shoes.BAREFOOT:
            shoe_str = "BAREFOOT (Grass Safe)"
            shoe_col = COLOR_UI_HIGHLIGHT
        else:
            shoe_str = "SHOES ON (Grass Danger)"
            shoe_col = COLOR_UI_WARNING
        shoe_render = self.font_small.render(shoe_str, True, shoe_col)
        surface.blit(shoe_render, (620, 10))

        ctrl_bar = pygame.Rect(0, SCREEN_HEIGHT - 38, SCREEN_WIDTH, 38)
        pygame.draw.rect(surface, COLOR_UI_BG, ctrl_bar)
        pygame.draw.rect(surface, COLOR_UI_BORDER, ctrl_bar, 1)

        if self.engine.status_message and self.engine.message_timer > 0.0:
            msg_text = self.font_main.render(
                self.engine.status_message, True, COLOR_UI_HIGHLIGHT
            )
            surface.blit(msg_text, (20, SCREEN_HEIGHT - 65))

        ctrl_text = (
            "SPACE: Step | A/D (or LEFT/RIGHT): Turn | R: Restart Level | "
            "K: Remove Shoes | L: Level Select | ESC: Town"
        )
        ctrl_render = self.font_small.render(ctrl_text, True, COLOR_UI_TEXT)
        surface.blit(ctrl_render, ctrl_render.get_rect(center=ctrl_bar.center))

    def _render_level_select(self, surface: pygame.Surface) -> None:
        """Draws modal for choosing any of the 20 levels."""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        surface.blit(overlay, (0, 0))

        box = pygame.Rect(80, 60, SCREEN_WIDTH - 160, SCREEN_HEIGHT - 120)
        pygame.draw.rect(surface, COLOR_UI_PANEL, box, border_radius=10)
        pygame.draw.rect(surface, COLOR_UI_HIGHLIGHT, box, 2, border_radius=10)

        t = self.font_bold.render("SELECT LEVEL (1 - 20)", True, COLOR_UI_HIGHLIGHT)
        surface.blit(t, t.get_rect(center=(box.centerx, box.top + 30)))

        for idx, lvl in enumerate(self.all_levels):
            col = idx % 5
            row = idx // 5
            btn_x = box.left + 35 + col * 115
            btn_y = box.top + 70 + row * 75
            btn_rect = pygame.Rect(btn_x, btn_y, 105, 60)

            is_sel = idx == self.level_index
            bg_col = (70, 80, 110) if is_sel else (35, 38, 50)
            b_col = COLOR_UI_HIGHLIGHT if is_sel else COLOR_UI_BORDER

            pygame.draw.rect(surface, bg_col, btn_rect, border_radius=6)
            pygame.draw.rect(
                surface, b_col, btn_rect, 2 if is_sel else 1, border_radius=6
            )

            num_txt = self.font_bold.render(f"LVL {lvl.number}", True, COLOR_WHITE)
            surface.blit(
                num_txt,
                num_txt.get_rect(center=(btn_rect.centerx, btn_rect.top + 20)),
            )

            sub_txt = "PLANT BOSS" if lvl.has_plant_officer else "STAGE"
            sub_col = COLOR_UI_WARNING if lvl.has_plant_officer else COLOR_LIGHT_GRAY
            sub_render = self.font_small.render(sub_txt, True, sub_col)
            surface.blit(
                sub_render,
                sub_render.get_rect(center=(btn_rect.centerx, btn_rect.top + 42)),
            )

        inst = self.font_small.render(
            "WASD / ARROWS: Choose Stage | SPACE/ENTER: Play | ESC: Close",
            True,
            COLOR_WHITE,
        )
        surface.blit(inst, inst.get_rect(center=(box.centerx, box.bottom - 25)))
