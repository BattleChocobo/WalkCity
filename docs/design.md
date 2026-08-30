# Visual & Game Design Specification (`design.md`)

This document defines the visual identity, art direction, and geometric rendering rules for **Walking Privileges Granted**.

---

## 1. Design Philosophy: 16-Bit Geometric Minimalism

The game uses vector and primitive form rendering using `pygame.draw` functions (`polygon`, `rect`, `circle`, `line`). No bitmap or `.png` assets are loaded.

---

## 2. Character Anatomy

### Free-Roam Character
- **Head & Eyes:** Circular head with normal eyes or glowing red eyes (if Torominos Finger / Cultist).
- **Torso:** Bare torso with abdominal shading, shirt-only layer, or layered jacket and shirt.
- **Arms & Hands:** Articulated arms holding equipped items (Torominos Finger relic, Merf toy gun, Security Baton).
- **Legs & Feet:** Jeans or boxer shorts with bare legs, colored sneakers with white soles, or bare feet.
- **Back Tattoos:** Displayed when facing north/away from camera (Scout Crown, Masterinos M, Walker Foot, Torominos Eye).

### Level Mode Character (Top-Down View)
- **Top-Down Perspective:** Overhead circular head, shoulder line, nose pointer, and spread rotating legs.
- **Leg Angles:** Left leg (`angle - 45°`) and Right leg (`angle + 45°`), flipping to `+45°` / `-45°` upon wall contact.
- **Feet:** Rendered at leg tips with shoe or skin tones.

---

## 3. Color Palette Constants

- Background/Roads: `(70, 75, 85)`
- Sidewalks: `(100, 105, 120)`
- Grass: `(34, 139, 34)` and Dark Grass: `(20, 100, 20)`
- Walls: `(80, 84, 96)` with dark core `(40, 44, 52)`
- Torominos Glow: `(255, 20, 40)`
- UI Accent / Highlights: `(255, 215, 0)` and `(0, 200, 255)`
