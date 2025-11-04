"""
Player - The character you control
===================================
Handles player movement, position, and collision.
Now with sprite support!
"""

from config.settings import *
from pgzero.actor import Actor
import time


class Player:
    """
    The player character.

    Moves tile-by-tile on the grid with collision detection.
    Uses sprites when available, falls back to circles.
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

        # Try to load sprite
        try:
            self.actor = Actor('girl')  # Loads images/girl.png
            self.has_sprite = True
            # Center sprite on tile
            self.actor.x = self.pixel_x + TILE_SIZE // 2
            self.actor.y = self.pixel_y + TILE_SIZE // 2 + Y_OFFSET
        except:
            # Fallback if sprite not found
            self.actor = None
            self.has_sprite = False
            print("Warning: images/girl.png not found, using circle fallback")

        # Movement cooldown (prevents moving too fast)
        self.last_move_time = 0
        self.move_cooldown = GRASS_MOVE_COOLDOWN  # Start with grass cooldown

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
            # Get destination tile type to determine cooldown
            dest_tile_type = world.grid[new_tile_y][new_tile_x]

            # Set cooldown based on terrain
            if dest_tile_type == 2:  # Road
                self.move_cooldown = ROAD_MOVE_COOLDOWN
            else:  # Grass (0) or other
                self.move_cooldown = GRASS_MOVE_COOLDOWN

            # Move!
            self.tile_x = new_tile_x
            self.tile_y = new_tile_y
            self.pixel_x = new_tile_x * TILE_SIZE
            self.pixel_y = new_tile_y * TILE_SIZE

            # Update sprite position if using sprite
            if self.has_sprite:
                self.actor.x = self.pixel_x + TILE_SIZE // 2
                self.actor.y = self.pixel_y + TILE_SIZE // 2 + Y_OFFSET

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
        if self.has_sprite:
            # Draw sprite
            self.actor.draw()
        else:
            # Fallback: draw as colored circle
            center_x = self.pixel_x + TILE_SIZE // 2
            center_y = self.pixel_y + TILE_SIZE // 2 + Y_OFFSET
            radius = TILE_SIZE // 3

            # Draw player as blue circle
            screen.draw.filled_circle((center_x, center_y), radius, (100, 149, 237))

            # Draw outline
            screen.draw.circle((center_x, center_y), radius, COLOR_BLACK)
