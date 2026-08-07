# Project Specification: Cross the Chicken's Road

This document details the game design, narrative concept, atmosphere, gameplay mechanics, and accessibility features for **Cross the Chicken's Road**.

---

## 1. Overview & Vision

- **Game Title:** *Cross the Chicken's Road*
- **Genre:** Retro Arcade / Endless Frogger-like
- **Target Audience:** Kids & Casual Arcade Gamers
- **Elevator Pitch:** A kid-friendly, "spooky" twist on the classic *Crossy Road* formula. The player controls a geometric Chicken hopping across eerie roads and ghostly rivers while fleeing from a looming geometric Monster stalking them from the bottom of the screen.
- **Tone & Mood:** "Scooby-Doo Spooky" — Suspenseful, atmospheric, and eerie, but completely safe, lighthearted, and fun for children. No gore, violence, or intense jump scares.

---

## 2. Atmosphere & Visual Design

Following the strict vector/form-only aesthetic defined in `docs/design.md`:

### Eerie Environmental Effects
- **Dark Night Sky:** Pitch-black background (`#000000`) representing a midnight landscape.
- **Headlight Beams:** Ghost vehicles project bright yellow rectangular beams (`#FFFF00`) that pierce through the darkness before the vehicle itself enters the screen, giving players a visual warning.
- **Spectral Rivers:** Dark blue/gray river bands with floating dim-white wave markers (`#555555`).
- **Fog of War Overlay:** The top and bottom edges of the display fade to black, restricting far-distance vision to heighten suspense.

---

## 3. Core Mechanics & Controls

### Movement
- **Grid-Based Hopping:** The Chicken moves in fixed grid increments (e.g., 32x32 pixel tiles) in four cardinal directions (Up, Down, Left, Right).
- **Controls:** Arrow keys, WASD, or gamepad D-pad.

### Hazards & Terrain
1. **Roads & Ghost Vehicles:** Lanes where geometric cars and trucks speed horizontally. 
2. **Rivers & Phantom Logs:** Water hazards that sink the Chicken unless it lands on top of horizontally moving wooden logs or lilypads.
3. **Safe Zones:** Grass strips where the player can pause to plan their next moves.

---

## 4. The Monster Mechanic

A massive, pulsating geometric entity (a composite of bright magenta `#AA00AA` polygons with glowing yellow eyes) slowly stalks the player from the bottom edge of the screen.

- **Auto-Scroll Enforcer:** The Monster serves as a gentle timer. If the player stays idle on a safe strip for too long, the Monster creeps upward, urging forward progress.
- **Visual & Audio Cues:** As the Monster gets closer, the screen border subtly pulses red/magenta, and an eerie low-frequency heartbeat sound effect accelerates.

---

## 5. Accessibility & Difficulty Modes

To ensure the game is accessible and fun for children of all skill levels, three distinct play modes are provided:

### 1. Standard Mode
- Balanced movement speeds for vehicles and logs.
- Colliding with a vehicle or falling into the river resets the player back a few rows rather than triggering a permanent "Game Over", allowing kids to continue playing while learning.

### 2. Easy Mode
- Slower vehicle speeds and wider gaps between cars.
- Flashing red indicator lights mark road lanes 1.5 seconds before a vehicle appears.
- The Monster moves at 50% speed.

### 3. Invincible / Sandbox Mode (Ghost Chicken)
- **Ghost Transformation:** The Chicken glows in electric cyan (`#00FFFF`) with a semi-transparent outline.
- **Phase Through Hazards:** The player cannot die. Cars pass harmlessly through the Chicken, and the Chicken floats across river water without needing logs.
- **The Monster Bumper:** If the Monster catches up to the player in Invincible Mode, **it does not harm or kill the Chicken**. Instead, it gently **pushes the Chicken forward** onto the next valid grid tile, acting as a helpful bumper to keep the adventure going effortlessly.
