"""Scene management and gameplay scenes for Walking Privileges Granted."""

import math

import pygame

from crossy.config import (
    COLOR_BLACK,
    COLOR_BLUE,
    COLOR_BROWN,
    COLOR_CHEF_WHITE,
    COLOR_CYAN,
    COLOR_DARK_GRAY,
    COLOR_DARK_JEANS,
    COLOR_GREEN,
    COLOR_JEANS_BLUE,
    COLOR_JUDGE_BLACK,
    COLOR_LIGHT_GRAY,
    COLOR_PINK_BOXERS,
    COLOR_POISON_GREEN,
    COLOR_POISON_PURPLE,
    COLOR_PURPLE,
    COLOR_RED,
    COLOR_SKIN_ALIEN,
    COLOR_SKIN_DARK,
    COLOR_SKIN_PALE,
    COLOR_SKIN_PEACH,
    COLOR_SKIN_TAN,
    COLOR_TOROMINO_GLOW,
    COLOR_UI_ACCENT,
    COLOR_UI_BG,
    COLOR_UI_BORDER,
    COLOR_UI_HIGHLIGHT,
    COLOR_UI_PANEL,
    COLOR_UI_TEXT,
    COLOR_UI_WARNING,
    COLOR_WHITE,
    COLOR_WHITE_BOXERS,
    COLOR_YELLOW,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)
from crossy.entities import (
    NPC,
    FoamDart,
    PlayerEntity,
    PoisonPool,
    create_default_npcs,
    judge_npc_verdict,
)
from crossy.models.profile import (
    Equipment,
    FoodItem,
    Job,
    Lowerwear,
    MasterinoSpecialty,
    Shoes,
    Tattoo,
    Upperwear,
)
from crossy.models.walker import WalkerState
from crossy.scenes.base import BaseScene
from crossy.scenes.level_scene import LevelScene
from crossy.utils import draw_bubble
from crossy.views.character import draw_character
from crossy.views.town import draw_town_environment


class TownPlayScene(BaseScene):
    """Town scene with step mechanics, NPCs, jobs, cooking, and verdicts."""

    def __init__(self, player: PlayerEntity | None = None) -> None:
        self.player = player or PlayerEntity(400.0, 300.0)
        self.npcs: list[NPC] = create_default_npcs()
        self.foam_darts: list[FoamDart] = []
        self.poison_pools: list[PoisonPool] = []
        self.active_dialog: str = ""
        self.dialog_timer: float = 0.0
        self.baton_swing_timer: float = 0.0
        self.font_main = pygame.font.Font(None, 24)
        self.font_bold = pygame.font.Font(None, 28)
        self.font_small = pygame.font.Font(None, 20)
        self.switch_to_customization: bool = False
        self.switch_to_level_mode: bool = False
        self.verdict_target_npc: NPC | None = None
        self.cooking_menu_open: bool = False

    def handle_events(self, events: list[pygame.event.Event]) -> None:
        for event in events:
            if event.type == pygame.KEYDOWN:
                # 1. When Verdict Menu is Open (Judge role)
                if self.verdict_target_npc:
                    if event.key == pygame.K_1:
                        msg, _ = judge_npc_verdict(
                            self.player,
                            self.verdict_target_npc,
                            "guilty",
                            self.npcs,
                        )
                        self.active_dialog = msg
                        self.dialog_timer = 5.0
                        self.verdict_target_npc = None
                    elif event.key == pygame.K_2:
                        msg, _ = judge_npc_verdict(
                            self.player,
                            self.verdict_target_npc,
                            "innocent",
                            self.npcs,
                        )
                        self.active_dialog = msg
                        self.dialog_timer = 5.0
                        self.verdict_target_npc = None
                    elif event.key in (pygame.K_ESCAPE, pygame.K_j):
                        self.verdict_target_npc = None
                    return

                # 2. When Cooking Menu is Open (Cook role)
                if self.cooking_menu_open:
                    if event.key == pygame.K_1:
                        self.player.cook_food(FoodItem.FRUIT_SANDWICH)
                        self.cooking_menu_open = False
                    elif event.key == pygame.K_2:
                        self.player.cook_food(FoodItem.ONIGIRI)
                        self.cooking_menu_open = False
                    elif event.key == pygame.K_3:
                        self.player.cook_food(FoodItem.MATCHA_DANGO)
                        self.cooking_menu_open = False
                    elif event.key == pygame.K_4:
                        self.player.cook_food(FoodItem.RAMEN)
                        self.cooking_menu_open = False
                    elif event.key in (pygame.K_ESCAPE, pygame.K_k):
                        self.cooking_menu_open = False
                    return

                # 3. Steer direction
                if event.key in (pygame.K_UP, pygame.K_w):
                    self.player.turn(0, -1)
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    self.player.turn(0, 1)
                elif event.key in (pygame.K_LEFT, pygame.K_a):
                    self.player.turn(-1, 0)
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    self.player.turn(1, 0)

                # 4. Step Left/Right or Stand Up
                elif event.key == pygame.K_SPACE:
                    self.player.press_space()

                # 5. Flop down
                elif event.key == pygame.K_r:
                    self.player.press_flop()

                # 6. Rip Shirt (Masterino or Torominos Finger)
                elif event.key == pygame.K_t:
                    self.player.rip_shirt()

                # 7. Buy new shirt (100% Free)
                elif event.key == pygame.K_b:
                    self.player.buy_shirt()

                # 8. Use Equipment (Merf gun shoot or Baton swing)
                elif event.key == pygame.K_f:
                    self._use_equipment()

                # 9. Viper Masterino: Drop floor poison pool
                elif event.key == pygame.K_v:
                    pool = self.player.drop_poison()
                    if pool:
                        self.poison_pools.append(pool)

                # 10. Shapeshifter Masterino: Disguise into closest NPC
                elif event.key == pygame.K_z:
                    closest = self._get_closest_npc()
                    if closest:
                        self.player.shapeshift(closest)
                    else:
                        self.player.last_action_message = (
                            "Walk closer to an NPC to shapeshift into them!"
                        )
                        self.player.action_timer = 2.5

                # 11. Cook Kitchen Cooking Menu
                elif event.key == pygame.K_k:
                    in_kitchen = (
                        540 <= self.player.x <= 780 and 340 <= self.player.y <= 580
                    )
                    if self.player.profile.job == Job.COOK or in_kitchen:
                        self.cooking_menu_open = True
                    else:
                        self.player.last_action_message = (
                            "Visit Kitchen or choose Cook in Closet [C]!"
                        )
                        self.player.action_timer = 3.0

                # 12. Judge Verdict Menu
                elif event.key == pygame.K_j:
                    if self.player.profile.job == Job.JUDGE:
                        closest = self._get_closest_npc()
                        if closest and not closest.is_in_prison:
                            self.verdict_target_npc = closest
                        else:
                            self.player.last_action_message = (
                                "Walk up to a worker NPC to deliver verdict!"
                            )
                            self.player.action_timer = 2.5
                    else:
                        self.player.last_action_message = (
                            "Need Judge role to deliver verdicts! (Press C)"
                        )
                        self.player.action_timer = 3.0

                # 13. Interact / Talk with nearest NPC
                elif event.key == pygame.K_e:
                    self._interact_with_npc(action="talk")

                # 14. Threaten NPC (Masterino Mafia)
                elif event.key in (pygame.K_q, pygame.K_x):
                    self._interact_with_npc(action="threaten")

                # 15. Open Wardrobe / Closet & Jobs GUI
                elif event.key in (pygame.K_c, pygame.K_TAB):
                    self.switch_to_customization = True

                # 16. Switch to 20-Stage Level Mode
                elif event.key == pygame.K_l:
                    self.switch_to_level_mode = True

    def _use_equipment(self) -> None:
        """Triggers equipment action in game."""
        eq = self.player.profile.equipment
        if eq == Equipment.MERF_GUN:
            dx = self.player.walker.facing_dx
            dy = self.player.walker.facing_dy
            self.foam_darts.append(FoamDart(self.player.x, self.player.y, dx, dy))
            self.player.last_action_message = "Fired foam dart from MERF TOY GUN!"
            self.player.action_timer = 2.0
        elif eq == Equipment.BATON:
            self.baton_swing_timer = 0.3
            self.player.last_action_message = (
                "Swung Security Baton to enforce town rules!"
            )
            self.player.action_timer = 2.0
        elif eq == Equipment.TOROMINOS_FINGER:
            self.player.last_action_message = "Torominos relic pulses with dark energy!"
            self.player.action_timer = 2.5
        else:
            self.player.last_action_message = (
                "No item equipped! Press C to get one for FREE."
            )
            self.player.action_timer = 2.0

    def _get_closest_npc(self, max_dist: float = 95.0) -> NPC | None:
        """Finds closest NPC within range."""
        closest_npc: NPC | None = None
        min_dist: float = max_dist
        for npc in self.npcs:
            dist = math.hypot(self.player.x - npc.pos.x, self.player.y - npc.pos.y)
            if dist < min_dist:
                min_dist = dist
                closest_npc = npc
        return closest_npc

    def _interact_with_npc(self, action: str) -> None:
        """Triggers contextual dialogue with closest NPC."""
        closest_npc = self._get_closest_npc()
        if closest_npc:
            if self.player.profile.job == Job.JUDGE and not closest_npc.is_in_prison:
                self.verdict_target_npc = closest_npc
                return

            self.active_dialog = closest_npc.get_interaction_dialog(
                self.player, action=action
            )
            self.dialog_timer = 5.0
        else:
            self.active_dialog = "No one close enough. Walk up to an NPC to talk!"
            self.dialog_timer = 2.5

    def update(self, dt: float) -> None:
        self.player.update(dt)

        for npc in self.npcs:
            npc.update(dt)

        if self.dialog_timer > 0.0:
            self.dialog_timer = max(0.0, self.dialog_timer - dt)
        else:
            self.active_dialog = ""

        if self.baton_swing_timer > 0.0:
            self.baton_swing_timer = max(0.0, self.baton_swing_timer - dt)

        # Update poison pools
        for pool in self.poison_pools:
            pool.update(dt)
        self.poison_pools = [p for p in self.poison_pools if p.is_alive()]

        # Update foam darts
        for dart in self.foam_darts:
            dart.update(dt)
        self.foam_darts = [d for d in self.foam_darts if d.is_alive()]

    def render(self, surface: pygame.Surface) -> None:
        draw_town_environment(surface)

        for pool in self.poison_pools:
            pool.draw(surface)

        for npc in self.npcs:
            npc.draw(surface)
            tag_color = COLOR_UI_WARNING if npc.is_in_prison else COLOR_WHITE
            name_text = self.font_small.render(npc.name, True, tag_color)
            surface.blit(
                name_text,
                (
                    round(npc.pos.x - name_text.get_width() // 2),
                    round(npc.pos.y - 38),
                ),
            )

        for dart in self.foam_darts:
            dart.draw(surface)

        self.player.draw(surface)

        if self.player.profile.disguised_name:
            d_text = self.font_small.render(
                f"[DISGUISE: {self.player.profile.disguised_name}]",
                True,
                COLOR_UI_HIGHLIGHT,
            )
            surface.blit(
                d_text,
                (
                    round(self.player.x - d_text.get_width() // 2),
                    round(self.player.y - 45),
                ),
            )

        if self.player.is_on_grass() and self.player.profile.job != Job.GARDEN_GUARD:
            warning_rect = pygame.Rect(SCREEN_WIDTH // 2 - 200, 10, 400, 28)
            pygame.draw.rect(surface, COLOR_UI_WARNING, warning_rect, border_radius=4)
            pygame.draw.rect(surface, COLOR_WHITE, warning_rect, 2, border_radius=4)
            warn_text = self.font_bold.render(
                "! YOU ARE STEPPING ON THE GRASS !", True, COLOR_WHITE
            )
            surface.blit(warn_text, warn_text.get_rect(center=warning_rect.center))

        if self.active_dialog:
            draw_bubble(
                surface,
                self.active_dialog,
                self.font_main,
                round(self.player.x),
                round(self.player.y - 30),
                text_color=COLOR_WHITE,
                bg_color=COLOR_UI_BG,
                border_color=COLOR_UI_HIGHLIGHT,
            )

        if self.player.last_action_message and self.player.action_timer > 0.0:
            act_text = self.font_bold.render(
                self.player.last_action_message, True, COLOR_UI_HIGHLIGHT
            )
            surface.blit(act_text, (20, SCREEN_HEIGHT - 75))

        self._render_hud(surface)

        if self.verdict_target_npc:
            self._render_verdict_modal(surface)
        elif self.cooking_menu_open:
            self._render_cooking_modal(surface)

    def _render_hud(self, surface: pygame.Surface) -> None:
        hud_bar = pygame.Rect(0, 0, SCREEN_WIDTH, 34)
        pygame.draw.rect(surface, COLOR_UI_BG, hud_bar)
        pygame.draw.rect(surface, COLOR_UI_BORDER, hud_bar, 1)

        if self.player.walker.is_flopped:
            step_str = "[FLOPPED! Press SPACE to Stand Up]"
            step_col = COLOR_UI_WARNING
        else:
            foot = (
                "LEFT FOOT"
                if self.player.walker.current_foot == "left"
                else "RIGHT FOOT"
            )
            step_str = f"NEXT: {foot} (SPACE)"
            step_col = COLOR_UI_HIGHLIGHT

        step_render = self.font_bold.render(step_str, True, step_col)
        surface.blit(step_render, (15, 7))

        job_title = {
            Job.NONE: "Citizen Walker",
            Job.MASTERINO: "Masterinos Mafia",
            Job.GARDEN_GUARD: "Garden Guard",
            Job.COOK: "Japanese Chef",
            Job.JUDGE: "Judge of the Court",
        }[self.player.profile.job]

        if (
            self.player.profile.job == Job.MASTERINO
            and self.player.profile.masterino_specialty != MasterinoSpecialty.NONE
        ):
            spec = (
                "Viper"
                if self.player.profile.masterino_specialty == MasterinoSpecialty.VIPER
                else "Shapeshifter"
            )
            job_title += f" ({spec})"

        job_render = self.font_main.render(f"Job: {job_title}", True, COLOR_UI_ACCENT)
        surface.blit(job_render, (350, 8))

        extra_str = (
            f"Food: {self.player.profile.held_food}"
            if self.player.profile.held_food
            else (
                f"Item: {self.player.profile.equipment.value}"
                if self.player.profile.equipment != Equipment.NONE
                else ""
            )
        )
        if extra_str:
            extra_render = self.font_small.render(extra_str, True, COLOR_WHITE)
            surface.blit(extra_render, (620, 9))

        ctrl_bar = pygame.Rect(0, SCREEN_HEIGHT - 38, SCREEN_WIDTH, 38)
        pygame.draw.rect(surface, COLOR_UI_BG, ctrl_bar)
        pygame.draw.rect(surface, COLOR_UI_BORDER, ctrl_bar, 1)

        shirt_hint = (
            "B: Buy Shirt (FREE) | "
            if self.player.profile.upperwear == Upperwear.BARE
            else "T: Rip Shirt | "
        )
        ctrl_text = (
            f"SPACE: Step | WASD: Aim | {shirt_hint}C: Closet (FREE) | "
            "L: Level Mode | J: Judge | K: Cook | V: Poison | Z: Disguise | E: Talk"
        )
        ctrl_render = self.font_small.render(ctrl_text, True, COLOR_UI_TEXT)
        surface.blit(ctrl_render, ctrl_render.get_rect(center=ctrl_bar.center))

    def _render_verdict_modal(self, surface: pygame.Surface) -> None:
        """Renders judicial verdict decision prompt."""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        surface.blit(overlay, (0, 0))

        box = pygame.Rect(SCREEN_WIDTH // 2 - 250, SCREEN_HEIGHT // 2 - 110, 500, 220)
        pygame.draw.rect(surface, COLOR_UI_PANEL, box, border_radius=10)
        pygame.draw.rect(surface, COLOR_UI_HIGHLIGHT, box, 3, border_radius=10)

        t1 = self.font_bold.render(
            f"COURT VERDICT: {self.verdict_target_npc.name}",
            True,
            COLOR_UI_HIGHLIGHT,
        )
        surface.blit(t1, t1.get_rect(center=(box.centerx, box.top + 35)))

        t2 = self.font_main.render(
            "As Judgeman / Judgewoman, decide their fate:", True, COLOR_WHITE
        )
        surface.blit(t2, t2.get_rect(center=(box.centerx, box.top + 70)))

        b1 = pygame.Rect(box.left + 30, box.top + 105, 440, 36)
        pygame.draw.rect(surface, (140, 30, 40), b1, border_radius=6)
        t_b1 = self.font_bold.render(
            "[ 1 ] GUILTY  -> Send to Prison & Call New Worker from Homesland",
            True,
            COLOR_WHITE,
        )
        surface.blit(t_b1, t_b1.get_rect(center=b1.center))

        b2 = pygame.Rect(box.left + 30, box.top + 150, 440, 36)
        pygame.draw.rect(surface, (30, 120, 60), b2, border_radius=6)
        t_b2 = self.font_bold.render(
            "[ 2 ] INNOCENT -> Clear Name & Keep at Workplace",
            True,
            COLOR_WHITE,
        )
        surface.blit(t_b2, t_b2.get_rect(center=b2.center))

    def _render_cooking_modal(self, surface: pygame.Surface) -> None:
        """Renders Japanese restaurant cooking menu."""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        surface.blit(overlay, (0, 0))

        box = pygame.Rect(SCREEN_WIDTH // 2 - 250, SCREEN_HEIGHT // 2 - 130, 500, 260)
        pygame.draw.rect(surface, COLOR_UI_PANEL, box, border_radius=10)
        pygame.draw.rect(surface, (240, 160, 40), box, 3, border_radius=10)

        t1 = self.font_bold.render(
            "JAPANESE KITCHEN MENU (100% FREE)", True, COLOR_YELLOW
        )
        surface.blit(t1, t1.get_rect(center=(box.centerx, box.top + 30)))

        menu_items = [
            ("1", "Japanese Fruit Sandwich (Strawberries & Fresh Cream)"),
            ("2", "Salmon Onigiri (Rice Ball with Crispy Nori)"),
            ("3", "Sweet Matcha Dango (Trio of Green Tea Rice Cakes)"),
            ("4", "Steaming Tonkotsu Ramen (Rich Broth & Springy Noodles)"),
        ]

        for idx, (key_num, desc) in enumerate(menu_items):
            b = pygame.Rect(box.left + 30, box.top + 65 + idx * 42, 440, 36)
            pygame.draw.rect(surface, (50, 55, 70), b, border_radius=6)
            pygame.draw.rect(surface, (90, 100, 120), b, 1, border_radius=6)
            t_item = self.font_main.render(f"[ {key_num} ]  {desc}", True, COLOR_WHITE)
            surface.blit(t_item, (b.left + 15, b.top + 9))


class CustomizationScene(BaseScene):
    """Interactive wardrobe, customization, tattoo, and job selector GUI."""

    CATEGORIES = [
        "Skin Color",
        "Upperwear Style",
        "Shirt Color",
        "Jacket Color",
        "Lowerwear Style",
        "Pants Color",
        "Footwear",
        "Shoe Color",
        "Tattoos",
        "Job / Occupation",
        "Equipped Item",
    ]

    SKIN_COLORS = [
        ("Peach", COLOR_SKIN_PEACH),
        ("Tan", COLOR_SKIN_TAN),
        ("Dark", COLOR_SKIN_DARK),
        ("Pale", COLOR_SKIN_PALE),
        ("Alien Green", COLOR_SKIN_ALIEN),
    ]

    UPPERWEARS = [
        ("Jacket & Shirt", Upperwear.JACKET_SHIRT),
        ("No Jacketed Shirt", Upperwear.SHIRT_ONLY),
        ("No Shirt Nor Jacket (Bare)", Upperwear.BARE),
    ]

    COLORS_PALETTE = [
        ("Red", COLOR_RED),
        ("Blue", COLOR_BLUE),
        ("Green", COLOR_GREEN),
        ("Yellow", COLOR_YELLOW),
        ("Purple", COLOR_PURPLE),
        ("Cyan", COLOR_CYAN),
        ("White", COLOR_WHITE),
        ("Dark Gray", COLOR_DARK_GRAY),
    ]

    PANTS_COLORS = [
        ("Jeans Blue", COLOR_JEANS_BLUE),
        ("Dark Denim", COLOR_DARK_JEANS),
        ("White Boxers", COLOR_WHITE_BOXERS),
        ("Pink Boxers", COLOR_PINK_BOXERS),
        ("Red", COLOR_RED),
    ]

    LOWERWEARS = [
        ("Jeans", Lowerwear.JEANS),
        ("Boxers", Lowerwear.BOXERS),
    ]

    SHOES_LIST = [
        ("With Shoes", Shoes.SHOES),
        ("No Shoes (Barefoot)", Shoes.BAREFOOT),
    ]

    SHOE_COLORS = [
        ("Brown", COLOR_BROWN),
        ("Red", COLOR_RED),
        ("Blue", COLOR_BLUE),
        ("White", COLOR_WHITE),
        ("Black", COLOR_BLACK),
    ]

    TATTOOS = [
        ("None", Tattoo.NONE),
        ("Scout Crown (Back)", Tattoo.SCOUT),
        ("Mafia 'M' (Masterino)", Tattoo.MAFIA),
        ("Walker Foot", Tattoo.WALKER),
        ("Torominos Cultist (Red Eyes)", Tattoo.TOROMINOS_CULTIST),
    ]

    JOBS = [
        ("Citizen / Walker", Job.NONE, MasterinoSpecialty.NONE),
        ("Masterinos Mafia (Standard)", Job.MASTERINO, MasterinoSpecialty.NONE),
        (
            "Viper Masterino (Floor Poison)",
            Job.MASTERINO,
            MasterinoSpecialty.VIPER,
        ),
        (
            "Shapeshifter Masterino (NPC Disguise)",
            Job.MASTERINO,
            MasterinoSpecialty.SHAPESHIFTER,
        ),
        ("Japanese Food Cook", Job.COOK, MasterinoSpecialty.NONE),
        ("Judge (Judgeman/Judgewoman)", Job.JUDGE, MasterinoSpecialty.NONE),
        ("Guard for Garden", Job.GARDEN_GUARD, MasterinoSpecialty.NONE),
    ]

    EQUIPMENTS = [
        ("None", Equipment.NONE),
        ("Torominos Finger (Red Eyes & Markings)", Equipment.TOROMINOS_FINGER),
        ("Merf Toy Gun", Equipment.MERF_GUN),
        ("Security Baton", Equipment.BATON),
    ]

    def __init__(self, player: PlayerEntity) -> None:
        self.player = player
        self.selected_category_idx: int = 0
        self.preview_walker = WalkerState()
        self.preview_walker.set_facing(0, 1)
        self.preview_timer: float = 0.0
        self.font_title = pygame.font.Font(None, 32)
        self.font_item = pygame.font.Font(None, 24)
        self.font_small = pygame.font.Font(None, 20)
        self.font_bold = pygame.font.Font(None, 26)
        self.exit_to_town: bool = False

    def handle_events(self, events: list[pygame.event.Event]) -> None:
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_ESCAPE, pygame.K_c, pygame.K_RETURN):
                    self.exit_to_town = True
                elif event.key in (pygame.K_UP, pygame.K_w):
                    self.selected_category_idx = (self.selected_category_idx - 1) % len(
                        self.CATEGORIES
                    )
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    self.selected_category_idx = (self.selected_category_idx + 1) % len(
                        self.CATEGORIES
                    )
                elif event.key in (pygame.K_LEFT, pygame.K_a):
                    self._cycle_option(-1)
                elif event.key in (pygame.K_RIGHT, pygame.K_d, pygame.K_SPACE):
                    self._cycle_option(1)
                elif event.key == pygame.K_r:
                    self._rotate_preview()

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_x, mouse_y = event.pos
                for idx in range(len(self.CATEGORIES)):
                    cat_rect = pygame.Rect(270, 70 + idx * 43, 505, 38)
                    if cat_rect.collidepoint(mouse_x, mouse_y):
                        self.selected_category_idx = idx
                        self._cycle_option(1)
                        break
                if 20 <= mouse_x <= 250 and 70 <= mouse_y <= 540:
                    self._rotate_preview()

    def _rotate_preview(self) -> None:
        """Rotates character preview to see front, back tattoo, sides."""
        if self.preview_walker.facing_dy == 1:
            self.preview_walker.set_facing(0, -1)
        elif self.preview_walker.facing_dy == -1:
            self.preview_walker.set_facing(1, 0)
        elif self.preview_walker.facing_dx == 1:
            self.preview_walker.set_facing(-1, 0)
        else:
            self.preview_walker.set_facing(0, 1)

    def _cycle_option(self, delta: int) -> None:
        """Cycles through choices for the selected category."""
        prof = self.player.profile
        cat = self.CATEGORIES[self.selected_category_idx]

        if cat == "Skin Color":
            skin_vals = [c[1] for c in self.SKIN_COLORS]
            cur_idx = (
                skin_vals.index(prof.skin_color) if prof.skin_color in skin_vals else 0
            )
            prof.skin_color = self.SKIN_COLORS[
                (cur_idx + delta) % len(self.SKIN_COLORS)
            ][1]

        elif cat == "Upperwear Style":
            cur_idx = [u[1] for u in self.UPPERWEARS].index(prof.upperwear)
            prof.upperwear = self.UPPERWEARS[(cur_idx + delta) % len(self.UPPERWEARS)][
                1
            ]

        elif cat == "Shirt Color":
            col_vals = [c[1] for c in self.COLORS_PALETTE]
            cur_idx = (
                col_vals.index(prof.shirt_color) if prof.shirt_color in col_vals else 0
            )
            prof.shirt_color = self.COLORS_PALETTE[
                (cur_idx + delta) % len(self.COLORS_PALETTE)
            ][1]

        elif cat == "Jacket Color":
            col_vals = [c[1] for c in self.COLORS_PALETTE]
            cur_idx = (
                col_vals.index(prof.jacket_color)
                if prof.jacket_color in col_vals
                else 0
            )
            prof.jacket_color = self.COLORS_PALETTE[
                (cur_idx + delta) % len(self.COLORS_PALETTE)
            ][1]

        elif cat == "Lowerwear Style":
            cur_idx = [lw[1] for lw in self.LOWERWEARS].index(prof.lowerwear)
            prof.lowerwear = self.LOWERWEARS[(cur_idx + delta) % len(self.LOWERWEARS)][
                1
            ]

        elif cat == "Pants Color":
            col_vals = [c[1] for c in self.PANTS_COLORS]
            cur_idx = (
                col_vals.index(prof.pants_color) if prof.pants_color in col_vals else 0
            )
            prof.pants_color = self.PANTS_COLORS[
                (cur_idx + delta) % len(self.PANTS_COLORS)
            ][1]

        elif cat == "Footwear":
            cur_idx = [s[1] for s in self.SHOES_LIST].index(prof.shoes)
            prof.shoes = self.SHOES_LIST[(cur_idx + delta) % len(self.SHOES_LIST)][1]

        elif cat == "Shoe Color":
            col_vals = [c[1] for c in self.SHOE_COLORS]
            cur_idx = (
                col_vals.index(prof.shoe_color) if prof.shoe_color in col_vals else 0
            )
            prof.shoe_color = self.SHOE_COLORS[
                (cur_idx + delta) % len(self.SHOE_COLORS)
            ][1]

        elif cat == "Tattoos":
            cur_idx = [t[1] for t in self.TATTOOS].index(prof.tattoo)
            prof.tattoo = self.TATTOOS[(cur_idx + delta) % len(self.TATTOOS)][1]

        elif cat == "Job / Occupation":
            cur_idx = 0
            for i, (_name, j_val, s_val) in enumerate(self.JOBS):
                if j_val == prof.job and s_val == prof.masterino_specialty:
                    cur_idx = i
                    break
            chosen = self.JOBS[(cur_idx + delta) % len(self.JOBS)]
            prof.job = chosen[1]
            prof.masterino_specialty = chosen[2]
            if prof.job == Job.COOK:
                prof.shirt_color = COLOR_CHEF_WHITE
            elif prof.job == Job.JUDGE:
                prof.jacket_color = COLOR_JUDGE_BLACK

        elif cat == "Equipped Item":
            cur_idx = [e[1] for e in self.EQUIPMENTS].index(prof.equipment)
            prof.equipment = self.EQUIPMENTS[(cur_idx + delta) % len(self.EQUIPMENTS)][
                1
            ]

    def _get_current_value_text(self, cat: str) -> str:
        """Gets user-friendly display string of the active setting."""
        prof = self.player.profile
        if cat == "Skin Color":
            for name, col in self.SKIN_COLORS:
                if col == prof.skin_color:
                    return name
            return "Custom"
        elif cat == "Upperwear Style":
            for name, val in self.UPPERWEARS:
                if val == prof.upperwear:
                    return name
        elif cat == "Shirt Color":
            for name, col in self.COLORS_PALETTE:
                if col == prof.shirt_color:
                    return name
            return "Custom"
        elif cat == "Jacket Color":
            for name, col in self.COLORS_PALETTE:
                if col == prof.jacket_color:
                    return name
            return "Custom"
        elif cat == "Lowerwear Style":
            for name, val in self.LOWERWEARS:
                if val == prof.lowerwear:
                    return name
        elif cat == "Pants Color":
            for name, col in self.PANTS_COLORS:
                if col == prof.pants_color:
                    return name
            return "Custom"
        elif cat == "Footwear":
            for name, val in self.SHOES_LIST:
                if val == prof.shoes:
                    return name
        elif cat == "Shoe Color":
            for name, col in self.SHOE_COLORS:
                if col == prof.shoe_color:
                    return name
            return "Custom"
        elif cat == "Tattoos":
            for name, val in self.TATTOOS:
                if val == prof.tattoo:
                    return name
        elif cat == "Job / Occupation":
            for name, j_val, s_val in self.JOBS:
                if j_val == prof.job and s_val == prof.masterino_specialty:
                    return name
        elif cat == "Equipped Item":
            for name, val in self.EQUIPMENTS:
                if val == prof.equipment:
                    return name
        return ""

    def update(self, dt: float) -> None:
        self.preview_walker.update(dt)

    def render(self, surface: pygame.Surface) -> None:
        surface.fill(COLOR_UI_BG)

        title_rect = pygame.Rect(0, 0, SCREEN_WIDTH, 50)
        pygame.draw.rect(surface, COLOR_UI_PANEL, title_rect)
        pygame.draw.rect(surface, COLOR_UI_BORDER, title_rect, 1)

        title_render = self.font_title.render(
            "CUSTOMIZATION & ROLES WARDROBE (100% FREE)",
            True,
            COLOR_UI_HIGHLIGHT,
        )
        surface.blit(title_render, (20, 14))

        preview_box = pygame.Rect(20, 70, 230, 470)
        pygame.draw.rect(surface, COLOR_UI_PANEL, preview_box, border_radius=8)
        pygame.draw.rect(surface, COLOR_UI_BORDER, preview_box, 2, border_radius=8)

        lbl_preview = self.font_bold.render("MIRROR PREVIEW", True, COLOR_WHITE)
        surface.blit(lbl_preview, (45, 85))

        draw_character(
            self.player.profile,
            self.preview_walker,
            surface,
            preview_box.centerx,
            240,
            scale=2.8,
        )

        facing_str = "Facing: " + (
            "FRONT"
            if self.preview_walker.facing_dy > 0
            else ("BACK (Tattoo View)" if self.preview_walker.facing_dy < 0 else "SIDE")
        )
        surface.blit(
            self.font_small.render(facing_str, True, COLOR_UI_ACCENT), (40, 370)
        )
        surface.blit(
            self.font_small.render("Press [R] to Rotate View", True, COLOR_LIGHT_GRAY),
            (40, 395),
        )

        if self.player.profile.job == Job.COOK:
            surface.blit(
                self.font_small.render("Role: Japanese Food Cook", True, COLOR_YELLOW),
                (35, 435),
            )
            surface.blit(
                self.font_small.render(
                    "+ Cook Fruit Sandos & Ramen", True, COLOR_YELLOW
                ),
                (35, 455),
            )
            surface.blit(
                self.font_small.render("+ Press [K] at Kitchen", True, COLOR_YELLOW),
                (35, 475),
            )
        elif self.player.profile.job == Job.JUDGE:
            surface.blit(
                self.font_small.render(
                    "Role: Judge of the Court", True, COLOR_UI_HIGHLIGHT
                ),
                (35, 435),
            )
            surface.blit(
                self.font_small.render(
                    "+ Deliver Guilty / Innocent", True, COLOR_UI_HIGHLIGHT
                ),
                (35, 455),
            )
            surface.blit(
                self.font_small.render(
                    "+ Call Workers from Homesland", True, COLOR_UI_HIGHLIGHT
                ),
                (35, 475),
            )
        elif self.player.profile.masterino_specialty == MasterinoSpecialty.VIPER:
            surface.blit(
                self.font_small.render(
                    "Specialty: Viper Masterino", True, COLOR_POISON_GREEN
                ),
                (35, 435),
            )
            surface.blit(
                self.font_small.render(
                    "+ Poison the floor [V key]", True, COLOR_POISON_GREEN
                ),
                (35, 455),
            )
            surface.blit(
                self.font_small.render("+ Can Rip Red Shirt [T key]", True, COLOR_RED),
                (35, 475),
            )
        elif self.player.profile.masterino_specialty == MasterinoSpecialty.SHAPESHIFTER:
            surface.blit(
                self.font_small.render(
                    "Specialty: Shapeshifter", True, COLOR_POISON_PURPLE
                ),
                (35, 435),
            )
            surface.blit(
                self.font_small.render(
                    "+ Disguise as NPCs [Z key]", True, COLOR_POISON_PURPLE
                ),
                (35, 455),
            )
            surface.blit(
                self.font_small.render("+ Can Rip Red Shirt [T key]", True, COLOR_RED),
                (35, 475),
            )
        elif self.player.profile.has_torominos_finger():
            surface.blit(
                self.font_small.render(
                    "Artifact: Torominos Finger", True, COLOR_TOROMINO_GLOW
                ),
                (35, 435),
            )
            surface.blit(
                self.font_small.render(
                    "+ Glowing Eyes & Markings", True, COLOR_TOROMINO_GLOW
                ),
                (35, 455),
            )
            surface.blit(
                self.font_small.render(
                    "+ Rip Shirt at Will [T key]", True, COLOR_TOROMINO_GLOW
                ),
                (35, 475),
            )
        elif self.player.profile.job == Job.MASTERINO:
            surface.blit(
                self.font_small.render("Job: Masterinos Mafia", True, COLOR_RED),
                (35, 435),
            )
            surface.blit(
                self.font_small.render("+ Threaten NPCs [Q key]", True, COLOR_RED),
                (35, 455),
            )
            surface.blit(
                self.font_small.render("+ Rip Red Shirt [T key]", True, COLOR_RED),
                (35, 475),
            )
        elif self.player.profile.job == Job.GARDEN_GUARD:
            surface.blit(
                self.font_small.render("Job: Garden Guard", True, COLOR_GREEN),
                (35, 435),
            )
            surface.blit(
                self.font_small.render("+ Enforce No-Grass Rule", True, COLOR_GREEN),
                (35, 455),
            )
            surface.blit(
                self.font_small.render("+ Guard Baton Authority", True, COLOR_GREEN),
                (35, 475),
            )

        for idx, cat in enumerate(self.CATEGORIES):
            is_selected = idx == self.selected_category_idx
            btn_rect = pygame.Rect(270, 70 + idx * 43, 505, 38)

            bg_col = (60, 70, 95) if is_selected else COLOR_UI_PANEL
            border_col = COLOR_UI_HIGHLIGHT if is_selected else COLOR_UI_BORDER

            pygame.draw.rect(surface, bg_col, btn_rect, border_radius=6)
            pygame.draw.rect(
                surface,
                border_col,
                btn_rect,
                2 if is_selected else 1,
                border_radius=6,
            )

            cat_text = self.font_item.render(
                cat, True, COLOR_UI_HIGHLIGHT if is_selected else COLOR_WHITE
            )
            surface.blit(cat_text, (btn_rect.left + 15, btn_rect.top + 9))

            val_str = f"<  {self._get_current_value_text(cat)}  >"
            val_text = self.font_item.render(
                val_str,
                True,
                COLOR_UI_ACCENT if is_selected else COLOR_LIGHT_GRAY,
            )
            surface.blit(
                val_text,
                (btn_rect.right - val_text.get_width() - 15, btn_rect.top + 9),
            )

        btm_bar = pygame.Rect(0, SCREEN_HEIGHT - 38, SCREEN_WIDTH, 38)
        pygame.draw.rect(surface, COLOR_UI_PANEL, btm_bar)
        pygame.draw.rect(surface, COLOR_UI_BORDER, btm_bar, 1)

        info_str = (
            "W/S (or UP/DOWN): Select | A/D (or LEFT/RIGHT): Change "
            "| R: Rotate Preview | ESC/ENTER: Back to Town"
        )
        info_render = self.font_small.render(info_str, True, COLOR_WHITE)
        surface.blit(info_render, info_render.get_rect(center=btm_bar.center))


__all__ = ["BaseScene", "CustomizationScene", "LevelScene", "TownPlayScene"]
