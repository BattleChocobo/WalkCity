# Pygame Testing Guide (`testing.md`)

This document details automated testing strategies for **Walking Privileges Granted**.

---

## 1. Test Strategy

1. **Headless Execution:** All Pygame tests run headlessly using dummy video and audio drivers (`SDL_VIDEODRIVER=dummy`, `SDL_AUDIODRIVER=dummy`).
2. **Logic & Physics Verification:**
   - Step alternation (Left -> Right -> Left).
   - Flop & stand-up sequence.
   - Masterino & Torominos shirt ripping rules.
   - Top-down leg rotation and foot coordinate math.
   - Wall collisions blocking body movement and flipping feet.
   - Level 10 Plant Officer shoes-on-grass capture and `K` key barefoot reset.
   - Level completion progression from Level 1 through 20.
   - Scene transitions between Town, Closet, and Level Mode.

---

## 2. Running Tests

```bash
uv run pytest -v
```
