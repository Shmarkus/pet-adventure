"""
Chore House - Do chores to earn money
======================================
"""

from entities.building import Building
from config.settings import *
from ui.menu import Menu
import time


class ChoreHouse(Building):
    """Neighbor's house for doing chores"""

    def __init__(self):
        super().__init__(
            name="Chores",
            tile_x=5,
            tile_y=13,
            color=(184, 134, 11),  # Dark goldenrod
            entrance_side='north'  # Enter from above (faces main road)
        )
        self.last_chore_time = 0

    def enter(self, game):
        """Enter chore house - show menu"""
        menu = Menu("CHORE HOUSE")

        def do_chores():
            current_time = time.time()
            time_since_chore = current_time - self.last_chore_time

            if time_since_chore >= CHORE_COOLDOWN:
                game.money += CHORE_PAY
                self.last_chore_time = current_time
                game.show_message(f"Earned ${CHORE_PAY}!")
            else:
                remaining = int(CHORE_COOLDOWN - time_since_chore)
                game.show_message(f"Wait {remaining}s for next chore")

        menu.add_option(f"Do chores (+${CHORE_PAY})", do_chores)

        menu.show()
        game.current_menu = menu
