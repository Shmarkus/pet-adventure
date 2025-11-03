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
