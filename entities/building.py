"""
Building - A location the player can enter
===========================================
Base class for all buildings in the game.
"""

from config.settings import *
from pygame import Rect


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
            Rect(self.pixel_x, self.pixel_y + Y_OFFSET, TILE_SIZE, TILE_SIZE),
            self.color
        )

        # Draw border
        screen.draw.rect(
            Rect(self.pixel_x, self.pixel_y + Y_OFFSET, TILE_SIZE, TILE_SIZE),
            COLOR_BLACK
        )

        # Draw name above building
        screen.draw.text(
            self.name,
            (self.pixel_x, self.pixel_y + Y_OFFSET - 15),
            color=COLOR_WHITE,
            fontsize=14
        )
