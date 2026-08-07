# Asset Management & Naming Guide

This guide standardizes how static assets (images, audio, fonts, levels) are structured, named, and formatted within the repository.

---

## 1. Directory Structure

Place all game assets under the root `/assets/` directory.

```text
assets/
├── audio/
│   ├── bgm/                  # Background music track loops (.ogg / .mp3)
│   └── sfx/                  # Sound effects (.wav / .ogg)
├── fonts/                    # TrueType / OpenType font files (.ttf, .otf)
├── images/
│   ├── background/           # Background textures and parallax layers
│   ├── ui/                   # Buttons, HUD icons, menu elements
│   └── sprites/              # Game entity sprites & spritesheets
└── maps/                     # Tiled JSON files, level metadata (.json, .tmx)
```

---

## 2. File Naming Conventions

All asset filenames must use **snake_case** combined with explicit prefixes identifying the type or purpose of the asset.

### Image Prefix Table
| Type | Prefix | Example |
| :--- | :--- | :--- |
| Sprite | `spr_` | `spr_player_idle.png`, `spr_car_red.png` |
| UI Element | `ui_` | `ui_button_start_normal.png`, `ui_icon_heart.png` |
| Background | `bg_` | `bg_forest_parallax_01.png` |
| Tile Set | `tileset_` | `tileset_grasslands.png` |

### Audio Prefix Table
| Type | Prefix | Example |
| :--- | :--- | :--- |
| Sound Effect | `sfx_` | `sfx_player_jump.wav`, `sfx_coin_collect.wav` |
| Background Music | `bgm_` | `bgm_level_01.ogg`, `bgm_main_menu.ogg` |

---

## 3. Recommended Formats & Specifications

### Audio Specifications
- **Sound Effects (`sfx_`):** Use `.wav` or uncompressed `.ogg` for zero-latency playback. Keep sample rate at `44100Hz`, 16-bit.
- **Background Music (`bgm_`):** Use `.ogg` (preferred) or `.mp3` to save memory. Streams directly from disk via `pygame.mixer.music`.

### Image Specifications
- **Transparency:** PNG-24 with alpha channel.
- **Power of Two:** Spritesheets should ideally use dimensions in powers of two (`256x256`, `512x512`) for hardware texture alignment.
- **Pixel Art:** Disable smoothing when scaling surfaces in code (`pygame.transform.scale` vs `pygame.transform.smoothscale`).
