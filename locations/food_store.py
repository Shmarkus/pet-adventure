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
