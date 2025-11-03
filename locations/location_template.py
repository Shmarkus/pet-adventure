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
7. Add to engine/game.py buildings list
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
