# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Dog Care Adventure Game** - A Pygame Zero-based educational game designed to teach Python programming to beginners. The game features tile-based movement, resource management (hunger, happiness, money), and multiple interactive locations.

**Target Platform:** Pygame Zero (Python 3.8+)
**Architecture:** Modular design with one class per file
**Development Approach:** Phased implementation (Movement → Locations → Game Mechanics)

## Installation & Setup

```bash
# Install Pygame Zero
pip install pgzero

# Run the game (once implemented)
python main.py

# Or use VS Code debugging (F5)
```

## Project Structure

The codebase follows a strict modular architecture:

```
pet-py/
├── main.py                    # Entry point - Pygame Zero game loop
├── config/
│   └── settings.py            # All configurable game parameters
├── engine/
│   ├── game.py                # Main game controller
│   ├── world.py               # Tile-based world/map system
│   ├── player.py              # Player movement and collision
│   └── camera.py              # Camera system (optional)
├── entities/
│   ├── stat.py                # Stat system (Stat, DecayingStat classes)
│   ├── timer.py               # Timer utilities
│   └── building.py            # Base building class
├── locations/
│   ├── location_template.py   # Template for creating new locations
│   ├── home.py                # Home location
│   ├── food_store.py          # Food store
│   ├── toy_store.py           # Toy store
│   ├── park.py                # Park
│   └── chore_house.py         # Chore house
├── ui/
│   ├── hud.py                 # Heads-up display (stats bars)
│   └── menu.py                # Building menu system
└── assets/
    ├── images/                # Sprite images
    ├── sounds/                # Sound effects
    └── maps/                  # Map data
```

## Core Architecture Principles

### 1. One Class Per File
Each file contains a single, focused class with clear responsibilities. This makes the codebase easy to navigate and understand.

### 2. Tile-Based World
- The world uses a 2D grid of tiles (default: 32x32 pixels per tile)
- Tile types: 0=grass (walkable), 1=wall (blocked), 2=road (walkable), 3=building
- Player moves tile-by-tile with collision detection via `World.is_walkable()`

### 3. Settings-Driven Configuration
All game parameters live in `config/settings.py`:
- Screen dimensions and colors
- Grid size and tile size
- Player starting position and movement speed
- Game mechanics (starting money, stat decay rates, prices)
- Effects (how much actions restore stats)

**Always check settings.py before hardcoding values.**

### 4. Game Loop Structure
Pygame Zero provides the game loop. The main.py file delegates to the Game class:
- `update()` - Called 60 times/second for game logic
- `draw()` - Called 60 times/second for rendering
- `on_key_down(key)` - Called when keys are pressed

### 5. Location/Building System
All locations inherit from `Building` base class:
- Each location defines its position, name, and color
- The `enter(game)` method defines what happens when the player enters
- Locations create menus for player interaction
- To add a new location: copy `location_template.py`, customize, and register in `game.py`

## Key Systems

### Stats System (`entities/stat.py`)
- `Stat`: Basic bounded value (min/max)
- `DecayingStat`: Automatically decreases over time
- Used for hunger, happiness tracking

### Menu System (`ui/menu.py`)
- Modal menus for building interactions
- Number keys (1-9) select options
- X key closes menu
- Pass game object to menu actions to modify game state

### HUD System (`ui/hud.py`)
- Displays stat bars (hunger, happiness)
- Shows money and inventory counts
- Semi-transparent overlay at top of screen

## Development Phases

The game is designed to be built in three phases:

**Phase 1: Movement & World**
- Implement world grid, player movement, collision detection
- Get basic game window running with tile-based navigation

**Phase 2: Buildings & Locations**
- Add Building base class
- Create 5 locations (Home, Food Store, Toy Store, Park, Chore House)
- Implement "Press E to enter" interaction

**Phase 3: Game Mechanics**
- Add hunger/happiness stats with decay
- Implement money system and inventory
- Wire up all building actions (feed, play, buy, walk, chores)
- Add game over conditions

## Common Development Tasks

### Adding a New Location

1. Copy `locations/location_template.py` to `locations/new_location.py`
2. Change class name, building name, position (tile_x, tile_y), and color
3. Implement `enter(self, game)` method with menu and actions
4. Import in `locations/__init__.py`
5. Add to buildings list in `engine/game.py._setup_buildings()`

Example action pattern:
```python
def enter(self, game):
    menu = Menu("LOCATION NAME")

    def do_action():
        if game.money >= cost:
            game.money -= cost
            game.happiness.change(amount)
            game.show_message("Action complete!")
        else:
            game.show_message("Not enough money!")

    menu.add_option("Action ($cost)", do_action)
    menu.show()
    game.current_menu = menu
```

### Modifying Game Balance

Edit `config/settings.py`:
- `STARTING_MONEY` - Initial player money
- `HUNGER_DECAY` - Seconds per -1 hunger point
- `HAPPINESS_DECAY` - Seconds per -1 happiness point
- `FOOD_PRICE`, `TOY_PRICE` - Item costs
- `FOOD_RESTORE`, `TOY_FUN` - Effect amounts

### Adding New Stats

1. Add DecayingStat in `engine/game.py.__init__()`
2. Update `ui/hud.py.draw()` to display new stat bar
3. Add stat changes to location actions

## Testing

Manual testing checklist per phase is documented in `doc/pygame-zero-complete-spec.md`.

Key things to test:
- Movement doesn't clip through walls
- Stats decay over time correctly
- Money/inventory updates properly
- Menu interactions work as expected
- Game over triggers at stat=0

## Educational Context

This codebase is designed to teach programming to beginners (target: 8-year-old). When working on this code:

- **Keep it simple** - Favor clarity over cleverness
- **Comment liberally** - Explain the "why" not just the "what"
- **Maintain modularity** - Each file should be understandable in isolation
- **Use descriptive names** - Variable and function names should be self-documenting
- **Preserve the template pattern** - `location_template.py` is for teaching copy-paste extension

## Pygame Zero Specifics

Pygame Zero provides these globals automatically:
- `screen` - Drawing surface
- `keyboard` - Keyboard state object
- `keys` - Key constants (keys.UP, keys.E, etc.)
- `Rect` - Rectangle class for drawing

The game uses:
- `screen.draw.filled_rect()` for filled shapes
- `screen.draw.rect()` for outlines
- `screen.draw.text()` for text
- `screen.draw.filled_circle()` and `screen.draw.circle()` for circles

## Key Files Reference

- `main.py` - Game entry point, defines window size, runs game loop
- `engine/game.py` - Central game state coordinator, handles building registry
- `engine/world.py` - Tile grid, walkability checks, building placement
- `engine/player.py` - Tile-based movement with cooldown, collision detection
- `config/settings.py` - Single source of truth for all game parameters
- `doc/pygame-zero-complete-spec.md` - Complete technical specification with implementation details
- memorize that keys in pygame zero are Constants, not strings