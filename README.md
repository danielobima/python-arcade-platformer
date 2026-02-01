# Arcade Platformer

A 2D platformer game built with Python and the [Arcade](https://api.arcade.academy/) library.

## Features

- **Classic Platforming**: Jump, run, and explore levels.
- **Enemies**: Alien enemies that patrol platforms. Jump on them to defeat them!
- **Health System**: Visual health bar. Take damage from enemies and lava.
- **Multiple Levels**: Progression system with map loading.
- **Game States**: Start Menu, Game View, Game Over, and Win screens.
- **Physics**: Custom physics integration for player and enemies.

## Setup

1. **Prerequisites**: Python 3.10+ installed.

2. **Create a Virtual Environment**:

   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**:

   ```bash
   pip install arcade
   ```

4. **Assets**:
   The game requires specific assets for tilemaps and sprites. Ensure the `images/` and `maps/` directories are present in the project root.

## How to Play

1. **Run the Game**:

   ```bash
   python main.py
   ```

2. **Controls**:
   - **Arrow Keys**: Move Left/Right
   - **Up Arrow**: Jump
   - **Q**: Quit (in menus)

## Project Structure

- `main.py`: Entry point.
- `game_view.py`: Main game logic (physics, updates, drawing).
- `views.py`: Menu and UI views.
- `enemy.py`: Enemy sprite and logic.
- `player.py`: Player sprite and animation.
- `state_manager.py`: Handles transitions between views.
- `constants.py`: Game constants (speed, gravity, dimensions).
- `maps/`: JSON tilemaps.
- `images/`: Game assets.
