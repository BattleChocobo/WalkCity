"""Game entities for player, NPCs, poison pools, and worker replacement."""

import math
import random

import pygame

from crossy.config import (
    COLOR_BLUE,
    COLOR_CHEF_WHITE,
    COLOR_DARK_GRAY,
    COLOR_DARK_JEANS,
    COLOR_GREEN,
    COLOR_JEANS_BLUE,
    COLOR_JUDGE_BLACK,
    COLOR_PINK_BOXERS,
    COLOR_POISON_GREEN,
    COLOR_POISON_PURPLE,
    COLOR_RED,
    COLOR_SKIN_ALIEN,
    COLOR_SKIN_DARK,
    COLOR_SKIN_PALE,
    COLOR_SKIN_PEACH,
    COLOR_SKIN_TAN,
    COLOR_WHITE,
    COLOR_YELLOW,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)
from crossy.models.profile import (
    CharacterProfile,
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
from crossy.views.character import draw_character


class PoisonPool:
    """A bubbling venomous slime pool placed on the floor by Viper Masterino."""

    def __init__(self, x: float, y: float) -> None:
        self.pos = pygame.math.Vector2(x, y)
        self.lifetime: float = 12.0
        self.max_lifetime: float = 12.0
        self.radius: float = 24.0

    def update(self, dt: float) -> None:
        self.lifetime -= dt

    def is_alive(self) -> bool:
        return self.lifetime > 0.0

    def draw(self, surface: pygame.Surface) -> None:
        px, py = round(self.pos.x), round(self.pos.y)
        alpha = min(255, int(255 * (self.lifetime / self.max_lifetime)))
        surf = pygame.Surface((60, 60), pygame.SRCALPHA)
        # Poison puddle circles
        pygame.draw.ellipse(surf, (*COLOR_POISON_PURPLE, alpha), (6, 12, 48, 36))
        pygame.draw.ellipse(surf, (*COLOR_POISON_GREEN, alpha), (14, 18, 32, 24))
        # Bubbles
        b_offset = int(math.sin(self.lifetime * 8.0) * 3)
        pygame.draw.circle(surf, (*COLOR_POISON_GREEN, alpha), (22, 24 + b_offset), 4)
        pygame.draw.circle(surf, (*COLOR_POISON_PURPLE, alpha), (36, 22 - b_offset), 5)
        surface.blit(surf, (px - 30, py - 30))


class PlayerEntity:
    """The player character with custom walking mechanics, jobs, and roles."""

    def __init__(self, x: float = 400.0, y: float = 300.0) -> None:
        self.pos = pygame.math.Vector2(x, y)
        self.profile = CharacterProfile()
        self.original_profile = CharacterProfile()
        self.walker = WalkerState()
        self.last_action_message: str = "Press SPACE to step! [C] for Roles & Closet."
        self.action_timer: float = 3.5

    @property
    def x(self) -> float:
        return self.pos.x

    @property
    def y(self) -> float:
        return self.pos.y

    def turn(self, dx: int, dy: int) -> None:
        """Turns the player to face a direction."""
        self.walker.set_facing(dx, dy)

    def press_space(self) -> str:
        """Handles space press for stepping or standing up."""
        result = self.walker.press_space()
        if result == "stood_up":
            self.last_action_message = "Stood back up! Ready to walk."
            self.action_timer = 2.5
        elif result == "stepped_left":
            self.pos.x += self.walker.facing_dx * self.walker.stride_distance
            self.pos.y += self.walker.facing_dy * self.walker.stride_distance
            self._clamp_to_screen()
            self.last_action_message = "Stepped with LEFT foot! Next is RIGHT."
            self.action_timer = 1.8
        elif result == "stepped_right":
            self.pos.x += self.walker.facing_dx * self.walker.stride_distance
            self.pos.y += self.walker.facing_dy * self.walker.stride_distance
            self._clamp_to_screen()
            self.last_action_message = "Stepped with RIGHT foot! Next is LEFT."
            self.action_timer = 1.8
        return result

    def press_flop(self) -> str:
        """Handles R key to flop down."""
        result = self.walker.press_flop()
        self.last_action_message = "Flopped down! Press SPACE to stand up."
        self.action_timer = 3.0
        return result

    def rip_shirt(self) -> bool:
        """Rips shirt if player is a Masterino or has Torominos Finger."""
        success = self.profile.rip_shirt()
        if success:
            if self.profile.has_torominos_finger():
                self.last_action_message = "TOROMINOS POWER: Ripped shirt at will!"
            else:
                self.last_action_message = "MASTERINO POWER: Ripped red shirt off!"
            self.action_timer = 3.5
        else:
            self.last_action_message = (
                "Need Masterino job or Torominos Finger to rip shirt!"
            )
            self.action_timer = 3.0
        return success

    def buy_shirt(self) -> bool:
        """Buys a fresh new shirt for FREE when ripped or bare."""
        if self.profile.upperwear == Upperwear.BARE:
            self.profile.upperwear = Upperwear.SHIRT_ONLY
            self.last_action_message = (
                "Bought a fresh new shirt (100% FREE)! Ready to rip again."
            )
            self.action_timer = 3.5
            return True
        else:
            self.last_action_message = (
                "Already wearing a shirt! Press T to rip it first."
            )
            self.action_timer = 2.5
            return False

    def cook_food(self, food: FoodItem) -> str:
        """Cooks a Japanese delicacy (100% Free)."""
        self.profile.held_food = food.value
        self.last_action_message = (
            f"Cooked fresh {food.value}! Delicious Japanese meal."
        )
        self.action_timer = 4.0
        return food.value

    def drop_poison(self) -> PoisonPool | None:
        """Drops a poison slime puddle on the floor (Viper Masterino)."""
        if self.profile.can_poison_floor():
            pool = PoisonPool(self.x, self.y)
            self.last_action_message = (
                "VIPER MASTERINO: Coated the floor in venom slime!"
            )
            self.action_timer = 3.5
            return pool
        else:
            self.last_action_message = (
                "Need Viper Masterino role to poison the floor! (Press C)"
            )
            self.action_timer = 3.0
            return None

    def shapeshift(self, npc: "NPC") -> bool:
        """Shapeshifts into an NPC disguise (Shapeshifter Masterino)."""
        if self.profile.can_shapeshift():
            if self.profile.disguised_name == npc.name:
                self.profile.disguised_name = None
                self.profile.skin_color = self.original_profile.skin_color
                self.profile.upperwear = self.original_profile.upperwear
                self.profile.shirt_color = self.original_profile.shirt_color
                self.profile.jacket_color = self.original_profile.jacket_color
                self.last_action_message = "Reverted back to your true Masterino form!"
            else:
                self.profile.disguised_name = npc.name
                self.profile.skin_color = npc.profile.skin_color
                self.profile.upperwear = npc.profile.upperwear
                self.profile.shirt_color = npc.profile.shirt_color
                self.profile.jacket_color = npc.profile.jacket_color
                self.last_action_message = (
                    f"SHAPESHIFTED: You disguised as '{npc.name}'!"
                )
            self.action_timer = 4.0
            return True
        else:
            self.last_action_message = (
                "Need Shapeshifter Masterino role to disguise! (Press C)"
            )
            self.action_timer = 3.0
            return False

    def is_on_grass(self) -> bool:
        """Check if player is standing inside the garden grass lawn."""
        return 540 <= self.pos.x <= 780 and 20 <= self.pos.y <= 190

    def _clamp_to_screen(self) -> None:
        """Keeps player within the visible town boundary."""
        self.pos.x = max(24.0, min(float(SCREEN_WIDTH - 24), self.pos.x))
        self.pos.y = max(24.0, min(float(SCREEN_HEIGHT - 24), self.pos.y))

    def update(self, dt: float) -> None:
        """Updates animation timers."""
        self.walker.update(dt)
        if self.action_timer > 0.0:
            self.action_timer = max(0.0, self.action_timer - dt)

    def draw(self, surface: pygame.Surface) -> None:
        """Draws player on target surface."""
        draw_character(
            self.profile,
            self.walker,
            surface,
            round(self.pos.x),
            round(self.pos.y),
        )


class NPC:
    """Town citizen or authority figure with dialog and role interactions."""

    def __init__(
        self,
        name: str,
        x: float,
        y: float,
        profile: CharacterProfile,
        default_message: str,
        workplace_role: str = "citizen",
    ) -> None:
        self.name = name
        self.pos = pygame.math.Vector2(x, y)
        self.workplace_pos = (x, y)
        self.workplace_role = workplace_role
        self.profile = profile
        self.walker = WalkerState()
        self.default_message = default_message
        self.is_in_prison: bool = False
        self.is_traveling_from_homesland: bool = False
        self.travel_target: tuple[float, float] = (x, y)

    def update(self, dt: float) -> None:
        """Updates walking movement for replacement workers from Homesland."""
        self.walker.update(dt)
        if self.is_traveling_from_homesland:
            tx, ty = self.travel_target
            dx = tx - self.pos.x
            dy = ty - self.pos.y
            dist = math.hypot(dx, dy)
            if dist > 4.0:
                speed = 70.0 * dt
                self.pos.x += (dx / dist) * speed
                self.pos.y += (dy / dist) * speed
                self.walker.set_facing(
                    int(dx / max(1, abs(dx))), int(dy / max(1, abs(dy)))
                )
                self.walker.step_animation = 0.6
            else:
                self.pos.x = tx
                self.pos.y = ty
                self.is_traveling_from_homesland = False
                self.walker.step_animation = 0.0

    def get_interaction_dialog(self, player: PlayerEntity, action: str = "talk") -> str:
        """Generates contextual dialog response based on player job and action."""
        if self.is_in_prison:
            return f"{self.name}: 'I was judged GUILTY! Doing time in jail!'"

        # Judge Verdict interaction
        if action == "judge_prompt" or player.profile.job == Job.JUDGE:
            return (
                f"{self.name}: 'Your Honor! What is your verdict on me? "
                "Press [1] for GUILTY (send to jail) or [2] for INNOCENT!'"
            )

        # Cook interaction at Kitchen
        if "Chef" in self.name or self.workplace_role == "chef":
            if player.profile.job == Job.COOK:
                return (
                    f"{self.name}: 'Welcome to Kitchen! Press [K] to cook "
                    "Fruit Sandwiches, Onigiri, Matcha Dango, or Ramen FREE!'"
                )
            return (
                f"{self.name}: 'Smells delicious! Change to Cook in Closet "
                "[C] to make Japanese food!'"
            )

        # Police Officer in Police Hub
        if "Police" in self.name or self.workplace_role == "police":
            if player.profile.job == Job.JUDGE:
                return (
                    f"{self.name}: 'Salute, Judge! Prison cells are secure. "
                    "Guilty NPCs will be locked up!'"
                )
            return f"{self.name}: 'Police Hub & Jail. Keep peace, citizen!'"

        # Viper Masterino (inside base behind Don)
        if "Viper" in self.name:
            if player.profile.job == Job.MASTERINO:
                return (
                    f"{self.name}: 'Sss... Viper Masterino here! Use [V] "
                    "to coat the floor in poison!'"
                )
            return f"{self.name}: 'Sss... only Masterinos learn the venom!'"

        # Shapeshifter Masterino (inside base behind Don)
        if "Shapeshifter" in self.name:
            if player.profile.job == Job.MASTERINO:
                return (
                    f"{self.name}: 'I can blend in anywhere. Use [Z] "
                    "to disguise into any NPC!'"
                )
            return f"{self.name}: 'Who am I? Join Masterinos to find out!'"

        # Masterinos Mafia Don
        if self.profile.job == Job.MASTERINO and "Don" in self.name:
            if player.profile.job == Job.MASTERINO:
                return (
                    f"{self.name}: 'Boss! Viper & Shapeshifter are ready "
                    "right behind me!'"
                )
            return f"{self.name}: 'We are Masterinos. Join us in the closet!'"

        # Threatened by Masterino Mafia
        if action == "threaten":
            if player.profile.job == Job.MASTERINO:
                return f"{self.name}: 'Whoa, Masterinos mafia?! I don't want trouble!'"
            elif player.profile.has_torominos_finger():
                return f"{self.name}: 'Those glowing eyes... the Torominos Finger!'"
            else:
                return f"{self.name}: 'You try to threaten, but aren't a Masterino!'"

        # Garden Guard
        if self.profile.job == Job.GARDEN_GUARD:
            if player.is_on_grass():
                if player.profile.job == Job.GARDEN_GUARD:
                    return f"{self.name}: 'Fellow guard! Keep folks off grass!'"
                return f"{self.name}: 'HEY! Step off grass! Rule #1 of garden!'"
            else:
                if player.profile.job == Job.GARDEN_GUARD:
                    return f"{self.name}: 'Great patrol work! Keep garden safe.'"
                return f"{self.name}: 'Welcome! Keep to path, no grass steps!'"

        # Stylist Coco in Boutique
        if "Stylist" in self.name:
            if player.profile.upperwear == Upperwear.BARE:
                player.buy_shirt()
                return f"{self.name}: 'You ripped shirt! Here is a free new one!'"
            return f"{self.name}: 'Press C to open your FREE wardrobe & closet!'"

        return f"{self.name}: '{self.default_message}'"

    def draw(self, surface: pygame.Surface) -> None:
        """Renders NPC."""
        draw_character(
            self.profile,
            self.walker,
            surface,
            round(self.pos.x),
            round(self.pos.y),
        )


class FoamDart:
    """Toy foam dart projectile launched from Merf gun."""

    def __init__(self, x: float, y: float, dx: int, dy: int) -> None:
        self.pos = pygame.math.Vector2(x, y)
        self.velocity = pygame.math.Vector2(dx * 350.0, dy * 350.0)
        if dx == 0 and dy == 0:
            self.velocity = pygame.math.Vector2(0, 350.0)
        self.lifetime: float = 1.2

    def update(self, dt: float) -> None:
        self.pos += self.velocity * dt
        self.lifetime -= dt

    def is_alive(self) -> bool:
        return self.lifetime > 0.0

    def draw(self, surface: pygame.Surface) -> None:
        pygame.draw.circle(
            surface, COLOR_YELLOW, (round(self.pos.x), round(self.pos.y)), 4
        )
        pygame.draw.circle(
            surface, COLOR_BLUE, (round(self.pos.x), round(self.pos.y)), 2
        )


def create_default_npcs() -> list[NPC]:
    """Generates the full cast of town NPCs across all areas."""
    npcs: list[NPC] = []

    # 1. Don Masterino (North-West Alley Front)
    mafia_don = CharacterProfile(
        skin_color=COLOR_SKIN_TAN,
        upperwear=Upperwear.JACKET_SHIRT,
        shirt_color=COLOR_RED,
        jacket_color=COLOR_DARK_GRAY,
        lowerwear=Lowerwear.JEANS,
        pants_color=COLOR_DARK_JEANS,
        shoes=Shoes.SHOES,
        tattoo=Tattoo.MAFIA,
        job=Job.MASTERINO,
    )
    npcs.append(
        NPC(
            "Don Masterino",
            130.0,
            160.0,
            mafia_don,
            "We rule the back alleys. Respect the crew!",
            "don",
        )
    )

    # 2. Viper Masterino (Inside base behind Don)
    viper_profile = CharacterProfile(
        skin_color=COLOR_SKIN_PALE,
        upperwear=Upperwear.JACKET_SHIRT,
        shirt_color=COLOR_POISON_GREEN,
        jacket_color=COLOR_POISON_PURPLE,
        lowerwear=Lowerwear.JEANS,
        pants_color=COLOR_DARK_JEANS,
        shoes=Shoes.SHOES,
        tattoo=Tattoo.MAFIA,
        job=Job.MASTERINO,
        masterino_specialty=MasterinoSpecialty.VIPER,
    )
    npcs.append(
        NPC(
            "Viper Masterino",
            80.0,
            75.0,
            viper_profile,
            "Sss... Venom coats my steps.",
            "viper",
        )
    )

    # 3. Shapeshifter Masterino (Inside base behind Don)
    shapeshifter_profile = CharacterProfile(
        skin_color=COLOR_SKIN_ALIEN,
        upperwear=Upperwear.SHIRT_ONLY,
        shirt_color=COLOR_POISON_PURPLE,
        lowerwear=Lowerwear.JEANS,
        pants_color=COLOR_DARK_JEANS,
        shoes=Shoes.SHOES,
        tattoo=Tattoo.MAFIA,
        job=Job.MASTERINO,
        masterino_specialty=MasterinoSpecialty.SHAPESHIFTER,
    )
    npcs.append(
        NPC(
            "Shapeshifter Masterino",
            170.0,
            75.0,
            shapeshifter_profile,
            "I can become anyone in town.",
            "shapeshifter",
        )
    )

    # 4. Police Chief Rex (Police Hub & Jail)
    police_profile = CharacterProfile(
        skin_color=COLOR_SKIN_PEACH,
        upperwear=Upperwear.JACKET_SHIRT,
        shirt_color=COLOR_WHITE,
        jacket_color=COLOR_BLUE,
        lowerwear=Lowerwear.JEANS,
        pants_color=COLOR_DARK_JEANS,
        shoes=Shoes.SHOES,
        job=Job.GARDEN_GUARD,
        equipment=Equipment.BATON,
    )
    npcs.append(
        NPC(
            "Police Chief Rex",
            370.0,
            80.0,
            police_profile,
            "Guilty NPCs go straight to our cells!",
            "police",
        )
    )

    # 5. Chef Kenji (Japanese Kitchen / Restaurant)
    chef_profile = CharacterProfile(
        skin_color=COLOR_SKIN_PEACH,
        upperwear=Upperwear.SHIRT_ONLY,
        shirt_color=COLOR_CHEF_WHITE,
        lowerwear=Lowerwear.JEANS,
        pants_color=COLOR_DARK_GRAY,
        shoes=Shoes.SHOES,
        job=Job.COOK,
    )
    npcs.append(
        NPC(
            "Chef Kenji",
            720.0,
            360.0,
            chef_profile,
            "Fruit sandwiches & matcha dango made fresh!",
            "chef",
        )
    )

    # 6. Judge Katherine (Courtroom)
    judge_profile = CharacterProfile(
        skin_color=COLOR_SKIN_DARK,
        upperwear=Upperwear.JACKET_SHIRT,
        shirt_color=COLOR_WHITE,
        jacket_color=COLOR_JUDGE_BLACK,
        lowerwear=Lowerwear.JEANS,
        pants_color=COLOR_JUDGE_BLACK,
        shoes=Shoes.SHOES,
        job=Job.JUDGE,
    )
    npcs.append(
        NPC(
            "Judge Katherine",
            620.0,
            240.0,
            judge_profile,
            "Order in the court! I deliver the verdicts.",
            "judge",
        )
    )

    # 7. Officer Daisy (Garden Park Guard)
    guard_profile = CharacterProfile(
        skin_color=COLOR_SKIN_PEACH,
        upperwear=Upperwear.SHIRT_ONLY,
        shirt_color=COLOR_GREEN,
        lowerwear=Lowerwear.JEANS,
        pants_color=COLOR_DARK_JEANS,
        shoes=Shoes.SHOES,
        job=Job.GARDEN_GUARD,
        equipment=Equipment.BATON,
    )
    npcs.append(
        NPC(
            "Officer Daisy",
            670.0,
            90.0,
            guard_profile,
            "Keep off the grass and protect the garden!",
            "guard",
        )
    )

    # 8. Stylist Coco (Boutique)
    stylist_profile = CharacterProfile(
        skin_color=COLOR_SKIN_PALE,
        upperwear=Upperwear.JACKET_SHIRT,
        shirt_color=COLOR_PINK_BOXERS,
        jacket_color=COLOR_BLUE,
        lowerwear=Lowerwear.JEANS,
        pants_color=COLOR_JEANS_BLUE,
        shoes=Shoes.SHOES,
        tattoo=Tattoo.SCOUT,
        job=Job.NONE,
    )
    npcs.append(
        NPC(
            "Stylist Coco",
            120.0,
            480.0,
            stylist_profile,
            "Fashion is totally free! Change anytime!",
            "stylist",
        )
    )

    # 9. Citizen Walker Sam (Plaza)
    citizen_profile = CharacterProfile(
        skin_color=COLOR_SKIN_DARK,
        upperwear=Upperwear.SHIRT_ONLY,
        shirt_color=COLOR_YELLOW,
        lowerwear=Lowerwear.JEANS,
        pants_color=COLOR_JEANS_BLUE,
        shoes=Shoes.SHOES,
        tattoo=Tattoo.WALKER,
        job=Job.NONE,
        equipment=Equipment.MERF_GUN,
    )
    npcs.append(
        NPC(
            "Walker Sam",
            400.0,
            380.0,
            citizen_profile,
            "Stepping rhythm is key. Space left, Space right!",
            "walker",
        )
    )

    return npcs


def judge_npc_verdict(
    judge_player: PlayerEntity,
    target_npc: NPC,
    verdict: str,
    all_npcs: list[NPC],
) -> tuple[str, NPC | None]:
    """Applies judicial verdict to an NPC."""
    if verdict == "guilty":
        target_npc.is_in_prison = True
        target_npc.pos.x = 430.0 + random.uniform(-10, 10)
        target_npc.pos.y = 80.0 + random.uniform(-10, 10)

        r_names = ["Alex", "Jordan", "Taylor", "Morgan", "Casey"]
        replacement_name = f"Worker {random.choice(r_names)}"
        r_skins = [
            COLOR_SKIN_PEACH,
            COLOR_SKIN_TAN,
            COLOR_SKIN_DARK,
            COLOR_SKIN_PALE,
        ]
        replacement_profile = CharacterProfile(
            skin_color=random.choice(r_skins),
            upperwear=target_npc.profile.upperwear,
            shirt_color=target_npc.profile.shirt_color,
            jacket_color=target_npc.profile.jacket_color,
            lowerwear=Lowerwear.JEANS,
            pants_color=COLOR_JEANS_BLUE,
            shoes=Shoes.SHOES,
            job=target_npc.profile.job,
        )
        new_worker = NPC(
            name=replacement_name,
            x=400.0,
            y=530.0,
            profile=replacement_profile,
            default_message="Reporting from Homesland to take over the post!",
            workplace_role=target_npc.workplace_role,
        )
        new_worker.workplace_pos = target_npc.workplace_pos
        new_worker.travel_target = target_npc.workplace_pos
        new_worker.is_traveling_from_homesland = True
        all_npcs.append(new_worker)

        return (
            f"VERDICT: {target_npc.name} GUILTY! Sent to Prison! "
            f"{replacement_name} is walking from Homesland!",
            new_worker,
        )
    else:
        return (
            f"VERDICT: {target_npc.name} INNOCENT! Retains post with honor!",
            None,
        )
