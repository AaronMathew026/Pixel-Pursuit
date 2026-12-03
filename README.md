<p align="center">
  <img src="docs/banner.png" alt="Pixel Pursuit" width="800">
</p>

<h3 align="center">A 2D top-down heist game — built in Python and Pygame as my A-level Computer Science NEA project (2024–25).</h3>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white">
  <img alt="Pygame" src="https://img.shields.io/badge/Pygame-2.x-8BC542">
  <img alt="SQLite" src="https://img.shields.io/badge/SQLite-accounts%20%2B%20leaderboard-003B57?logo=sqlite&logoColor=white">
  <img alt="Tiled" src="https://img.shields.io/badge/Maps-Tiled%20TMX-5ba100">
  <img alt="Platform" src="https://img.shields.io/badge/Platform-Windows-0078D6?logo=windows&logoColor=white">
  <img alt="License" src="https://img.shields.io/badge/License-MIT-black">
</p>

---

![Gameplay](docs/gameplay_shop.gif)

## 🚨 The Job

Pick a character, pick a target, and work your way up from a corner shop stick-up to the United Depository. Grab the goods, dodge the guards, kill the bosses, and get your name on the leaderboard before the timer runs out and your three lives are gone.

| Heist | Parts | What to expect |
|---|---|---|
| 🏪 **The Corner Shop** | 3 | Street stick-up → store interior → the back-room drug den |
| 🏦 **ALM Bank** | 3 | Entrance, lobby and vault locker room — patrolled by guards and a boss |
| 🏛️ **United Depository** | 1 | The final job |
| ♾️ **Endless Mode** | — | Survive the crowd. How long can you last? |

## ✨ Features

- **A full account system** — register, log in, and track your progress across all three heists, backed by SQLite. Credentials are SHA-256-hashed when checked.
- **A persistent leaderboard** — score, time and kills per player, sorted with a hand-written **merge sort** (no `sorted()` allowed!).
- **Four weapons** — Glock, rifle, tactical shotgun and a sniper, each with its own damage, speed and capacity. Switch with keys `1`–`4`, reload with `R`.
- **Gadget hotbar** — rope, shovel, bolt cutters, masks, money bags… and Milo the dog. Use the selected item with `E`.
- **Lives & objectives** — three hearts per run, with on-screen objectives telling you what to grab next.
- **Boss fights** — every heist ends with a boss.
- **Hand-built maps** — every level is a Tiled TMX map rendered by a custom map loader with tile-based collision detection.

<details>
<summary>🎮 More footage (GIFs)</summary>

| | |
|:---:|:---:|
| ![Register](docs/register.gif) | ![Level select](docs/level_select.gif) |
| **Register an account** | **Level select** |
| ![Corner shop](docs/gameplay_shop.gif) | ![Bank](docs/gameplay_bank.gif) |
| **The Corner Shop** | **ALM Bank lobby** |

</details>

## ▶️ How to run

> [!NOTE]
> The game is written with Windows-style asset paths, so run it on **Windows**.

1. Install Python 3.8+ and add it to PATH.
2. Install the dependencies:

   ```bat
   pip install -r requirements.txt
   ```

3. Run the game from the repo root (the maps and assets load relative to it):

   ```bat
   python Main.py
   ```

4. On first launch the game creates its SQLite databases (`players.db`, `leaderboard.db`, `inventory.db`, `Items.db`) — just **register** an account and start pulling jobs.

### Controls

| Input | Action |
|---|---|
| `W A S D` | Move |
| Mouse | Aim |
| Left click | Shoot |
| `1` `2` `3` `4` | Switch weapon |
| `E` | Use selected hotbar item |
| `R` | Reload |
| `Enter` / `Backspace` | Confirm / delete text |

## 🧱 How it's built

```
Main.py            ~3,400 lines — game loop, menus, login, player, enemies,
                   weapons, items, objectives, lives, HUD and all three heists
Map_Loader_CS.py     ~290 lines — custom TMX map loader: renders every tile
                   layer with Pygame and extracts per-tile collision data
Databases.py         ~390 lines — SQLite layer: players, leaderboard, items and
                   inventory + SHA-256 hashing + a hand-written merge sort
Settings.py           ~30 lines — screen, player and tile constants
Sprites.py                  — Pygame bootstrap import
```

- **Maps** are built in [Tiled](https://www.mapeditor.org/) and loaded with [pytmx](https://github.com/bitcraft/pytmx). The loader (`Map_Loader_CS.py`) renders each visible tile layer to a surface once, then blits it — and pulls out unmoveable tiles for collision checks against the player.
- **Accounts and progress** live in SQLite. On launch the game creates any missing tables, seeds the item catalogue, and loads every account's credentials into an in-memory SHA-256-hashed lookup table for login checks.
- **The leaderboard** is read from SQLite into Python lists and ranked with a merge sort written from scratch — scores, times and kills each get their own ranking table.
- **Enemies** patrol, chase and shoot; every heist ends in a boss fight with its own weapon.

## 🗺️ Project structure

```
├── Main.py                    # the game
├── Map_Loader_CS.py            # TMX loader + collision
├── Databases.py                # SQLite + merge sort + hashing
├── Settings.py / Sprites.py
├── ALM BANK/                   # bank heist maps + tilesets
├── Level 1 - P2/               # corner shop part 2 map + tilesets
├── Level_1 UPDATED/            # corner shop part 1 map + tilesets
├── Level_1_P3/                 # drug den map
├── Endless_Mode/               # endless map
├── Level_1_CS_Assets/          # shared tileset images
├── Tilesets/                   # Modern Interiors tileset
├── Images/                     # UI, characters, enemies, items, screens
├── Audios/                     # music + SFX
└── Fonts/                      # FFFFORWA
```

## ⚠️ Known issues

- **Windows only** — asset paths are Windows-style (`Images\...`), so the game won't find its art on Linux/macOS.
- **ALM Bank part 3 needs one missing image.** The map references `maxresdefault.jpg` (a picture displayed inside the vault), which lived outside the project folder on my dev machine. Drop a 1280×720 `maxresdefault.jpg` into `ALM BANK/` and the tileset `maxresdefault.tsx` will find it — every other map runs as-is.
- The GIFs above come from my original dev recording, so the debug collision boxes are visible around the player.
- The enemy/boss sprites in this repo are simple pixel-art stand-ins; the original sprites were photo collages I've kept offline.

## 🙏 Credits

**Code:** Aaron Mathew · A-level Computer Science NEA (non-exam assessment), 2024–25.

**Assets** (free packs — thanks to the creators):
- *Modern Interiors* (free edition) by **LimeZu** — interior tilesets
- *Pixel Art Top Down — Basic* — outdoor tiles (`Level_1_CS_Assets/Sources/`)
- *FFF Forward* font — in-game typography
- 8-bit SFX from free sound libraries

**Music/SFX:** the game mixes free 8-bit SFX with meme clips and a track from the *GTA Online — Diamond Casino Heist* score for the heist levels. All rights belong to their owners; this is a non-commercial school project.

## 📄 License

The code is released under the MIT License — see [LICENSE](LICENSE). Third-party assets remain the property of their respective creators and are subject to the licences above.

---

<p align="center"><i>Revised &amp; reviewed by <a href="https://github.com/AaronMathew026/Amadeus-AMTH">AMADEUS</a> 🔥</i></p>
