# Dog Care Adventure Game

A Pygame Zero-based educational game designed to teach Python programming to beginners. Players take care of a virtual dog by managing hunger, happiness, and money while exploring a tile-based world.

## Project Overview

**Platform:** Pygame Zero (Free)
**Language:** Python 3.8+
**IDE:** IntelliJ Ultimate / PyCharm
**Architecture:** Modular design - one class per file
**Target Audience:** Beginner programmers (ages 8+)

## Features

- **Tile-based world** with collision detection
- **Resource management** (hunger, happiness, money)
- **Multiple locations** (Home, Food Store, Toy Store, Park, Chore House)
- **Interactive menus** for building actions
- **Stat decay system** - stats decrease over time
- **Game over conditions** when dog gets too hungry or sad
- **Extensible architecture** - easy to add new locations and features

## Project Structure

```
pet-py/
├── main.py                    # Entry point (Run this!)
├── config/
│   └── settings.py            # All game configuration
├── engine/
│   ├── game.py                # Main game controller
│   ├── world.py               # Tile-based world/map
│   └── player.py              # Player movement
├── entities/
│   ├── stat.py                # Stat system (hunger, happiness)
│   └── building.py            # Building base class
├── locations/
│   ├── location_template.py   # Template for new locations
│   ├── home.py                # Home location
│   ├── food_store.py          # Food store
│   ├── toy_store.py           # Toy store
│   ├── park.py                # Park
│   └── chore_house.py         # Chore house
├── ui/
│   ├── hud.py                 # Heads-up display
│   └── menu.py                # Menu system
└── assets/
    ├── images/                # Sprite images (optional)
    └── sounds/                # Sound effects (optional)
```

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- IntelliJ IDEA Ultimate or PyCharm

### 1. Clone/Open the Repository

```bash
cd /home/markus/Projects/codehouse/pet-py
```

### 2. Set Up Virtual Environment

The virtual environment is already created. To activate it:

```bash
# On Linux/macOS
source venv/bin/activate

# On Windows
venv\Scripts\activate
```

### 3. Install Dependencies

Dependencies are already installed. If you need to reinstall:

```bash
pip install -r requirements.txt
```

### 4. Configure IntelliJ/PyCharm

1. **Open the project** in IntelliJ Ultimate or PyCharm
2. **Set Python Interpreter:**
   - Go to `File > Project Structure > Project Settings > Project`
   - Set SDK to the virtual environment: `<project-root>/venv/bin/python`
   - Or in PyCharm: `File > Settings > Project > Python Interpreter`
   - Click gear icon > Add > Existing Environment > Select `venv/bin/python`

3. **Configure Run Configuration:**
   - Go to `Run > Edit Configurations...`
   - Click `+` > Python
   - Name: `Run Dog Care Game`
   - Script path: `<project-root>/main.py`
   - Python interpreter: Project venv
   - Working directory: `<project-root>`
   - Click OK

### 5. Run the Game

Once implemented, you can run the game by:

- Pressing **Shift+F10** (or your configured run shortcut)
- Clicking the green play button in the toolbar
- Or from terminal: `python main.py`

## Development Phases

The game is designed to be built in three phases:

### Phase 1: Movement & World (Weekend 1)
- Create game window and tile-based world
- Implement player movement with collision detection
- Set up basic game loop

### Phase 2: Buildings & Locations (Weekend 2)
- Add Building base class
- Create 5 interactive locations
- Implement "Press E to enter" system

### Phase 3: Game Mechanics (Weekend 3)
- Add hunger/happiness stats with decay
- Implement money and inventory systems
- Wire up all building actions
- Add game over conditions

See `doc/pygame-zero-complete-spec.md` for complete implementation details.

## How to Play (Once Implemented)

### Controls
- **Arrow Keys** or **WASD** - Move player
- **E** - Enter building
- **Number Keys (1-9)** - Select menu option
- **X** - Close menu
- **P** - Pause game
- **R** - Restart (after game over)

### Game Mechanics
- Keep your dog fed by buying food and feeding at home
- Keep your dog happy by buying toys and playing at home
- Earn money by doing chores
- Walk your dog at the park for free happiness
- Don't let hunger or happiness reach 0, or it's game over!

## How to Extend the Game

### Adding a New Location

1. **Copy the template:**
   ```bash
   cp locations/location_template.py locations/new_location.py
   ```

2. **Edit the file:**
   - Change class name
   - Modify building name, position (tile_x, tile_y), and color
   - Implement the `enter(self, game)` method

3. **Register the location:**
   - Add import in `locations/__init__.py`
   - Add to buildings list in `engine/game.py._setup_buildings()`

### Modifying Game Balance

Edit `config/settings.py`:
- `STARTING_MONEY` - Initial player money
- `HUNGER_DECAY` - How fast hunger decreases
- `HAPPINESS_DECAY` - How fast happiness decreases
- `FOOD_PRICE`, `TOY_PRICE` - Item costs
- `FOOD_RESTORE`, `TOY_FUN` - Effect amounts

## Development Guidelines

This is an educational project designed for beginners:

- **Keep it simple** - Favor clarity over cleverness
- **One class per file** - Each file has a single, focused responsibility
- **Comment liberally** - Explain the "why" not just the "what"
- **Use descriptive names** - Variables and functions should be self-documenting
- **Test incrementally** - Make small changes and test frequently

## Technical Details

### Tile-Based World System
- World is a 2D grid (default: 25x18 tiles)
- Each tile is 32x32 pixels
- Tile types: 0=grass (walkable), 1=wall (blocked), 2=road (walkable), 3=building

### Pygame Zero Integration
- `main.py` defines the game loop
- `update()` - Called 60 times/second for game logic
- `draw()` - Called 60 times/second for rendering
- `on_key_down(key)` - Handles key presses

### Stats System
- `Stat` - Basic bounded value (min/max)
- `DecayingStat` - Automatically decreases over time
- Used for hunger and happiness tracking

## Documentation

- **CLAUDE.md** - Guidance for AI assistants working on this codebase
- **doc/pygame-zero-complete-spec.md** - Complete technical specification with implementation details

## Dependencies

- **pgzero** (>=1.2) - Pygame Zero game framework
  - Includes pygame (~2.0) and numpy as dependencies

## License

Educational project - free to use and modify.

## Credits

Designed as a teaching tool for introducing children to Python programming through game development.
