"""Character appearance, jobs, equipment, and clothing customization."""

from dataclasses import dataclass
from enum import StrEnum

from crossy.config import (
    COLOR_BLUE,
    COLOR_BROWN,
    COLOR_JEANS_BLUE,
    COLOR_RED,
    COLOR_SKIN_PEACH,
)


class Upperwear(StrEnum):
    """Upperwear styles."""

    JACKET_SHIRT = "jacket_shirt"  # jacket n shirt
    SHIRT_ONLY = "shirt_only"  # no jacketed shirt
    BARE = "bare"  # no shirt nor jacket


class Lowerwear(StrEnum):
    """Lowerwear pants styles."""

    JEANS = "jeans"
    BOXERS = "boxers"


class Shoes(StrEnum):
    """Footwear options."""

    SHOES = "shoes"
    BAREFOOT = "barefoot"


class Job(StrEnum):
    """Available occupations."""

    NONE = "none"  # Walker / Citizen
    MASTERINO = "masterino"  # Mafia of the Masterinos
    GARDEN_GUARD = "garden_guard"  # Guard for the garden
    COOK = "cook"  # Chef / Japanese food cook
    JUDGE = "judge"  # Judgeman / Judgewoman


class MasterinoSpecialty(StrEnum):
    """Specialized roles within the Masterinos Mafia."""

    NONE = "none"
    VIPER = "viper"  # Viper Masterino - can poison the floor
    SHAPESHIFTER = "shapeshifter"  # Shapeshifter Masterino - disguise as NPCs


class Tattoo(StrEnum):
    """Tattoo designs."""

    NONE = "none"
    SCOUT = "scout"  # Back tattoo that is a crown
    MAFIA = "mafia"  # M for Masterino
    WALKER = "walker"  # Foot tattoo
    TOROMINOS_CULTIST = "torominos_cultist"  # Red eyes tattoo


class Equipment(StrEnum):
    """Equippable hand items and artifacts."""

    NONE = "none"
    TOROMINOS_FINGER = "torominos_finger"
    MERF_GUN = "merf_gun"
    BATON = "baton"


class FoodItem(StrEnum):
    """Japanese culinary delicacies cooked by the Cook role."""

    FRUIT_SANDWICH = "Japanese Fruit Sandwich"
    ONIGIRI = "Salmon Onigiri"
    MATCHA_DANGO = "Sweet Matcha Dango"
    RAMEN = "Steaming Tonkotsu Ramen"
    MELON_PAN = "Crispy Melon Pan"


@dataclass
class CharacterProfile:
    """Stores a character's complete visual and role configuration."""

    skin_color: tuple[int, int, int] = COLOR_SKIN_PEACH
    upperwear: Upperwear = Upperwear.SHIRT_ONLY
    shirt_color: tuple[int, int, int] = COLOR_RED
    jacket_color: tuple[int, int, int] = COLOR_BLUE
    lowerwear: Lowerwear = Lowerwear.JEANS
    pants_color: tuple[int, int, int] = COLOR_JEANS_BLUE
    shoes: Shoes = Shoes.SHOES
    shoe_color: tuple[int, int, int] = COLOR_BROWN
    tattoo: Tattoo = Tattoo.NONE
    job: Job = Job.NONE
    masterino_specialty: MasterinoSpecialty = MasterinoSpecialty.NONE
    equipment: Equipment = Equipment.NONE
    disguised_name: str | None = None
    held_food: str = ""

    def has_torominos_finger(self) -> bool:
        """Check if character has the Torominos Finger equipped."""
        return self.equipment == Equipment.TOROMINOS_FINGER

    def can_rip_shirt(self) -> bool:
        """Check if character has the ability to rip off their shirt."""
        if self.upperwear == Upperwear.BARE:
            return False
        return self.job == Job.MASTERINO or self.has_torominos_finger()

    def rip_shirt(self) -> bool:
        """Rips off the upperwear down to bare torso if allowed."""
        if self.can_rip_shirt():
            self.upperwear = Upperwear.BARE
            return True
        return False

    def can_poison_floor(self) -> bool:
        """Check if character can drop poison slime pool on floor."""
        return (
            self.job == Job.MASTERINO
            and self.masterino_specialty == MasterinoSpecialty.VIPER
        ) or self.has_torominos_finger()

    def can_shapeshift(self) -> bool:
        """Check if character can disguise/shapeshift into NPCs."""
        return (
            self.job == Job.MASTERINO
            and self.masterino_specialty == MasterinoSpecialty.SHAPESHIFTER
        ) or self.has_torominos_finger()

    def can_judge(self) -> bool:
        """Check if character can deliver verdicts to NPCs."""
        return self.job == Job.JUDGE

    def can_cook(self) -> bool:
        """Check if character can cook Japanese foods at kitchen."""
        return self.job == Job.COOK

    def get_effective_back_tattoo(self) -> Tattoo:
        """Determine the visible back tattoo according to job and finger rules."""
        if self.has_torominos_finger():
            return self.tattoo

        if self.job == Job.MASTERINO and self.tattoo == Tattoo.NONE:
            return Tattoo.MAFIA

        return self.tattoo

    def has_red_eyes(self) -> bool:
        """Check if character has glowing red eyes."""
        return self.has_torominos_finger() or self.tattoo == Tattoo.TOROMINOS_CULTIST

    def has_torominos_markings(self) -> bool:
        """Check if character has body markings from Torominos Finger."""
        return self.has_torominos_finger()
