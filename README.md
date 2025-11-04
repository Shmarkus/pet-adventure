# Dog Care Adventure Game

A Pygame Zero-based educational game designed to teach Python programming to beginners. Players take care of a virtual dog by managing hunger, happiness, and money while exploring a tile-based world.

![Game Screenshot](doc/screenshot.png)

## Project Overview

**Platform:** Pygame Zero (Free)
**Language:** Python 3.8+
**IDE:** IntelliJ Ultimate / PyCharm
**Architecture:** Modular design - one class per file
**Target Audience:** Beginner programmers (ages 8+)

## Features

- **Tile-based world** with collision detection and village layout
- **Terrain-based movement** - move faster on roads, slower on grass
- **Resource management** (hunger, happiness, money, inventory)
- **Multiple locations** (Home, Food Store, Toy Store, Park, Chore House, Library, Cafe, School, Empty Building)
- **Fetch quest system** - complete quests by bringing items between buildings
- **Interactive menus** for building actions
- **Stat decay system** - stats decrease over time
- **Action cooldowns** - prevents spam and encourages exploration
- **Dynamic gameplay** - happiness from toys scales with inventory
- **Game over conditions** when dog gets too hungry or sad
- **Extensible architecture** - includes empty template buildings for easy customization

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
│   ├── chore_house.py         # Chore house (fetch quests)
│   ├── library.py             # Library (borrow books)
│   ├── cafe.py                # Cafe (get coffee)
│   ├── school.py              # School (extensible template)
│   └── empty_building.py      # Empty building (blank canvas)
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

## How to Play

### Controls
- **Arrow Keys** or **WASD** - Move player
- **E** - Enter building
- **Number Keys (1-9)** - Select menu option
- **X** - Close menu
- **P** - Pause game
- **R** - Restart (after game over)

### Game Mechanics

**Basic Care:**
- Keep your dog fed by buying food and feeding at home
- Keep your dog happy by buying toys and playing at home
- Playing with more toys gives more happiness (1 toy = +1, 5 toys = +5)
- Walk your dog at the park for free happiness

**Fetch Quest System:**
- Visit the Chore House to see the current quest
- Quests require bringing items: books (Library), coffee (Cafe), food (Food Store), or toys (Toy Store)
- Complete quests to earn $30
- New quest appears after each completion

**Movement:**
- Roads are faster to travel on (0.15s per tile)
- Grass is slower (0.4s per tile) - plan your routes!

**Action Cooldowns:**
- Most actions have cooldowns to prevent spam
- Buying has no cooldown (money is the limit)
- Cooldowns encourage exploring different buildings

**Game Over:**
- Don't let hunger or happiness reach 0, or it's game over!

## Beginner Guides

**New to game development or Python?** Check out our comprehensive beginner guides:

- **[Beginner's Guide (English)](doc/BEGINNER_GUIDE.md)** - Step-by-step tutorials for customizing the game
- **[Algajate juhend (Eesti keeles)](doc/BEGINNER_GUIDE_ET.md)** - Samm-sammuline õpetus mängu kohandamiseks

These guides teach you how to:
1. Add new buildings to the game
2. Create new actions for existing buildings
3. Adjust game parameters (difficulty, prices, stats)
4. Understand which files are safe to modify

Perfect for young programmers learning to code!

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

**For detailed step-by-step instructions, see the [Beginner's Guide](doc/BEGINNER_GUIDE.md)!**

### Modifying Game Balance

Edit `config/settings.py`:
- `STARTING_MONEY` - Initial player money
- `HUNGER_DECAY` - How fast hunger decreases (seconds per -1)
- `HAPPINESS_DECAY` - How fast happiness decreases (seconds per -1)
- `FOOD_PRICE`, `TOY_PRICE` - Item costs
- `FOOD_RESTORE` - How much hunger food restores
- `CHORE_PAY` - Money earned per quest
- `ROAD_MOVE_COOLDOWN` - Movement speed on roads
- `GRASS_MOVE_COOLDOWN` - Movement speed on grass
- Action cooldowns: `PLAY_COOLDOWN`, `FEED_COOLDOWN`, `WALK_COOLDOWN`, `CHORE_COOLDOWN`, etc.

**For complete settings documentation, see the [Beginner's Guide](doc/BEGINNER_GUIDE.md#4-adjusting-game-parameters)!**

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
- Village layout: Buildings arranged around a town square with roads connecting them
- Buildings have entrance on one side only (indicated by missing border line)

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

- **[Beginner's Guide (English)](doc/BEGINNER_GUIDE.md)** - Comprehensive guide for beginners learning to customize the game
- **[Algajate juhend (Eesti keeles)](doc/BEGINNER_GUIDE_ET.md)** - Eestikeelne algajate juhend
- **CLAUDE.md** - Guidance for AI assistants working on this codebase
- **doc/pygame-zero-complete-spec.md** - Complete technical specification with implementation details

## Dependencies

- **pgzero** (>=1.2) - Pygame Zero game framework
  - Includes pygame (~2.0) and numpy as dependencies

## License

Educational project - free to use and modify.

## Credits

Designed as a teaching tool for introducing children to Python programming through game development.
