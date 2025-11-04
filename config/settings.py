"""
Game Configuration
==================
⭐ CHANGE THESE VALUES TO MODIFY THE GAME! ⭐
"""

# Screen settings
SCREEN_WIDTH = 800
HUD_HEIGHT = 80                  # Height of HUD at top
GAME_AREA_HEIGHT = 576           # 18 tiles * 32 pixels
SCREEN_HEIGHT = HUD_HEIGHT + GAME_AREA_HEIGHT  # 680 total
TITLE = "Dog Care Adventure"

# Layout offsets
Y_OFFSET = HUD_HEIGHT            # Offset game area below HUD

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
PLAYER_START_X = 12              # Starting tile X (home position)
PLAYER_START_Y = 5               # Starting tile Y (home position)
PLAYER_SPEED = TILE_SIZE         # Move one tile at a time

# Movement cooldowns (terrain-based)
ROAD_MOVE_COOLDOWN = 0.15        # Fast movement on roads
GRASS_MOVE_COOLDOWN = 0.4        # Slower movement on grass

# Phase 3 settings - Game mechanics
STARTING_MONEY = 2
STARTING_HUNGER = 50
STARTING_HAPPINESS = 50
STARTING_FOOD = 2
STARTING_TOYS = 1

# Stat decay
HUNGER_DECAY = 2.0               # Seconds per -1 hunger
HAPPINESS_DECAY = 3.0            # Seconds per -1 happiness

# Prices
FOOD_PRICE = 10
FOOD_JUMBO_PRICE = 30            # Jumbo pack: 5 food for price of 3

# Toy types with different quality levels
TOY_BASIC_PRICE = 15             # Basic toy: +1 happiness
TOY_GOOD_PRICE = 25              # Good toy: +2 happiness
TOY_GREAT_PRICE = 40             # Great toy: +3 happiness
TOY_AMAZING_PRICE = 60           # Amazing toy: +4 happiness
TOY_PREMIUM_PRICE = 90           # Premium toy: +5 happiness

# Effects
FOOD_RESTORE = 30
TOY_FUN = 25                     # No longer used (dynamic based on toy count)
WALK_HAPPINESS = 15
WALK_HUNGER_COST = 5
CHORE_PAY = 30

# Cooldowns (prevent spam, encourage exploration)
CHORE_COOLDOWN = 10.0            # Seconds between chores
PLAY_COOLDOWN = 15.0             # Seconds between playing with toys
FEED_COOLDOWN = 10.0             # Seconds between feeding
WALK_COOLDOWN = 12.0             # Seconds between walks
BORROW_BOOK_COOLDOWN = 8.0       # Seconds between borrowing books
GET_COFFEE_COOLDOWN = 8.0        # Seconds between getting coffee

# Inventory limits
MAX_FOOD = 10
MAX_TOYS = 5
