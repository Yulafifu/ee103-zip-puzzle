# Zip Route (EE103 Bonus Project)

A Python and Pygame implementation of the Zip (Numberlink) puzzle game built for EE103 Introduction to Programming. The goal is to draw a single continuous path starting from `1`, visiting every numbered checkpoint in order, and filling every cell on the board exactly once.

## What's Included

- **15 Progressive Levels (3x3 to 8x8):** Starts with quick 3x3 warmups and scales up to 8x8 boards with verified Hamiltonian paths.
- **Decoupled Game Logic:** Core puzzle rules (`is_adjacent`, `can_move`, `is_solved`) live in `logic.py` with zero Pygame imports and are covered by unit tests in `test_logic.py`.
- **15 Procedural Themes:** Each level has its own light-to-dark animated Pygame background rendered in code without external image assets.
- **Secret Apple Vault & 4x4 Finale:** Clearing each level awards a themed apple. Collecting all 15 unlocks an underground 4x4 worm finale (`bonus.py`) that reveals a hidden phrase.

## Project Files

- `logic.py` — Pure Python rules (`is_adjacent`, `can_move`, `is_solved`, `find_start_cell`, `apply_move`).
- `test_logic.py` — Unit tests with `assert` statements for every core logic function.
- `levels.py` — Grid sizes and checkpoint coordinates for all 15 levels.
- `themes.py` — Procedural 60 FPS background scenery and particle effects.
- `bonus.py` — Secret Apple Vault UI and the 4x4 Orchard Burrow worm finale.
- `game.py` — Main Pygame loop, board rendering, HUD, and mouse/keyboard controls.

## How to Run

1. Install Pygame (Python 3 required):
```bash
pip install pygame
```
2. Run the logic unit tests:
```bash
python test_logic.py
```
3. Start the game:
```bash
python game.py
```

## Controls

- **Left Click / Drag:** Extend the path cell by cell.
- **Backtrack / Z:** Undo the last step.
- **R:** Restart the current level.
- **Left / Right Arrow:** Switch between levels.

## AI Usage Disclosure

**Tool Used:** Google Gemini

Gemini was used to plan the modular file structure, verify level solvability, iterate on procedural Pygame backgrounds and UI layout, and write unit tests. All core logic functions in `logic.py` were reviewed and tested before submission.

### Example Prompts
1. "Separate the Zip Puzzle rules into a pure Python logic.py (is_adjacent, can_move, is_solved) and write at least 3 assert tests for each function."
2. "Level 15 felt too easy because of the spiral layout—redesign the higher levels up to 8x8 with trickier turns and verify that every level is solvable."
3. "Add a 15-apple collection vault where each cleared level gives a themed apple, and collecting all 15 unlocks a 4x4 worm finale that reveals a 15-letter English phrase."