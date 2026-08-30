# Walking Privileges Granted

A 2D retro arcade game featuring an expanded Free-Roam Town mode and a 20-Stage Level Mode with open rotating legs, foot wall-spin physics, and the Level 10 Plant Officer challenge.

---

## 🎮 Game Modes & New Roles

### 1. Town Free-Roam Mode
- **Cook (Japanese Chef):** Cook delicious Japanese foods for free at the Kitchen (Fruit Sandwiches with fresh whipped cream & strawberries, Salmon Onigiri, Sweet Matcha Dango, and Tonkotsu Ramen).
- **Judge (Judgeman / Judgewoman):** Deliver judicial verdicts to any worker NPC!
  - **Guilty:** The convicted NPC is escorted to the iron-barred Prison Cell inside the Police Hub! A new replacement worker immediately walks from **Homesland** to take their post.
  - **Innocent:** Clears their name so they keep working with honor.
- **Masterinos Mafia Specialties (Inside Base behind Don Masterino):**
  - **Viper Masterino:** Press **[ V ]** to coat the ground in bubbling venom slime puddles!
  - **Shapeshifter Masterino:** Press **[ Z ]** to disguise into any citizen NPC in town!
  - **Don Masterino:** Stand guard at the front of the lair with red carpet and mafia crates.
- **Police Hub & Jail:** Visit the Police Chief and inspect guilty NPCs doing time behind iron prison bars.
- **Garden Guard:** Enforce flowerbed rules and prevent citizens from stepping on the grass.

### 2. Level Mode (20 Stages)
- Top-down view with open, spread legs that rotate with your character.
- **Foot Wall-Spin Mechanic:** When a foot hits a wall, that leg flips/spins to the opposite side while body movement is blocked.
- **Level 10 Boss - The Forbidden Plant Garden:**
  - Guarded by the **Plant Officer**.
  - **Shoes are strictly forbidden on grass!** Stepping onto grass with shoes triggers Plant Officer capture.
  - Press **[ K ]** to remove your shoes and restart the stage barefoot.
  - **Barefoot players can freely walk across the grass** to reach the goal portal!
- **Stages 1-9 & 11-20:** Progressive wall maze obstacle courses testing foot rotation and timing.

---

## 🕹️ Controls

| Key | Action |
| --- | --- |
| **SPACE** | Step forward (alternates Left foot, then Right foot). Stands up after flop. |
| **W / A / S / D** (or Arrows) | Steer facing direction (rotate in Level Mode, navigate menus). |
| **R** | Flop down (Town) / Restart stage (Level Mode) / Rotate preview (Closet). |
| **C / TAB** | Open 100% Free Customization Closet & Roles Wardrobe. |
| **L** | Switch between Town Mode and Level Mode (or open Level Select). |
| **J** | Deliver Judge Verdict on nearby NPC ([1] Guilty -> Prison / [2] Innocent). |
| **K** | Open Japanese Cooking Menu (Cook) / Remove shoes to go Barefoot (Level 10). |
| **V** | Drop floor poison slime pool (Viper Masterino role). |
| **Z** | Shapeshift & disguise as closest NPC (Shapeshifter Masterino role). |
| **B** | Buy / Equip a fresh new shirt for FREE when ripped off. |
| **T** | Rip off shirt (Masterinos Mafia or Torominos Finger). |
| **E** | Talk to nearby NPCs in Town. |
| **Q / X** | Threaten NPCs (Masterinos Mafia or Torominos Finger). |
| **F** | Use equipped item (fire Merf toy gun foam dart or swing Security Baton). |
| **ESC / ENTER** | Return to Town / Advance to next stage / Close menu. |

---

## 🚀 How to Run

```bash
# Setup dependencies
uv sync

# Run the Game
uv run python -m crossy.main

# Run Code Formatting & Linting
uv run ruff format .
uv run ruff check .

# Run Full Test Suite
uv run pytest
```
