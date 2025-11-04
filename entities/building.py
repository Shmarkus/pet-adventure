"""
Building - A location the player can enter
===========================================
Base class for all buildings in the game.
"""

from config.settings import *
from pygame import Rect
import pygame
import os


class Building:
    """
    A building that can be entered.

    Subclasses override the enter() method to define
    what happens when the player enters.
    """

    def __init__(self, name, tile_x, tile_y, color=COLOR_WALL, entrance_side='south', sprite=None):
        """
        Create a building.

        Args:
            name: Building name (e.g., "Food Store")
            tile_x: Tile X coordinate
            tile_y: Tile Y coordinate
            color: Color to draw building (used if no sprite)
            entrance_side: Which side the entrance is on ('north', 'south', 'east', 'west')
            sprite: Optional sprite name (e.g., 'home' loads images/home.png)
        """
        self.name = name
        self.tile_x = tile_x
        self.tile_y = tile_y
        self.color = color
        self.entrance_side = entrance_side

        # Load sprite image with proper alpha channel if provided
        self.sprite_image = None
        if sprite:
            sprite_path = os.path.join('images', f'{sprite}.png')
            if os.path.exists(sprite_path):
                self.sprite_image = pygame.image.load(sprite_path).convert_alpha()

        # Pixel position (for drawing)
        self.pixel_x = tile_x * TILE_SIZE
        self.pixel_y = tile_y * TILE_SIZE

    def is_player_at_entrance(self, player):
        """
        Check if player is at the entrance.

        Player must be at the specific entrance side.

        Args:
            player: The player object

        Returns:
            True if player is at entrance
        """
        # Check based on entrance side
        if self.entrance_side == 'south':
            # Player must be below building
            return player.tile_x == self.tile_x and player.tile_y == self.tile_y + 1
        elif self.entrance_side == 'north':
            # Player must be above building
            return player.tile_x == self.tile_x and player.tile_y == self.tile_y - 1
        elif self.entrance_side == 'east':
            # Player must be to the right of building
            return player.tile_x == self.tile_x + 1 and player.tile_y == self.tile_y
        elif self.entrance_side == 'west':
            # Player must be to the left of building
            return player.tile_x == self.tile_x - 1 and player.tile_y == self.tile_y

        return False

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
        # Draw building - use sprite if provided, otherwise use colored square
        if self.sprite_image:
            # Draw sprite with transparency
            screen.surface.blit(self.sprite_image, (self.pixel_x, self.pixel_y + Y_OFFSET))
        else:
            # Draw building as a colored square
            screen.draw.filled_rect(
                Rect(self.pixel_x, self.pixel_y + Y_OFFSET, TILE_SIZE, TILE_SIZE),
                self.color
            )

            # Draw border lines individually (skip entrance side)
            px = self.pixel_x
            py = self.pixel_y + Y_OFFSET

            # Top line (north side)
            if self.entrance_side != 'north':
                screen.draw.line((px, py), (px + TILE_SIZE, py), COLOR_BLACK)

            # Bottom line (south side)
            if self.entrance_side != 'south':
                screen.draw.line((px, py + TILE_SIZE), (px + TILE_SIZE, py + TILE_SIZE), COLOR_BLACK)

            # Left line (west side)
            if self.entrance_side != 'west':
                screen.draw.line((px, py), (px, py + TILE_SIZE), COLOR_BLACK)

            # Right line (east side)
            if self.entrance_side != 'east':
                screen.draw.line((px + TILE_SIZE, py), (px + TILE_SIZE, py + TILE_SIZE), COLOR_BLACK)

        # Draw name above building
        screen.draw.text(
            self.name,
            (self.pixel_x, self.pixel_y + Y_OFFSET - 15),
            color=COLOR_WHITE,
            fontsize=14
        )
