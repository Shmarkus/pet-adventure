# Beginner's Guide to Modifying the Dog Care Game

**Welcome!** This guide will teach you how to customize the Dog Care Adventure game. You'll learn how to add new buildings, create new actions, and change game settings.

---

## Table of Contents

1. [Safety Guidelines - Where NOT to Make Changes](#safety-guidelines---where-not-to-make-changes)
2. [Adding a New Building](#2-adding-a-new-building)
3. [Adding a New Action to a Building](#3-adding-a-new-action-to-a-building)
4. [Adjusting Game Parameters](#4-adjusting-game-parameters)

---

## Safety Guidelines - Where NOT to Make Changes

**IMPORTANT:** Some files control the core game engine and should not be modified unless you're very experienced. Making mistakes in these files can break the entire game!

### 🚫 NO-GO ZONES (Don't Touch These!)

These files control important game systems. **DO NOT modify them:**

#### 1. `main.py` - Game Entry Point
- This file starts the game and connects to Pygame Zero
- **Why not touch it:** If you break this, the game won't start at all
- **When you might touch it:** Never, unless Dad helps you

#### 2. `engine/` folder - Core Game Systems
Most files in here should not be modified:

- **`engine/player.py`** - Controls how the player moves
  - **Why not touch it:** Movement is complicated! Breaking this means the player can't move or walks through walls

- **`engine/world.py`** - Controls the map/tile system
  - **Why not touch it:** This manages the entire game world. One mistake and nothing will display correctly

- **`engine/game.py`** - Main game controller
  - **Special case:** You CAN modify TWO specific parts:
    - ✓ The imports at the top (when adding buildings)
    - ✓ The `_setup_buildings()` method (around line 58)
    - ✗ Everything else is off-limits!

#### 3. `entities/` folder - Game Objects
These define how things work internally:

- **`entities/building.py`** - Base building class
  - **Why not touch it:** All your buildings inherit from this. Breaking it breaks ALL buildings
  - **It's OK to READ this file** to understand how buildings work

- **`entities/stat.py`** - Stat system (hunger/happiness)
  - **Why not touch it:** This controls how stats decay over time. It's complex math!

#### 4. `ui/` folder - User Interface Systems
These control menus and displays:

- **`ui/menu.py`** - Menu system
  - **Why not touch it:** This makes all menus work. You USE this in your buildings, but don't modify it

- **`ui/hud.py`** - Heads-up display (stats at top)
  - **Why not touch it:** This draws all the bars and numbers at the top of the screen

### ✅ SAFE ZONES (You Can Work Here!)

These are the places where you SHOULD make changes:

#### 1. `config/settings.py` - Game Settings
- **100% Safe!** This is DESIGNED to be modified
- Change any number you want
- If you mess up, just undo or reset the numbers
- **Worst case:** Game is too easy/hard, but nothing breaks

#### 2. `locations/` folder - All Building Files
- **Safe to create new files!** Copy the template and go wild
- **Safe to modify existing buildings!** Add new actions, change menus
- **Worst case:** One building is broken, but the rest of the game works fine

#### 3. `location_template.py`
- **Safe to copy and modify!** That's what it's for
- Don't delete the original template though (you'll need it for future buildings)

### 🟨 LIMITED ACCESS ZONES (Touch With Caution)

These files need small changes when adding buildings, but be careful:

#### 1. `locations/__init__.py`
- **What to change:** Only add import lines and update the `__all__` list
- **Be careful:** One typo here and none of your buildings will load
- **Tip:** Follow the existing pattern exactly

#### 2. `engine/game.py`
- **What to change:** Only the imports (line 10) and `_setup_buildings()` method (line 58)
- **Be careful:** Don't accidentally delete or change anything else in this file
- **Tip:** Just add your building to the list, don't modify existing entries

### Quick Decision Guide

**"Can I edit this file?"** - Use this flowchart:

```
Is it in locations/ folder?
├─ YES → ✅ Go ahead! Safe to modify
└─ NO → Is it config/settings.py?
    ├─ YES → ✅ Go ahead! Safe to modify
    └─ NO → Is it locations/__init__.py or engine/game.py?
        ├─ YES → 🟨 Careful! Only add building imports/registrations
        └─ NO → 🚫 STOP! Ask Dad for help first
```

### What If I Accidentally Break Something?

Don't panic! Here's what to do:

1. **Git to the rescue!** Your dad probably has this in Git version control
   - He can run `git status` to see what changed
   - He can run `git diff` to see exactly what you modified
   - He can run `git restore <filename>` to undo changes to a file

2. **Read the error message** - Python will tell you:
   - Which file has the problem
   - Which line number
   - What kind of error (typo, missing import, etc.)

3. **Common fixes:**
   - **SyntaxError:** Usually a typo or missing `:` or `)` or `"`
   - **NameError:** You tried to use something that doesn't exist (check spelling!)
   - **ImportError:** Your import statement has a typo or wrong class name
   - **IndentationError:** Your spaces/tabs are wrong (Python is picky about this!)

4. **Ask for help!** Show Dad:
   - What you were trying to do
   - Which file you edited
   - The error message

Remember: **It's impossible to permanently break the game!** Everything can be fixed. The no-go zones are just to avoid frustrating errors while you're learning.

---

## 2. Adding a New Building

Buildings are places your player can visit (like the Home, Food Store, Park, etc.). Here's how to add your own!

### Step-by-Step Instructions

#### Step 1: Copy the Template File

1. Go to the `locations` folder
2. Find the file called `location_template.py`
3. Make a copy of it
4. Rename the copy to something like `vet_clinic.py` (use lowercase letters and underscores, no spaces!)

#### Step 2: Change the Class Name

Open your new file and find this line near the top:

```python
class TemplateLocation(Building):
```

Change `TemplateLocation` to match your building. For example:

```python
class VetClinic(Building):
```

**Naming Rule:** Use "camel case" - start with a capital letter, and if you have multiple words, capitalize each word with no spaces. Examples:
- `VetClinic` ✓
- `PizzaShop` ✓
- `DogPark` ✓
- `vet_clinic` ✗ (don't use underscores in class names)

#### Step 3: Set Up Your Building Properties

Find the `__init__` section (around line 28). You need to change these things:

```python
def __init__(self):
    super().__init__(
        name="Vet Clinic",          # ⭐ The name that appears on screen
        tile_x=8,                    # ⭐ X position on the map (0-24)
        tile_y=3,                    # ⭐ Y position on the map (0-17)
        color=(200, 100, 255),       # ⭐ Color if no image (R, G, B)
        entrance_side='south',       # ⭐ Where the door is!
        sprite='vet'                 # ⭐ Optional: image name
    )
```

Let's understand each part:

**name:** This is what the player sees on screen. Use any text you want!

**tile_x and tile_y:** These are coordinates on the map.
- The map is 25 tiles wide (0-24) and 18 tiles tall (0-17)
- Each tile is 32 pixels
- The Home is at position (12, 5) in the center
- Try positions around the edges first, so you don't overlap other buildings!

**color:** A color code in RGB (Red, Green, Blue) format.
- Each number is between 0 and 255
- Examples:
  - `(255, 0, 0)` = Red
  - `(0, 255, 0)` = Green
  - `(0, 0, 255)` = Blue
  - `(255, 255, 0)` = Yellow
  - `(128, 0, 128)` = Purple

**entrance_side:** This is VERY IMPORTANT! It controls where the door is.

### Understanding Entrance Sides (Doors)

The entrance side tells the game where the player needs to stand to enter your building. Think of it as which side of the building has the door!

```
        ┌─────────┐
        │         │
'west'  │ BUILDING│  'east'
(left)  │         │  (right)
        └─────────┘
           'south'
          (below)
```

- **'south'** (most common): Player enters from below the building
  - The building is at tile (10, 5)
  - Player must stand at tile (10, 6) to enter
  - Use this when your building faces a road below it

- **'north'**: Player enters from above the building
  - The building is at tile (10, 5)
  - Player must stand at tile (10, 4) to enter

- **'east'**: Player enters from the right side
  - The building is at tile (10, 5)
  - Player must stand at tile (11, 5) to enter

- **'west'**: Player enters from the left side
  - The building is at tile (10, 5)
  - Player must stand at tile (9, 5) to enter

**Tip:** Look at the map in the game. Most buildings are above roads, so they use `entrance_side='south'` so the player walks up to them from the road!

**sprite:** (Optional) If you want to use a custom image instead of a colored square:
- Put your image file in the `images` folder
- Name it something like `vet.png`
- Set `sprite='vet'` (don't include the `.png`)
- The image should be 32x32 pixels

#### Step 4: Define What Happens When Entered

Find the `enter` method (around line 36). This is where you write what happens when the player presses E at your building!

Example - A Vet Clinic where you can heal your dog:

```python
def enter(self, game):
    """What happens when player enters the vet clinic"""
    from ui.menu import Menu

    # Create a menu
    menu = Menu("VET CLINIC")

    # Add an action: Check-up
    def checkup():
        # Check if player has enough money
        if game.money >= 20:
            game.money -= 20  # Take away money
            game.hunger.change(10)  # Restore some hunger
            game.happiness.change(10)  # Make dog happier
            game.show_message("Dog got a checkup! Feels better!")
        else:
            game.show_message("Need $20 for a checkup!")

    # Add the option to the menu
    menu.add_option("Get checkup ($20)", checkup)

    # Show the menu
    menu.show()
    game.current_menu = menu
```

**What you can do in actions:**
- `game.money` - The player's money (add or subtract)
- `game.hunger.change(amount)` - Change hunger (positive = more full)
- `game.happiness.change(amount)` - Change happiness (positive = more happy)
- `game.food_count` - Number of food items
- `game.toy_count` - Number of toys
- `game.show_message("text")` - Show a message to the player

#### Step 5: Register Your Building

Now you need to tell the game your building exists!

**5a. Edit `locations/__init__.py`:**

Open `locations/__init__.py` and add your building to the import list:

```python
from locations.home import Home
from locations.food_store import FoodStore
# ... other imports ...
from locations.vet_clinic import VetClinic  # ⭐ ADD THIS LINE

# Then update the __all__ list at the bottom:
__all__ = ['Home', 'FoodStore', ..., 'VetClinic']  # ⭐ ADD YOUR CLASS NAME
```

**5b. Edit `engine/game.py`:**

Open `engine/game.py` and find the `_setup_buildings` method (around line 58).

First, add your import at the top of the file (around line 10):

```python
from locations import Home, FoodStore, ToyStore, Park, ChoreHouse, Library, School, Cafe, EmptyBuilding, VetClinic
```

Then add your building to the list in `_setup_buildings`:

```python
def _setup_buildings(self):
    """Create all buildings and add them to the world"""
    # ⭐ ADD NEW BUILDINGS HERE!
    buildings = [
        # North side of town square
        Home(),
        FoodStore(),
        Library(),
        ToyStore(),
        School(),
        # South side of town square
        ChoreHouse(),
        Cafe(),
        Park(),
        VetClinic(),  # ⭐ ADD THIS LINE
        EmptyBuilding(),
    ]
```

#### Step 6: Test Your Building!

1. Run the game: `python main.py`
2. Walk to where you placed your building
3. Stand at the entrance (the side you specified)
4. Press **E** to enter
5. Test all the menu options

**Common Problems:**
- **Building doesn't appear:** Check that you added it to both `__init__.py` and `game.py`
- **Can't enter the building:** Make sure you're standing on the correct entrance side
- **Game crashes:** Check for typos in your code, especially in the `__init__` section

---

## 3. Adding a New Action to a Building

Want to add a new thing you can do at an existing building? Here's how!

### Example: Adding "Buy Medicine" to the Food Store

#### Step 1: Open the Building File

Go to `locations/food_store.py` (or whichever building you want to modify)

#### Step 2: Find the `enter` Method

Look for the `enter` method. It looks like this:

```python
def enter(self, game):
    """Enter food store - show menu"""
    menu = Menu("FOOD STORE")

    # ... existing actions ...

    menu.show()
    game.current_menu = menu
```

#### Step 3: Add Your New Action

Add your new action **before** the `menu.show()` line:

```python
def enter(self, game):
    """Enter food store - show menu"""
    menu = Menu("FOOD STORE")

    # Existing actions...
    def buy_food():
        # ... existing code ...

    menu.add_option(f"Buy food (${FOOD_PRICE})", buy_food)

    # ⭐ ADD YOUR NEW ACTION HERE ⭐
    def buy_medicine():
        medicine_price = 15
        if game.money >= medicine_price:
            game.money -= medicine_price
            game.hunger.change(20)
            game.happiness.change(5)
            game.show_message(f"Bought medicine! Dog feels better!")
        else:
            game.show_message(f"Need ${medicine_price}!")

    menu.add_option("Buy medicine ($15)", buy_medicine)
    # ⭐ END OF NEW ACTION ⭐

    menu.show()
    game.current_menu = menu
```

### Anatomy of an Action

Every action follows this pattern:

```python
def action_name():
    # 1. Check if player can do the action
    if game.money >= cost:
        # 2. Take the cost
        game.money -= cost

        # 3. Apply the effect
        game.happiness.change(10)

        # 4. Show a success message
        game.show_message("Success!")
    else:
        # 5. Show a failure message
        game.show_message("Can't afford it!")

# 6. Add the action to the menu
menu.add_option("Action name ($cost)", action_name)
```

### Adding Cooldowns (Prevent Spam)

If you want to stop players from using an action too quickly (like at the Home), you need to track time:

```python
# At the top of the file, add:
import time

# In the __init__ method, add:
def __init__(self):
    super().__init__(...)
    self.last_action_time = 0  # ⭐ Track when action was last used

# In your action:
def my_action():
    current_time = time.time()
    time_since_action = current_time - self.last_action_time

    # Check if enough time has passed (e.g., 10 seconds)
    if time_since_action < 10.0:
        remaining = int(10.0 - time_since_action)
        game.show_message(f"Wait {remaining}s")
        return

    # Do the action...
    game.happiness.change(10)
    self.last_action_time = current_time  # ⭐ Update the time
    game.show_message("Success!")
```

### Things You Can Access in Actions

Inside any action function, you can use `game` to access:

**Money and Inventory:**
- `game.money` - Current money (can read or change)
- `game.food_count` - Number of food items
- `game.toy_count` - Number of toys
- `game.book_count` - Number of books
- `game.coffee_count` - Number of coffees

**Stats:**
- `game.hunger.change(amount)` - Change hunger (positive = more full)
- `game.hunger.value` - Current hunger value (0-100)
- `game.happiness.change(amount)` - Change happiness
- `game.happiness.value` - Current happiness value (0-100)

**Messages:**
- `game.show_message("text")` - Display a message for 2 seconds
- `game.show_message("text", duration=5.0)` - Show for 5 seconds

**Example - Complex Action:**

```python
def special_treat():
    cost = 50
    # Check multiple conditions
    if game.food_count < 1:
        game.show_message("Need food to make a treat!")
        return

    if game.money >= cost:
        game.money -= cost
        game.food_count -= 1  # Use one food
        game.happiness.change(50)  # Big happiness boost!
        game.show_message("Made a gourmet meal! Dog loves it!")
    else:
        game.show_message(f"Need ${cost}!")
```

---

## 4. Adjusting Game Parameters

Want to make the game easier, harder, or just different? Change the settings!

### Step 1: Open the Settings File

Open `config/settings.py` - this file controls EVERYTHING!

### Categories of Settings

#### Starting Values

Control what the player starts with:

```python
STARTING_MONEY = 2         # ⭐ Starting money (try 100 for easy mode!)
STARTING_HUNGER = 50       # ⭐ Starting hunger (0-100)
STARTING_HAPPINESS = 50    # ⭐ Starting happiness (0-100)
STARTING_FOOD = 2          # ⭐ Starting food items
STARTING_TOYS = 1          # ⭐ Starting toys
```

**Ideas:**
- Make it easier: Set `STARTING_MONEY = 1000`
- Make it harder: Set `STARTING_HUNGER = 20`
- Start with supplies: Set `STARTING_FOOD = 10`

#### Stat Decay (How Fast Things Get Worse)

Control how quickly hunger and happiness decrease:

```python
HUNGER_DECAY = 2.0         # ⭐ Seconds per -1 hunger
HAPPINESS_DECAY = 3.0      # ⭐ Seconds per -1 happiness
```

**Higher number = slower decay = easier game**

Examples:
- Easy mode: `HUNGER_DECAY = 10.0` (dog gets hungry very slowly)
- Hard mode: `HUNGER_DECAY = 0.5` (dog gets hungry very fast!)
- No decay (infinite mode): Set to a huge number like `999999`

#### Prices (How Much Things Cost)

Control shop prices:

```python
FOOD_PRICE = 10            # ⭐ Price for one food
FOOD_JUMBO_PRICE = 30      # ⭐ Price for 5 food (bulk deal)
TOY_BASIC_PRICE = 15       # ⭐ Basic toy price
TOY_GOOD_PRICE = 25        # ⭐ Good toy price
TOY_GREAT_PRICE = 40       # ⭐ Great toy price
TOY_AMAZING_PRICE = 60     # ⭐ Amazing toy price
TOY_PREMIUM_PRICE = 90     # ⭐ Premium toy price
```

**Ideas:**
- Everything is free: Set all prices to `0`
- Expensive mode: Double all prices (`FOOD_PRICE = 20`)
- Cheap food: `FOOD_PRICE = 1`

#### Effects (How Much Things Help)

Control how much actions restore stats:

```python
FOOD_RESTORE = 30          # ⭐ How much hunger one food restores
WALK_HAPPINESS = 15        # ⭐ Happiness from walking at park
WALK_HUNGER_COST = 5       # ⭐ Hunger cost of walking
CHORE_PAY = 30             # ⭐ Money earned from doing chores
```

**Ideas:**
- Super food: `FOOD_RESTORE = 100` (one food fills hunger completely!)
- Tired walks: `WALK_HUNGER_COST = 20` (walking makes dog very hungry)
- Rich rewards: `CHORE_PAY = 100` (get rich quickly from chores)

#### Cooldowns (How Long You Must Wait)

Control how often you can do actions:

```python
CHORE_COOLDOWN = 10.0      # ⭐ Seconds between chores
PLAY_COOLDOWN = 15.0       # ⭐ Seconds between playing
FEED_COOLDOWN = 10.0       # ⭐ Seconds between feeding
WALK_COOLDOWN = 12.0       # ⭐ Seconds between walks
```

**Ideas:**
- No waiting: Set all to `0.1` (basically instant)
- Must plan ahead: Set all to `30.0` (long waits between actions)

#### Inventory Limits

Control how much you can carry:

```python
MAX_FOOD = 10              # ⭐ Maximum food you can hold
MAX_TOYS = 5               # ⭐ Maximum toys you can hold
```

**Ideas:**
- Hoarder mode: `MAX_FOOD = 999`
- Minimal inventory: `MAX_FOOD = 3`

#### Movement Speed

Control how the player moves:

```python
ROAD_MOVE_COOLDOWN = 0.15  # ⭐ How fast you move on roads (lower = faster)
GRASS_MOVE_COOLDOWN = 0.4  # ⭐ How fast you move on grass (lower = faster)
```

**Ideas:**
- Sonic speed: `ROAD_MOVE_COOLDOWN = 0.01`
- Slow motion: `GRASS_MOVE_COOLDOWN = 1.0`

#### Map Size

Control the world size:

```python
GRID_WIDTH = 25            # ⭐ Map width in tiles
GRID_HEIGHT = 18           # ⭐ Map height in tiles
TILE_SIZE = 32             # ⭐ Size of each tile in pixels
```

**Warning:** Changing these can make buildings appear in wrong places! You might need to adjust building positions in your location files.

### Example Preset Configurations

Copy and paste one of these into `settings.py` to try different game modes!

**Easy Mode (Good for Learning):**
```python
STARTING_MONEY = 1000
HUNGER_DECAY = 10.0
HAPPINESS_DECAY = 10.0
FOOD_PRICE = 5
FOOD_RESTORE = 50
```

**Hard Mode (Challenge!):**
```python
STARTING_MONEY = 10
HUNGER_DECAY = 1.0
HAPPINESS_DECAY = 1.5
FOOD_PRICE = 20
CHORE_PAY = 15
```

**Chaos Mode (Just for Fun!):**
```python
STARTING_MONEY = 0
HUNGER_DECAY = 0.5
HAPPINESS_DECAY = 0.5
FOOD_PRICE = 1
FOOD_RESTORE = 5
CHORE_PAY = 100
ROAD_MOVE_COOLDOWN = 0.05
```

### Step 2: Test Your Changes

1. Save `settings.py`
2. Run the game: `python main.py`
3. Try out your changes!
4. Adjust the numbers until the game feels right

**Tip:** Change ONE thing at a time so you can see what each setting does!

---

## Quick Reference Card

### Adding a Building - Checklist
- [ ] Copy `location_template.py`
- [ ] Rename the file (use `lowercase_with_underscores.py`)
- [ ] Change the class name (use `CamelCase`)
- [ ] Set name, tile_x, tile_y, color, entrance_side
- [ ] Write the `enter()` method with menu and actions
- [ ] Add import to `locations/__init__.py`
- [ ] Add to `__all__` list in `locations/__init__.py`
- [ ] Import in `engine/game.py`
- [ ] Add to buildings list in `_setup_buildings()`
- [ ] Test in game!

### Adding an Action - Checklist
- [ ] Open the building file
- [ ] Find the `enter()` method
- [ ] Write your action function
- [ ] Add `menu.add_option()` call
- [ ] Make sure it's before `menu.show()`
- [ ] Test in game!

### Adjusting Settings - Checklist
- [ ] Open `config/settings.py`
- [ ] Find the setting you want to change
- [ ] Change the number
- [ ] Save the file
- [ ] Test in game!

---

## Troubleshooting

### "The building doesn't show up!"
- Did you add it to `locations/__init__.py`?
- Did you add it to the buildings list in `engine/game.py`?
- Did you use the correct class name (capitalized)?
- Check for typos in your imports

### "I can't enter the building!"
- Are you standing at the correct entrance side?
  - `entrance_side='south'` means stand BELOW the building
  - `entrance_side='north'` means stand ABOVE the building
  - etc.
- Is the building on a walkable tile?

### "The game crashes when I press E!"
- Check for typos in your `enter()` method
- Make sure you imported `Menu` at the top: `from ui.menu import Menu`
- Make sure you call `menu.show()` and set `game.current_menu = menu`

### "My action doesn't work!"
- Check that you added `menu.add_option()` BEFORE `menu.show()`
- Make sure your action function is defined BEFORE you add it to the menu
- Check for typos in variable names like `game.money`, `game.hunger`, etc.

### "The game is too easy/hard!"
- Adjust the settings in `config/settings.py`
- Change `STARTING_MONEY` to start with more/less money
- Change `HUNGER_DECAY` and `HAPPINESS_DECAY` to make stats last longer/shorter
- Change prices and effects to balance the game

---

## Next Steps

Now that you know the basics, try these challenges:

1. **Create a Vet Clinic** - Add a building where you can heal your dog
2. **Add a "Super Treat"** - Add an expensive action at Home that gives a big happiness boost
3. **Make an Easy Mode** - Adjust settings to make the game easier for younger players
4. **Create a Grooming Salon** - Add a new building with multiple grooming options
5. **Add a Bank** - Create a building where you can save money and earn interest

Have fun customizing your game! Remember: you can always look at the existing building files (like `home.py`, `food_store.py`) for examples of how to do things.

Happy coding! 🐕✨
