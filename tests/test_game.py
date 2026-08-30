"""Test suite for Walking Privileges Granted (Town, Roles, Closet, and 20 Levels)."""

import pygame

from crossy.entities import (
    PlayerEntity,
    PoisonPool,
    create_default_npcs,
    judge_npc_verdict,
)
from crossy.levels.definitions import create_all_levels
from crossy.levels.engine import LevelEngine
from crossy.models.profile import (
    CharacterProfile,
    Equipment,
    FoodItem,
    Job,
    MasterinoSpecialty,
    Shoes,
    Tattoo,
    Upperwear,
)
from crossy.models.top_walker import TopDownWalkerState
from crossy.models.walker import WalkerState
from crossy.scenes import TownPlayScene


def test_walker_step_alternation() -> None:
    """Test that Space key alternates stepping left foot and right foot."""
    walker = WalkerState()
    assert walker.current_foot == "left"
    assert not walker.is_flopped

    step1 = walker.press_space()
    assert step1 == "stepped_left"
    assert walker.current_foot == "right"
    assert walker.total_steps == 1

    step2 = walker.press_space()
    assert step2 == "stepped_right"
    assert walker.current_foot == "left"
    assert walker.total_steps == 2


def test_flop_and_stand_up() -> None:
    """Test that R flops and Space stands the character up."""
    walker = WalkerState()
    assert not walker.is_flopped

    flop_result = walker.press_flop()
    assert flop_result == "flopped"
    assert walker.is_flopped is True

    stand_result = walker.press_space()
    assert stand_result == "stood_up"
    assert walker.is_flopped is False


def test_masterino_shirt_ripping_and_buying() -> None:
    """Test Masterino mafia can rip shirt and buy a fresh one for free."""
    player = PlayerEntity(200.0, 200.0)
    player.profile.job = Job.MASTERINO
    player.profile.upperwear = Upperwear.SHIRT_ONLY

    assert player.rip_shirt() is True
    assert player.profile.upperwear == Upperwear.BARE

    assert player.buy_shirt() is True
    assert player.profile.upperwear == Upperwear.SHIRT_ONLY
    assert "FREE" in player.last_action_message


def test_cook_japanese_food() -> None:
    """Test Cook role can prepare Japanese delicacies for free."""
    player = PlayerEntity(200.0, 200.0)
    player.profile.job = Job.COOK

    res = player.cook_food(FoodItem.FRUIT_SANDWICH)
    assert res == FoodItem.FRUIT_SANDWICH.value
    assert player.profile.held_food == "Japanese Fruit Sandwich"
    assert "Delicious Japanese meal" in player.last_action_message

    player.cook_food(FoodItem.RAMEN)
    assert player.profile.held_food == "Steaming Tonkotsu Ramen"


def test_judge_verdict_and_homesland_worker_replacement() -> None:
    """Test Judge delivers Guilty verdict and calls new worker from Homesland."""
    player = PlayerEntity(200.0, 200.0)
    player.profile.job = Job.JUDGE

    npcs = create_default_npcs()
    chef_npc = next(n for n in npcs if n.workplace_role == "chef")
    orig_x, orig_y = chef_npc.workplace_pos

    msg, new_worker = judge_npc_verdict(player, chef_npc, "guilty", npcs)
    assert chef_npc.is_in_prison is True
    assert "GUILTY" in msg
    assert new_worker is not None
    assert new_worker.workplace_role == "chef"
    assert new_worker.travel_target == (orig_x, orig_y)
    assert new_worker.is_traveling_from_homesland is True
    assert len(npcs) == 10

    guard_npc = next(n for n in npcs if n.workplace_role == "guard")
    innocent_msg, no_worker = judge_npc_verdict(player, guard_npc, "innocent", npcs)
    assert guard_npc.is_in_prison is False
    assert "INNOCENT" in innocent_msg
    assert no_worker is None


def test_viper_masterino_poison_floor() -> None:
    """Test Viper Masterino role can poison the floor with venom slime."""
    player = PlayerEntity(200.0, 200.0)
    player.profile.job = Job.NONE
    assert player.drop_poison() is None

    player.profile.job = Job.MASTERINO
    player.profile.masterino_specialty = MasterinoSpecialty.VIPER
    pool = player.drop_poison()
    assert isinstance(pool, PoisonPool)
    assert pool.lifetime > 0.0
    assert "venom slime" in player.last_action_message


def test_shapeshifter_masterino_disguise() -> None:
    """Test Shapeshifter Masterino can disguise as an NPC and revert."""
    player = PlayerEntity(200.0, 200.0)
    player.profile.job = Job.MASTERINO
    player.profile.masterino_specialty = MasterinoSpecialty.SHAPESHIFTER

    npcs = create_default_npcs()
    target_npc = npcs[0]

    assert player.shapeshift(target_npc) is True
    assert player.profile.disguised_name == target_npc.name

    assert player.shapeshift(target_npc) is True
    assert player.profile.disguised_name is None


def test_all_town_npcs_and_masterino_base_placement() -> None:
    """Test all town NPCs exist and Viper/Shapeshifter are stationed in base."""
    npcs = create_default_npcs()
    names = [n.name for n in npcs]

    assert "Don Masterino" in names
    assert "Viper Masterino" in names
    assert "Shapeshifter Masterino" in names
    assert "Police Chief Rex" in names
    assert "Chef Kenji" in names
    assert "Judge Katherine" in names
    assert "Officer Daisy" in names
    assert "Stylist Coco" in names
    assert "Walker Sam" in names

    viper = next(n for n in npcs if n.name == "Viper Masterino")
    shapeshifter = next(n for n in npcs if n.name == "Shapeshifter Masterino")
    don = next(n for n in npcs if n.name == "Don Masterino")

    assert viper.pos.y < don.pos.y
    assert shapeshifter.pos.y < don.pos.y


def test_torominos_finger_powers_and_tattoo_rules() -> None:
    """Test Torominos Finger features, red eyes, and back tattoo logic."""
    profile = CharacterProfile(
        job=Job.NONE,
        upperwear=Upperwear.JACKET_SHIRT,
        equipment=Equipment.TOROMINOS_FINGER,
        tattoo=Tattoo.NONE,
    )
    assert profile.has_torominos_finger()
    assert profile.has_red_eyes()
    assert profile.has_torominos_markings()
    assert profile.can_rip_shirt()


def test_all_20_levels_exist_and_are_valid() -> None:
    """Test that all 20 levels are defined with spawn, walls, and goals."""
    levels = create_all_levels()
    assert len(levels) == 20

    for idx, lvl in enumerate(levels, start=1):
        assert lvl.number == idx
        assert lvl.spawn_x > 0
        assert lvl.spawn_y > 0
        assert len(lvl.walls) > 0
        assert lvl.goal_rect.width > 0 and lvl.goal_rect.height > 0


def test_level_10_plant_officer_shoes_grass_catch_and_k_key() -> None:
    """Test Level 10 Plant Officer captures shoes on grass, K resets barefoot."""
    levels = create_all_levels()
    lvl10 = levels[9]
    assert lvl10.number == 10

    profile = CharacterProfile(shoes=Shoes.SHOES)
    engine = LevelEngine(lvl10, profile)
    engine.walker.x = 250.0
    engine.walker.y = 250.0

    engine.press_space()
    assert engine.is_caught is True
    assert "PLANT OFFICER" in engine.caught_message

    success = engine.press_k_remove_shoes_and_restart()
    assert success is True
    assert profile.shoes == Shoes.BAREFOOT
    assert engine.is_caught is False
    assert engine.walker.x == lvl10.spawn_x


def test_top_down_walker_rotation_and_feet() -> None:
    """Test top-down character rotating legs and feet position calculations."""
    top_walker = TopDownWalkerState(x=100.0, y=100.0, angle=0.0)

    lx, ly = top_walker.get_left_foot_pos()
    rx, ry = top_walker.get_right_foot_pos()
    assert lx > 100.0
    assert ly < 100.0
    assert rx > 100.0
    assert ry > 100.0

    top_walker.flip_left_foot()
    assert top_walker.left_flipped
    new_lx, new_ly = top_walker.get_left_foot_pos()
    assert new_ly > 100.0


def test_scene_transitions() -> None:
    """Test pressing C switches to closet, and L switches to level mode."""
    player = PlayerEntity(300.0, 300.0)
    town_scene = TownPlayScene(player)

    c_event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_c)
    town_scene.handle_events([c_event])
    assert town_scene.switch_to_customization is True

    l_event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_l)
    town_scene.handle_events([l_event])
    assert town_scene.switch_to_level_mode is True
