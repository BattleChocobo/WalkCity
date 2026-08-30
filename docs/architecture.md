# Game Architecture Guide (`architecture.md`)

This document outlines the architecture for **Walking Privileges Granted**.

---

## 1. Directory Structure

```text
src/crossy/
├── config.py                 # Color constants, screen dimensions, frame rate
├── entities/                 # Player, NPC, and projectile models
│   └── __init__.py
├── levels/                   # 20 stage geometry and physics simulation
│   ├── __init__.py
│   ├── definitions.py        # Level layouts and goal coordinates
│   └── engine.py             # Collision detection, foot spin, and Plant Officer capture
├── models/                   # Core state machines
│   ├── __init__.py
│   ├── profile.py            # Character profile, clothing, tattoos, jobs, artifacts
│   ├── top_walker.py         # Top-down rotating walker state and leg math
│   └── walker.py             # Step alternation and flop state
├── scenes/                   # Scene state controllers
│   ├── __init__.py
│   ├── base.py               # BaseScene interface
│   ├── level_scene.py        # 20-stage level mode scene and level select
│   └── ...                   # TownPlayScene, CustomizationScene
├── utils/                    # Shared bubbles and math utilities
│   └── __init__.py
└── views/                    # Procedural shape rendering
    ├── __init__.py
    ├── character.py          # Free-roam 2D character drawing
    ├── level_view.py         # Level mode walls, grass, goal, and capture modal
    ├── top_character.py      # Top-down character drawing with rotating legs
    └── town.py               # Free-roam town map drawing
```

---

## 2. State & Scene Routing

- `main.py` executes the deterministic Pygame loop (Events -> Update -> Render -> Flip).
- `CharacterProfile` is shared across all scenes, ensuring clothes, tattoos, jobs, and equipment persist between Town Mode, Closet, and Level Mode.
