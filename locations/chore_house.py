"""
Chore House - Do chores to earn money
======================================
"""

from entities.building import Building
from config.settings import *


class ChoreHouse(Building):
    """Neighbor's house for doing chores"""

    def __init__(self):
        super().__init__(
            name="Chores",
            tile_x=12,
            tile_y=15,
            color=(184, 134, 11)  # Dark goldenrod
        )

    def enter(self, game):
        """Enter chore house"""
        print("Help your neighbor! Press C to do chores (+$30)")
        # Phase 3: Add chore functionality
