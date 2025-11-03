"""
Park - Walk your dog
====================
"""

from entities.building import Building
from config.settings import *


class Park(Building):
    """Park location"""

    def __init__(self):
        super().__init__(
            name="Park",
            tile_x=19,
            tile_y=13,
            color=(34, 139, 34)  # Green
        )

    def enter(self, game):
        """Enter park"""
        print("Beautiful park! Press W to walk dog (free!)")
        # Phase 3: Add walking functionality
