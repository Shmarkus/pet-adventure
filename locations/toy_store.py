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
