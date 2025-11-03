## How Sprites Work in Pygame Zero

### Pygame Zero's Actor System

Pygame Zero has a built-in `Actor` class that makes sprites trivial:

```python
# This one line loads and displays a sprite!
player = Actor('player')  # Loads images/player.png automatically
player.x = 400
player.y = 300

# Draw it
def draw():
    player.draw()
```

That's it! No complex sprite loading code needed.

---

## Adding Sprites to Your Game

### File Structure:

```
dog-care-game/
├── images/              # ⭐ Pygame Zero looks here automatically!
│   ├── player.png       # Player sprite
│   ├── dog.png          # Dog sprite
│   ├── home.png         # Home building
│   ├── store.png        # Store building
│   ├── park.png         # Park building
│   └── grass.png        # Tile sprites (optional)
├── main.py
└── ... (other files)
```

Pygame Zero automatically searches the `images/` folder!

---

## Updating the Code for Sprites

### Option 1: Replace Player Circle with Sprite

**Current code** (`engine/player.py`):
```python
def draw(self, screen):
    # Draw as circle (current)
    center_x = self.pixel_x + TILE_SIZE // 2
    center_y = self.pixel_y + TILE_SIZE // 2
    radius = TILE_SIZE // 3
    screen.draw.filled_circle((center_x, center_y), radius, (100, 149, 237))
```

**With sprite** (updated):
```python
class Player:
    def __init__(self, start_tile_x, start_tile_y):
        self.tile_x = start_tile_x
        self.tile_y = start_tile_y
        
        # ⭐ Create actor for sprite
        self.actor = Actor('player')  # Loads images/player.png
        self.actor.x = start_tile_x * TILE_SIZE + TILE_SIZE // 2
        self.actor.y = start_tile_y * TILE_SIZE + TILE_SIZE // 2
        
        self.last_move_time = 0
        self.move_cooldown = MOVE_COOLDOWN
    
    def try_move(self, dx, dy, world):
        # ... existing collision code ...
        
        if world.is_walkable(new_tile_x, new_tile_y):
            self.tile_x = new_tile_x
            self.tile_y = new_tile_y
            
            # ⭐ Update sprite position
            self.actor.x = new_tile_x * TILE_SIZE + TILE_SIZE // 2
            self.actor.y = new_tile_y * TILE_SIZE + TILE_SIZE // 2
            
            self.last_move_time = time.time()
            return True
    
    def draw(self, screen):
        # ⭐ Draw sprite instead of circle
        self.actor.draw()
```

### Option 2: Buildings with Sprites

**Current code** (`entities/building.py`):
```python
def draw(self, screen):
    # Draw as colored square (current)
    screen.draw.filled_rect(...)
```

**With sprite** (updated):
```python
class Building:
    def __init__(self, name, tile_x, tile_y, sprite_name=None, color=COLOR_WALL):
        self.name = name
        self.tile_x = tile_x
        self.tile_y = tile_y
        self.color = color
        
        # ⭐ Create actor if sprite provided
        if sprite_name:
            self.actor = Actor(sprite_name)
            self.actor.x = tile_x * TILE_SIZE + TILE_SIZE // 2
            self.actor.y = tile_y * TILE_SIZE + TILE_SIZE // 2
        else:
            self.actor = None
    
    def draw(self, screen):
        if self.actor:
            # ⭐ Draw sprite
            self.actor.draw()
        else:
            # Fallback to colored rectangle
            screen.draw.filled_rect(
                Rect(self.pixel_x, self.pixel_y, TILE_SIZE, TILE_SIZE),
                self.color
            )
```

Then in your locations:
```python
class Home(Building):
    def __init__(self):
        super().__init__(
            name="Home",
            tile_x=12,
            tile_y=9,
            sprite_name='home'  # ⭐ Loads images/home.png
        )
```

---

## Creating/Finding Sprites

### Option 1: Use Simple Placeholder Images (Quickest)

Create basic colored squares in any image editor:

**Python script to generate placeholder sprites:**
```python
from PIL import Image

# Create player sprite (32x32 blue square)
img = Image.new('RGB', (32, 32), color=(100, 149, 237))
img.save('images/player.png')

# Create home sprite (32x32 brown square)
img = Image.new('RGB', (32, 32), color=(139, 69, 19))
img.save('images/home.png')

# etc...
```

### Option 2: Draw Your Own (Best for Learning)

**Free Tools:**
- **Piskel** (https://www.piskelapp.com/) - Online pixel art editor
- **GIMP** (https://www.gimp.org/) - Free image editor
- **Krita** (https://krita.org/) - Free painting software
- **MS Paint** - Already on Windows!

**For 8-year-old:** Piskel is perfect - simple, visual, fun!

### Option 3: Use Free Sprite Assets

**Free Sprite Sites:**
- OpenGameArt.org
- Kenney.nl (excellent free assets!)
- itch.io (search "free sprites")

**Example:** Kenney's "Micro Roguelike" or "Pixel Platformer" packs

### Option 4: AI-Generated

Use AI tools to generate sprites:
- Midjourney
- DALL-E
- Stable Diffusion

---

## Animated Sprites (Bonus!)

Pygame Zero supports animated sprites easily:

```python
class Player:
    def __init__(self, start_tile_x, start_tile_y):
        # ... existing code ...
        
        # Animation frames
        self.walking_images = [
            'player_walk_1',  # images/player_walk_1.png
            'player_walk_2',  # images/player_walk_2.png
            'player_walk_3',  # images/player_walk_3.png
        ]
        self.current_frame = 0
        self.animation_timer = 0
    
    def update_animation(self, dt):
        """Update walking animation"""
        self.animation_timer += dt
        if self.animation_timer >= 0.1:  # Change frame every 0.1 seconds
            self.animation_timer = 0
            self.current_frame = (self.current_frame + 1) % len(self.walking_images)
            self.actor.image = self.walking_images[self.current_frame]
```

---

## Complete Sprite Example

Here's a fully working example with sprites:

**`engine/player.py` (with sprites):**

```python
"""
Player with Sprite Support
"""

from config.settings import *
import time

class Player:
    """Player character with sprite"""
    
    def __init__(self, start_tile_x, start_tile_y):
        self.tile_x = start_tile_x
        self.tile_y = start_tile_y
        
        # Create sprite actor
        try:
            # Try to load sprite
            self.actor = Actor('player')
            self.has_sprite = True
        except:
            # Fallback if sprite not found
            self.actor = None
            self.has_sprite = False
            print("Warning: images/player.png not found, using fallback")
        
        # Position
        self.pixel_x = start_tile_x * TILE_SIZE
        self.pixel_y = start_tile_y * TILE_SIZE
        
        if self.has_sprite:
            self.actor.x = self.pixel_x + TILE_SIZE // 2
            self.actor.y = self.pixel_y + TILE_SIZE // 2
        
        # Movement
        self.last_move_time = 0
        self.move_cooldown = MOVE_COOLDOWN
    
    def can_move(self):
        current_time = time.time()
        return current_time - self.last_move_time >= self.move_cooldown
    
    def try_move(self, dx, dy, world):
        if not self.can_move():
            return False
        
        new_tile_x = self.tile_x + dx
        new_tile_y = self.tile_y + dy
        
        if world.is_walkable(new_tile_x, new_tile_y):
            self.tile_x = new_tile_x
            self.tile_y = new_tile_y
            self.pixel_x = new_tile_x * TILE_SIZE
            self.pixel_y = new_tile_y * TILE_SIZE
            
            # Update sprite position
            if self.has_sprite:
                self.actor.x = self.pixel_x + TILE_SIZE // 2
                self.actor.y = self.pixel_y + TILE_SIZE // 2
            
            self.last_move_time = time.time()
            return True
        else:
            self.last_move_time = time.time() - (self.move_cooldown * 0.5)
            return False
    
    def draw(self, screen):
        """Draw player"""
        if self.has_sprite:
            # Draw sprite
            self.actor.draw()
        else:
            # Fallback: draw as circle
            center_x = self.pixel_x + TILE_SIZE // 2
            center_y = self.pixel_y + TILE_SIZE // 2
            radius = TILE_SIZE // 3
            screen.draw.filled_circle(
                (center_x, center_y), 
                radius, 
                (100, 149, 237)
            )
```

---

## Pygame Zero Sprite Features

### Built-in Features:

✅ **Automatic loading** from `images/` folder  
✅ **Automatic centering** (actor.x, actor.y are center points)  
✅ **Rotation** (`actor.angle = 45`)  
✅ **Scaling** (`actor.scale = 2.0`)  
✅ **Flipping** (`actor.flip_x = True`)  
✅ **Animation** (change `actor.image`)  
✅ **Collision** (`actor.colliderect(other_actor)`)

### Example - Directional Sprites:

```python
class Player:
    def __init__(self, start_tile_x, start_tile_y):
        self.actor = Actor('player_down')  # Default facing down
        self.direction = 'down'
    
    def try_move(self, dx, dy, world):
        # ... movement code ...
        
        # Update sprite based on direction
        if dx < 0:
            self.actor.image = 'player_left'
        elif dx > 0:
            self.actor.image = 'player_right'
        elif dy < 0:
            self.actor.image = 'player_up'
        elif dy > 0:
            self.actor.image = 'player_down'
```

---

## Recommended Approach

### Phase 1: Start with Shapes
Use the code as-is (circles/rectangles) to get the game working quickly.

### Phase 2: Add Basic Sprites
Replace player and buildings with simple sprite images.

### Phase 3: Polish Sprites
Add animated walking, directional sprites, etc.

This way you can:
1. Get a working game fast
2. Add sprites when ready
3. Polish sprites later

---

## Creating Sprites with Your Daughter

**This is a great learning activity!**

### Week 1: Draw Player Character
- Open Piskel.com
- Draw a simple character (32x32 pixels)
- Export as PNG
- Save to `images/player.png`
- See it in game!

### Week 2: Draw Buildings
- Draw home (brown house)
- Draw store (colorful shop)
- Draw park (green with trees)

### Week 3: Animate
- Draw walking frames
- Add to game
- Watch character walk!

---

## Quick Start: Add Sprites Now

**1. Install Pillow (for image handling):**
```bash
pip install pillow
```

**2. Create placeholder sprites:**
```python
# create_sprites.py
from PIL import Image
import os

os.makedirs('images', exist_ok=True)

# Player (blue)
img = Image.new('RGB', (32, 32), color=(100, 149, 237))
img.save('images/player.png')

# Home (brown)
img = Image.new('RGB', (32, 32), color=(139, 69, 19))
img.save('images/home.png')

# Food store (orange)
img = Image.new('RGB', (32, 32), color=(255, 165, 0))
img.save('images/store.png')

print("Sprites created in images/ folder!")
```

**3. Update player.py to use sprites** (code shown above)

**4. Run game** - you'll see sprites instead of shapes!