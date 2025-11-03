# Dog Care Adventure Game - Pygame Zero Edition
## Complete Technical Specification - Modular Architecture

**Platform:** Pygame Zero (Free)  
**Language:** Python 3.8+  
**IDE:** VS Code (or any Python IDE)  
**Architecture:** One class per file, phased development  
**Target:** 8-year-old learning to code  
**Document Version:** 1.0  
**Date:** November 3, 2025

---

## 1. Overview

### 1.1 Why Pygame Zero?

✅ **Real Python** - Full language, any IDE  
✅ **Real debugging** - Breakpoints, print statements, IntelliSense  
✅ **Modular files** - One class per file, easy to understand  
✅ **Visual map** - See entire world at once  
✅ **Professional workflow** - Git, VS Code, testing  
✅ **Unlimited potential** - Add any features later  

### 1.2 Architecture Philosophy

**Modular Design:**
- One class per file
- Clear separation of concerns
- Easy to understand individual pieces
- Simple to add new content

**Phased Development:**
- Phase 1: Movement (Weekend 1)
- Phase 2: Locations (Weekend 2)
- Phase 3: Game Mechanics (Weekend 3)

**Copy-Paste Extensions:**
- Adding a location = copy template file
- Adding an action = copy function template
- Everything is a reusable pattern

---

## 2. Project Structure

```
dog-care-game/
├── main.py                      # Entry point (⭐ Run this!)
│
├── config/
│   ├── __init__.py
│   └── settings.py              # ⭐ All game settings (easy to change!)
│
├── engine/
│   ├── __init__.py
│   ├── game.py                  # Main game loop
│   ├── world.py                 # The game world/map
│   ├── player.py                # Player character
│   └── camera.py                # Camera system (optional)
│
├── entities/
│   ├── __init__.py
│   ├── stat.py                  # Stat system (hunger, happiness)
│   ├── timer.py                 # Timer system
│   └── building.py              # Building class
│
├── locations/
│   ├── __init__.py
│   ├── home.py                  # ⭐ Home location
│   ├── food_store.py            # ⭐ Food store
│   ├── toy_store.py             # ⭐ Toy store
│   ├── park.py                  # ⭐ Park
│   ├── chore_house.py           # ⭐ Chore house
│   └── location_template.py    # 📋 Copy this to add new locations!
│
├── ui/
│   ├── __init__.py
│   ├── hud.py                   # Heads-up display (stats bars)
│   └── menu.py                  # Menu system
│
├── assets/
│   ├── images/                  # Sprite images (optional)
│   ├── sounds/                  # Sound effects (optional)
│   └── maps/                    # Map data
│
├── tests/
│   └── test_game.py             # Unit tests (optional)
│
├── requirements.txt             # Python dependencies
└── README.md                    # How to run and modify

Total: ~15 files, each small and focused
```

---

## 3. Installation & Setup

### 3.1 Install Dependencies

```bash
# Create project folder
mkdir dog-care-game
cd dog-care-game

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install Pygame Zero
pip install pgzero

# Create requirements.txt
echo "pgzero>=1.2" > requirements.txt
```

### 3.2 VS Code Setup

**Install Extensions:**
- Python (Microsoft)
- Pylance (Microsoft)
- Python Test Explorer (optional)

**Create `.vscode/launch.json`:**
```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Run Dog Care Game",
            "type": "python",
            "request": "launch",
            "program": "${workspaceFolder}/main.py",
            "console": "integratedTerminal",
            "justMyCode": true
        }
    ]
}
```

Now press **F5** to run with debugging!

---

## 4. Phase 1: Movement & World (Weekend 1)

**Goal:** Create game world, player movement, collision detection

### 4.1 Files to Create

#### `config/settings.py`

```python
"""
Game Configuration
==================
⭐ CHANGE THESE VALUES TO MODIFY THE GAME! ⭐
"""

# Screen settings
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
TITLE = "Dog Care Adventure"

# Colors (RGB tuples)
COLOR_GRASS = (34, 139, 34)      # Green
COLOR_ROAD = (105, 105, 105)     # Gray
COLOR_WALL = (139, 69, 19)       # Brown
COLOR_SKY = (135, 206, 250)      # Light blue
COLOR_WHITE = (255, 255, 255)
COLOR_BLACK = (0, 0, 0)
COLOR_RED = (255, 0, 0)
COLOR_YELLOW = (255, 255, 0)
COLOR_GREEN = (0, 255, 0)

# Grid settings
TILE_SIZE = 32                   # Each tile is 32x32 pixels
GRID_WIDTH = 25                  # 25 tiles wide
GRID_HEIGHT = 18                 # 18 tiles tall

# Player settings
PLAYER_START_X = 12              # Starting tile X (center)
PLAYER_START_Y = 9               # Starting tile Y (center)
PLAYER_SPEED = TILE_SIZE         # Move one tile at a time
MOVE_COOLDOWN = 0.2              # Seconds between moves

# Phase 3 settings (not used yet)
STARTING_MONEY = 50
STARTING_HUNGER = 100
STARTING_HAPPINESS = 100
HUNGER_DECAY = 2.0               # Lose 1 hunger every 2 seconds
HAPPINESS_DECAY = 3.0            # Lose 1 happiness every 3 seconds
```

#### `engine/world.py`

```python
"""
World - The game map
====================
Manages the tile grid, buildings, and walkable areas.
"""

from config.settings import *

class World:
    """
    The game world map.
    
    The map is a 2D grid of tiles:
    0 = Grass (walkable)
    1 = Wall (not walkable)
    2 = Road (walkable)
    3 = Building marker (special)
    """
    
    def __init__(self):
        # Create the map grid
        self.grid = self._create_map()
        
        # Track buildings (added in Phase 2)
        self.buildings = []
    
    def _create_map(self):
        """
        Create the initial map layout.
        
        Returns a 2D list representing the map.
        """
        # Create empty grid (all grass)
        grid = [[0 for x in range(GRID_WIDTH)] for y in range(GRID_HEIGHT)]
        
        # Add border walls
        for x in range(GRID_WIDTH):
            grid[0][x] = 1              # Top wall
            grid[GRID_HEIGHT - 1][x] = 1  # Bottom wall
        
        for y in range(GRID_HEIGHT):
            grid[y][0] = 1              # Left wall
            grid[y][GRID_WIDTH - 1] = 1   # Right wall
        
        # Add a road (horizontal, middle of screen)
        road_y = GRID_HEIGHT // 2
        for x in range(1, GRID_WIDTH - 1):
            grid[road_y][x] = 2
        
        # Add some decorative walls/obstacles
        # Example: Small house outline
        for x in range(5, 9):
            grid[5][x] = 1
            grid[8][x] = 1
        grid[5][5] = 1
        grid[5][8] = 1
        grid[6][5] = 1
        grid[6][8] = 1
        grid[7][5] = 1
        grid[7][8] = 1
        grid[8][5] = 1
        grid[8][8] = 1
        
        return grid
    
    def is_walkable(self, tile_x, tile_y):
        """
        Check if a tile position is walkable.
        
        Args:
            tile_x: Tile X coordinate
            tile_y: Tile Y coordinate
        
        Returns:
            True if walkable, False otherwise
        """
        # Check bounds
        if tile_x < 0 or tile_x >= GRID_WIDTH:
            return False
        if tile_y < 0 or tile_y >= GRID_HEIGHT:
            return False
        
        # Check tile type
        tile = self.grid[tile_y][tile_x]
        
        # 0 = grass (walkable), 2 = road (walkable)
        # 1 = wall (not walkable)
        return tile in [0, 2]
    
    def get_tile_color(self, tile_type):
        """Get color for a tile type"""
        if tile_type == 0:
            return COLOR_GRASS
        elif tile_type == 1:
            return COLOR_WALL
        elif tile_type == 2:
            return COLOR_ROAD
        else:
            return COLOR_BLACK
    
    def draw(self, screen):
        """
        Draw the world map.
        
        Args:
            screen: Pygame Zero screen object
        """
        # Draw each tile
        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):
                tile_type = self.grid[y][x]
                color = self.get_tile_color(tile_type)
                
                # Calculate pixel position
                pixel_x = x * TILE_SIZE
                pixel_y = y * TILE_SIZE
                
                # Draw tile
                screen.draw.filled_rect(
                    Rect(pixel_x, pixel_y, TILE_SIZE, TILE_SIZE),
                    color
                )
                
                # Draw grid lines (optional, helps see tiles)
                screen.draw.rect(
                    Rect(pixel_x, pixel_y, TILE_SIZE, TILE_SIZE),
                    (0, 0, 0, 50)  # Semi-transparent black
                )
```

#### `engine/player.py`

```python
"""
Player - The character you control
===================================
Handles player movement, position, and collision.
"""

from config.settings import *
import time

class Player:
    """
    The player character.
    
    Moves tile-by-tile on the grid with collision detection.
    """
    
    def __init__(self, start_tile_x, start_tile_y):
        """
        Create a player.
        
        Args:
            start_tile_x: Starting tile X coordinate
            start_tile_y: Starting tile Y coordinate
        """
        # Position in tiles
        self.tile_x = start_tile_x
        self.tile_y = start_tile_y
        
        # Position in pixels (for drawing)
        self.pixel_x = start_tile_x * TILE_SIZE
        self.pixel_y = start_tile_y * TILE_SIZE
        
        # Movement cooldown (prevents moving too fast)
        self.last_move_time = 0
        self.move_cooldown = MOVE_COOLDOWN
    
    def can_move(self):
        """Check if enough time has passed to move again"""
        current_time = time.time()
        return current_time - self.last_move_time >= self.move_cooldown
    
    def try_move(self, dx, dy, world):
        """
        Try to move in a direction.
        
        Args:
            dx: Change in X (-1, 0, or 1)
            dy: Change in Y (-1, 0, or 1)
            world: The game world (to check collision)
        
        Returns:
            True if moved successfully, False otherwise
        """
        # Check cooldown
        if not self.can_move():
            return False
        
        # Calculate new position
        new_tile_x = self.tile_x + dx
        new_tile_y = self.tile_y + dy
        
        # Check if walkable
        if world.is_walkable(new_tile_x, new_tile_y):
            # Move!
            self.tile_x = new_tile_x
            self.tile_y = new_tile_y
            self.pixel_x = new_tile_x * TILE_SIZE
            self.pixel_y = new_tile_y * TILE_SIZE
            
            # Reset cooldown timer
            self.last_move_time = time.time()
            return True
        else:
            # Hit a wall - short cooldown so can try again quickly
            self.last_move_time = time.time() - (self.move_cooldown * 0.5)
            return False
    
    def draw(self, screen):
        """
        Draw the player.
        
        Args:
            screen: Pygame Zero screen object
        """
        # For now, draw as a simple colored circle
        # In Phase 2, we'll add sprite images
        
        center_x = self.pixel_x + TILE_SIZE // 2
        center_y = self.pixel_y + TILE_SIZE // 2
        radius = TILE_SIZE // 3
        
        # Draw player as blue circle
        screen.draw.filled_circle((center_x, center_y), radius, (100, 149, 237))
        
        # Draw outline
        screen.draw.circle((center_x, center_y), radius, COLOR_BLACK, 2)
```

#### `engine/game.py`

```python
"""
Game - Main game controller
============================
Manages the game state and coordinates all systems.
"""

from config.settings import *
from engine.world import World
from engine.player import Player

class Game:
    """
    Main game controller.
    
    Coordinates world, player, and all game systems.
    """
    
    def __init__(self):
        # Create world
        self.world = World()
        
        # Create player
        self.player = Player(PLAYER_START_X, PLAYER_START_Y)
        
        # Game state
        self.paused = False
        
        # Phase 3 attributes (not used yet)
        self.money = STARTING_MONEY
        self.hunger = STARTING_HUNGER
        self.happiness = STARTING_HAPPINESS
    
    def update(self, keyboard):
        """
        Update game state.
        
        Called every frame.
        
        Args:
            keyboard: Pygame Zero keyboard object
        """
        if self.paused:
            return
        
        # Handle player movement
        if keyboard.up or keyboard.w:
            self.player.try_move(0, -1, self.world)
        elif keyboard.down or keyboard.s:
            self.player.try_move(0, 1, self.world)
        elif keyboard.left or keyboard.a:
            self.player.try_move(-1, 0, self.world)
        elif keyboard.right or keyboard.d:
            self.player.try_move(1, 0, self.world)
    
    def draw(self, screen):
        """
        Draw everything.
        
        Args:
            screen: Pygame Zero screen object
        """
        # Clear screen
        screen.clear()
        screen.fill(COLOR_SKY)
        
        # Draw world
        self.world.draw(screen)
        
        # Draw player
        self.player.draw(screen)
        
        # Draw instructions (Phase 1 only)
        screen.draw.text(
            "Arrow keys or WASD to move",
            (10, SCREEN_HEIGHT - 30),
            color=COLOR_WHITE,
            fontsize=20
        )
```

#### `main.py`

```python
"""
Dog Care Adventure - Main Entry Point
======================================
⭐ RUN THIS FILE TO START THE GAME! ⭐

Run with: python main.py
Or press F5 in VS Code
"""

import pgzrun
from config.settings import *
from engine.game import Game

# Set window properties
WIDTH = SCREEN_WIDTH
HEIGHT = SCREEN_HEIGHT
TITLE = "Dog Care Adventure"

# Create game instance
game = Game()

def update():
    """
    Update game state.
    
    Called 60 times per second by Pygame Zero.
    """
    game.update(keyboard)

def draw():
    """
    Draw everything.
    
    Called 60 times per second by Pygame Zero.
    """
    game.draw(screen)

def on_key_down(key):
    """
    Handle key press events.
    
    Args:
        key: The key that was pressed
    """
    # P to pause/unpause
    if key == keys.P:
        game.paused = not game.paused

# Start the game!
pgzrun.go()
```

### 4.2 Phase 1 Testing Checklist

- [ ] Game window opens (800x600)
- [ ] Map displays (grass, walls, road)
- [ ] Player appears as blue circle
- [ ] Arrow keys move player tile-by-tile
- [ ] WASD also moves player
- [ ] Can't walk through walls
- [ ] Movement feels smooth (cooldown works)
- [ ] Instructions show at bottom

### 4.3 Phase 1 Completion

**At this point you have:**
✅ Working game window  
✅ Visual map  
✅ Player movement  
✅ Collision detection  
✅ Modular file structure  

**Time estimate:** 2-3 hours

---

## 5. Phase 2: Buildings & Locations (Weekend 2)

**Goal:** Add buildings that player can enter

### 5.1 New Files to Create

#### `entities/building.py`

```python
"""
Building - A location the player can enter
===========================================
Base class for all buildings in the game.
"""

from config.settings import *

class Building:
    """
    A building that can be entered.
    
    Subclasses override the enter() method to define
    what happens when the player enters.
    """
    
    def __init__(self, name, tile_x, tile_y, color=COLOR_WALL):
        """
        Create a building.
        
        Args:
            name: Building name (e.g., "Food Store")
            tile_x: Tile X coordinate
            tile_y: Tile Y coordinate
            color: Color to draw building
        """
        self.name = name
        self.tile_x = tile_x
        self.tile_y = tile_y
        self.color = color
        
        # Pixel position (for drawing)
        self.pixel_x = tile_x * TILE_SIZE
        self.pixel_y = tile_y * TILE_SIZE
    
    def is_player_at_entrance(self, player):
        """
        Check if player is at the entrance.
        
        Player is at entrance if on the same tile or adjacent.
        
        Args:
            player: The player object
        
        Returns:
            True if player is at entrance
        """
        dx = abs(player.tile_x - self.tile_x)
        dy = abs(player.tile_y - self.tile_y)
        
        # Within 1 tile (including diagonals)
        return dx <= 1 and dy <= 1
    
    def enter(self, game):
        """
        Called when player enters this building.
        
        Subclasses override this to define behavior.
        
        Args:
            game: The main game object
        """
        print(f"Entered {self.name}!")  # Default behavior
    
    def draw(self, screen):
        """
        Draw the building.
        
        Args:
            screen: Pygame Zero screen object
        """
        # Draw building as a colored square
        screen.draw.filled_rect(
            Rect(self.pixel_x, self.pixel_y, TILE_SIZE, TILE_SIZE),
            self.color
        )
        
        # Draw border
        screen.draw.rect(
            Rect(self.pixel_x, self.pixel_y, TILE_SIZE, TILE_SIZE),
            COLOR_BLACK,
            2
        )
        
        # Draw name above building
        screen.draw.text(
            self.name,
            (self.pixel_x, self.pixel_y - 15),
            color=COLOR_WHITE,
            fontsize=14
        )
```

#### `locations/location_template.py`

```python
"""
📋 LOCATION TEMPLATE
====================
⭐ COPY THIS FILE TO CREATE A NEW LOCATION! ⭐

Steps to add a new location:
1. Copy this file
2. Rename it (e.g., vet_clinic.py)
3. Change the class name
4. Change the name, position, and color
5. Implement what happens when entered
6. Add to locations/__init__.py
7. Add to world.py buildings list
"""

from entities.building import Building
from config.settings import *

class TemplateLocation(Building):
    """
    Template for a new location.
    
    ⭐ Change this docstring to describe your location!
    """
    
    def __init__(self):
        # Initialize the building
        super().__init__(
            name="Template",        # ⭐ Change name
            tile_x=15,              # ⭐ Change X position
            tile_y=5,               # ⭐ Change Y position
            color=(200, 100, 50)    # ⭐ Change color (R, G, B)
        )
    
    def enter(self, game):
        """
        What happens when player enters this location.
        
        ⭐ Implement your location behavior here!
        
        Args:
            game: The main game object
                 game.money - Access money
                 game.hunger - Access hunger
                 game.happiness - Access happiness
        """
        print(f"You entered {self.name}!")
        
        # Example: Give player money
        # game.money += 10
        
        # Example: Show message
        # game.show_message("Welcome to my location!")
```

#### `locations/home.py`

```python
"""
Home - Player's home
====================
Where you can feed and play with your dog.
"""

from entities.building import Building
from config.settings import *

class Home(Building):
    """Player's home location"""
    
    def __init__(self):
        super().__init__(
            name="Home",
            tile_x=12,
            tile_y=9,
            color=(139, 69, 19)  # Brown
        )
    
    def enter(self, game):
        """Enter home"""
        print("You're home! Press E to feed dog, Q to play with dog")
        # Phase 3: Add feeding and playing actions
```

#### `locations/food_store.py`

```python
"""
Food Store - Buy food for your dog
===================================
"""

from entities.building import Building
from config.settings import *

class FoodStore(Building):
    """Food store location"""
    
    def __init__(self):
        super().__init__(
            name="Food Store",
            tile_x=5,
            tile_y=5,
            color=(255, 165, 0)  # Orange
        )
    
    def enter(self, game):
        """Enter food store"""
        print("Welcome to Pete's Pet Food! Press B to buy food ($10)")
        # Phase 3: Add buying functionality
```

#### `locations/toy_store.py`

```python
"""
Toy Store - Buy toys for your dog
==================================
"""

from entities.building import Building
from config.settings import *

class ToyStore(Building):
    """Toy store location"""
    
    def __init__(self):
        super().__init__(
            name="Toy Store",
            tile_x=19,
            tile_y=5,
            color=(255, 192, 203)  # Pink
        )
    
    def enter(self, game):
        """Enter toy store"""
        print("Toy Store! Press B to buy toy ($20)")
        # Phase 3: Add buying functionality
```

#### `locations/park.py`

```python
"""
Park - Walk your dog
====================
"""

from entities.building import Building
from config.settings import *

class Park(Building):
    """Park location"""
    
    def __init__(self):
        super().__init__(
            name="Park",
            tile_x=19,
            tile_y=13,
            color=(34, 139, 34)  # Green
        )
    
    def enter(self, game):
        """Enter park"""
        print("Beautiful park! Press W to walk dog (free!)")
        # Phase 3: Add walking functionality
```

#### `locations/chore_house.py`

```python
"""
Chore House - Do chores to earn money
======================================
"""

from entities.building import Building
from config.settings import *

class ChoreHouse(Building):
    """Neighbor's house for doing chores"""
    
    def __init__(self):
        super().__init__(
            name="Chores",
            tile_x=12,
            tile_y=15,
            color=(184, 134, 11)  # Dark goldenrod
        )
    
    def enter(self, game):
        """Enter chore house"""
        print("Help your neighbor! Press C to do chores (+$30)")
        # Phase 3: Add chore functionality
```

#### `locations/__init__.py`

```python
"""
Locations Package
=================
Import all location classes here.
"""

from locations.home import Home
from locations.food_store import FoodStore
from locations.toy_store import ToyStore
from locations.park import Park
from locations.chore_house import ChoreHouse

# ⭐ When you add a new location, import it here!
# from locations.vet_clinic import VetClinic

__all__ = [
    'Home',
    'FoodStore',
    'ToyStore',
    'Park',
    'ChoreHouse',
]
```

### 5.2 Update Existing Files

#### Update `engine/world.py`

Add this method to the World class:

```python
def add_building(self, building):
    """
    Add a building to the world.
    
    Args:
        building: A Building object
    """
    self.buildings.append(building)
    
    # Mark tile as non-walkable
    self.grid[building.tile_y][building.tile_x] = 3  # 3 = building

def get_building_at_player(self, player):
    """
    Check if player is at any building entrance.
    
    Args:
        player: The player object
    
    Returns:
        Building if at entrance, None otherwise
    """
    for building in self.buildings:
        if building.is_player_at_entrance(player):
            return building
    return None

# Update draw method to draw buildings
def draw(self, screen):
    """Draw the world map and buildings"""
    # ... existing tile drawing code ...
    
    # Draw buildings
    for building in self.buildings:
        building.draw(screen)
```

#### Update `engine/game.py`

```python
from locations import Home, FoodStore, ToyStore, Park, ChoreHouse

class Game:
    def __init__(self):
        # ... existing code ...
        
        # Create and add buildings
        self._setup_buildings()
        
        # Track which building we're in
        self.current_building = None
    
    def _setup_buildings(self):
        """Create all buildings and add them to the world"""
        # ⭐ ADD NEW BUILDINGS HERE!
        buildings = [
            Home(),
            FoodStore(),
            ToyStore(),
            Park(),
            ChoreHouse(),
        ]
        
        for building in buildings:
            self.world.add_building(building)
    
    def update(self, keyboard):
        """Update game state"""
        if self.paused:
            return
        
        # Movement (existing code)
        if keyboard.up or keyboard.w:
            self.player.try_move(0, -1, self.world)
        elif keyboard.down or keyboard.s:
            self.player.try_move(0, 1, self.world)
        elif keyboard.left or keyboard.a:
            self.player.try_move(-1, 0, self.world)
        elif keyboard.right or keyboard.d:
            self.player.try_move(1, 0, self.world)
    
    def on_key_down(self, key):
        """
        Handle key press.
        
        Called from main.py when a key is pressed.
        """
        # E to enter building
        if key == 'e':
            building = self.world.get_building_at_player(self.player)
            if building:
                building.enter(self)
    
    def draw(self, screen):
        """Draw everything"""
        screen.clear()
        screen.fill(COLOR_SKY)
        
        # Draw world (includes buildings now)
        self.world.draw(screen)
        
        # Draw player
        self.player.draw(screen)
        
        # Draw hint if at building entrance
        building = self.world.get_building_at_player(self.player)
        if building:
            hint = f"Press E to enter {building.name}"
            screen.draw.text(
                hint,
                (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT - 30),
                color=COLOR_YELLOW,
                fontsize=20
            )
```

#### Update `main.py`

```python
def on_key_down(key):
    """Handle key press events"""
    # Pass to game
    game.on_key_down(key)
    
    # P to pause/unpause
    if key == keys.P:
        game.paused = not game.paused
```

### 5.3 Phase 2 Testing Checklist

- [ ] 5 buildings appear on map
- [ ] Buildings have names above them
- [ ] Buildings have different colors
- [ ] Can walk up to buildings
- [ ] "Press E to enter" appears when near building
- [ ] Pressing E prints message to console
- [ ] Can't walk through buildings

### 5.4 Phase 2 Completion

**At this point you have:**
✅ 5 different locations  
✅ Buildings visible on map  
✅ Can enter buildings (prints to console)  
✅ Easy to add new locations (copy template)  

**Time estimate:** 2-3 hours

---

## 6. Phase 3: Game Mechanics (Weekend 3)

**Goal:** Add hunger, happiness, money, and actions

### 6.1 New Files to Create

#### `entities/stat.py`

```python
"""
Stat - A game statistic (hunger, happiness, etc.)
==================================================
Manages a numeric value with bounds and decay.
"""

import time

class Stat:
    """
    A statistic with min/max bounds.
    
    Examples: hunger, happiness
    """
    
    def __init__(self, value, min_val=0, max_val=100):
        """
        Create a stat.
        
        Args:
            value: Initial value
            min_val: Minimum value (default 0)
            max_val: Maximum value (default 100)
        """
        self.value = value
        self.min = min_val
        self.max = max_val
    
    def change(self, amount):
        """
        Change the stat by an amount.
        
        Automatically clamps to min/max.
        
        Args:
            amount: Amount to change (can be negative)
        """
        self.value = max(self.min, min(self.max, self.value + amount))
    
    def set(self, value):
        """Set stat to a specific value (clamped)"""
        self.value = max(self.min, min(self.max, value))
    
    def is_empty(self):
        """Check if stat is at minimum"""
        return self.value <= self.min
    
    def is_full(self):
        """Check if stat is at maximum"""
        return self.value >= self.max
    
    def get_percentage(self):
        """Get stat as percentage (0.0 to 1.0)"""
        return (self.value - self.min) / (self.max - self.min)


class DecayingStat(Stat):
    """
    A stat that decreases over time.
    
    Examples: hunger (decreases), happiness (decreases)
    """
    
    def __init__(self, value, min_val=0, max_val=100, decay_rate=1.0):
        """
        Create a decaying stat.
        
        Args:
            value: Initial value
            min_val: Minimum value
            max_val: Maximum value
            decay_rate: Seconds between each -1 decrease
        """
        super().__init__(value, min_val, max_val)
        self.decay_rate = decay_rate
        self.last_decay_time = time.time()
    
    def update(self, dt):
        """
        Update the stat (call every frame).
        
        Args:
            dt: Delta time (time since last frame)
        """
        current_time = time.time()
        time_since_decay = current_time - self.last_decay_time
        
        if time_since_decay >= self.decay_rate:
            self.change(-1)
            self.last_decay_time = current_time
```

#### `ui/hud.py`

```python
"""
HUD - Heads-Up Display
=======================
Shows stats, money, inventory at top of screen.
"""

from config.settings import *

class HUD:
    """
    Heads-up display for game stats.
    
    Shows hunger, happiness, money, inventory.
    """
    
    def __init__(self):
        self.bar_width = 150
        self.bar_height = 20
        self.margin = 10
    
    def draw_stat_bar(self, screen, x, y, label, stat, color):
        """
        Draw a stat bar.
        
        Args:
            screen: Pygame Zero screen
            x, y: Position
            label: Text label (e.g., "Hunger")
            stat: Stat object
            color: Bar color
        """
        # Draw label
        screen.draw.text(
            label,
            (x, y),
            color=COLOR_WHITE,
            fontsize=18
        )
        
        # Draw bar background
        bar_y = y + 20
        screen.draw.rect(
            Rect(x, bar_y, self.bar_width, self.bar_height),
            COLOR_WHITE,
            2
        )
        
        # Draw filled portion
        fill_width = int(self.bar_width * stat.get_percentage())
        if fill_width > 0:
            screen.draw.filled_rect(
                Rect(x + 2, bar_y + 2, fill_width - 4, self.bar_height - 4),
                color
            )
        
        # Draw value text
        screen.draw.text(
            f"{int(stat.value)}/{stat.max}",
            (x + self.bar_width + 10, bar_y),
            color=COLOR_WHITE,
            fontsize=16
        )
    
    def draw(self, screen, game):
        """
        Draw the HUD.
        
        Args:
            screen: Pygame Zero screen
            game: The game object
        """
        # Semi-transparent background
        screen.draw.filled_rect(
            Rect(0, 0, SCREEN_WIDTH, 80),
            (0, 0, 0, 180)
        )
        
        # Hunger bar
        self.draw_stat_bar(
            screen,
            self.margin,
            self.margin,
            "Hunger",
            game.hunger,
            COLOR_RED
        )
        
        # Happiness bar
        self.draw_stat_bar(
            screen,
            self.margin,
            self.margin + 50,
            "Happiness",
            game.happiness,
            COLOR_YELLOW
        )
        
        # Money
        screen.draw.text(
            f"Money: ${game.money}",
            (SCREEN_WIDTH - 150, self.margin),
            color=COLOR_GREEN,
            fontsize=24
        )
        
        # Inventory
        screen.draw.text(
            f"Food: {game.food_count}  Toys: {game.toy_count}",
            (SCREEN_WIDTH - 200, self.margin + 40),
            color=COLOR_WHITE,
            fontsize=18
        )
```

#### `ui/menu.py`

```python
"""
Menu - Building menu system
============================
Shows options when inside a building.
"""

from config.settings import *

class Menu:
    """
    A menu with options.
    
    Displays when player enters a building.
    """
    
    def __init__(self, title):
        """
        Create a menu.
        
        Args:
            title: Menu title
        """
        self.title = title
        self.options = []
        self.visible = False
    
    def add_option(self, text, action):
        """
        Add a menu option.
        
        Args:
            text: Option text (e.g., "Buy food")
            action: Function to call when selected
        """
        self.options.append({
            'text': text,
            'action': action
        })
    
    def show(self):
        """Show the menu"""
        self.visible = True
    
    def hide(self):
        """Hide the menu"""
        self.visible = False
    
    def handle_key(self, key):
        """
        Handle key press.
        
        Args:
            key: The key pressed (e.g., '1', '2', 'x')
        
        Returns:
            True if menu should stay open, False to close
        """
        # X to close
        if key == 'x':
            return False
        
        # Number keys to select option
        if key.isdigit():
            index = int(key) - 1
            if 0 <= index < len(self.options):
                # Execute action
                self.options[index]['action']()
        
        return True
    
    def draw(self, screen):
        """
        Draw the menu.
        
        Args:
            screen: Pygame Zero screen
        """
        if not self.visible:
            return
        
        # Semi-transparent background
        screen.draw.filled_rect(
            Rect(200, 150, 400, 300),
            (0, 0, 0, 220)
        )
        
        # Border
        screen.draw.rect(
            Rect(200, 150, 400, 300),
            COLOR_WHITE,
            3
        )
        
        # Title
        screen.draw.text(
            self.title,
            (250, 170),
            color=COLOR_YELLOW,
            fontsize=28
        )
        
        # Options
        for i, option in enumerate(self.options):
            y = 220 + i * 40
            text = f"[{i+1}] {option['text']}"
            screen.draw.text(
                text,
                (250, y),
                color=COLOR_WHITE,
                fontsize=20
            )
        
        # Instructions
        screen.draw.text(
            "Press number to select, X to close",
            (250, 400),
            color=COLOR_WHITE,
            fontsize=16
        )
```

### 6.2 Update Existing Files

#### Update `config/settings.py`

Add these to enable Phase 3:

```python
# Game mechanics
STARTING_MONEY = 50
STARTING_HUNGER = 100
STARTING_HAPPINESS = 100
STARTING_FOOD = 2
STARTING_TOYS = 1

# Stat decay
HUNGER_DECAY = 2.0               # Seconds per -1 hunger
HAPPINESS_DECAY = 3.0            # Seconds per -1 happiness

# Prices
FOOD_PRICE = 10
TOY_PRICE = 20
VET_PRICE = 40

# Effects
FOOD_RESTORE = 30
TOY_FUN = 25
WALK_HAPPINESS = 15
WALK_HUNGER_COST = 5
CHORE_PAY = 30
CHORE_COOLDOWN = 10.0            # Seconds between chores

# Inventory limits
MAX_FOOD = 10
MAX_TOYS = 5
```

#### Update `engine/game.py`

```python
from entities.stat import Stat, DecayingStat
from ui.hud import HUD
from ui.menu import Menu

class Game:
    def __init__(self):
        # World and player (existing)
        self.world = World()
        self.player = Player(PLAYER_START_X, PLAYER_START_Y)
        
        # Setup buildings
        self._setup_buildings()
        
        # Game mechanics (Phase 3!)
        self.money = STARTING_MONEY
        self.hunger = DecayingStat(STARTING_HUNGER, 0, 100, HUNGER_DECAY)
        self.happiness = DecayingStat(STARTING_HAPPINESS, 0, 100, HAPPINESS_DECAY)
        self.food_count = STARTING_FOOD
        self.toy_count = STARTING_TOYS
        
        # UI
        self.hud = HUD()
        self.current_menu = None
        
        # Game state
        self.paused = False
        self.game_over = False
        self.game_over_reason = ""
        self.message = ""
        self.message_timer = 0
    
    def update(self, keyboard):
        """Update game state"""
        if self.paused or self.game_over:
            return
        
        # Update stats
        self.hunger.update(1/60)  # Assuming 60 FPS
        self.happiness.update(1/60)
        
        # Check game over
        if self.hunger.is_empty():
            self.game_over = True
            self.game_over_reason = "Your dog got too hungry!"
        
        if self.happiness.is_empty():
            self.game_over = True
            self.game_over_reason = "Your dog got too sad!"
        
        # Movement (existing code)
        if keyboard.up or keyboard.w:
            self.player.try_move(0, -1, self.world)
        elif keyboard.down or keyboard.s:
            self.player.try_move(0, 1, self.world)
        elif keyboard.left or keyboard.a:
            self.player.try_move(-1, 0, self.world)
        elif keyboard.right or keyboard.d:
            self.player.try_move(1, 0, self.world)
        
        # Update message timer
        if self.message_timer > 0:
            self.message_timer -= 1/60
            if self.message_timer <= 0:
                self.message = ""
    
    def show_message(self, text, duration=2.0):
        """
        Show a message to the player.
        
        Args:
            text: Message text
            duration: How long to show (seconds)
        """
        self.message = text
        self.message_timer = duration
    
    def on_key_down(self, key):
        """Handle key press"""
        # If menu is open, pass key to menu
        if self.current_menu and self.current_menu.visible:
            should_stay_open = self.current_menu.handle_key(key)
            if not should_stay_open:
                self.current_menu.hide()
                self.current_menu = None
            return
        
        # E to enter building
        if key == 'e':
            building = self.world.get_building_at_player(self.player)
            if building:
                building.enter(self)
    
    def draw(self, screen):
        """Draw everything"""
        screen.clear()
        screen.fill(COLOR_SKY)
        
        # Draw world
        self.world.draw(screen)
        
        # Draw player
        self.player.draw(screen)
        
        # Draw HUD
        self.hud.draw(screen, self)
        
        # Draw message
        if self.message:
            screen.draw.text(
                self.message,
                (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT - 60),
                color=COLOR_YELLOW,
                fontsize=24
            )
        
        # Draw building hint
        building = self.world.get_building_at_player(self.player)
        if building:
            hint = f"Press E to enter {building.name}"
            screen.draw.text(
                hint,
                (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT - 30),
                color=COLOR_YELLOW,
                fontsize=20
            )
        
        # Draw menu (if open)
        if self.current_menu:
            self.current_menu.draw(screen)
        
        # Draw game over
        if self.game_over:
            self.draw_game_over(screen)
    
    def draw_game_over(self, screen):
        """Draw game over screen"""
        # Dark overlay
        screen.draw.filled_rect(
            Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT),
            (0, 0, 0, 200)
        )
        
        # Game over text
        screen.draw.text(
            "GAME OVER",
            (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 50),
            color=COLOR_RED,
            fontsize=48
        )
        
        screen.draw.text(
            self.game_over_reason,
            (SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 + 20),
            color=COLOR_WHITE,
            fontsize=24
        )
        
        screen.draw.text(
            "Press R to restart",
            (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 + 80),
            color=COLOR_YELLOW,
            fontsize=20
        )
```

#### Update `locations/home.py`

```python
from ui.menu import Menu

class Home(Building):
    def enter(self, game):
        """Enter home - show menu"""
        menu = Menu("HOME")
        
        # Feed dog option
        def feed_dog():
            if game.food_count > 0:
                game.food_count -= 1
                game.hunger.change(FOOD_RESTORE)
                game.show_message(f"Dog ate! +{FOOD_RESTORE} hunger")
            else:
                game.show_message("No food! Go buy some.")
        
        menu.add_option("Feed dog", feed_dog)
        
        # Play with dog option
        def play_with_dog():
            if game.toy_count > 0:
                game.happiness.change(TOY_FUN)
                game.show_message(f"Dog played! +{TOY_FUN} happiness")
            else:
                game.show_message("No toys! Go buy some.")
        
        menu.add_option("Play with dog", play_with_dog)
        
        # Show menu
        menu.show()
        game.current_menu = menu
```

#### Update `locations/food_store.py`

```python
from ui.menu import Menu

class FoodStore(Building):
    def enter(self, game):
        """Enter food store - show menu"""
        menu = Menu("FOOD STORE")
        
        def buy_food():
            if game.money >= FOOD_PRICE:
                if game.food_count < MAX_FOOD:
                    game.money -= FOOD_PRICE
                    game.food_count += 1
                    game.show_message(f"Bought food for ${FOOD_PRICE}!")
                else:
                    game.show_message("Inventory full!")
            else:
                game.show_message(f"Need ${FOOD_PRICE}!")
        
        menu.add_option(f"Buy food (${FOOD_PRICE})", buy_food)
        
        menu.show()
        game.current_menu = menu
```

Similar updates for `toy_store.py`, `park.py`, `chore_house.py`...

### 6.3 Phase 3 Testing Checklist

- [ ] Hunger and happiness bars visible
- [ ] Stats decrease over time
- [ ] Can enter home and feed dog
- [ ] Can enter home and play with dog
- [ ] Can buy food at food store
- [ ] Can buy toys at toy store
- [ ] Can walk dog at park
- [ ] Can do chores for money
- [ ] Game over when hunger reaches 0
- [ ] Game over when happiness reaches 0

### 6.4 Phase 3 Completion

**You now have a complete game!**

✅ Full game mechanics  
✅ All 5 locations functional  
✅ Hunger/happiness system  
✅ Economy (money, buying, earning)  
✅ Game over conditions  

**Time estimate:** 3-4 hours

---

## 7. For Your Daughter: Adding New Content

### 7.1 How to Add a New Location (Copy-Paste!)

**Step 1:** Copy the template

```bash
cp locations/location_template.py locations/vet_clinic.py
```

**Step 2:** Edit `locations/vet_clinic.py`

```python
from entities.building import Building
from config.settings import *
from ui.menu import Menu

class VetClinic(Building):  # ⭐ Change class name
    """Vet clinic - health checkup for your dog"""
    
    def __init__(self):
        super().__init__(
            name="Vet Clinic",        # ⭐ Change name
            tile_x=8,                  # ⭐ Change position
            tile_y=13,
            color=(255, 255, 255)      # ⭐ White color
        )
    
    def enter(self, game):
        """Enter vet clinic"""
        menu = Menu("VET CLINIC")
        
        def checkup():
            if game.money >= 40:
                game.money -= 40
                game.hunger.change(30)
                game.happiness.change(20)
                game.show_message("Checkup complete!")
            else:
                game.show_message("Need $40!")
        
        menu.add_option("Checkup ($40)", checkup)
        
        menu.show()
        game.current_menu = menu
```

**Step 3:** Add to `locations/__init__.py`

```python
from locations.vet_clinic import VetClinic  # ⭐ Add this

__all__ = [
    # ... existing ...
    'VetClinic',  # ⭐ Add this
]
```

**Step 4:** Add to `engine/game.py`

```python
from locations import Home, FoodStore, ToyStore, Park, ChoreHouse, VetClinic

def _setup_buildings(self):
    buildings = [
        Home(),
        FoodStore(),
        ToyStore(),
        Park(),
        ChoreHouse(),
        VetClinic(),  # ⭐ Add this!
    ]
    # ...
```

**Done!** Run the game and your new location appears!

### 7.2 How to Change Settings

Open `config/settings.py`:

```python
# ⭐ Change these to make the game different!

STARTING_MONEY = 100     # Start with more money
FOOD_PRICE = 5           # Make food cheaper
HUNGER_DECAY = 5.0       # Hunger decreases slower
```

### 7.3 How to Add a New Action to Existing Location

Open the location file (e.g., `locations/home.py`):

```python
def enter(self, game):
    menu = Menu("HOME")
    
    # Existing actions...
    menu.add_option("Feed dog", feed_dog)
    menu.add_option("Play with dog", play_with_dog)
    
    # ⭐ Add new action!
    def pet_dog():
        game.happiness.change(5)
        game.show_message("Dog is happy! +5 happiness")
    
    menu.add_option("Pet dog (free!)", pet_dog)  # ⭐ Add to menu
    
    menu.show()
    game.current_menu = menu
```

---

## 8. Learning Progression

### Week 1: Play & Understand
- [ ] Run the game
- [ ] Play for 5+ minutes
- [ ] Understand hunger, happiness, money
- [ ] Visit all locations
- [ ] Experience game over

### Week 2: First Modifications
- [ ] Open `config/settings.py`
- [ ] Change `STARTING_MONEY` to 100
- [ ] Run game, see difference
- [ ] Change `FOOD_PRICE` to 5
- [ ] Make game easier/harder

### Week 3: Add First Location
- [ ] Copy `location_template.py`
- [ ] Rename to `grooming_salon.py`
- [ ] Change name, position, color
- [ ] Add simple action (e.g., +10 happiness for $15)
- [ ] Add to imports
- [ ] Add to game
- [ ] Run and test!

### Month 2: Understanding Code
- [ ] Read `player.py` - understand movement
- [ ] Read `stat.py` - understand stats
- [ ] Read a location file - understand menus
- [ ] Modify an action
- [ ] Add print statements to debug

### Month 3+: Creative Freedom
- [ ] Design own locations
- [ ] Create new game mechanics
- [ ] Add mini-games
- [ ] Add new stats (energy, cleanliness)
- [ ] Create her own game!

---

## 9. Development Tips

### 9.1 Git Workflow

```bash
# Initialize git
git init

# Create .gitignore
echo "__pycache__/" > .gitignore
echo "*.pyc" >> .gitignore
echo ".venv/" >> .gitignore

# First commit
git add .
git commit -m "Initial commit - Phase 1 complete"

# After each phase
git add .
git commit -m "Phase 2 complete - Added buildings"

# Your daughter's commits
git add locations/vet_clinic.py
git commit -m "Added vet clinic!"
```

### 9.2 Debugging Tips

**Use print statements:**
```python
def try_move(self, dx, dy, world):
    print(f"Trying to move to ({self.tile_x + dx}, {self.tile_y + dy})")
    # ... rest of code
```

**Use VS Code debugger:**
- Click left of line number to add breakpoint
- Press F5 to run with debugger
- When code hits breakpoint, inspect variables

**Check console for errors:**
- Look at terminal/console output
- Read error messages carefully
- Google the error if unclear

### 9.3 Testing Strategy

**Test after each change:**
1. Make one small change
2. Run the game
3. Test that change works
4. Commit to git
5. Repeat

**Don't make many changes at once!**

---

## 10. Extension Ideas

### Easy Extensions (Week 4-8)
- [ ] Add more locations (vet, grooming, training)
- [ ] Add more items (treats, leash, collar)
- [ ] Change colors of buildings
- [ ] Add sound effects (optional)
- [ ] Add background music (optional)

### Medium Extensions (Month 2-3)
- [ ] Multiple dogs with different stats
- [ ] Day/night cycle
- [ ] Weather system
- [ ] Save/load game progress
- [ ] Achievements

### Advanced Extensions (Month 3+)
- [ ] Dog follows player around
- [ ] Other NPCs walking around
- [ ] Mini-games (fetch, tricks)
- [ ] Quest system
- [ ] Multiple areas/maps

---

## 11. Common Issues & Solutions

### Issue: "ModuleNotFoundError: No module named 'pgzero'"

**Solution:**
```bash
pip install pgzero
```

### Issue: "ImportError: cannot import name 'Home'"

**Solution:** Check `locations/__init__.py` has correct imports

### Issue: Player moves through walls

**Solution:** Check `is_walkable()` in `world.py`

### Issue: Stats don't decrease

**Solution:** Make sure `update()` is being called in game loop

### Issue: Menu doesn't appear

**Solution:** Check `current_menu` is set and `visible` is True

---

## 12. Resources

### Python Learning
- Python.org tutorial: https://docs.python.org/3/tutorial/
- Real Python: https://realpython.com/
- Python for Kids book

### Pygame Zero
- Official docs: https://pygame-zero.readthedocs.io/
- GitHub examples: https://github.com/lordmauve/pgzero

### Game Development
- r/gamedev: https://reddit.com/r/gamedev
- Game Maker's Toolkit: https://www.youtube.com/c/MarkBrownGMT

---

## 13. Summary

### What You Built

**Phase 1 (Weekend 1):**
- Game window and visual map
- Tile-based player movement
- Collision detection

**Phase 2 (Weekend 2):**
- 5 buildings on the map
- Enter buildings with E key
- Building menu system

**Phase 3 (Weekend 3):**
- Hunger and happiness stats
- Money and inventory
- All game actions functional
- Game over conditions

### Total Time Investment
- **Parent:** 6-10 hours across 3 weekends
- **Daughter:** Unlimited learning and fun!

### What She Can Do Now
✅ Change game settings  
✅ Add new locations (copy-paste)  
✅ Add new actions to locations  
✅ Modify colors and positions  
✅ Learn Python fundamentals  
✅ Use professional development tools  

### Skills Learned
✅ Python programming  
✅ Object-oriented programming  
✅ File organization  
✅ Debugging  
✅ Git version control  
✅ Problem solving  
✅ Creative thinking  

---

## 14. Final Checklist

### For Parent - Implementation

**Phase 1:**
- [ ] Install Python and Pygame Zero
- [ ] Set up VS Code
- [ ] Create file structure
- [ ] Implement world, player, game
- [ ] Test movement and collision

**Phase 2:**
- [ ] Create Building class
- [ ] Create 5 location files
- [ ] Update world to handle buildings
- [ ] Test entering buildings

**Phase 3:**
- [ ] Create Stat and HUD classes
- [ ] Create Menu class
- [ ] Update all locations with menus
- [ ] Test all game mechanics

### For Daughter - Learning

**Week 1:**
- [ ] Play the complete game
- [ ] Understand all mechanics
- [ ] Experience game over

**Week 2:**
- [ ] Change settings in config.py
- [ ] See changes in game

**Week 3:**
- [ ] Add first location (copy template)
- [ ] Test it works

**Month 2+:**
- [ ] Read and understand code files
- [ ] Create custom locations
- [ ] Invent new game mechanics

---

**END OF SPECIFICATION**

You now have everything you need to build a complete, modular, extensible dog care adventure game that teaches Python programming! 🐕🎮🐍

The phased approach means you can stop at any phase and still have a working game, and the modular structure makes it easy for your daughter to add content without overwhelming complexity.

Good luck and have fun! 🎉
