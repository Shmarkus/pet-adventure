"""
Home - Player's home
====================
Where you can feed and play with your dog.
"""

from entities.building import Building
from config.settings import *


class Home(Building):
    """Player's home location"""

    def __init__(self):
        super().__init__(
            name="Home",
            tile_x=12,
            tile_y=9,
            color=(139, 69, 19)  # Brown
        )

    def enter(self, game):
        """Enter home"""
        print("You're home! Press E to feed dog, Q to play with dog")
        # Phase 3: Add feeding and playing actions
